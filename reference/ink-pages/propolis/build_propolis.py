"""Build Green Bee Propolis's ink paintings (Mo, October 13-14, 2026; picks in
reference/ink-pages/propolis/README.md).

Originals: reference/ink-pages/propolis/originals/gpt25-<take>.png (GPT Image 2.5 on rice paper;
prompts in prompts/; spend in reference/ink-pages/spend.md). Output: public/images/products/
green-bee-propolis/ink/*.webp (lossless plates in plates/, not committed) and
src/components/product/ink/propolis-art.ts. NuriCell's treatments (build_nuricell.py): the paper
divided out and lifted to white so each painting multiplies onto the page's paper with no box, gold
leaf kept as a light mask for the kit's glint.

Why: the bee tree with its cracks sealed in gold, and the same tree with the cracks open. Since
November 18, 2026 (Mo: the other product pages the same way as Advanced OPC, the same pictures in
color) both are Codex colour takes: hive-colour-a repaints October's gold take (paint_colour.sh),
hiveopen-colour-a is a Codex edit of it with the cracks open. In colour the warm bark and the amber
bees pass the kit's gold test, so the cracks are found where the two takes differ (crack_mask());
only they are laid in from the open take, deepened toward leaf, and given the light mask, so nothing
but the cracks changes as the gold spreads in. `spread` is where the gold starts (the middle of
the cracks, near the hollow), as fractions. The research specimen and the mug are Codex colour
takes too; the mug ships without a light mask (its capsule is paint, plain at rest).

Buy: the painted scene Mo picked (round 7 A) with its painted bottle taken out by a GPT edit
(buy-painted-empty); the real bottle photo stands in its place (Mo, October 14: the bottle is never
redrawn). `bottle` is where it stands, `front` the painting's lowest share laid again in front of it.

What's inside: the dish of raw green propolis and its capsule, a Codex colour take since November
26, 2026 (resin-colour-b); the opening card's capsule is cut from it, yellow (Mo, the same day).

usage: python -X utf8 reference/ink-pages/propolis/build_propolis.py [--only=resin]
"""

import json
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image, ImageFilter

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / "reference/ink-pages/about"))
import build_about as bd  # noqa: E402

ba = bd.ba
OUT = REPO / "public/images/products/green-bee-propolis/ink"
URL = "/images/products/green-bee-propolis/ink"
TS = REPO / "src/components/product/ink/propolis-art.ts"
# Bump when a shipped picture changes after it has been pushed (the image optimizer caches by URL).
V = "v1"
# The Buy scene was cut again after the first preview (October 14: the bigger bottle).
SCENE_V = "v2"
# The card's capsule went pale after going live (October 16, v2); yellow, as the real capsule
# is, on Mo's "Yes, yellow" (November 26, 2026, v3).
CAPSULE_V = "v3"
# The colour takes (Codex, no gpt25- prefix; paint_colour.sh).
HIVE_TAKE, HIVEOPEN_TAKE = "hive-colour-a", "hiveopen-colour-a"
SPECIMEN_TAKE, MUG_TAKE = "specimen-colour-a", "mug-colour-a"
# The dish of raw green propolis (November 26, 2026; of two takes, b: the cleaner bowl).
RESIN_TAKE = "resin-colour-b"
TAKES = {
    "hive-gold": "why-hive-gold",
    "hive-open": "why-hive-open",
    "resin": "inside-resin-dish",
    "specimen": "research-specimen",
    "mug": "daily-mug-v2",
    "scene": "buy-painted-empty",
}
EDGE = 0.03

bd.ORIG = HERE / "originals"
bd.URL = URL
bd.V = V
bd.TAKES = TAKES
ba.OUT = OUT
ba.PLATES = HERE / "plates"


def finish(img, name, width):
    """Paper lifted to white, the outer edge feathered to white, saved; its art entry."""
    return bd.art_of(bd.feathered(bd.levelled(img), EDGE), f"{name}-{V}", width)


def cropped(key, pad=0.04):
    flat = bd.divided(bd.load(TAKES[key]))
    return flat.crop(bd.ink_box(np.asarray(flat), pad=pad))


def codex(take):
    """A Codex take (originals/<take>.png) with its paper divided out."""
    return bd.divided(Image.open(HERE / "originals" / f"{take}.png").convert("RGB"))


def codex_cropped(take, pad=0.04):
    flat = codex(take)
    return flat.crop(bd.ink_box(np.asarray(flat), pad=pad))


def gold_of(arr):
    return cv2.morphologyEx(bd.gold_pixels(arr.astype(np.uint8)).astype(np.uint8), cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))


def richer_gold(img, strength=0.75):
    """Dividing by the cream paper bleaches the leaf: the gold pushed back toward deep leaf."""
    a = np.asarray(img).astype(np.float32)
    gold = cv2.dilate(bd.gold_pixels(a.astype(np.uint8)).astype(np.float32), np.ones((3, 3), np.uint8))
    m = (cv2.GaussianBlur(gold, (0, 0), 1.2) * strength)[..., None]
    deep = a * np.array([0.98, 0.80, 0.42], np.float32)
    return Image.fromarray(np.clip(a * (1 - m) + deep * m, 0, 255).astype(np.uint8))


def trunk_fade(img, frac=0.12):
    """The trunk runs off the top and bottom of the take: faded out over `frac` of the height (a
    soft brush end, not a cropped photo), and the sides over 3%."""
    arr = np.asarray(img).astype(np.float32)
    h, w = arr.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    v = np.clip(np.minimum(yy, h - 1 - yy) / (h * frac), 0, 1)
    v = v * v * (3 - 2 * v)
    s = np.clip(np.minimum(xx, w - 1 - xx) / (w * 0.03), 0, 1)
    keep = (v * s)[..., None]
    return Image.fromarray((arr * keep + 255 * (1 - keep)).astype(np.uint8))


def registered(fixed, moving):
    if moving.size != fixed.size:
        moving = moving.resize(fixed.size, Image.LANCZOS)
    grey = lambda im: cv2.GaussianBlur(np.asarray(im.convert("L")).astype(np.float32) / 255, (0, 0), 3)
    warp = np.eye(2, 3, dtype=np.float32)
    criteria = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6)
    _, warp = cv2.findTransformECC(grey(fixed), grey(moving), warp, cv2.MOTION_EUCLIDEAN, criteria, None, 5)
    print(f"hive: open take registered by ({warp[0, 2]:.1f}, {warp[1, 2]:.1f}) px")
    w, h = fixed.size
    moved = cv2.warpAffine(np.asarray(moving), warp, (w, h), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP,
                           borderMode=cv2.BORDER_REPLICATE)
    return Image.fromarray(moved)


def cracks_open(gold_take, open_take):
    """The gold take everywhere except along its cracks, where the open take's painted crack shows
    (registered, and toned to the gold take's bark in a ring around the cracks)."""
    a = np.asarray(gold_take).astype(np.float32)
    e = np.asarray(registered(gold_take, open_take)).astype(np.float32)
    gold = gold_of(a)
    zone = cv2.dilate(gold, np.ones((19, 19), np.uint8)).astype(bool)
    ring = zone & ~cv2.dilate(gold, np.ones((7, 7), np.uint8)).astype(bool)
    for c in range(3):
        ma, sa = a[..., c][ring].mean(), a[..., c][ring].std()
        me, se = e[..., c][ring].mean(), e[..., c][ring].std()
        e[..., c] = (e[..., c] - me) * (sa / max(se, 1e-3)) + ma
    m = cv2.GaussianBlur(zone.astype(np.float32), (0, 0), 4)[..., None]
    return Image.fromarray(np.clip(a * (1 - m) + e * m, 0, 255).astype(np.uint8))


def crack_mask(gold_take, open_reg):
    """The gilded cracks of the colour take: where the open take differs from it, and the gold take
    is bright, saturated gold there (the edit changed nothing else, give or take a little drift)."""
    a = np.asarray(gold_take).astype(np.float32)
    e = np.asarray(open_reg).astype(np.float32)
    differs = np.abs(a - e).max(axis=2) > 30
    hi, lo = a.max(axis=2), a.min(axis=2)
    sat = (hi - lo) / np.maximum(hi, 1)
    gold = bd.gold_pixels(a.astype(np.uint8)) & (sat > 0.32) & (hi > 120)
    m = (differs & gold).astype(np.uint8)
    m = cv2.morphologyEx(m, cv2.MORPH_OPEN, np.ones((3, 3), np.uint8))
    n, lab, st, _ = cv2.connectedComponentsWithStats(m, 8)
    keep = np.isin(lab, [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] >= 40]).astype(np.uint8)
    return cv2.morphologyEx(keep, cv2.MORPH_CLOSE, np.ones((5, 5), np.uint8))


def hive():
    """(open, gold, spread): the two Why layers in register and where the gold starts."""
    gold_take = codex(HIVE_TAKE)
    open_reg = registered(gold_take, codex(HIVEOPEN_TAKE))
    cracks = crack_mask(gold_take, open_reg)
    a = np.asarray(gold_take).astype(np.float32)
    e = np.asarray(open_reg).astype(np.float32)
    zone = cv2.GaussianBlur(cv2.dilate(cracks, np.ones((15, 15), np.uint8)).astype(np.float32), (0, 0), 2.5)[..., None]
    before = Image.fromarray(np.clip(a * (1 - zone) + e * zone, 0, 255).astype(np.uint8))
    leaf = cv2.GaussianBlur(cv2.dilate(cracks, np.ones((3, 3), np.uint8)).astype(np.float32), (0, 0), 1.2)[..., None] * 0.6
    after = Image.fromarray(np.clip(a * (1 - leaf) + a * np.array([0.98, 0.80, 0.42], np.float32) * leaf, 0, 255).astype(np.uint8))
    lit = bd.art_of(trunk_fade(bd.levelled(after)), f"hive-gold-colour-{V}", 1100)
    unlit = bd.art_of(trunk_fade(bd.levelled(before)), f"hive-open-colour-{V}", 1100)
    # The light mask: the cracks alone (white, the cracks as alpha), as ba.gold_mask writes it.
    width = 1000
    m = cv2.resize(cv2.GaussianBlur(cracks.astype(np.float32), (0, 0), 1.0), (width, round(cracks.shape[0] * width / cracks.shape[1])), interpolation=cv2.INTER_AREA)
    rgba = np.dstack([np.full(m.shape + (3,), 255, np.uint8), (np.clip(m, 0, 1) * 255).astype(np.uint8)])
    path = OUT / f"hive-gold-colour-{V}-gold.webp"
    Image.fromarray(rgba, "RGBA").save(path, "WEBP", quality=90, method=6)
    lit["gold"] = f"{URL}/hive-gold-colour-{V}-gold.webp"
    # Where the gold starts: the middle of the gilded cracks (the cracks fan out from the hollow).
    ys, xs = np.nonzero(cracks)
    h, w = cracks.shape
    spread = {"x": round(float(np.median(xs)) / w, 4), "y": round(float(np.median(ys)) / h, 4)}
    print(f"hive: cracks {len(xs) / (w * h) * 100:.2f}% of the picture, gold spreads from {spread}")
    return unlit, lit, spread


# The capsule in the resin painting, on the 1100-wide shipped picture: its centre, length, width and
# tilt (degrees, counter-clockwise), measured on the take. It is painted white; the real capsule is
# yellow (yellow iron oxide on the label), so it is tinted to the mug painting's gold.
CAPSULE = ((945, 545), 230, 89, 27)
YELLOW = np.array([1.0, 0.88, 0.52], np.float32)


def capsule_mask(shape):
    (cx, cy), length, width, angle = CAPSULE
    h, w = shape[:2]
    mask = np.zeros((h, w), np.uint8)
    t = np.deg2rad(angle)
    ux, uy = np.cos(t), -np.sin(t)
    half = (length - width) / 2
    p0 = (int(cx - ux * half), int(cy - uy * half))
    p1 = (int(cx + ux * half), int(cy + uy * half))
    cv2.line(mask, p0, p1, 255, int(width))
    cv2.circle(mask, p0, int(width / 2), 255, -1)
    cv2.circle(mask, p1, int(width / 2), 255, -1)
    return cv2.GaussianBlur(mask.astype(np.float32) / 255, (0, 0), 2.5)


def resin_october():
    """October's take (grey ink, a white capsule) and where its capsule lies: the opening card's
    pale capsule (capsule-v2, live until November 26, 2026) was cut from it by supply(). Kept as
    the record of that picture; nothing calls it now."""
    flat = bd.feathered(bd.levelled(cropped("resin")), EDGE)
    flat = flat.resize((1100, round(flat.height * 1100 / flat.width)), Image.LANCZOS)
    return flat, capsule_mask(np.asarray(flat).shape)


def resin():
    """What's inside: the dish of raw green propolis and one capsule. Since November 26, 2026 a
    Codex colour take (paint_colour.sh resin-b): October's heavy black ink rim was the last black
    ink on the page, and its capsule was painted white and tinted yellow here; this one is painted
    yellow. The light mask keeps to the propolis's gold-leaf edges: the yellow capsule passes the
    gold test too, and is paint, plain at rest (as the mug's capsule is)."""
    flat = bd.feathered(bd.levelled(codex_cropped(RESIN_TAKE)), EDGE)
    flat = flat.resize((1100, round(flat.height * 1100 / flat.width)), Image.LANCZOS)
    name = f"resin-colour-{V}"
    art = bd.art_of(flat, name, 1100)
    ba.gold_mask(name)
    path = OUT / f"{name}-gold.webp"
    mask = np.asarray(Image.open(path).convert("RGBA")).copy()
    # The capsule is the gold test's island farthest right, clear of the dish: taken out.
    solid = cv2.dilate((mask[..., 3] > 40).astype(np.uint8), np.ones((9, 9), np.uint8))
    n, lab, st, cen = cv2.connectedComponentsWithStats(solid, 8)
    big = [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 0.002 * solid.size]
    capsule = max(big, key=lambda i: cen[i][0])
    x, y, w, h = (st[capsule, k] for k in (cv2.CC_STAT_LEFT, cv2.CC_STAT_TOP, cv2.CC_STAT_WIDTH, cv2.CC_STAT_HEIGHT))
    others = max(st[i, cv2.CC_STAT_LEFT] + st[i, cv2.CC_STAT_WIDTH] for i in big if i != capsule)
    assert x > others, "the capsule's island is not clear of the dish: look at the gold mask"
    mask[..., 3][lab == capsule] = 0
    mask[..., 3][y : y + h, x : x + w] = 0
    # The capsule's box on the shipped picture (the mask is 1000 wide, the picture 1100).
    k = flat.width / mask.shape[1]
    box = (round(x * k), round(y * k), round((x + w) * k), round((y + h) * k))
    Image.fromarray(mask, "RGBA").save(path, "WEBP", quality=80, method=6)
    left = float((mask[..., 3] > 128).mean())
    print(f"resin: capsule ({x},{y} {w}x{h} of {mask.shape[1]}x{mask.shape[0]}) out of the light mask; gold {left:.1%}")
    art["gold"] = f"{URL}/{name}-gold.webp"
    return art, flat, box


def supply_yellow(resin_img, box, pad=10, fade=14):
    """The opening's "One bottle" card: the capsule as the dish painting shows it, yellow like the
    real one (yellow iron oxide on the label; Mo, November 26, 2026: "Yes, yellow", over the pale
    capsule he had picked on October 16 "for now"). Cut from the colour take with a little paper
    round it, its edge faded to paper so no box shows, then ink on a clear ground as supply() makes
    it (over the paper it draws as a multiplied painting would)."""
    x0, y0, x1, y1 = box
    a = np.asarray(resin_img.crop((x0 - pad, y0 - pad, x1 + pad, y1 + pad))).astype(np.float32)
    h, w = a.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    edge = np.clip(np.minimum(np.minimum(xx, w - 1 - xx), np.minimum(yy, h - 1 - yy)) / fade, 0, 1)[..., None]
    a = a * edge + 255 * (1 - edge)
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    img = img.resize((150, round(img.height * 150 / img.width)), Image.LANCZOS)
    rgb = np.asarray(img).astype(np.float32)
    alpha = np.clip(255 - rgb.min(axis=2), 0, 255)
    colour = np.where(alpha[..., None] > 0, 255 - (255 - rgb) * 255 / np.maximum(alpha[..., None], 1), 255)
    rgba = np.dstack([np.clip(colour, 0, 255), alpha]).astype(np.uint8)
    path = OUT / f"capsule-{CAPSULE_V}.webp"
    Image.fromarray(rgba, "RGBA").save(path, "WEBP", quality=90, method=6)
    print(f"{path.relative_to(REPO)}  {img.width}x{img.height}")
    return {"src": f"{URL}/capsule-{CAPSULE_V}.webp", "width": img.width, "height": img.height}


def supply(resin_img, mask):
    """The opening's "One bottle" card: the capsule alone, as painted (pale, the colour of
    NuriCell's capsule halves: Mo, October 16, 2026, over the yellow it is in the Inside painting),
    ink on a clear ground (as NuriCell's capsule pair: over the paper it draws as a multiplied
    painting would, with no box inside the words' settle animation)."""
    ys, xs = np.nonzero(mask > 0.02)
    pad = 10
    box = (xs.min() - pad, ys.min() - pad, xs.max() + pad, ys.max() + pad)
    a = np.asarray(resin_img.crop(box)).astype(np.float32)
    m = mask[box[1]:box[3], box[0]:box[2]][..., None]
    a = a * m + 255 * (1 - m)
    img = Image.fromarray(np.clip(a, 0, 255).astype(np.uint8))
    img = img.resize((150, round(img.height * 150 / img.width)), Image.LANCZOS)
    rgb = np.asarray(img).astype(np.float32)
    # Ink on a clear ground: each pixel as the colour that, multiplied onto paper, gives it.
    alpha = np.clip(255 - rgb.min(axis=2), 0, 255)
    colour = np.where(alpha[..., None] > 0, 255 - (255 - rgb) * 255 / np.maximum(alpha[..., None], 1), 255)
    rgba = np.dstack([np.clip(colour, 0, 255), alpha]).astype(np.uint8)
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"capsule-{CAPSULE_V}.webp"
    Image.fromarray(rgba, "RGBA").save(path, "WEBP", quality=90, method=6)
    print(f"{path.relative_to(REPO)}  {img.width}x{img.height}")
    return {"src": f"{URL}/capsule-{CAPSULE_V}.webp", "width": img.width, "height": img.height}


def mug():
    """How to take it: a mug of tea and one gold capsule (Mo, October 14: an everyday mug, not a
    teacup)."""
    # The whole take (its pale steam fails the ink box, which cut it off at the top).
    return finish(codex(MUG_TAKE), "mug-colour2", 1100)


# The Buy scene, in the take's own pixels (1744 x 2336). Mo, October 14: the bottle as big as
# NuriCell's (its photo 90% of the picture's width, as on NuriCell's stroke), so the scene is cut
# from higher up, for room over the cap, and the bee, which the bigger bottle would cover, is moved
# up and right of the cap. The bottle's glass keeps its foot on the painted ground (GLASS_FOOT,
# where the painted bottle stood in round 7 A); the bottle photo's glass ends 5.2% above its
# picture's bottom. The front band keeps its height on the take (282 px, fading over 116 above).
SCENE_TOP, SCENE_BOTTOM = 0.111, 0.93
BEE_BOX, BEE_TO = (1070, 628, 1268, 828), (1330, 300)
GLASS_FOOT = 1945
BOTTLE_WIDTH = 0.9
FRONT_BAND, FRONT_FADE = 282, 116


def scene():
    """The Buy scene: the painting without its bottle, its bee moved clear of the bottle's cap, from
    just above the bee to just under the ground wash."""
    img = bd.levelled(bd.divided(bd.load(TAKES["scene"])))
    w, h = img.size
    a = np.asarray(img).copy()
    x0, y0, x1, y1 = BEE_BOX
    bee = a[y0:y1, x0:x1].copy()
    a[y0:y1, x0:x1] = 255
    bx, by = BEE_TO
    a[by : by + (y1 - y0), bx : bx + (x1 - x0)] = np.minimum(a[by : by + (y1 - y0), bx : bx + (x1 - x0)], bee)
    top, bottom = int(h * SCENE_TOP), int(h * SCENE_BOTTOM)
    flat = Image.fromarray(a).crop((0, top, w, bottom))
    art = bd.art_of(bd.feathered(flat, EDGE), f"scene-{SCENE_V}", 1100)
    bottle = Image.open(BOTTLE)
    pic_h = BOTTLE_WIDTH * w * bottle.height / bottle.width
    pic_bottom = GLASS_FOOT + 0.052 * pic_h
    crop_h = bottom - top
    art["bottle"] = {"width": BOTTLE_WIDTH, "bottom": round((bottom - pic_bottom) / crop_h, 4)}
    art["front"] = scene_front(art, FRONT_BAND / crop_h, FRONT_FADE / crop_h)
    return art


BOTTLE = REPO / "public/images/products/green-bee-propolis.png"


def scene_front(art, band, fade=0.07):
    """What of the scene is laid again in front of the bottle: the painting's lowest `band` (fading
    out over `fade` above it), but only where the bottle photo is, so a blossom crosses its foot and
    nothing else is painted twice (a full band multiplied onto the painting deepened the blossoms
    beside the bottle; review of October 14). White elsewhere, so it multiplies to nothing. Cut for
    the bottle's place in `art["bottle"]` and the bottle photo as it is: run again if either changes."""
    scene_img = Image.open(OUT / f"scene-{SCENE_V}.webp").convert("RGB")
    w, h = scene_img.size
    bottle = Image.open(BOTTLE).convert("RGBA")
    bw = round(w * art["bottle"]["width"])
    bh = round(bw * bottle.height / bottle.width)
    alpha = np.zeros((h, w), np.float32)
    left = round(w / 2 - bw / 2)
    top = round(h - h * art["bottle"]["bottom"] - bh)
    a = np.asarray(bottle.resize((bw, bh), Image.LANCZOS))[..., 3].astype(np.float32) / 255
    y0, x0 = max(0, top), max(0, left)
    alpha[y0 : top + bh, x0 : left + bw] = a[y0 - top : min(bh, h - top), x0 - left : min(bw, w - left)]
    yy = np.arange(h, dtype=np.float32)[:, None] / h
    rows = np.clip((yy - (1 - band - fade)) / fade, 0, 1)
    m = (alpha * rows)[..., None]
    paint = np.asarray(scene_img).astype(np.float32)
    front = Image.fromarray(np.clip(255 - (255 - paint) * m, 0, 255).astype(np.uint8))
    path = OUT / f"scene-front-{SCENE_V}.webp"
    front.save(path, "WEBP", quality=88, method=6)
    print(f"{path.relative_to(REPO)}  {w}x{h}  {path.stat().st_size // 1024} KB")
    return f"{URL}/scene-front-{SCENE_V}.webp"


def write_ts(art):
    head = [
        "// Generated by reference/ink-pages/propolis/build_propolis.py. Do not edit by hand: change",
        "// the script (or its TAKES) and run it again. Green Bee Propolis's ink paintings (October",
        "// 13-14, 2026): GPT Image 2.5 on rice paper, the paper divided out so each multiplies onto the",
        "// page's own paper; gold leaf as a light mask (`gold`). hiveSpread: where the gold starts, as",
        "// fractions of the painting. scene.bottle: where the real bottle stands, as fractions of the",
        "// painting (its width, and its picture's bottom above the painting's); scene.front: the",
        "// painting's lowest share where the bottle stands, laid again in front of its foot.",
        "",
    ]
    TS.parent.mkdir(parents=True, exist_ok=True)
    TS.write_text("\n".join(head) + f"export const propolisArt = {json.dumps(art, indent=2)} as const;\n",
                  encoding="utf-8", newline="\n")
    prettier = REPO / "node_modules/prettier/bin/prettier.cjs"
    subprocess.run(["node", str(prettier), "--write", str(TS)], cwd=REPO, check=True, capture_output=True)
    print(TS.relative_to(REPO))


def only_resin():
    """--only=resin: the dish and the card's capsule cut from it, their entries replaced in the
    generated file. The other pictures are live under their names; building them again could change
    their bytes under the same URL."""
    import re

    art, flat, box = resin()
    capsule = supply_yellow(flat, box)
    text = TS.read_text(encoding="utf-8")
    for key, value in (("resin", art), ("capsule", capsule)):
        block = f"{key}: " + json.dumps(value, indent=2) + ","
        text, count = re.subn(key + r": \{.*?\},", lambda _: block, text, count=1, flags=re.S)
        assert count == 1, f"no {key} entry in propolis-art.ts"
    TS.write_text(text, encoding="utf-8", newline="\n")
    prettier = REPO / "node_modules/prettier/bin/prettier.cjs"
    subprocess.run(["node", str(prettier), "--write", str(TS)], cwd=REPO, check=True, capture_output=True)
    print(TS.relative_to(REPO))


if __name__ == "__main__":
    if "--only=resin" in sys.argv:
        only_resin()
        sys.exit(0)
    unlit, lit, spread = hive()
    resin_art, resin_img, capsule_box = resin()
    write_ts(
        {
            "hiveOpen": unlit,
            "hiveGold": lit,
            "hiveSpread": spread,
            "resin": resin_art,
            "capsule": supply_yellow(resin_img, capsule_box),
            "specimen": finish(codex_cropped(SPECIMEN_TAKE), "specimen-colour", 1100),
            "mug": mug(),
            "scene": scene(),
        }
    )
