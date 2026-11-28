#!/usr/bin/env python3
"""Build the smoke fixture: five state files and one operable prototype.

The smoke brief is not a pilot brief. It exists so the gates, the sidecar
and the interaction check can be run end to end on something real without
exposing or tuning against the pilot. Task: rename a saved search; the
first save fails and keeps the typed name; the retry is recorded.

Usage: python3 build.py   (writes states/, prototype.html, pairs.json, REPORT.md beside this file)
"""
import json
import os

HERE = os.path.dirname(os.path.abspath(__file__))
CSS = """
:root{--canvas:#131313;--panel:#1c1c1c;--ink:#f4f4f5;--ink-2:#a1a1aa;--line:rgba(255,255,255,.08);
--field:#8a8f98;--primary:#f4f4f5;--on-primary:#131313;--bad:#ff8f85}
*{box-sizing:border-box}
body{margin:0;background:var(--canvas);color:var(--ink);font:15px/1.5 Inter,system-ui,sans-serif;-webkit-font-smoothing:antialiased}
main{max-width:560px;margin:0 auto;padding:48px 20px}
h1{font-size:16px;font-weight:600;margin:0 0 4px}
.sub{color:var(--ink-2);margin:0 0 24px}
.panel{background:var(--panel);border:1px solid var(--line);border-radius:10px;padding:20px}
.row{display:flex;align-items:center;justify-content:space-between;gap:16px;flex-wrap:wrap}
.name{font-weight:600;overflow-wrap:anywhere}
.meta{color:var(--ink-2);font-size:13px;margin:2px 0 0}
label{display:block;font-size:13px;color:var(--ink-2);margin:0 0 6px}
input{width:100%;height:40px;padding:0 12px;border-radius:8px;border:1px solid var(--field);background:var(--canvas);color:var(--ink);font:inherit}
.actions{display:flex;gap:8px;margin-top:16px;flex-wrap:wrap}
button{height:36px;padding:0 14px;border-radius:8px;border:1px solid var(--line);background:transparent;color:var(--ink);font:inherit;font-weight:500;cursor:pointer}
button.primary{background:var(--primary);color:var(--on-primary);border-color:var(--primary)}
button[disabled]{opacity:.6;cursor:default}
button:focus-visible,input:focus-visible{outline:2px solid var(--ink);outline-offset:2px}
.status{margin:16px 0 0;font-size:13px;color:var(--ink-2);min-height:20px}
.status.bad{color:var(--bad)}
.mark{font-weight:600}
"""
HEAD = ("<!doctype html><html lang='en'><head><meta charset='utf-8'>"
        "<meta name='viewport' content='width=device-width, initial-scale=1'>"
        "<title>Saved search</title><style>" + CSS + "</style></head><body><main>"
        "<h1>Saved search</h1><p class='sub'>Shown in the left rail for everyone in this office.</p>")
TAIL = "</main></body></html>"
OLD, NEW = "Wires awaiting callback", "Callbacks still open this week"


def view(name, meta, status="", bad=False):
    return (f"<section class='panel'><div class='row'><div><div class='name'>{name}</div>"
            f"<p class='meta'>{meta}</p></div><button type='button'>Rename</button></div>"
            f"<p class='status{' bad' if bad else ''}' role='status'>{status}</p></section>")


def form(value, status="", bad=False, busy=False, retry=False):
    dis = " disabled" if busy else ""
    main = "Saving" if busy else ("Try again" if retry else "Save name")
    return (f"<section class='panel'><form><label for='n'>Name</label>"
            f"<input id='n' name='name' type='text' value='{value}' autocomplete='off'{dis}>"
            f"<div class='actions'><button class='primary' type='submit'{dis}>{main}</button>"
            f"<button type='button'{dis}>Cancel</button></div>"
            f"<p class='status{' bad' if bad else ''}' role='status'>{status}</p></form></section>")


STATES = {
    "default": view(OLD, "Last changed Tue, Nov 24 by Nora Bell"),
    "editing": form(NEW),
    "saving": form(NEW, "Saving the new name.", busy=True),
    "not-saved": form(NEW, "<span class='mark'>&#215; Not saved.</span> The name is still "
                           f"&#8220;{OLD}&#8221;. What you typed is kept in the field.", bad=True, retry=True),
    "saved": view(NEW, "Last changed today, 9:12 AM by you", "<span class='mark'>&#10003; Saved</span> at 9:12 AM."),
}
SCRIPT = """
<script>
const OLD=%s, states=%s; let typed='', tries=0;
const root=document.querySelector('main');
function show(key, html){ const old=root.querySelector('.panel'); const t=document.createElement('template');
  t.innerHTML=html; old.replaceWith(t.content.firstChild); wire(key); }
function wire(key){
  const p=root.querySelector('.panel'), input=p.querySelector('input');
  if(key==='default'||key==='saved'){ const b=p.querySelector('button');
    b.addEventListener('click',()=>{ show('editing',states.editing); const i=root.querySelector('input'); i.focus(); i.select(); }); return; }
  if(input && typed) input.value=typed;
  p.querySelector('form').addEventListener('submit',e=>{ e.preventDefault(); typed=input.value.trim(); if(!typed) return;
    show('saving',states.saving); tries++;
    setTimeout(()=>{ if(tries===1){ show('not-saved',states['not-saved']); root.querySelector('button.primary').focus(); }
      else { show('saved',states.saved.replaceAll(%s,typed)); root.querySelector('button').focus(); } }, 400); });
  p.querySelector('button[type=button]').addEventListener('click',()=>{ typed=''; show('default',states.default); root.querySelector('button').focus(); });
}
wire('default');
</script>
"""


def main():
    os.makedirs(os.path.join(HERE, "states"), exist_ok=True)
    for key, body in STATES.items():
        open(os.path.join(HERE, "states", key + ".html"), "w", encoding="utf-8").write(HEAD + body + TAIL)
    script = SCRIPT % (json.dumps(OLD), json.dumps(STATES), json.dumps(NEW))
    open(os.path.join(HERE, "prototype.html"), "w", encoding="utf-8").write(HEAD + STATES["default"] + script + TAIL)
    pairs = [["#f4f4f5", "#131313", "body"], ["#a1a1aa", "#131313", "body"], ["#f4f4f5", "#1c1c1c", "body"],
             ["#a1a1aa", "#1c1c1c", "body"], ["#131313", "#f4f4f5", "body"], ["#ff8f85", "#1c1c1c", "body"],
             ["#8a8f98", "#131313", "outline"]]
    json.dump(pairs, open(os.path.join(HERE, "pairs.json"), "w"))
    print("built", len(STATES), "states and prototype.html")


if __name__ == "__main__":
    main()
