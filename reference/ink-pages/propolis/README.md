# Green Bee Propolis in Ink & Gold

October 13-14, 2026. Branch `propolis-ink` (worktree `codes/bigh-propolis-ink`), from `origin/main`
c31650f. NuriCell's ink template (`docs/superpowers/specs/2026-10-09-nuricell-ink-design.md`) with
Propolis's own paintings in every chapter and its own signature moment in "Why it matters".

## Mo's picks

| Chapter        | Painting                                                                                        | Take(s)                                         |
| -------------- | ----------------------------------------------------------------------------------------------- | ----------------------------------------------- |
| Opening        | The real bottle between "Green Bee" and "Propolis" (the name set to fit; phones stack it)       | the hills of Minas Gerais (since November 18)   |
| Why it matters | An old bee tree; as you arrive, gold runs into its cracks from where they meet (Mo: "1A")       | `why-hive-gold`, `why-hive-open` (its cracks)   |
| What's inside  | Raw green propolis like amber in a porcelain dish, one capsule (tinted yellow, as the real one) | `inside-resin-dish`                             |
| The research   | A pressed alecrim sprig on a specimen sheet; no gold, so the eye rests                          | `research-specimen`                             |
| How to take it | An everyday mug of tea, one gold capsule (an American mug, not a teacup: Mo's California rule)  | `daily-mug-v2`                                  |
| Buy            | The real bottle standing in a watercolour scene: alecrim, fallen golden ipê blossoms, a bee     | `buy-painted-empty` (round 7 A, bottle removed) |

No People chapter (the product has no person in its data). No painted sum: one capsule a day makes
"1 × 60 = 60", which says nothing the heading does not.

## Rules learned on the way

- **The bottle is never redrawn** (Mo, October 14). Only backgrounds are painted; the real
  approved bottle photo stands in them. GPT given the bottle as a reference redraws its label with
  typos.
- **Watercolour, not photographs** (October 14): Aesop-style photo scenes did not match the site.
- **California, not Asian** (October 13): no "kintsugi" wording, no teacup; Brazil's own imagery
  (alecrim, the golden ipê, Minas Gerais) is welcome.
- Buy rounds Mo turned down: brush-like alecrim branch, hive lid, poppy meadow, redwood round, hive
  box, full ipê bough (busy), twig / fallen blossoms / quiet bough, a map of Brazil, a lone ipê on a
  plain, green-and-gold alecrim, two photo scenes, a painted bottle. Their originals (142 MB, kept
  out of the public repo) are in `codes/bigh-archive/propolis-ink-unused-originals-2026-10-14/`;
  `originals/` holds the takes the page uses, plus `buy-painted-bottle`, the source of the Buy
  scene.

## Files

- `hf_propolis.py`: GPT Image 2.5 jobs (ledger `%LOCALAPPDATA%/HiggsfieldAPI/bigh-propolis-ink`,
  cap 42 jobs; Mo's $3). Prompts in `prompts/` (`_style.txt` + `_<name>.txt` → `<name>.txt`).
- `build_propolis.py`: originals → `public/images/products/green-bee-propolis/ink/` and
  `src/components/product/ink/propolis-art.ts`.
- `translations-propolis.cjs`: draft translations m612-m617 (not native-reviewed).
- QA: `scripts/qa/qa_propolis_ink.py`.

## Local design refinement — October 16, 2026

Mo asked Codex to improve the page's design and keep reviewing real desktop and phone screenshots.
This is a **local proposal, not yet published or approved as a new brand rule**. Two opening
mockups are saved in `reference/ink-pages/mockups/propolis-refinement/`: A, a botanical editorial,
and B, the existing split name in lighter type. Codex recommended and developed A.

- A readable two-line product name in Ysabeau beside the unchanged approved bottle. The opening's
  purchase details sit openly on the paper, with the existing supply, refund promise and preview
  checkout behavior.
- Four numbered chapter links. The source, extract, research and daily ritual alternate painting
  and words on desktop; each painting precedes its words on a phone. The tree keeps its gold-filling
  animation in the source chapter only.
- The chapter shortcuts opt in to a heading target in the shared scroll controller. They use the
  real document position after native focus scrolling, update the URL, and move keyboard focus to
  the destination. Touch and reduced motion have a native browser fallback. Other site links keep
  their existing path through the controller.
- Clearer ingredient hierarchy, larger study titles, and years above study titles on phones.
  Questions have a separate heading column on desktop.
- Existing paintings, product facts, study summaries, cautions, translations, real bottle pixels,
  shared menu and footer are preserved. No generation or spending.
- Changes are scoped to Propolis in `propolis-opening.tsx` and `propolis.module.css`. The product
  route supplies Ysabeau without preloading it on the other products.
- The QA script now checks readable, non-overlapping titles and working chapter navigation instead
  of the old split-name geometry. It checks both real bottles for distortion and cropping instead
  of requiring an exact match to NuriCell's dimensions. All painting, motion, copy, language,
  research and deep-link checks remain.

`scripts/qa/capture_propolis_design.py` records viewport screenshots, the tree's moving states,
questions and footer. Raw captures and check logs live in `scripts/qa/out/propolis-design/`
(ignored). `build_review.py` makes the phone-friendly screenshot review at
`reference/ink-pages/mockups/propolis-refinement/index.html` after the final built capture.

### Final local validation

- Production build, lint, TypeScript and changed-file formatting passed.
- Built-site browser checks: Propolis 217/217, homepage 282/282, navigation 436/436. The final
  Propolis run includes 27 chapter-navigation checks for mouse, keyboard and touch. The shared
  homepage/navigation suites ran before the final opt-in shortcut correction; the existing
  homepage chapter link was also checked afterward in the final build.
- Inspected desktop and phone viewport captures through the footer, including the tree arriving,
  filling and at rest. No horizontal overflow or broken images in the responsive review gallery.
- Design assessment: 9/10. The remaining limitation is dense research copy on small phones.
- No public update. Automatic approval review blocked a network-visible phone gallery because it
  would expose unpublished designs to other devices. The review is served only on this PC at
  `http://localhost:3008/`; the built page is at
  `http://localhost:3006/products/green-bee-propolis`.

## Opening revision — bottle between the words

Mo preferred the original opening direction and asked for a better version of it on October 16, 2026. That preference is now in `AGENTS.md`. This revision changes only the opening component and
its scoped styles; the chapter design from the earlier local proposal remains.

- Two browser mockups: A keeps Green on the left and Bee / Propolis on the right; B groups Green
  Bee on the left. A was recommended, shown in chat, and developed.
- The approved bottle stays in the middle on desktop. Lighter Ysabeau lettering and clear space
  around the bottle replace the heavy lettering. The product introduction and simple purchase
  area sit beneath it. The original bottle file is unchanged.
- On a phone, the same name arrangement sits above the bottle at readable sizes. There is still
  one accessible heading named Green Bee Propolis. The purchase preview and chapter links work
  with mouse, keyboard and touch.
- No new copy or generated assets. The extra "Made by bees" eyebrow from the first local proposal
  is removed to restore the original opening's clean title composition.
- `mockup_opening.py` captured the starting concepts. `build_centered_review.py` builds the new
  review from real production-browser screenshots. The pictures and review are in
  `reference/ink-pages/mockups/propolis-centered/`; raw captures and logs are ignored under
  `scripts/qa/out/propolis-design/centered-*`.
- Focused dev checks: 143/143. Final production Propolis checks: 230/230; homepage: 282/282;
  navigation: 436/436, including 103 keyboard focus stops. All three scripts exited successfully.
  Production build, lint, TypeScript and changed-file formatting passed. No public update or push.
- WebKit touch smoke check: HTTP 200, no horizontal overflow or page errors, research shortcut
  lands below the menu, and the honest checkout preview opens. The local review's pictures load.
  **Font caveat:** Windows WebKit draws variable font weights too heavily and ignores explicit
  weight-axis changes. The observed behavior matches the reproduced upstream issue
  [Playwright #43004](https://github.com/microsoft/playwright/issues/43004). Its screenshots cannot
  certify iPhone font appearance; no site workaround was added for this test-browser limitation.
  The intended lighter lettering was also visually confirmed in Firefox.
- Visual assessment: 9/10. The introductory paragraph is still dense on a small phone. Desktop,
  phone and moving tree states were inspected on the production build.

## The paintings in colour (Mo, November 18, 2026)

The same way as the other product pages: the same pictures in color. Green Bee Propolis's grey ink
paintings were the bee tree, the alecrim specimen and the mug (the resin dish and the buy scene
were already colour). `paint_colour.sh` pads each October take with its own paper
(`plates/colour/`, git-ignored) and has Codex repaint it with the page's resin dish and buy scene
as the colour reference (`prompts/{hive,specimen,mug}-colour.txt`). The Why needs two layers in
register: `hive-colour-a` repaints October's gold take (warm bark with moss, amber bees, the gold
cracks kept), `hiveopen-colour-a` is a Codex edit of it with the cracks open
(`prompts/hiveopen-colour.txt`), registered onto it. In colour the bark and the bees pass the
kit's gold test, so `crack_mask()` finds the cracks where the two layers differ and the gold is
bright; only they are laid in from the open take, deepened toward leaf, and given the light mask.
The mug ships whole (`mug-colour2-v1`: cropping to the ink box cut its pale steam off) and
without a light mask; the specimen as `specimen-colour-v1`. Descriptions m613, m615 and m616 now
say watercolor. The `b` takes are in `codes/bigh-archive/questions-colour-unused-2026-11-18/`. The
questions: `../questions/README.md`. Before and after: `../mockups/propolis-colour/`.

## The opening's painting (November 18, 2026)

On Mo's go-ahead for the product pages: the last product opening on bare paper. Five takes
(`paint_opening.sh`, prompts `opening-ipe`, `opening-apiary`, their low-horizon versions and
`opening-ipemid`): the ipê hills read as the place better than the beehive row, and the first
takes' land rose into the name (its baselines sit only about a fifth of the bottle's height over
its foot). The keeper, `opening-ipemid-bh`, has a very low horizon and the ipê at 61% across, in
the gap between the bottle and "Bee Propolis" (a first take hid it behind "Propolis").
`build_propolis_opening.py` divides out its paper, cuts it under the last shrubs and stands the
bottle on the far hills (`GROUND`, about 70 rows under their crest), a little of their ground laid
over its foot (`front`). The page draws it as wide as the window from 960px, 858px (wider in a
wide phone) centred on the bottle in one column, 1150px on a tablet (0.6 of it left of the
bottle). Unused takes: `bigh-archive\propolis-opening-unused-2026-11-18\`.


## The dish in color (November 26, 2026)

Mo's goal for the page ("ready to go live ... superb"). The dish of raw propolis was October's
grey ink take: a heavy black brush rim, the darkest thing on a page that had otherwise turned to
soft color, and a capsule painted white that the build tinted yellow. Codex repainted it with the
composition kept (`paint_colour.sh resin-a resin-b`, prompt `prompts/resin-colour.txt`; the mug's
color take and the buy scene as color references): a pale cream stoneware dish with a soft warm
grey-brown rim, the same olive and amber propolis with its gold-leaf edges, a closed yellow
capsule. Of two takes `resin-colour-b` ships (the cleaner bowl) as `resin-colour-v1`;
`build_propolis.py --only=resin` builds it alone and rewrites its entry in `propolis-art.ts` (the
other pictures are live under their names, so they are not built again). Its light mask keeps to
the propolis: the yellow capsule passes the gold test too and is taken out of the mask. The
opening card's capsule is cut from this painting too, yellow like the real one (`capsule-v3`,
`supply_yellow()`): Mo said "Yes, yellow" on November 26, 2026 (it was pale, `capsule-v2`, his
pick of October 16 "for now", cut from October's take). The description m613 is still true. The `a` take is in
`codes/bigh-archive/propolis-resin-unused-2026-11-26/`. New words of the same pass (the label
card, the daily chapter, the research heading): `translations-propolis-superb.cjs` (m1274-m1290,
draft translations). Round three (November 27, 2026): `translations-propolis-round3.cjs` (m1291
"Inside every capsule, one main ingredient." and m1292 "1 capsule a day"; drafts). Round four
(November 28, 2026): `translations-propolis-round4.cjs` (m1293, the scientists' credit, which
had no key and showed in English in every language; Turmerific's credit is the same sentence;
draft). Before and after: `../mockups/propolis-superb/`.
