# Turmerific in Ink & Gold

October 16, 2026. Branch `turmerific-ink` (worktree `codes/bigh-turmerific-ink`), from `origin/main`
934d313. NuriCell's ink template (`docs/superpowers/specs/2026-10-09-nuricell-ink-design.md`) with
Green Bee Propolis's additions (`../propolis/README.md`), and Turmerific's own paintings in every
chapter and its own signature moment in "Why it matters".

## Mo's picks

Round 1 offered two options for Why and for Buy, and one painting for each other chapter. Mo: "Why A
and Buy A" (October 16).

| Chapter        | Painting                                                                                              | Take(s)                             |
| -------------- | ----------------------------------------------------------------------------------------------------- | ----------------------------------- |
| Opening        | The real bottle between "Turm" and "erific" (sized to fit; one word on phones)                         | (no painting)                       |
| Why it matters | A turmeric root and a slice cut from it; as you arrive the slice turns gold and the gold soaks out into the paper | `why-soak-lit`, `why-soak-unlit` |
| What's inside  | A wooden spoon of golden curcumin powder and two capsules (made matte in the build: painted glossy)    | `inside-scoop`                      |
| The research   | Reading glasses on an open notebook, a turmeric leaf as a bookmark; no gold, so the eye rests         | `research-glasses`                  |
| How to take it | A glass of water and two gold capsules, and the painted sum 2 × 30 = 60                                | `daily-glass`, `daily-sum`          |
| Buy            | The real bottle standing in the turmeric plant in flower, as the label draws it; gold root slices at its foot | `buy-plant`                  |

No People chapter (the product has no person in its data; the credit line stays under Add to cart).
The card in the opening shows the two capsules from the daily painting. No big number in Why: the
data file has none, and none is invented. The liver question stays out of the questions until Mo has
done his research.

## Ready for launch (Mo's goal, November 26, 2026)

The page's words and layout after a visitor's look at every screen; the paintings above are
unchanged. The label card, the research heading, the daily lead, the 45 days under the last Add to
cart, two new questions with new paintings (`../questions/paint_turmerific_new.sh`), the chapter
lines on their heading's edge and a fact-checked copy edit: `docs/DESIGN-DECISIONS.md` ("Turmerific,
ready for launch") and `../mockups/turmerific-superb/README.md`. New strings m745-m749
(`translations_superb.py`, draft translations; the questions stay English like the rest of them).

## The opening: the turmeric field (Mo picked A, November 16, 2026)

The second product page to leave bare paper, after Advanced OPC Formula's vineyard (Mo's goal that
day: every product page superb). Three California places for turmeric were painted by Codex
(`paint_opening.sh`, `prompts/opening-{field,garden,ojai}-1.txt`; takes `a` and `b`, each with the
homepage's Big Sur close as the painter's hand) and mocked on the live page by script
(`../mockups/turmerific-opening/`; review page https://claude.ai/artifact/3oxar6sXLceaYD6Ka9ZxYC):
A a small Ventura County farm's turmeric field, freshly dug roots with bright orange cut ends
beside the rows, a eucalyptus windbreak and soft hills behind; B turmeric along a whitewashed
stucco garden wall with a lemon tree; C the Ojai Valley's bluffs glowing at dusk (it read as
Arizona). Mo picked **A** (take `opening-field-ah`), Claude's pick.

Built with Advanced OPC Formula's opening, now shared (`build_turmerific_opening.py` →
`opening-field-*-v1.webp`, `src/components/product/ink/turmerific-opening-art.ts`;
`painted-opening.tsx`, `painted-opening.module.css`): the hills under the name at row 575, the
ground at row 785 (inside the earth's wash). The field has much land between those rows, so at the
name's size the painting would be narrower than the window: it is drawn as wide as the window,
standing on the glass's foot, and the name is lifted 0.41 of its size (as far as in the mockup Mo
picked; OPC's 0.1). On a phone the painting is drawn closer (two bands of bare earth beside the
bottle taken out) so turmeric and a dug root stand on each side. Checks: `qa_turmerific_ink`
section `field`. The other five takes are in
`codes/bigh-archive/turmerific-opening-unused-2026-11-16/`.

## The signature: the gold soaks in

Absorption is the chapter's point ("A golden compound. A hard one to absorb."), told in the site's
own medium: watercolour soaking into rice paper. The template's new optional `why.soak` mode
(`product-types.ts`, `why.tsx`, `product-ink.module.css`): the build script works out when each
pixel turns gold (its distance from the slice divided by how far the gold reaches in that direction,
so the bloom grows in its own ragged shape, plus a fine noise on the wet edge) and writes ten masks
into one sprite (`soak-v1.webp`). The page stacks nine layers of the lit painting, each through one
mask, under the whole lit painting, and fades them in one after another: quick at first, then slower
as the bloom widens (layer k starts at (k / 10)² of 1.8 breaths). It waits for the same three things
as the lantern and the hive (bloom started, half in view, pictures decoded). Reduced motion and no
script: whole from the first paint. NuriCell's lantern and Propolis's spread are unchanged.

## Not chosen

Why B "tiny drops" (a trail of gold drops for Longvida's "tiny particles of fat": read as a sparkler)
and Buy B "California golden hour" (golden hills and an oak: says California, not turmeric). Their
originals are kept out of the public repo, in
`codes/bigh-archive/turmerific-ink-unused-originals-2026-10-16/`; their prompts stay in `prompts/`.

## Files

- `hf_turmerific.py`: GPT Image 2.5 jobs (ledger `%LOCALAPPDATA%/HiggsfieldAPI/bigh-turmerific-ink`,
  cap 42 jobs; Mo's $3 of October 16).
- `prompts/make_prompts.py`: writes the prompts (`_<name>.txt` the subject, `<name>.txt` the full
  prompt; `_style.txt` for ink, `_style-color.txt` for the Buy scenes).
- `build_turmerific.py`: originals → `public/images/products/turmerific/ink/` and
  `src/components/product/ink/turmerific-art.ts`.
- `translations-turmerific.cjs`: draft translations, keys m740 onward (Turmerific's range is
  m740-m779; m740-m744 used), not native-reviewed.
- QA: `scripts/qa/qa_turmerific_ink.py`. The old template's `scripts/qa/qa_turmerific.py` no longer
  applies to this page.

## The paintings in colour (Mo, November 17, 2026)

With Advanced OPC all colour, Mo chose the same way for the other pages: the same pictures in
color, page by page. Turmerific's grey ink paintings were the Why root, the research notebook and
the five questions (the spoon, the glass and the plant were already colour). `paint_colour.sh`
pads each October take with its own paper to 1024 x 1536 (`plates/colour/`, git-ignored) and has
Codex repaint it with the page's own spoon and plant as the colour reference
(`prompts/{lit,notebook}-colour.txt`). The Why needs two layers in register: `lit-colour-a` is the
repaint of October's lit take (the root's skin warm tan, the gold leaf and the soaked stain kept),
`unlit-colour-a` a Codex edit of it (`prompts/unlit-colour.txt`: the cut faces fresh orange, the
stain gone), registered onto it by `why()`. `faces()` measures the two cut faces (the strong orange
only they have on the unlit layer) and where the soak starts (the lower face), so the leaf-only
gold mask and the sprite follow the new painting. Shipped as `root-{gold,plain}-colour-v1`,
`soak-colour-v1`, `notebook-colour-v1`. Descriptions m740 and m742 now say watercolor (all five
catalogs). The `b` takes are in `codes/bigh-archive/turmerific-colour-unused-2026-11-17/`. The
questions: `../questions/README.md`. Before and after: `../mockups/turmerific-colour/`.

The daily glass followed on November 18: its heavy black outlines (the last on the painted pages)
softened to a warm grey-brown, the water pale blue (`prompts/glass-colour.txt`, take
`glass-colour-a`, shipped as `glass-colour-v1`); the opening card's capsules still come from the
October glass (`supply()`). Description m743 now says watercolor.
