#!/usr/bin/env bash
# NuriCell's grey ink chapter paintings repainted in California colour, compositions kept (Mo's
# goal of November 26, 2026: the NuriCell page superb; the same way the other four product pages
# went on November 17-18). Codex repaints each approved painting; the repaints ship as painted
# (build_nuricell.py: the lighthouse, Dr. Liu's view west and its grass, the redwood round;
# ../nuricell-pairs/build_nuricell_pairs.py: the three ranch scenes).
#   bash reference/ink-pages/nuricell/paint_colour.sh <key>-<take> [...]
#   key: lighthouse stove windmill rider west grass rings, then the edits of those repaints
#        (lighthouse-unlit: the lamp out; windmill-nowheel: the wheel taken away, to turn it over)
#        and two new pictures with no first picture: capsule-open (the opened capsule with no
#        powder) and buy-bluff (the grass and poppies the real bottle stands in)
# The first attached picture is the approved painting; then the page's coast (opening-clearday2-ch)
# and its window sill (research-berkeley-shelf-v1) for how its paintings are coloured now.
# Out: originals/<key>-colour-<take>.png. stdin must be /dev/null, or codex exec waits on it.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
LOGS="$HERE/plates/logs"
PAIRS="$HERE/../nuricell-pairs/originals"
COAST="$HERE/originals/opening-clearday2-ch.png"
SILL="$HERE/originals/research-berkeley-shelf-v1.png"
mkdir -p "$LOGS" "$HERE/originals"
declare -A SRC=(
  [lighthouse]="$HERE/originals/why-lighthouse-a2.png"
  [stove]="$PAIRS/ranch-stove.png"
  [windmill]="$PAIRS/ranch-windmill-v2.png"
  [rider]="$PAIRS/ranch-rider.png"
  [west]="$HERE/originals/liu-berkeley-west-ink-v2b.png"
  [grass]="$HERE/originals/liu-berkeley-grass-v1.png"
  [rings]="$HERE/originals/daily-rings-b1.png"
  [lighthouse-unlit]="$HERE/originals/lighthouse-colour-a.png"
  [windmill-nowheel]="$HERE/originals/windmill-colour-a.png"
  [capsule-open]=""
  [buy-bluff]=""
)
declare -A SHAPE=(
  [lighthouse]="portrait 1024x1536"
  [stove]="landscape, the same proportions as the first attached picture"
  [windmill]="landscape, the same proportions as the first attached picture"
  [rider]="landscape, the same proportions as the first attached picture"
  [west]="landscape 1536x1024"
  [grass]="landscape 1536x1024"
  [rings]="square 1024x1024"
  [lighthouse-unlit]="portrait 1024x1536"
  [windmill-nowheel]="landscape, the same proportions as the first attached picture"
  [capsule-open]="landscape 1536x1024"
  [buy-bluff]="portrait 1024x1536"
)
for name in "$@"; do
  key="${name%-*}"
  take="${name##*-}"
  out="$key-colour-$take"
  first=()
  how="using the first attached picture as the image to repaint"
  case "$key" in
    *-unlit | *-nowheel) how="by EDITING the first attached picture" ;;
  esac
  if [ -n "${SRC[$key]}" ]; then first=(-i "${SRC[$key]}"); else how="a new picture"; fi
  codex exec --skip-git-repo-check -C "$HERE" -s workspace-write -c model_reasoning_effort="low" \
    -o "$LOGS/$out.txt" "${first[@]}" -i "$COAST" -i "$SILL" -- \
    "Read the picture order in prompts/$key-colour.txt and follow it exactly. Use your built-in image generation tool to make exactly ONE picture (${SHAPE[$key]}), $how. Copy the generated PNG into originals/ as $out.png. Reply with its full path." \
    < /dev/null > "$LOGS/$out.out" 2>&1 &
  sleep 2
done
wait
ls -la "$HERE/originals" | grep colour- | tail -n 30
