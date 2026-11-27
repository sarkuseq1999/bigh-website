"""Build Nature Calm's ink paintings (Mo, October 16, 2026; picks in
reference/ink-pages/nature-calm/README.md).

Originals: reference/ink-pages/nature-calm/originals/gpt25-<take>.png (GPT Image 2.5 on rice paper;
prompts in prompts/; spend in reference/ink-pages/spend.md). Output: public/images/products/
nature-calm/ink/*.webp (lossless plates in plates/, not committed) and
src/components/product/ink/nature-calm-art.ts. NuriCell's treatments (build_nuricell.py): the paper
divided out and lifted to white so each painting multiplies onto the page's paper with no box, gold
leaf kept as a light mask for the kit's glint.

What is this product's own:
- Why: the lake. The lit painting is the still take (one gold line down the water); the unlit one
  its edit with the water ruffled and the gold scattered, registered onto it, so the cross-fade
  (NuriCell's lantern mode) reads as the water going still and the light gathering. Both keep the
  whole sheet (the wash runs to its edges) and get the same gentle lift and the same deepened wash:
  the take's still water is only 7% darker than its paper and vanished once multiplied onto the page.
- Gold: the kit's detector (hue 24-58) takes the pine cone's browns and any ochre for gold; the leaf
  on these takes sits at hue 38-60 (measured), so a stricter detector (gold_soft) cuts the masks.
- Buy: high Sierra meadow grass with the real bottle standing in the gap (never redrawn); the take is
  cut from its bottom up to 7% over the bottle's cap, the glass's foot on the ground wash. Until
  November 27, 2026 it was a lavender field; Mo picked B (no lavender: Nature Calm has none, and a
  calming herb in the picture would suggest it does).
- The opening's "One bottle" card: the three capsules from the moon painting (three a day), ink on a
  clear ground as NuriCell's capsule pair.

usage: python -X utf8 reference/ink-pages/nature-calm/build_nature_calm.py
"""

import json
import subprocess
import sys
from pathlib import Path

import cv2
import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
REPO = HERE.parents[2]
sys.path.insert(0, str(REPO / "reference/ink-pages/about"))
import build_about as bd  # noqa: E402

ba = bd.ba
OUT = REPO / "public/images/products/nature-calm/ink"
URL = "/images/products/nature-calm/ink"
TS = REPO / "src/components/product/ink/nature-calm-art.ts"
BOTTLE = REPO / "public/images/products/nature-calm.png"
# Bump when a shipped picture changes after it has been pushed (the image optimizer caches by URL).
V = "v1"
# The Big Dipper and the moon in colour (Mo, November 17, 2026: the other product pages the same
# way as Advanced OPC, the same pictures in color): Codex repaints of the October takes
# (paint_colour.sh; no gpt25- prefix). The moon's thin crescents are now clear crescents (they
# read as brackets). The opening card's capsules still come from the October moon.
STARS_TAKE, MOON_TAKE = "stars-colour-a", "moon-colour-b"
# November 18, 2026 (Mo's go-ahead for the product pages): the Big Dipper's sky painted at dusk
# (paint_colour.sh `dusk`, an edit of stars-colour-a: the stars and the ridge kept). On bare paper
# the seven gold dabs read as scattered coins, not stars.
STARS_TAKE = "dusk-colour-a"
TAKES = {
    "water-still": "why-water-still",
    "water-ripple": "why-water-ripple",
    "cone": "inside-cone",
    "stars": "research-stars-v2",
    "moon": "daily-moon",
}
# The Buy scene's take (a Codex repaint of buy-lavender, the same ground line and gap; prompt in
# prompts/buy-meadow.txt). Its webp names are new (meadow-*), so no cached lavender is served.
MEADOW_TAKE = "buy-meadow-a"
EDGE = 0.03
WIDTH = 1100

bd.ORIG = HERE / "originals"
bd.URL = URL
bd.V = V
bd.TAKES = TAKES
ba.OUT = OUT
ba.PLATES = HERE / "plates"


# --- gold ---------------------------------------------------------------------------------------


def gold_soft(arr):
    """Gold leaf on these takes as a soft 0-1 mask: hue 36-62 (the pine cone's browns top out at
    34, an ochre hill at 39), any clear saturation (dividing out the paper bleaches the leaf to
    about 0.3), bright. Measured on the round-1 takes, October 16, 2026."""
    a = arr.astype(np.float32) / 255
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    hi, lo = a.max(axis=2), a.min(axis=2)
    sat = (hi - lo) / np.maximum(hi, 1e-4)
    warm = (r >= g) & (g > b)
    hue = np.where(warm, 60 * (g - b) / np.maximum(hi - lo, 1e-4), 0)
    in_hue = np.clip((hue - 35) / 4, 0, 1) * np.clip((64 - hue) / 5, 0, 1)
    return in_hue * np.clip((sat - 0.13) / 0.08, 0, 1) * np.clip((hi - 0.55) / 0.1, 0, 1)


def richer_gold(img, strength=0.75):
    """Dividing by the cream paper bleaches the leaf: the gold pushed back toward deep leaf
    (build_propolis.py), through the strict detector."""
    a = np.asarray(img).astype(np.float32)
    m = (cv2.GaussianBlur(gold_soft(a), (0, 0), 1.2) * strength)[..., None]
    deep = a * np.array([0.98, 0.80, 0.42], np.float32)
    return Image.fromarray(np.clip(a * (1 - m) + deep * m, 0, 255).astype(np.uint8))


def gold_mask(name, width=1000, rows=1.0):
    """The shipped painting's gold leaf as an alpha mask (<name>-gold.webp, as ba.gold_mask), with
    the strict detector, soft-edged, none below `rows` of its height. Returns the share of its
    pixels that are gold."""
    img = Image.open(ba.PLATES / f"{name}.png").convert("RGB")
    img = img.resize((width, round(img.height * width / img.width)), Image.LANCZOS)
    m = cv2.GaussianBlur(gold_soft(np.asarray(img)), (0, 0), 1.0)
    m[int(m.shape[0] * rows):] = 0
    rgba = np.dstack([np.full(m.shape + (3,), 255, np.uint8), (m * 255).astype(np.uint8)])
    path = OUT / f"{name}-gold.webp"
    Image.fromarray(rgba, "RGBA").save(path, "WEBP", quality=90, method=6)
    share = float((m > 0.5).mean())
    print(f"{path.relative_to(REPO)}  gold {share * 100:.2f}%")
    return share


def gilded(art, name, rows=1.0):
    gold_mask(name, rows=rows)
    art["gold"] = f"{URL}/{name}-gold.webp"
    return art


# --- paper --------------------------------------------------------------------------------------


def gentle(img, knee=200.0, white=252.0):
    """A divided picture with its paper lifted to white while its pale washes stay: from `white` up
    is white, ink at `knee` or darker unchanged, a straight ramp between (bd.levelled's 220/245
    bleaches a 230-245 wash to nothing)."""
    arr = np.asarray(img).astype(np.float32)
    out = np.where(arr <= knee, arr, knee + (arr - knee) * (255.0 - knee) / (white - knee))
    return Image.fromarray(np.clip(np.rint(out), 0, 255).astype(np.uint8))


def deepen_wash(img, k=2.5, lo=205.0, hi=235.0):
    """A pale wash deepened: the ink in every pale pixel (255 - value) times `k`, eased in from `lo`
    to `hi`, so strokes darker than `lo` keep their depth and bare paper stays white."""
    a = np.asarray(img).astype(np.float32)
    s = np.clip((a - lo) / (hi - lo), 0, 1)
    out = a - (255 - a) * (k - 1) * s
    return Image.fromarray(np.clip(np.rint(out), 0, 255).astype(np.uint8))


def finish(img, name, width=WIDTH, lift=bd.levelled):
    """Paper lifted to white, the outer edge feathered to white, saved; its art entry."""
    return bd.art_of(bd.feathered(lift(img), EDGE), f"{name}-{V}", width)


def cropped(key, pad=0.04):
    flat = bd.divided(bd.load(TAKES[key]))
    return flat.crop(bd.ink_box(np.asarray(flat), pad=pad))


def codex_cropped(take, pad=0.04):
    """A Codex take (originals/<take>.png) with its paper divided out, cropped to its ink."""
    flat = bd.divided(Image.open(HERE / "originals" / f"{take}.png").convert("RGB"))
    return flat.crop(bd.ink_box(np.asarray(flat), pad=pad))


def registered(fixed, moving):
    if moving.size != fixed.size:
        moving = moving.resize(fixed.size, Image.LANCZOS)
    grey = lambda im: cv2.GaussianBlur(np.asarray(im.convert("L")).astype(np.float32) / 255, (0, 0), 3)
    warp = np.eye(2, 3, dtype=np.float32)
    criteria = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6)
    _, warp = cv2.findTransformECC(grey(fixed), grey(moving), warp, cv2.MOTION_TRANSLATION, criteria, None, 5)
    print(f"lake: ruffled take registered by ({warp[0, 2]:.1f}, {warp[1, 2]:.1f}) px")
    w, h = fixed.size
    moved = cv2.warpAffine(np.asarray(moving), warp, (w, h), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP,
                           borderMode=cv2.BORDER_REPLICATE)
    return Image.fromarray(moved)


# --- the paintings --------------------------------------------------------------------------------


# Lake Tahoe (November 16, 2026, for launch): the grey misty lake read as an East Asian ink
# landscape, so Codex repainted it at Tahoe with a little colour (warm granite boulders in clear
# shallows, the snowy Sierra), loose ink and wash (paint_tahoe.sh, take loose-e), and painted its
# ruffled twin as an edit of it (paint_tahoe_ripple.sh, take a). Its washes are colour and already
# carry on the page, so it is not deepened like the grey take was.
TAHOE = {"still": "why-tahoe-loose-e", "ripple": "why-tahoe-ripple-a"}
TAHOE_V = "v1"
# The still lake's gold line, v2 (November 26, 2026, the launch pass): in the take it is one stripe
# of even width that runs on past the water's end, down the bare paper to the sheet's foot, so on
# the page it read as a yellow pole stood in the lake. A reflection lies on the water only, and
# narrows toward the far shore: the line now tapers from a sliver at the horizon to its full width,
# thins out through the shallows and is gone where the water ends. It widens all the way down (a
# first try reached its full width halfway and still read as a straight rod at the page's size).
TAHOE_STILL_V = "v2"
# Rows of the divided still take (1536 tall): the horizon (the line's first gold), the row it would
# reach its full width (its width measured just above), and the shallows over which it thins away
# (the water is gone by about 1330). The line stands in columns 470-560.
LINE_TOP, LINE_FULL, LINE_FADE, LINE_END = 463, 1200, 1150, 1300
LINE_COLS = (470, 560)
# With the line gone from the paper below the water, the sheet's last rows are bare paper and the
# caption stood far under the painting: both layers are cut at this row, a little under the
# shallows' last wash (the ruffled water's last faint ripples go into the feathered edge), so the
# ruffled layer ships as v2 too. (1420 at first: the caption still stood 90px under the water.)
LAKE_ROWS = 1370
# Its first 270 rows are all but bare paper (the sky over the glow), so on the page a third of a
# screen of blank stood between the opening and the lake: both layers start at this row.
LAKE_TOP = 200
TAHOE_RUFFLED_V = "v2"


def reflection(still):
    """The still take with its gold line on the water only: tapered toward the horizon (a ragged
    edge, as the leaf's own), thinning out through the shallows, none below them. The water under
    the line is first filled in from the water round it with the whole line gone (cv2.inpaint), and
    the line's kept core is then laid back from the take (inpainting only its outer part would pull
    gold from the core into it)."""
    a = np.asarray(still)
    h, w, _ = a.shape
    f = a.astype(np.float32)
    g = gold_soft(f)
    x0, x1 = LINE_COLS
    band = np.zeros((h, w), bool)
    band[LINE_TOP - 8 :, x0:x1] = True
    line = band & (g > 0.06)
    ys, xs = np.nonzero(line)
    centre = np.full(h, (x0 + x1) / 2, np.float32)
    for y in range(LINE_TOP, h):
        row = xs[ys == y]
        if row.size:
            centre[y] = row.mean()
    centre = cv2.GaussianBlur(centre.reshape(-1, 1), (1, 0), 12).ravel()
    widths = [np.ptp(xs[ys == y]) / 2 for y in range(1120, 1200) if (ys == y).any()]
    full = float(np.mean(widths))
    yy, xx = np.mgrid[0:h, 0:w]
    near = band & (np.abs(xx - centre[:, None]) < full + 14)
    # Everything of the line: its leaf, its soft edge and the warm tinge the paint left round it.
    warm = (f[..., 0] - f[..., 2] > 5) & (f.min(axis=2) < 250)
    gone_mask = cv2.dilate((line | (near & warm)).astype(np.uint8) * 255, np.ones((7, 7), np.uint8))
    gone = cv2.inpaint(a, gone_mask, 7, cv2.INPAINT_TELEA).astype(np.float32)
    rng = np.random.default_rng(7)
    ragged = cv2.GaussianBlur(rng.normal(0, 1.6, (h, 1)).astype(np.float32), (1, 0), 3).ravel()
    t = np.clip((np.arange(h) - LINE_TOP) / (LINE_FULL - LINE_TOP), 0, 1)
    half = 1.5 + (full - 1.5) * t**1.15 + ragged * (0.4 + 0.6 * t)
    core = (np.abs(xx - centre[:, None]) <= half[:, None]).astype(np.float32)
    core = cv2.GaussianBlur(core, (0, 0), 0.8) * (gone_mask > 0)
    fade = np.clip((np.arange(h) - LINE_FADE) / (LINE_END - LINE_FADE), 0, 1).astype(np.float32)
    keep = (core * (1 - fade)[:, None])[..., None]
    out = f * keep + gone * (1 - keep)
    print(f"lake: the still line tapered from row {LINE_TOP} (full {full * 2:.0f} px by {LINE_FULL}), gone by {LINE_END}")
    return Image.fromarray(np.clip(np.rint(out), 0, 255).astype(np.uint8))


def lake():
    """(unlit, lit): the ruffled water and the still water at Lake Tahoe, in register, whole sheet,
    the same gentle lift. The still water's line lies on the water only (reflection())."""
    load = lambda name: Image.open(HERE / "originals" / f"{name}.png").convert("RGB")
    still = bd.divided(load(TAHOE["still"]))
    ripple = registered(still, bd.divided(load(TAHOE["ripple"])))
    lift = lambda img: gentle(img, 200, 252)
    cut = lambda img: img.crop((0, LAKE_TOP, img.width, LAKE_ROWS))
    name = f"tahoe-still-{TAHOE_STILL_V}"
    lit = bd.art_of(bd.feathered(lift(richer_gold(cut(reflection(still)))), EDGE), name, WIDTH)
    unlit = bd.art_of(bd.feathered(lift(richer_gold(cut(ripple))), EDGE), f"tahoe-ruffled-{TAHOE_RUFFLED_V}", WIDTH)
    return unlit, gilded(lit, name)


def cone():
    return gilded(finish(richer_gold(cropped("cone")), "cone"), f"cone-{V}")


# v2 (November 16, 2026): each star's pale yellow halo taken out (dehalo), so the leaf no longer
# glows (AGENTS.md: gold leaf behaves like real gold, no glow; DESIGN.md: no fuzzy glows). The halo
# had also passed the gold detector, so the kit's band of light crossed it and brightened it.
STARS_V = "v2"


def dehalo(img):
    """Pale yellow wash round the gold leaf taken back to paper. The leaf is a deep orange-brown
    (green about two thirds of red); its halo is a light lemon yellow (green near red, blue well
    under both). A pixel is lifted toward white as far as it is both that yellow and that light, so
    the leaf and its edge keep their colour."""
    a = np.asarray(img).astype(np.float32)
    r, g, b = a[..., 0], a[..., 1], a[..., 2]
    yellow = np.clip((g / np.maximum(r, 1) - 0.74) / 0.1, 0, 1) * np.clip((g - b - 6) / 20, 0, 1)
    light = np.clip((np.minimum(r, g) - 190) / 30, 0, 1)
    k = (yellow * light)[..., None]
    return Image.fromarray(np.clip(np.rint(a + (255 - a) * k), 0, 255).astype(np.uint8))


# The stars' gold lies above this share of the dusk take's height; under it is the apricot glow over
# the ridge, warm enough to pass the gold detector in places, so no gold is deepened or masked there.
STARS_GOLD_ROWS = 0.72


def stars():
    """The dusk take (November 18, 2026): the painted sky, the stars and the ridge. Its paper lifted
    to white gently; the gold deepened and masked only in the sky above the glow. No dehalo: the
    stars sit on the dark sky with nothing round them, and it would lift the apricot glow. (Until
    then the colour take on bare paper, stars-colour-v1, with dehalo.)"""
    img = codex_cropped(STARS_TAKE)
    top = int(img.height * STARS_GOLD_ROWS)
    img.paste(richer_gold(img.crop((0, 0, img.width, top))), (0, 0))
    img = bd.feathered(gentle(img, 200, 248), EDGE)
    name = f"stars-dusk-{V}"
    return gilded(bd.art_of(img, name, WIDTH), name, rows=STARS_GOLD_ROWS)


def moon():
    """The colour take, its paper lifted gently (the pale silver-blue moons stay); and the October
    take, whose three capsules make the opening card (supply())."""
    img = richer_gold(codex_cropped(MOON_TAKE))
    art = gilded(finish(img, "moon-colour", lift=lambda im: gentle(im, 200, 248)), f"moon-colour-{V}")
    return art, richer_gold(cropped("moon"))


def supply(moon_img):
    """The opening's "One bottle" card: the three capsules from the moon painting (three a day), ink
    on a clear ground (NuriCell's capsule pair). The capsules are the small ink marks in the lower
    right of the painting, under the glass: every ink component there shorter than a tenth of the
    painting, their box with a little air."""
    a = np.asarray(bd.levelled(moon_img))
    h, w, _ = a.shape
    ink = (cv2.GaussianBlur(a.min(axis=2).astype(np.float32), (0, 0), 2) < 228).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(ink, 8)
    boxes, ids = [], []
    for i in range(1, n):
        x, y, bw, bh, area = (int(v) for v in st[i])
        if y > h * 0.6 and x + bw / 2 > w * 0.5 and bh < h * 0.1 and bw < w * 0.2 and area > 400:
            boxes.append((x, y, x + bw, y + bh))
            ids.append(i)
    if not boxes:
        raise SystemExit("supply: no capsules found under the glass")
    x0, y0 = min(b[0] for b in boxes), min(b[1] for b in boxes)
    x1, y1 = max(b[2] for b in boxes), max(b[3] for b in boxes)
    print(f"supply: {len(boxes)} capsule marks in ({x0}, {y0})-({x1}, {y1})")
    m = 18
    box = (max(0, x0 - m), max(0, y0 - m), min(w, x1 + m), min(h, y1 + m))
    crop = Image.fromarray(a).crop(box)
    # Faded to white away from the capsules' own ink, so no glass or its shadow comes with it
    # (November 26, 2026: v1 kept all the ink in the box, and a dark corner of the glass's foot
    # showed at the card's left like a broken capsule).
    c = np.asarray(crop).astype(np.float32)
    own = np.isin(lab[box[1] : box[3], box[0] : box[2]], ids)
    mark = (own & (c.mean(axis=2) < 235)).astype(np.uint8) * 255
    keep = cv2.GaussianBlur(cv2.dilate(mark, np.ones((9, 9), np.uint8)).astype(np.float32), (0, 0), 5) / 255
    c = c * keep[..., None] + 255 * (1 - keep[..., None])
    img = Image.fromarray(np.clip(c, 0, 255).astype(np.uint8))
    img = img.resize((320, round(img.height * 320 / img.width)), Image.LANCZOS)
    OUT.mkdir(parents=True, exist_ok=True)
    path = OUT / f"capsules-{CAPSULES_V}.webp"
    grey = np.asarray(img.convert("L")).astype(np.float32)
    rgba = np.zeros((*grey.shape, 4), np.uint8)
    rgba[..., 3] = np.clip(255 - grey, 0, 255).astype(np.uint8)
    Image.fromarray(rgba, "RGBA").save(path, "WEBP", quality=90, method=6)
    print(f"{path.relative_to(REPO)}  {img.width}x{img.height}")
    return {"src": f"{URL}/capsules-{CAPSULES_V}.webp", "width": img.width, "height": img.height}


# v2 (November 26, 2026): only the capsules' own ink, no corner of the glass.
CAPSULES_V = "v2"


# The Buy scene: the meadow take's ground line, from its bottom, as a share of its height (the
# real bottle's glass foot rests on it); the bottle NuriCell's size (90% of the painting's width);
# the take cut from its bottom up to HEADROOM over the bottle's cap; the front band (the painting's
# lowest share laid again in front of the bottle's foot, so stalks cross it) reaches a little over
# the ground line.
FOOT = 0.075
BOTTLE_WIDTH = 0.9
HEADROOM = 0.07
FRONT_OVER, FRONT_FADE = 0.04, 0.06


def bottle_foot_offset():
    """How far the glass's foot sits above the bottle picture's bottom edge (its clear margin)."""
    a = np.asarray(Image.open(BOTTLE).convert("RGBA"))[..., 3]
    ys = np.nonzero(a > 8)[0]
    return (a.shape[0] - 1 - ys.max()) / a.shape[0]


def scene():
    take = bd.divided(Image.open(HERE / "originals" / f"{MEADOW_TAKE}.png").convert("RGB"))
    w, h = take.size
    bottle = Image.open(BOTTLE)
    bw = BOTTLE_WIDTH * w
    bh = bw * bottle.height / bottle.width
    bottom_px = FOOT * h - bottle_foot_offset() * bh
    crop_h = min(h, (bottom_px + bh) / (1 - HEADROOM))
    img = take.crop((0, int(h - crop_h), w, h))
    art = finish(img, "meadow")
    art["bottle"] = {"width": BOTTLE_WIDTH, "bottom": round(bottom_px / crop_h, 4)}
    band = FOOT * h / crop_h + FRONT_OVER
    art["front"] = scene_front(art, band, FRONT_FADE)
    print(f"meadow: cut to {crop_h / h:.0%} of the take, bottle bottom {art['bottle']['bottom']:.3f}, front band {band:.3f}")
    return art


def scene_front(art, band, fade):
    """What of the scene is laid again in front of the bottle: the painting's lowest `band` (fading
    out over `fade` above it), but only where the bottle photo is, so stalks cross its foot and
    nothing else is painted twice. White elsewhere, so it multiplies to nothing (build_propolis.py)."""
    scene_img = Image.open(OUT / f"meadow-{V}.webp").convert("RGB")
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
    path = OUT / f"meadow-front-{V}.webp"
    front.save(path, "WEBP", quality=88, method=6)
    print(f"{path.relative_to(REPO)}  {w}x{h}  {path.stat().st_size // 1024} KB")
    return f"{URL}/meadow-front-{V}.webp"


def write_ts(art):
    head = [
        "// Generated by reference/ink-pages/nature-calm/build_nature_calm.py. Do not edit by hand:",
        "// change the script (or its TAKES) and run it again. Nature Calm's ink paintings (October 16,",
        "// 2026): GPT Image 2.5 on rice paper, the paper divided out so each multiplies onto the page's",
        "// own paper; gold leaf as a light mask (`gold`). lakeRuffled and lakeStill are one painting in",
        "// register (the water goes still, the light gathers). meadow.bottle: where the real bottle",
        "// stands, as fractions of the painting (its width, and its picture's bottom above the",
        "// painting's); meadow.front: the painting's lowest share where the bottle stands, laid again",
        "// in front of its foot. capsules: the three capsules for the opening's card, ink on a clear ground.",
        "",
    ]
    TS.parent.mkdir(parents=True, exist_ok=True)
    TS.write_text("\n".join(head) + f"export const natureCalmArt = {json.dumps(art, indent=2)} as const;\n",
                  encoding="utf-8", newline="\n")
    prettier = REPO / "node_modules/prettier/bin/prettier.cjs"
    subprocess.run(["node", str(prettier), "--write", str(TS)], cwd=REPO, check=True, capture_output=True)
    print(TS.relative_to(REPO))


if __name__ == "__main__":
    OUT.mkdir(parents=True, exist_ok=True)
    unlit, lit = lake()
    moon_art, moon_img = moon()
    write_ts(
        {
            "lakeRuffled": unlit,
            "lakeStill": lit,
            "cone": cone(),
            "stars": stars(),
            "moon": moon_art,
            "capsules": supply(moon_img),
            "meadow": scene(),
        }
    )
