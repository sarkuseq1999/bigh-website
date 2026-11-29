# Green Bee Propolis, ready for launch (November 26, 2026)

Mo's goal: the page ready to go live, its "aesthetic, content, marketing, UI, design ... superb";
Add to cart comes later.

## How it was looked at

`shoot.py <base-url> <round>` scrolls the page like a visitor (1440x900 with a mouse wheel, a
390x844 phone at 2x) and photographs every screen after it settles: `before/` is the built site
at `main` `cf4d8b26` (the live site of that morning), `after/` the built site with this pass.
`shoot_chapters.py` takes one picture per chapter (menu bar hidden): quick looks while building
(`work1/` to `work3/`: dev site; 1440, 1024, 768 and 390 px) and the review page's pairs
(`before-chapters/` from the public demo, `after-chapters/` from the final build). All of these
are in `scripts/qa/out/propolis-superb/` (git-ignored). Kept here: `review/` (the page Mo saw:
`index.html` and its pictures, gathered by `build_review.py`) and `capsule/` (the buy card with
a pale and a yellow capsule, `mock_capsule.py`: a mockup, nothing on the site changed).

## Scores before (Claude, out of 10)

| Part                    | Score | Why                                                                                                                             |
| ----------------------- | ----- | ------------------------------------------------------------------------------------------------------------------------------- |
| Opening                 | 9     | The name, the real bottle and Minas Gerais; price, supply and the 45 days on the first screen.                                  |
| 01 Why green propolis   | 8.5   | The gold running into the cracks; short words; the bee's 7 minutes.                                                             |
| 02 What's inside        | 6.5   | One row, then three loose grey notes; a heavy black ink dish on a color page; half the screen empty.                            |
| 03 The research         | 8     | Clear list. Its heading said "the ingredients" on a one-ingredient page, under a label that had just said "The research".       |
| 04 How to take it       | 5.5   | "Take 1 capsule a day." and nothing else; the buy box under it and the first question say the same.                             |
| 05 Buy                  | 8.5   | The real bottle in its painted scene. The page's last Add to cart had no word of the 45 days.                                   |
| Questions, More, footer | 8.5   | A painting per answer; nothing to fix.                                                                                          |

## What changed

1. Research heading: "Seven studies, in plain words."
2. What's inside: the label's other lines as one card ("Also on the label"); the dish repainted
   in soft color with a yellow capsule (`resin-colour-b`).
3. How to take it: the label's direction in full as its lead; "60¢ a day, at $36 a bottle"
   (worked out from the shop's price); "Store in a cool, dry place."
4. Buy: "45 days to decide. Not right for you? Send it back for a refund." under Add to cart.

Left out on purpose: the label's "VEGAN" badge (propolis is made by bees), "100% natural" and "No
artificial flavor, color..." (the capsule is colored with titanium dioxide and yellow iron
oxide), and the label's "Supports immune system*" lines (health claims: Mo's and his lawyer's
call).

## Scores after

Inside 8.5, research 8.5, daily 8, buy 9; the page 8.5. What still holds it back is Mo's to
decide: the opening card's pale capsule beside the paintings' yellow one, no plain line on what
the product is for, no real customer words.

## Round two (the same day)

Round one went live on Mo's "Push it live". Claude's own 8.5 is not proof of "superb", so a
second reviewer (a subagent given only the live screens and the brand's two documents) scored
the live page: 7.5 overall (opening 7.5 and 8, the buy chapter 7, "More from BiGH" 6.5), with
defects. Fixed in round two: the rule and heavy bar by the opening's two facts, the index arrows,
"60¢ a day" beside the price and the credit in ink in the buy chapter, the questions' order, the
citations' line breaks, the room between a caption and the next label on phones. `round2/`
holds the two ideas left to Mo, drawn on the built page by `mock_round2.py`: the first buy box
with the scientists' credit under the button (`opening-a`, `opening-c`; the capsule is yellow in
both: Mo said "Yes, yellow" to it the same day, and it is built), and
"Why green propolis" ending on one study line (`why-a`, `why-c`). The review page shows round two
on top.

## Round three (November 27, 2026)

Round two went live on Mo's second "Push it live". A fresh outside reviewer (a subagent given
the 27 screens of the live page in `scripts/qa/out/propolis-superb/live-nov27/`, `DESIGN.md`,
`PRODUCT.md` and the page's content file, and no hints) scored it 7 overall: aesthetic 8, UI 8,
design 7.5, content 6.5, marketing 6. Its main point: a first-time visitor finishes the page
without learning why anyone takes propolis. That is the line waiting for Mo's lawyer, not a
design problem. Five word fixes it was right about (Propolis only): "Why green propolis" says
why it is green (young, still green shoot tips; poplar buds in Europe; Salatino et al. 2005), "one main
ingredient", "1 capsule a day" on the opening card, the ingredient's repeated second sentence,
the two trials' amounts beside one capsule's 200 mg. `shoot_round3.py` photographs those four
spots (`scripts/qa/out/propolis-superb/round3/` built, `round3-before/` live); `build_review.py`
cuts them for the review page, which shows round three on top with Mo's five choices.

## Round four (November 28, 2026)

Mo answered the open choices with "Your picks" (Claude's picks: 1B, 3A, 4B). Built: the
scientists' credit under the opening's first Add to cart too (the `opening-c` mockup of round
two, with the line balanced on two lines), and four questions in place of six ("How do I take
Green Bee Propolis?" and "How long does one bottle last?" repeated the page). "Why green
propolis" stays as it is (no 2021 study line). `shoot_round4.py` photographs the first screen,
the purchase block at seven widths and in Korean, and the questions
(`scripts/qa/out/propolis-superb/round4/`).
