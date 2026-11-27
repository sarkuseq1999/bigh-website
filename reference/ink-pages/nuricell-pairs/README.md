# NuriCell pairs: on the ranch

"Why these four work together" on NuriCell's ink page. Mo found the 1A scenes' white powder heaps
with gold on top "a little strange, like drugs" (October 27, 2026). Ideas page (A two hands, B an old
California ranch, C a gold trail map): `../mockups/nuricell-pairs/index.html`, artifact
`H9XUk1ya3vXH7Ei7WvghnL`. Mo picked **B**. Built page recorded: `../mockups/nuricell-pairs/built.html`,
artifact `S6d2aNgCzBhZMUHdoQQebb`.

## In colour (November 26, 2026)

On Mo's goal of November 26, 2026 (the NuriCell page superb) the three scenes were repainted in
California colour, compositions kept: `../nuricell/paint_colour.sh` (`stove-a`, `windmill-a`,
`rider-a`, then `windmill-nowheel-a`, an edit of the colour windmill), prompts in
`../nuricell/prompts/<key>-colour.txt`, takes in `../nuricell/originals/<key>-colour-a.png`.
`build_nuricell_pairs.py` builds from those (`pair-*-v2.webp`). In colour the grass, the
firewood and the saddle leather are warm too, so the gold leaf is looked for only inside each
scene's own boxes (`GOLD`); the wheel's half over the tower is its clean half turned half way
round (`CLEAN_FROM`), since the two colour takes paint the tower's head a little differently.
The grey takes below stay here; they no longer ship.

## Pictures

All by Codex on Mo's ChatGPT plan (`codex exec`, the crane style reference), no paid credits.

| Original (`originals/`)      | Prompt                                                   | Used as                          |
| ---------------------------- | -------------------------------------------------------- | -------------------------------- |
| `ranch-stove.png`            | `prompts/subjects.txt` (`ranch-stove`) + `_style.txt`    | firewood and the stove (flipped) |
| `ranch-windmill-v2.png`      | `prompts/subjects.txt` (`ranch-windmill-v2`) + `_style.txt` | the windmill and its tank     |
| `ranch-windmill-nowheel.png` | `prompts/ranch-windmill-nowheel.txt` (an edit of v2)     | the still windmill under the wheel |
| `ranch-rider.png`            | `prompts/subjects.txt` (`ranch-rider`) + `_style.txt`    | the rider and his horse          |

`paint_pairs.py` sends the orders in `prompts/subjects.txt` (one line per picture); the wheel-less
repaint was sent by hand with the attached painting (`-i`). Run `codex exec` with stdin closed
(`< /dev/null`): left open, it waits forever.

`build_nuricell_pairs.py` turns them into the site's pictures (`public/images/products/nuricell/ink/
pair-*-v1.webp`) and writes `src/components/product/ink/nuricell-pairs.ts`.

The originals of ideas A and C, the first windmill (its gold read as straw) and the first keepsake
tin (it read as a stash tin) are in `C:\Users\mcbig\Documents\codes\bigh-archive\nuricell-pairs-2026-10-27\`.
