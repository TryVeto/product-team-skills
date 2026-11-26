#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["mcp>=1.2,<2"]
# ///
"""Tinycast MCP server.

Tinycast (https://github.com/abue-ammar/tinycast) is a native macOS launcher.
It has no MCP server, CLI, AppleScript dictionary or HTTP API of its own. It
exposes two control surfaces, and this server wraps both:

1. Deeplinks: tinycast://command/<slug>, tinycast://search?fallbackText=...,
   tinycast://settings/<tab>, tinycast://quicklink/<uuid> and so on
   (docs/features/deeplinks.md in the Tinycast repo).
2. Its on-disk stores: snippet Markdown files (watched live by the app),
   note Markdown files (re-listed on every show), the quicklinks SQLite
   database (read-only here) and ~/.config/tinycast*/settings.json.

Deeplinks that carry input, or that act outside Tinycast (quicklinks,
snippets, window and system actions), make Tinycast show a consent dialog
(Always Allow / Run Once / Cancel). A person must answer it.
"""

from __future__ import annotations

import json
import os
import plistlib
import re
import shutil
import sqlite3
import subprocess
import time
import urllib.parse
from dataclasses import dataclass
from pathlib import Path

from mcp.server.fastmcp import FastMCP

HOME = Path.home()

VARIANTS = [
    # (app path, bundle id, settings folder)
    ("/Applications/Tinycast.app", "com.abueammar.tinycast", ".config/tinycast"),
    ("/Applications/Tinycast Beta.app", "com.abueammar.tinycast.beta", ".config/tinycast-beta"),
    (str(HOME / "Applications/Tinycast.app"), "com.abueammar.tinycast", ".config/tinycast"),
    (str(HOME / "Applications/Tinycast Beta.app"), "com.abueammar.tinycast.beta", ".config/tinycast-beta"),
]

BUILTIN_COMMANDS = [
    "ai-chat", "ai-chat-window", "fix-grammar", "rewrite", "translate", "summarize",
    "calculator-history", "clipboard-history", "paste-sequentially", "search-emoji",
    "search-files", "search-menu-items", "switch-windows", "switch-windows-backwards",
    "open-camera", "create-custom-command", "search-custom-commands", "define",
    "join-next-meeting", "my-schedule", "create-event", "copy-meeting-link", "open-in-calendar",
    "show-notes", "create-note", "search-notes", "create-window-layout", "capture-window-layout",
    "switch-room", "create-room", "switch-to-previous-room", "tidy-current-room",
    "create-quicklink", "search-quicklinks", "import-quicklinks", "export-quicklinks",
    "search-snippets", "create-snippet", "export-settings", "import-settings",
    "import-from-raycast", "check-for-updates", "settings", "about", "support",
]
# Tinycast gives these no deeplink at all (they would run shell text or quit).
NO_LINK_COMMANDS = {"open-in-browser", "run-shell-command", "quit"}

SETTINGS_TABS = [
    "general", "icloud-sync", "applications", "system-settings", "system-actions", "commands",
    "quicklinks", "apple-shortcuts", "fallbacks", "clipboard", "snippets", "file-search",
    "window-management", "navigation", "notes", "calendar", "emoji", "dictation", "ai",
    "quick-actions", "extensions", "permissions", "backup", "about",
]


@dataclass
class App:
    path: str
    bundle_id: str
    settings_dir: Path
    executable: str
    version: str
    scheme: str

    @property
    def support_dir(self) -> Path:
        return HOME / "Library/Application Support" / self.bundle_id


def _load_app(path: str, bundle_id: str, settings_rel: str) -> App | None:
    plist = Path(path) / "Contents/Info.plist"
    if not plist.exists():
        return None
    info = plistlib.loads(plist.read_bytes())
    return App(
        path=path,
        bundle_id=info.get("CFBundleIdentifier", bundle_id),
        settings_dir=HOME / settings_rel,
        executable=info.get("CFBundleExecutable", Path(path).stem),
        version=info.get("CFBundleShortVersionString", "?"),
        scheme=info.get("TinycastURLScheme", "tinycast"),
    )


def _pid(app: App) -> int | None:
    exe = str(Path(app.path) / "Contents/MacOS" / app.executable)
    out = subprocess.run(["pgrep", "-f", "-x", re.escape(exe)], capture_output=True, text=True)
    pids = [int(p) for p in out.stdout.split()]
    return pids[0] if pids else None


def find_app() -> App:
    """Pick the Tinycast install: $TINYCAST_APP, else a running one, else the first installed."""
    override = os.environ.get("TINYCAST_APP")
    candidates = []
    if override:
        bid = "com.abueammar.tinycast.beta" if "Beta" in override else "com.abueammar.tinycast"
        rel = ".config/tinycast-beta" if "Beta" in override else ".config/tinycast"
        candidates.append((override, bid, rel))
    candidates += VARIANTS
    apps = [a for a in (_load_app(*c) for c in candidates) if a]
    if not apps:
        raise RuntimeError("Tinycast is not installed in /Applications or ~/Applications.")
    if override:
        return apps[0]
    running = [a for a in apps if _pid(a)]
    return (running or apps)[0]


def _settings(app: App) -> dict:
    f = app.settings_dir / "settings.json"
    try:
        return json.loads(f.read_text())
    except (OSError, ValueError):
        return {}


def _content_folder(app: App, section: str, default_name: str) -> Path:
    folder = (_settings(app).get(section) or {}).get("folder")
    if folder:
        return Path(os.path.expanduser(folder))
    return app.support_dir / default_name


def _defaults_bool(app: App, key: str) -> bool | None:
    out = subprocess.run(["defaults", "read", app.bundle_id, key], capture_output=True, text=True)
    if out.returncode != 0:
        return None
    return out.stdout.strip() == "1"


def _open_url(app: App, url: str, foreground: bool) -> None:
    args = ["open"] + ([] if foreground else ["-g"]) + ["-b", app.bundle_id, url]
    res = subprocess.run(args, capture_output=True, text=True)
    if res.returncode != 0:
        raise RuntimeError(f"open failed: {res.stderr.strip() or res.stdout.strip()}")


def _build_link(app: App, path: str, fallback_text: str | None, arguments, context) -> str:
    path = path.strip().lstrip("/")
    if path.startswith(f"{app.scheme}://"):
        path = path[len(app.scheme) + 3:]
    query = {}
    if fallback_text is not None:
        query["fallbackText"] = fallback_text
    if arguments is not None:
        query["arguments"] = json.dumps(arguments)
    if context is not None:
        query["context"] = json.dumps(context)
    url = f"{app.scheme}://{path}"
    if query:
        url += "?" + urllib.parse.urlencode(query, quote_via=urllib.parse.quote)
    return url


# ---------- snippet Markdown codec (matches docs/features/snippets.md) ----------

_ESC = {"\\": "\\\\", '"': '\\"', "\n": "\\n", "\r": "\\r", "\t": "\\t"}
_UNESC = {"\\": "\\", '"': '"', "n": "\n", "r": "\r", "t": "\t"}


def _q(s: str) -> str:
    return '"' + "".join(_ESC.get(c, c) for c in s) + '"'


def _unq(s: str) -> str:
    s = s.strip()
    if len(s) < 2 or s[0] != '"' or s[-1] != '"':
        raise ValueError(f"unquoted value {s!r}")
    out, i, body = [], 0, s[1:-1]
    while i < len(body):
        c = body[i]
        if c == "\\":
            i += 1
            if i >= len(body) or body[i] not in _UNESC:
                raise ValueError("unsupported escape")
            out.append(_UNESC[body[i]])
        else:
            out.append(c)
        i += 1
    return "".join(out)


def parse_snippet(path: Path) -> dict:
    raw = path.read_text()
    meta = {"name": path.stem.replace("-", " ").title(), "keyword": None, "enabled": True,
            "show_confirmation": False, "pinned": False}
    body = raw
    lines = raw.split("\n")
    if lines and lines[0].rstrip("\r") == "---":
        try:
            end = next(i for i in range(1, len(lines)) if lines[i].rstrip("\r") == "---")
        except StopIteration:
            raise ValueError("unterminated front matter")
        for line in lines[1:end]:
            line = line.rstrip("\r")
            if not line.strip():
                continue
            key, _, val = line.partition(":")
            key = key.strip().lower()
            val = val.strip()
            if key in ("name", "keyword"):
                meta[key] = _unq(val)
            elif key in ("enabled", "show_confirmation", "pinned"):
                if val not in ("true", "false"):
                    raise ValueError(f"{key} must be true or false")
                meta[key] = val == "true"
            else:
                raise ValueError(f"unknown key {key!r}")
        body = "\n".join(lines[end + 1:])
    meta["text"] = body
    meta["file"] = str(path)
    return meta


def render_snippet(name: str, keyword: str | None, enabled: bool, show_confirmation: bool,
                   pinned: bool, text: str) -> str:
    out = ["---", f"name: {_q(name)}"]
    if keyword:
        out.append(f"keyword: {_q(keyword)}")
    out.append(f"enabled: {'true' if enabled else 'false'}")
    out.append(f"show_confirmation: {'true' if show_confirmation else 'false'}")
    if pinned:
        out.append("pinned: true")
    out.append("---")
    return "\n".join(out) + "\n" + text


def _snippets(app: App) -> tuple[Path, list[dict], list[str]]:
    folder = _content_folder(app, "snippets", "Snippets")
    items, problems = [], []
    if folder.is_dir():
        for f in sorted(folder.rglob("*.md")):
            if any(p.startswith(".") for p in f.relative_to(folder).parts):
                continue
            try:
                items.append(parse_snippet(f))
            except (ValueError, OSError) as e:
                problems.append(f"{f.name}: {e}")
    return folder, items, problems


def _find_snippet(items: list[dict], name_or_keyword: str) -> dict | None:
    k = name_or_keyword.strip().lower()
    for s in items:
        if s["name"].lower() == k or (s["keyword"] or "").lower() == k or Path(s["file"]).stem.lower() == k:
            return s
    return None


def _safe_filename(name: str) -> str:
    # Same slug rule as Tinycast's SnippetMarkdownSerializer.slug(for:).
    return "-".join(p for p in re.split(r"[^0-9a-z]+", name.lower()) if p) or "snippet"


def _trash(path: Path) -> str:
    dest_dir = HOME / ".Trash"
    dest = dest_dir / path.name
    if dest.exists():
        dest = dest_dir / f"{path.stem} {time.strftime('%H.%M.%S')}{path.suffix}"
    shutil.move(str(path), str(dest))
    return str(dest)


# ---------------------------------- tools ----------------------------------

mcp = FastMCP("tinycast")


@mcp.tool()
def tinycast_status() -> dict:
    """Which Tinycast is installed and running, its URL scheme, data folders and which features are on."""
    app = find_app()
    return {
        "app": app.path,
        "bundle_id": app.bundle_id,
        "version": app.version,
        "running_pid": _pid(app),
        "url_scheme": app.scheme,
        "settings_file": str(app.settings_dir / "settings.json"),
        "snippets_folder": str(_content_folder(app, "snippets", "Snippets")),
        "notes_folder": str(_content_folder(app, "notes", "Notes")),
        "snippets_enabled": _defaults_bool(app, "snippetsEnabled"),
        "notes_enabled": _defaults_bool(app, "notesEnabled"),
        "control_surfaces": "tinycast:// deeplinks, snippet/note Markdown files, quicklinks SQLite "
                            "(read-only). No AppleScript, CLI or HTTP API.",
    }


@mcp.tool()
def tinycast_list_commands() -> dict:
    """Built-in command slugs and Settings tabs you can open with tinycast_run_command / tinycast_open_settings,
    plus the other deeplink shapes tinycast_open accepts."""
    return {
        "commands": BUILTIN_COMMANDS,
        "settings_tabs": SETTINGS_TABS,
        "no_deeplink": sorted(NO_LINK_COMMANDS),
        "other_links": [
            "search?fallbackText=<text>", "command/<slug>", "window-command/<slug> (e.g. left-half)",
            "system-action/<slug> (e.g. lock-screen, set-volume)", "quicklink/<uuid>",
            "custom-command/<uuid>", "quick-action/<uuid>", "apple-shortcut/<uuid>",
            "snippet/<percent-encoded path>", "note/<file name>", "chat/<uuid>",
            "window-size/<uuid>", "window-layout/<uuid>", "window-room/<uuid>",
            "settings/<tab>", "extensions/<owner>/<extension>/<command>",
        ],
        "consent": "Links that carry input, or act outside Tinycast (window/system actions, quicklinks, "
                   "snippets, custom commands, shortcuts), show a Tinycast dialog a person must answer.",
    }


@mcp.tool()
def tinycast_open(path: str, fallback_text: str | None = None, arguments: dict | list | None = None,
                  context: dict | list | None = None, foreground: bool = True) -> dict:
    """Open any Tinycast deeplink. `path` is the part after tinycast://, e.g. "command/clipboard-history",
    "window-command/left-half" or "settings/snippets". `arguments` and `context` are sent as JSON.
    foreground=True (default) activates Tinycast first; its palette hides again at once without it.
    Use foreground=False only for links that paste into the app in front (snippets, Paste Sequentially)."""
    app = find_app()
    url = _build_link(app, path, fallback_text, arguments, context)
    _open_url(app, url, foreground)
    return {"opened": url, "may_need_consent": bool(fallback_text or arguments or context)}


@mcp.tool()
def tinycast_run_command(slug: str, fallback_text: str | None = None, foreground: bool = True) -> dict:
    """Run a built-in Tinycast command by slug (see tinycast_list_commands), e.g. "clipboard-history",
    "search-snippets", "show-notes". `fallback_text` seeds a search screen (triggers a consent dialog)."""
    slug = slug.removeprefix("command:").removeprefix("command/")
    if slug in NO_LINK_COMMANDS:
        raise ValueError(f"Tinycast gives '{slug}' no deeplink.")
    if slug not in BUILTIN_COMMANDS:
        raise ValueError(f"Unknown command '{slug}'. Call tinycast_list_commands.")
    return tinycast_open(f"command/{slug}", fallback_text=fallback_text, foreground=foreground)


@mcp.tool()
def tinycast_search(text: str = "") -> dict:
    """Open the Tinycast launcher, optionally with `text` typed in (text triggers a consent dialog)."""
    return tinycast_open("search" if text else "", fallback_text=text or None, foreground=True)


@mcp.tool()
def tinycast_open_settings(tab: str = "general") -> dict:
    """Open Tinycast Settings on a tab (see tinycast_list_commands for slugs)."""
    if tab not in SETTINGS_TABS:
        raise ValueError(f"Unknown tab '{tab}'. One of: {', '.join(SETTINGS_TABS)}")
    return tinycast_open(f"settings/{tab}", foreground=True)


@mcp.tool()
def tinycast_list_snippets(query: str = "", include_text: bool = False) -> dict:
    """List Tinycast snippets (name, keyword, enabled, file). `query` filters by name, keyword or text."""
    app = find_app()
    folder, items, problems = _snippets(app)
    q = query.lower()
    out = []
    for s in items:
        if q and q not in s["name"].lower() and q not in (s["keyword"] or "").lower() and q not in s["text"].lower():
            continue
        row = {k: s[k] for k in ("name", "keyword", "enabled", "show_confirmation", "file")}
        if include_text:
            row["text"] = s["text"]
        out.append(row)
    return {"folder": str(folder), "count": len(out), "snippets": out, "unreadable": problems}


@mcp.tool()
def tinycast_get_snippet(name_or_keyword: str) -> dict:
    """Read one snippet by name, keyword (e.g. "/handoff") or file stem, including its full text."""
    _, items, _ = _snippets(find_app())
    s = _find_snippet(items, name_or_keyword)
    if not s:
        raise ValueError(f"No snippet named or keyed '{name_or_keyword}'.")
    return s


@mcp.tool()
def tinycast_save_snippet(name: str, text: str, keyword: str | None = None, enabled: bool = True,
                          show_confirmation: bool = False, overwrite: bool = False) -> dict:
    """Create a snippet (or replace one when overwrite=True). Writes the Markdown file Tinycast's
    folder watcher picks up live; no restart needed. Refuses a name or keyword already in use
    unless overwrite=True, which replaces that same file in place."""
    app = find_app()
    folder, items, _ = _snippets(app)
    existing = _find_snippet(items, name)
    clash = next((s for s in items if keyword and (s["keyword"] or "").lower() == keyword.lower()), None)
    if (existing or clash) and not overwrite:
        hit = existing or clash
        raise ValueError(f"Snippet '{hit['name']}' (keyword {hit['keyword']!r}) already exists at "
                         f"{hit['file']}. Pass overwrite=True to replace it.")
    target = existing or clash
    if target:
        path = Path(target["file"])
        pinned = target.get("pinned", False)
    else:
        folder.mkdir(parents=True, exist_ok=True)
        stem = _safe_filename(name)
        path, n = folder / f"{stem}.md", 2
        while path.exists():
            path, n = folder / f"{stem}-{n}.md", n + 1
        pinned = False
    content = render_snippet(name, keyword, enabled, show_confirmation, pinned, text)
    tmp = path.with_name(f".{path.name}.tmp")
    tmp.write_text(content)
    os.replace(tmp, path)
    back = parse_snippet(path)
    ok = back["name"] == name and back["keyword"] == keyword and back["text"] == text and back["enabled"] == enabled
    return {"saved": str(path), "replaced": bool(target), "read_back_matches": ok,
            "snippets_enabled": _defaults_bool(app, "snippetsEnabled")}


@mcp.tool()
def tinycast_delete_snippet(name_or_keyword: str) -> dict:
    """Move one snippet's file to the Trash (recoverable)."""
    _, items, _ = _snippets(find_app())
    s = _find_snippet(items, name_or_keyword)
    if not s:
        raise ValueError(f"No snippet named or keyed '{name_or_keyword}'.")
    return {"trashed": s["file"], "now_at": _trash(Path(s["file"]))}


@mcp.tool()
def tinycast_expand_snippet(name_or_keyword: str) -> dict:
    """Paste a snippet into the frontmost app via tinycast://snippet/<path>. Tinycast asks for consent first."""
    app = find_app()
    _, items, _ = _snippets(app)
    s = _find_snippet(items, name_or_keyword)
    if not s:
        raise ValueError(f"No snippet named or keyed '{name_or_keyword}'.")
    return tinycast_open("snippet/" + urllib.parse.quote(str(Path(s["file"]).resolve()), safe="/"), foreground=False)


@mcp.tool()
def tinycast_list_quicklinks(query: str = "") -> dict:
    """List Tinycast quicklinks (id, name, link, enabled) from its database, read-only."""
    app = find_app()
    db = app.support_dir / "quicklinks.sqlite3"
    if not db.exists():
        return {"count": 0, "quicklinks": []}
    con = sqlite3.connect(f"file:{db}?mode=ro", uri=True)
    try:
        rows = con.execute("select id, name, link, open_with, is_enabled, pinned_at is not null "
                           "from quicklinks order by name collate nocase").fetchall()
    finally:
        con.close()
    q = query.lower()
    out = [{"id": r[0], "name": r[1], "link": r[2], "open_with": r[3], "enabled": bool(r[4]),
            "pinned": bool(r[5]), "deeplink": f"{app.scheme}://quicklink/{r[0]}"}
           for r in rows if not q or q in r[1].lower() or q in r[2].lower()]
    return {"count": len(out), "quicklinks": out}


@mcp.tool()
def tinycast_create_quicklink(name: str, link: str, open_with: str | None = None) -> dict:
    """Open Tinycast's Create Quicklink editor pre-filled. Tinycast never saves a link-created quicklink
    on its own: a person confirms the consent dialog and presses Save."""
    ctx = {"name": name, "link": link}
    if open_with:
        ctx["openWith"] = open_with
    return tinycast_open("command/create-quicklink", context=ctx, foreground=True)


@mcp.tool()
def tinycast_open_quicklink(name_or_id: str, arguments: dict | None = None) -> dict:
    """Run a quicklink by name or id. `arguments` fills its {argument name="..."} fields. Asks for consent."""
    q = name_or_id.lower()
    links = tinycast_list_quicklinks()["quicklinks"]
    hit = next((l for l in links if l["id"].lower() == q or l["name"].lower() == q), None)
    if not hit:
        raise ValueError(f"No quicklink '{name_or_id}'.")
    return tinycast_open(f"quicklink/{hit['id']}", arguments=arguments)


@mcp.tool()
def tinycast_list_notes() -> dict:
    """List Tinycast notes (one .md file each), newest first."""
    folder = _content_folder(find_app(), "notes", "Notes")
    files = sorted((f for f in folder.glob("*.md") if not f.name.startswith(".")),
                   key=lambda f: f.stat().st_mtime, reverse=True) if folder.is_dir() else []
    return {"folder": str(folder), "notes": [
        {"title": f.stem, "file": str(f), "modified": time.strftime("%Y-%m-%d %H:%M", time.localtime(f.stat().st_mtime))}
        for f in files]}


@mcp.tool()
def tinycast_read_note(title: str) -> dict:
    """Read a Tinycast note by title (its file name without .md)."""
    f = _content_folder(find_app(), "notes", "Notes") / f"{title}.md"
    if not f.is_file():
        raise ValueError(f"No note '{title}'.")
    return {"title": title, "file": str(f), "text": f.read_text()}


@mcp.tool()
def tinycast_write_note(title: str, text: str, overwrite: bool = False, open_after: bool = False) -> dict:
    """Create a Tinycast note (or replace it with overwrite=True). Tinycast re-lists notes each time it
    shows them. Avoid overwriting a note open with unsaved edits in Tinycast."""
    if "/" in title or title in (".", "..") or not title.strip():
        raise ValueError("Title must be a plain file name.")
    app = find_app()
    folder = _content_folder(app, "notes", "Notes")
    folder.mkdir(parents=True, exist_ok=True)
    f = folder / f"{title}.md"
    if f.exists() and not overwrite:
        raise ValueError(f"Note '{title}' exists. Pass overwrite=True to replace it.")
    tmp = f.with_name(f".{f.name}.tmp")
    tmp.write_text(text)
    os.replace(tmp, f)
    res = {"saved": str(f)}
    if open_after:
        res["opened"] = tinycast_open("note/" + urllib.parse.quote(f.name, safe=""), foreground=True)["opened"]
    return res


if __name__ == "__main__":
    mcp.run()
