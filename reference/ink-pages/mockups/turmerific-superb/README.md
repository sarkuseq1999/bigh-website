# Turmerific, ready for launch (November 26, 2026)

Mo's goal: the Turmerific page ready to go live, its "aesthetic, content, marketing, UI, design ...
superb" (Add to cart comes later). The design notes are in `docs/DESIGN-DECISIONS.md` ("Turmerific,
ready for launch"); this folder holds how the page was looked at and the review page.

## How it was looked at

`shoot.py` scrolls the page like a visitor (1440x900 with the mouse wheel, and a 390x844 phone) and
photographs every screen after it settles. The live page first (round `live`, from the public
demo), then the build. Scores of the live page, out of 10: opening 9, Why (the gold soaking out)
8.5, "What's inside" 6.5, research 7, "How to take it" 7, buy 8.5, questions 7.5. After: Why 9,
inside 8.5, research 8.5, daily 8, buy 9, questions 8.5 (the page about 8.5).

What held each part back, and what changed:

- **What's inside:** three grey notes under one ingredient (the label line, the other ingredients,
  the science note) read as loose ends. Now the label card NuriCell and Green Bee Propolis have.
- **Research:** "The research on the ingredients" on a one-ingredient page; the line under it
  called all six studies Longvida studies and said each gives its dose, which two did not and one
  (a general curcumin review) could not. A copy editor (a subagent) flagged it; the doses and the
  2020 trial's design were read from the PubMed abstracts (25277322, 29951592, 32512782).
- **How to take it:** a small grey line indented 22px under the painted sum, the third time the
  page says it. Now the lead in ink on the heading's edge.
- **Buy:** the 45 days only at the top of the page.
- **Questions:** two questions buyers ask were missing (where it is made, what if it is not right);
  the first answer repeated the page a third time; the trial answer did not say "No".
- **Everywhere:** chapter lines 22px right of their heading, a leftover from a side line removed
  on October 26.

## Files

- `shoot.py`: the visitor's screens (`scripts/qa/out/turmerific-superb/<round>/`, git-ignored).
- `shoot_chapters.py`: one picture per chapter (rounds `before-chapters`, `after-chapters`).
- `shoot_questions.py`: the two new questions opened, and where to cut the phone pictures.
- `build_review.py`: copies the pictures the review page shows into `review/img/`.
- `review/index.html`: the review page (published as an Artifact for Mo).

The two new question paintings: `../../questions/paint_turmerific_new.sh` (Codex, Mo's ChatGPT
plan), prompts `../../questions/prompts/turmerific-{made,refund}-colour.txt`; takes `a` kept, the
`b` takes in `codes/bigh-archive/turmerific-superb-unused-2026-11-26/`.
