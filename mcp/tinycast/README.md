# tinycast-mcp

A stdio MCP server that lets Claude Code (or any MCP client) control [Tinycast](https://github.com/abue-ammar/tinycast), the native macOS launcher.

Tinycast has no MCP server, CLI, AppleScript dictionary or HTTP API of its own. This server wraps the two control surfaces it does have:

- **Deeplinks** (`tinycast://command/<slug>`, `tinycast://search?fallbackText=…`, `tinycast://settings/<tab>`, `tinycast://quicklink/<uuid>` …), sent with `open -b <bundle id>`.
- **Its files**: snippet Markdown files (Tinycast watches the folder, so changes show up live), note Markdown files, and the quicklinks SQLite database (read-only).

It finds the installed app itself (`/Applications/Tinycast.app` or `Tinycast Beta.app`, preferring the one that is running). Set `TINYCAST_APP` to force one.

## Install

Needs [uv](https://docs.astral.sh/uv/). Dependencies are declared inline in `server.py`.

```sh
claude mcp add --scope user tinycast -- uv run --quiet --script /path/to/server.py
```

## Tools

| Tool | What it does |
|---|---|
| `tinycast_status` | Installed variant, version, PID, URL scheme, data folders, which features are on |
| `tinycast_list_commands` | Built-in command slugs, Settings tabs and other deeplink shapes |
| `tinycast_open` | Open any `tinycast://` deeplink, with optional `fallbackText`, `arguments`, `context` |
| `tinycast_run_command` | Run a built-in command (`clipboard-history`, `search-snippets`, `show-notes` …) |
| `tinycast_search` | Open the launcher, optionally with text typed in |
| `tinycast_open_settings` | Open Settings on a tab |
| `tinycast_list_snippets` / `tinycast_get_snippet` | Read snippets (name, keyword, enabled, text) |
| `tinycast_save_snippet` | Create or replace a snippet file in Tinycast's own format |
| `tinycast_delete_snippet` | Move a snippet file to the Trash |
| `tinycast_expand_snippet` | Paste a snippet into the frontmost app |
| `tinycast_list_quicklinks` | Read quicklinks |
| `tinycast_create_quicklink` | Open the Create Quicklink editor pre-filled (a person presses Save) |
| `tinycast_open_quicklink` | Run a quicklink, with its arguments |
| `tinycast_list_notes` / `tinycast_read_note` / `tinycast_write_note` | Read and write notes |

## Limits

- A deeplink that carries input, or acts outside Tinycast (quicklinks, snippets, window and system actions, custom commands), makes Tinycast show a consent dialog: **Always Allow / Run Once / Cancel**. A person has to answer it. Plain screen links (`command/search-snippets`, `settings/…`) open without asking.
- UI links open in the foreground by default; Tinycast's palette hides again straight away if it is opened in the background.
- Open in Browser, Run Shell Command and Quit have no deeplink by design.
- Snippets must be switched on in Tinycast (Settings → Snippets) for saved snippets to expand.
