#!/usr/bin/env bash
# Two new question paintings for Advanced OPC Formula (its launch pass, November 26, 2026): "Where
# is it made?" and "What if it isn't right for me?". New pictures, so the first attached picture is
# the page's own colour question painting (opc-take-colour-a: framing and colour), then its grapes
# and its plants, as paint_colour.sh attaches them.
#   bash reference/ink-pages/questions/paint_new_opc.sh made-a refund-a [...]
# Out: originals/opc-<key>-colour-<take>.png. stdin must be /dev/null, or codex exec waits.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
LOGS="$HERE/plates/logs"
REF0="$HERE/originals/opc-take-colour-a.png"
REF1="$HERE/../opc/originals/why-seedsbig-ah.png"
REF2="$HERE/../opc/originals/inside-nine-ah.png"
mkdir -p "$LOGS" "$HERE/originals"
for name in "$@"; do
  key="${name%-*}"
  take="${name##*-}"
  out="opc-$key-colour-$take"
  codex exec --skip-git-repo-check -C "$HERE" -s workspace-write -c model_reasoning_effort="low" \
    -o "$LOGS/$out.txt" -i "$REF0" -i "$REF1" -i "$REF2" -- \
    "Read the picture order in prompts/opc-$key-colour.txt and follow it exactly. Use your built-in image generation tool to make exactly ONE picture (landscape 1536x1024). Copy the generated PNG into originals/ as $out.png. Reply with its full path." \
    < /dev/null > "$LOGS/$out.out" 2>&1 &
  sleep 2
done
wait
ls -la "$HERE/originals" | grep -E "opc-(made|refund)-colour" | tail -n 20
