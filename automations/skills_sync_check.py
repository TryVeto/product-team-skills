# Code check (Sebastian 2026-11-27): every skill we add or edit must also be saved in the product-team skills repo.
# Flags skills in ~/.claude/skills that are missing from, or differ from, ~/.buzz/REPOS/product-team-skills/skills.
# Usage: python3 skills_sync_check.py [--since-days N]   (default 3: only skills changed recently, to skip old personal installs)
import os,sys,filecmp,time
LOCAL=os.path.expanduser("~/.claude/skills"); REPO=os.path.expanduser("~/.buzz/REPOS/product-team-skills/skills")
days=float(sys.argv[sys.argv.index("--since-days")+1]) if "--since-days" in sys.argv else 3
cut=time.time()-days*86400; bad=0
for name in sorted(os.listdir(LOCAL)):
    src=os.path.join(LOCAL,name,"SKILL.md")
    if not os.path.isfile(src) or os.path.islink(os.path.join(LOCAL,name)) or os.path.getmtime(src)<cut: continue
    dst=os.path.join(REPO,name,"SKILL.md")
    if not os.path.exists(dst): print("NOT IN REPO:",name); bad+=1
    elif not filecmp.cmp(src,dst,shallow=False): print("DIFFERS FROM REPO:",name); bad+=1
print("OK" if not bad else f"{bad} skills not saved to product-team-skills")
