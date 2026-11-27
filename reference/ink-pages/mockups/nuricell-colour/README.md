# NuriCell in California color: before and after

Mo's goal of November 26, 2026: "the aesthetic, content, marketing, UI, design of the NuriCell
product page to be superb." After the color bookshelf (November 20) NuriCell's middle chapters
were the site's last grey ink. This pass repainted them in California color with every approved
composition kept, took the powder out of the capsule, stood the buy bottle in grass in place of
its black stroke, and added two questions. The decision is recorded in
[`docs/DESIGN-DECISIONS.md`](../../../../docs/DESIGN-DECISIONS.md) ("NuriCell's chapters in
California color").

## Pictures here

Taken on the real page at 1440 x 900 by `shoot_parts.py` (each part photographed as its own
element once its moment has settled): `<part>-before.jpg` from the public demo of November 20
(`main` `cf4d8b26`), `<part>-after.jpg` from the built branch `nuricell-superb`
(`npm run build` + `npm start`).

| Part                 | Before                    | After                                |
| -------------------- | ------------------------- | ------------------------------------ |
| Why (the lighthouse) | `why-before.jpg`          | `why-after.jpg`                      |
| What's inside        | `inside-before.jpg`       | `inside-after.jpg` (no powder)       |
| The pairs            | `stove-`, `windmill-`, `rider-before.jpg` | the same, `-after.jpg` |
| Dr. Liu              | `liu-before.jpg`          | `liu-after.jpg`                      |
| The same formula     | `rings-before.jpg`        | `rings-after.jpg`                    |
| Buy                  | `buy-before.jpg`          | `buy-after.jpg` (grass, the 45 days) |
| Questions            |                           | `q-made-after.jpg`, `q-refund-after.jpg` |
| A phone (390 x 844)  | `phone-*-before.jpg`      | `phone-*-after.jpg`                  |

## How the paintings were made

Codex on Mo's ChatGPT plan, no paid credits: `reference/ink-pages/nuricell/paint_colour.sh`
(prompts `reference/ink-pages/nuricell/prompts/<key>-colour.txt`, takes
`reference/ink-pages/nuricell/originals/<key>-colour-a.png`); the two new question paintings by
`reference/ink-pages/questions/paint_colour.sh nuricell made-a refund-a`. Two takes were not used
(the first opened capsule, the second patch of grass): they are in
`C:\Users\mcbig\Documents\codes\bigh-archive\nuricell-colour-unused-2026-11-26\`.
