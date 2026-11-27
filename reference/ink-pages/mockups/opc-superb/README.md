# Advanced OPC Formula, ready for launch (November 26, 2026)

Mo's goal: the page ready to go live, its "aesthetic, content, marketing, UI, design ... superb";
Add to cart comes later.

## How it was looked at

`shoot.py <base-url> <round>` scrolls the page like a visitor (1440x900 with a mouse wheel, a
390x844 phone at 2x) and photographs every screen after it settles: `before/` is the public demo
(the live site that evening), `after/` the built site with this pass. `shoot_chapters.py` takes one
picture per chapter (menu bar hidden): quick looks while building (`work1/`, `work2/`: dev site)
and the review page's pairs (`before-chapters/` from the public demo, `after-chapters/` from the
final build). All of these are in `scripts/qa/out/opc-superb/` (git-ignored). Kept here: `review/`
(the page Mo saw: `index.html` and its pictures, gathered by `build_review.py`).

## Scores before (Claude, out of 10)

| Part                    | Score | Why                                                                                                                                                                                                         |
| ----------------------- | ----- | ----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Opening                 | 8.5   | The vineyard at harvest, the name round the real bottle; price, supply and the 45 days on the first screen.                                                                                                 |
| Why it matters          | 8     | The cut grape's seeds turning to gold; three short lines.                                                                                                                                                   |
| What's inside           | 6.5   | Fine plant plates, but a typewriter label over the heading (against Mo's rule), an "In this chapter" index, a third grape bunch, Georgia italic amounts, two loose grey notes at the end; 13px list on phones. |
| The research            | 7.5   | Clear list under a plain heading; "Cochrane review · Cochrane"; journal names broke in two on phones.                                                                                                      |
| Dr. Iris Wang           | 7.5   | Honest and short; the mortar painting carries it.                                                                                                                                                           |
| How to take it          | 6.5   | The painted sum, then the same short direction the buy box and the first question give; half the column empty.                                                                                            |
| Buy                     | 8     | The real bottle in the vines. The page's last Add to cart had no word of the 45 days.                                                                                                                       |
| Questions, More, footer | 8.5   | A painting per answer. No word on where it is made or what happens if it isn't right.                                                                                                                      |

## What changed

See `docs/DESIGN-DECISIONS.md` ("Advanced OPC Formula, ready for launch").

## Reviews and scores after

A copy editor (a subagent) read every line; its study points were checked against the abstracts
at Europe PMC. Then an independent reviewer (a subagent, from the built site's photos, not told
Claude's score) scored the first version 7, mostly for What's inside's type (weights 740 and 680,
ochre amounts and toggle, against DESIGN.md) and a few phone and wording slips; fixed (see
`docs/DESIGN-DECISIONS.md`, point 8). Claude's score after both: 8.5 (inside 8.5, research 8.5,
daily 8.5, buy 8.5, questions 8.5; Dr. Wang 7.5, thin by nature). What still holds it back: no
real customer words, nothing plain on what it is for (the label's "Support Healthy Aging*" waits
for Mo's lawyer), the shared caution after "More from BiGH".
