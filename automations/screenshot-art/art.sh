#!/bin/zsh
# Puts each new screenshot in ~/Screenshots on a dark backdrop (rounded corners, soft shadow),
# saves it to ~/Screenshots/Shareable, and copies the newest one to the clipboard.
setopt extendedglob
SRC="$HOME/Screenshots"; OUT="$SRC/Shareable"; M=/opt/homebrew/bin/magick; T=$(mktemp -d)
mkdir -p "$OUT"; STAMP="$OUT/.last"; [[ -f $STAMP ]] || touch "$STAMP"
sleep 1; newest=""
for f in "$SRC"/*.png(N.); do
  [[ "$f" -nt "$STAMP" ]] || continue
  o="$OUT/$(basename "$f")"; [[ -f "$o" ]] && continue
  read w h <<< $($M identify -format "%w %h" "$f")
  r=$(( (w<h?w:h) / 60 + 12 )); pad=$(( (w>h?w:h) / 10 + 40 )); sg=$(( pad/4 > 40 ? 40 : pad/4 ))
  # 1 rounded screenshot
  $M -size ${w}x${h} xc:none -fill white -draw "roundrectangle 0,0,$((w-1)),$((h-1)),$r,$r" "$T/mask.png"
  $M "$f" "$T/mask.png" -alpha off -compose CopyOpacity -composite "$T/round.png"
  # 2 shadow
  $M "$T/round.png" -background black -shadow 55x${sg}+0+$((pad/8)) "$T/shadow.png"
  # 3 backdrop, then shadow, then screenshot, all centered
  bds=("$SRC/Backdrops"/*.(jpg|jpeg|png|heic)(N)); bd=""; (( ${#bds} )) && bd=${bds[$(( RANDOM % ${#bds} + 1 ))]}
  if [[ -n "$bd" ]]; then $M "$bd" -resize "$((w+2*pad))x$((h+2*pad))^" -gravity center -extent $((w+2*pad))x$((h+2*pad)) "$T/bg.png"
  else $M -size $((w+2*pad))x$((h+2*pad)) xc:"#2E2E30" "$T/bg.png"; fi
  $M "$T/bg.png" \
     "$T/shadow.png" -gravity center -compose over -composite \
     "$T/round.png" -gravity center -compose over -composite "$o" && newest="$o"
done
touch "$STAMP"; rm -rf "$T"
[[ -n "$newest" ]] && osascript -e "set the clipboard to (read (POSIX file \"$newest\") as «class PNGf»)"
exit 0
