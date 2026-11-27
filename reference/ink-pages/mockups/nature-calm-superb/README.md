# Nature Calm, ready for launch (November 26, 2026)

Mo's goal: the page ready to go live, its "aesthetic, content, marketing, UI, design ... superb";
Add to cart comes later. Built on the branch `nature-calm-superb` in a scratch worktree while the
other product pages had the same pass in their own.

## How it was looked at

`shoot.py <base-url> <round>` scrolls the page like a visitor (1440x900 with a mouse wheel, a
390x844 phone at 2x) and photographs every screen after it settles: `before/` is the public demo
(the live site that evening), `after/` the built site with this pass. `shoot_chapters.py` takes
one picture per chapter (menu bar hidden): `work1/`, `work2/` while building (dev site), and the
review page's pairs (`before-chapters/` from the public demo, `after-chapters/` from the final
build). All of these are in `scripts/qa/out/nature-calm-superb/` (git-ignored). Kept here:
`review/` (the page Mo saw: `index.html` and its pictures, gathered by `build_review.py`).

## Scores before (Claude, out of 10)

| Part                 | Score | Why                                                                                                                                                                        |
| -------------------- | ----- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Opening              | 8.5   | The high meadow, the real bottle, the buy card. Nothing to fix.                                                                                                            |
| Why (the lake)       | 7     | The still lake's gold line ran on past the water, down the bare paper: a yellow pole in the lake. The lines sat 22px in from their heading, like a slip.                  |
| What's inside        | 6     | Eighteen rows of one size (two and a half screens on a computer, six on a phone), then three loose grey notes.                                                           |
| The research         | 7.5   | A clear list. The seven gold stars meant seven studies, but nothing said so; the note credited a review to the wrong scientists; one study's summary overstated its result. |
| Dr. Liu and Dr. Wang | 7.5   | The portrait and the words are sound; the lines sat 22px in from the names.                                                                                                |
| How to take it       | 5.5   | "One bottle, one month." and one line the buy box and the first question said again.                                                                                      |
| Buy                  | 8.5   | The real bottle in the lavender. No word of the 45 days at the page's last Add to cart.                                                                                    |
| Questions            | 8     | A painting per answer; opened on how to take it (said three times already); nothing on where it is made or what if it isn't right.                                       |

## What changed

1. What's inside: two groups under small headings, "Eight nutrients at the heart of the formula"
   (full rows) and "With nine vitamins and calcium" (smaller rows; the label itself sets them
   apart: they carry a % Daily Value); what the amounts are per, once, under the heading; the
   label's other lines as one card ("Also on the label": other ingredients, vegetable cellulose).
   A first try set the vitamins two to a line: each wrapped into four to six short lines, so they
   are one to a line, just smaller.
2. Why: the still lake's gold line (`tahoe-still-v2`) lies on the water only: a sliver at the far
   shore, widening toward you, thinning out in the shallows; both layers trimmed at the same row, so
   the caption sits under the water, not under bare paper.
3. The lines of Why and of the scientists start on their heading's left edge (Nature Calm only).
4. The research heading is "Seven studies on stress and the ingredients." (the seven stars now
   mean something; not "behind the formula": four of the studies are about stress, and some came
   after it). "Show all seven studies" in words (every product page, in English).
5. How to take it: the label's direction in full as its lead, and what a day costs, "$2.67 a day,
   at $80 a bottle" (worked out from the shop's price).
6. Buy: "45 days to decide. Not right for you? Send it back for a refund." under Add to cart.
7. Questions: two new ones with new Codex paintings, "Where is Nature Calm made?" (a Sierra
   foothill in spring, lupine and poppies; it opens the list) and "What if Nature Calm isn't right
   for me?" (a parcel tied with twine, a lavender sprig under it).
8. A copy editor's pass (a subagent; five of the seven abstracts checked): the L-theanine trial's
   summary (only some sleep scores beat the placebo), the research note (not all the studies are
   Dr. Liu and Dr. Wang's), the 1994 note (a dose of glutathione), the Why line (defenses and the
   brain), the trial answer (four of the seven are reviews), the medicines answer, five ingredient
   lines that said the same thing twice, "norepinephrine".

Left out on purpose: the label's % Daily Values (printed against the pre-2020 values: vitamin C
60 mg is 100% there, 67% today); "Made in U.S.A." on the card (only an older label shows it; the
made-in-California answer is Mo's own word); storage (not on the current label's panel); the
label's front lines "Relieve stress, boost energy" (health claims, Mo's lawyer's call).

## Scores after

See the review page and docs/HANDOFF.md.
