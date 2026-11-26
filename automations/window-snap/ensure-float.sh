#!/bin/zsh
# Float the focused window in Spaceman if it's tiled, so manual resize/snap sticks.
S=/Applications/Spaceman.app/Contents/MacOS/spaceman
$S ctl debug 2>/dev/null | /usr/bin/python3 -c '
import json,sys
d=json.load(sys.stdin); f=d.get("focused")
fl=[x["window"] for x in d.get("floating",[])]
sys.exit(0 if (f is None or f in fl) else 1)' || $S ctl float >/dev/null
