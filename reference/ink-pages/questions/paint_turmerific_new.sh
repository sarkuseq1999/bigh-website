#!/usr/bin/env bash
# Turmerific's two new question paintings (November 26, 2026: where it is made, and the 45 days to
# decide), painted in colour from the start, as NuriCell's were the same day.
#   bash reference/ink-pages/questions/paint_turmerific_new.sh made-a refund-a [...]
# Refs: the page's breakfast answer in colour (the set's hand and framing), then the opening's
# turmeric farm (made) or the buy chapter's turmeric plant in flower (refund).
# Out: originals/turmerific-<key>-colour-<take>.png. stdin must be /dev/null, or codex exec waits.
set -u
HERE="$(cd "$(dirname "$0")" && pwd)"
LOGS="$HERE/plates/logs"
REF1="$HERE/originals/turmerific-take-colour-a.png"
mkdir -p "$LOGS" "$HERE/originals"
for name in "$@"; do
  key="${name%-*}"
  take="${name##*-}"
  case "$key" in
    made) REF2="$HERE/../turmerific/originals/opening-field-ah.png" ;;
    refund) REF2="$HERE/../turmerific/originals/gpt25-buy-plant.png" ;;
    *) echo "unknown key $key" >&2; exit 1 ;;
  esac
  out="turmerific-$key-colour-$take"
  codex exec --skip-git-repo-check -C "$HERE" -s workspace-write -c model_reasoning_effort="low" \
    -o "$LOGS/$out.txt" -i "$REF1" -i "$REF2" -- \
    "Read the picture order in prompts/turmerific-$key-colour.txt and follow it exactly. Use your built-in image generation tool to make exactly ONE picture (landscape 1536x1024). Copy the generated PNG into originals/ as $out.png. Reply with its full path." \
    < /dev/null > "$LOGS/$out.out" 2>&1 &
  sleep 2
done
wait
ls -la "$HERE/originals" | grep "turmerific-.*-colour-" | tail -n 20
