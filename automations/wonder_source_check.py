# Code check (Sebastian 2026-11-27): "if you do something that has a design, the source of truth has to be in Wonder."
# Every UI project we change must carry WONDER.md with a Wonder link (app.wonder.so) to its design. Flags UI repos
# touched in the last N days (default 3) that lack it. Add repos to UI_REPOS as we build them.
import os,subprocess,sys,time
UI_REPOS=["~/.buzz/REPOS/big-bear-outlook","~/.buzz/REPOS/veto-taste-gallery","~/.buzz/automations/taste","~/.buzz/REPOS/palomar-release-main","~/.buzz/REPOS/kite-restyle"]
days=float(sys.argv[sys.argv.index("--since-days")+1]) if "--since-days" in sys.argv else 3
bad=0
for r in map(os.path.expanduser,UI_REPOS):
    if not os.path.isdir(r): continue
    out=subprocess.run(["git","-C",r,"log",f"--since={int(days*24)} hours ago","--name-only","--format="],capture_output=True,text=True).stdout
    ui=[f for f in out.split() if f.endswith((".tsx",".jsx",".css",".html",".vue",".svelte"))]
    if not ui: continue
    w=os.path.join(r,"WONDER.md")
    if not os.path.exists(w) or "app.wonder.so" not in open(w).read():
        print(f"NO WONDER SOURCE: {r} ({len(ui)} UI file changes, no WONDER.md with an app.wonder.so link)"); bad+=1
print("OK" if not bad else f"{bad} UI projects changed without a Wonder source of truth")
