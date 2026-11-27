"""Build NuriCell's ink paintings (Mo, October 9, 2026; spec
docs/superpowers/specs/2026-10-09-nuricell-ink-design.md).

Originals: reference/ink-pages/nuricell/originals/gpt25-<take>.png (GPT Image 2.5 on rice paper;
prompts in prompts/; spend in reference/ink-pages/spend.md). Output: public/images/products/
nuricell/ink/*.webp (lossless plates in plates/, not committed) and
src/components/product/ink/nuricell-art.ts. About's treatments (reference/ink-pages/about/
build_about.py): the paper divided out and lifted to white so each painting multiplies onto the
page's paper with no box, the outer edge feathered, gold leaf kept as a light mask for the kit's
glint. The lantern's unlit take is registered onto its lit take and both share one crop, so the
light comes on in place (lantern). Only shipped pictures are written to public/. The painted sum is
laid out again with even gaps.

usage: python -X utf8 reference/ink-pages/nuricell/build_nuricell.py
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
OUT = REPO / "public/images/products/nuricell/ink"
URL = "/images/products/nuricell/ink"
TS = REPO / "src/components/product/ink/nuricell-art.ts"
# Bump when a shipped picture changes after it has been pushed (the image optimizer caches by URL).
V = "v1"
# The take of each painting that ships (the original's name after "gpt25-"); the lantern's are in
# GOLDRUSH.
TAKES = {
    "capsule": "P7-capsule",
    "liu": "P11-liu-face-bold",
    "breakfast": "P7-egg-capsules",
    "sum": "P7-sum",
    "stroke": "P5-stroke",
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


def bookshelf():
    """Keep the approved full canvas so the seven click targets line up at every width."""
    name = "berkeley-bookshelf-v1.webp"
    with Image.open(HERE / "originals/research-berkeley-shelf-v1.png") as painting:
        width, height = painting.size
        bd.feathered(painting.convert("RGB"), 0.008).save(OUT / name, quality=88, method=6)
    return {"src": f"{URL}/{name}", "width": width, "height": height}


def gilded(key, width, sat_from=0.3, pad=0.04):
    art = finish(cropped(key, pad), key, width)
    ba.gold_mask(f"{key}-{V}", sat_from=sat_from)
    art["gold"] = f"{URL}/{key}-{V}-gold.webp"
    return art


# The Why chapter's light since October 26, 2026: a lighthouse on the California coast. Mo first picked
# A of three California lights (a Gold Rush miner's lantern; the paper lantern read as Asian), saw it
# built beside the lighthouse sample, and switched to B the same day. In colour since November 26,
# 2026 (Mo's goal: the NuriCell page superb; the same pictures in California colour, as the other
# four product pages went on November 17-18): Codex repainted the approved grey painting
# (why-lighthouse-a2) with its composition kept (lighthouse-colour-a, prompts/lighthouse-colour.txt),
# then put its lamp out as an edit of that repaint (lighthouse-unlit-colour-a). The grey takes stay
# in originals/; the paper lantern's too. The Gold Rush lantern's went to
# codes/bigh-archive/nuricell-why-unused-2026-10-26/ (outside the public repo). None of them ships.
LIGHTHOUSE = {"lit": "lighthouse-colour-a", "unlit": "lighthouse-unlit-colour-a"}
# Its own names (the image optimizer caches by name; the grey pair was lighthouse-*-v1).
LIGHTHOUSE_V = "colour-v1"
# The light is where the lit take is warmer than the unlit one over a wide area (red and green
# over blue, blurred by WARM_BLUR, more than WARM): the edit also repainted the cliff's and the
# sea's grain a little, but that is fine and evens out to nothing. The biggest such patch is the
# lamp and its beam; its hull, widened by GLOW_PAD (the light bleeds a little past the glass) and
# softened by GLOW_SOFT, is where the unlit take is used. The lamp's glass itself (the gold mask)
# is where the two takes differ by more than LAMP.
WARM, WARM_BLUR = 12, 10
GLOW_PAD, GLOW_SOFT = 41, 14
LAMP = 40


def gentle(img, knee=200.0, white=250.0):
    """A divided colour painting with its paper lifted to white while its pale washes stay: from
    `white` up is white, paint at `knee` or darker unchanged, a straight ramp between (bd.levelled's
    220/245 would bleach a pale sky or a beam of light to nothing)."""
    arr = np.asarray(img).astype(np.float32)
    out = np.where(arr <= knee, arr, knee + (arr - knee) * (255.0 - knee) / (white - knee))
    return Image.fromarray(np.clip(np.rint(out), 0, 255).astype(np.uint8))


def registered(moving, onto):
    """`moving` (an edit of `onto`, the same size) shifted and turned onto it, as their blurred greys
    say."""
    grey = lambda im: cv2.GaussianBlur(np.asarray(im.convert("L")).astype(np.float32) / 255, (0, 0), 3)
    warp = np.eye(2, 3, dtype=np.float32)
    criteria = (cv2.TERM_CRITERIA_EPS | cv2.TERM_CRITERIA_COUNT, 200, 1e-6)
    _, warp = cv2.findTransformECC(grey(onto), grey(moving), warp, cv2.MOTION_EUCLIDEAN, criteria, None, 5)
    w, h = onto.size
    moved = cv2.warpAffine(
        np.asarray(moving), warp, (w, h), flags=cv2.INTER_LINEAR + cv2.WARP_INVERSE_MAP, borderMode=cv2.BORDER_REPLICATE
    )
    print(f"lantern: unlit registered by ({warp[0, 2]:.1f}, {warp[1, 2]:.1f}) px")
    return moved


def glow_mask(a, u):
    """Where the lit take's light is: the biggest patch where it is warmer than the unlit take (WARM
    over WARM_BLUR), as its hull, widened and softened."""
    h, w = a.shape[:2]
    warmth = lambda x: x[..., 0] + x[..., 1] - 2 * x[..., 2]
    light = (cv2.GaussianBlur(warmth(a) - warmth(u), (0, 0), WARM_BLUR) > WARM).astype(np.uint8)
    _, lab, st, _ = cv2.connectedComponentsWithStats(light, 8)
    glow = 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))
    hull = cv2.convexHull(np.column_stack(np.nonzero(lab == glow)[::-1]).astype(np.int32))
    mask = np.zeros((h, w), np.uint8)
    cv2.fillConvexPoly(mask, hull, 1)
    mask = cv2.dilate(mask, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (GLOW_PAD, GLOW_PAD)))
    return cv2.GaussianBlur(mask.astype(np.float32), (0, 0), GLOW_SOFT)[..., None]


def lantern():
    """The lighthouse lit and unlit, cut by one box. Only the unlit take's light is used (the lamp
    room's glass and the sky where the beam was): everywhere else both pictures are the lit take's
    own strokes, so nothing but the light changes as it comes on."""
    load = lambda name: bd.divided(Image.open(HERE / "originals" / f"{name}.png").convert("RGB"))
    lit, unlit = load(LIGHTHOUSE["lit"]), load(LIGHTHOUSE["unlit"])
    if unlit.size != lit.size:
        unlit = unlit.resize(lit.size, Image.LANCZOS)
    a = np.asarray(lit).astype(np.float32)
    u = registered(unlit, lit).astype(np.float32)
    mask = glow_mask(a, u)
    plain = Image.fromarray(np.clip(np.rint(a * (1 - mask) + u * mask), 0, 255).astype(np.uint8))
    # More air above and below than at the sides: the sea and the clouds already run to the
    # painting's sides, and the finial needs sky over it, clear of the feathered edge.
    (x0, _, x1, _), (_, y0, _, y1) = bd.ink_box(a.astype(np.uint8), pad=0.04), bd.ink_box(a.astype(np.uint8), pad=0.07)
    box = (x0, y0, x1, y1)
    lit_name, unlit_name = f"lighthouse-lit-{LIGHTHOUSE_V}", f"lighthouse-unlit-{LIGHTHOUSE_V}"
    lit_art = bd.art_of(bd.feathered(gentle(lit.crop(box)), EDGE), lit_name, 1100)
    # The gold mask is the lamp's glass alone: the light round it and the beam are light, not leaf.
    lamp = cv2.GaussianBlur((np.abs(a - u).max(axis=2) > LAMP).astype(np.float32), (0, 0), 2)
    leaf = Image.fromarray(np.rint(lamp * 255).astype(np.uint8), "L").crop(box)
    leaf = leaf.resize((1000, round(leaf.height * 1000 / leaf.width)), Image.LANCZOS)
    white = Image.new("L", leaf.size, 255)
    path = OUT / f"{lit_name}-gold.webp"
    Image.merge("RGBA", (white, white, white, leaf)).save(path, "WEBP", quality=80, method=6)
    print(f"{path.relative_to(REPO)}  {leaf.width}x{leaf.height}  lamp {float((np.asarray(leaf) > 128).mean()):.1%}")
    lit_art["gold"] = f"{URL}/{lit_name}-gold.webp"
    unlit_art = bd.art_of(bd.feathered(gentle(plain.crop(box)), EDGE), unlit_name, 1100)
    return unlit_art, lit_art


def brushed_sum():
    """The painted 3 × 30 = 90 with even gaps (the model wrote 30 and = touching), and the centres
    of its three numbers as fractions of its width (the page sets a caption under each)."""
    flat = np.asarray(bd.levelled(bd.divided(bd.load(TAKES["sum"]))))
    dark = (flat.min(axis=2) < 150).astype(np.uint8)
    n, lab, st, _ = cv2.connectedComponentsWithStats(cv2.dilate(dark, np.ones((5, 5), np.uint8)), 8)
    comps = [i for i in range(1, n) if st[i, cv2.CC_STAT_AREA] > 200]
    tallest = max(st[i, cv2.CC_STAT_HEIGHT] for i in comps)
    digits = sorted((i for i in comps if st[i, cv2.CC_STAT_HEIGHT] > 0.5 * tallest), key=lambda i: st[i, 0])
    signs = sorted((i for i in comps if i not in digits), key=lambda i: st[i, 0])
    if len(digits) != 5:
        raise SystemExit(f"expected the five digits of 3 30 90, found {len(digits)}")
    groups = [[digits[0]], digits[1:3], digits[3:5]]
    # Each sign belongs between the two groups its centre lies between.
    times = [i for i in signs if st[groups[0][-1], 0] < st[i, 0] < st[groups[1][0], 0]]
    equals = [i for i in signs if st[groups[1][-1], 0] < st[i, 0] < st[groups[2][0], 0]]
    pieces = [groups[0], times, groups[1], equals, groups[2]]
    if not times or not equals:
        raise SystemExit("the × or the = sign was not found")
    y0 = max(0, min(st[i, 1] for i in comps) - 40)
    y1 = min(flat.shape[0], max(st[i, 1] + st[i, 3] for i in comps) + 40)
    gap, pad = int(0.32 * tallest), int(0.25 * tallest)
    spans = [(min(st[i, 0] for i in p), max(st[i, 0] + st[i, 2] for i in p)) for p in pieces]
    width = sum(b - a for a, b in spans) + gap * 4 + pad * 2
    canvas = np.full((y1 - y0, width, 3), 255, np.uint8)
    x, centres = pad, []
    for k, (piece, (a, b)) in enumerate(zip(pieces, spans)):
        own = np.isin(lab[y0:y1, a:b], piece)[..., None]
        region = canvas[:, x : x + b - a]
        canvas[:, x : x + b - a] = np.where(own, np.minimum(region, flat[y0:y1, a:b]), region)
        if k % 2 == 0:
            centres.append(round((x + (b - a) / 2) / width, 4))
        x += b - a + gap
    art = bd.art_of(bd.feathered(Image.fromarray(canvas), EDGE), f"sum-{V}", 1400)
    art["numbers"] = [3, 30, 90]
    art["centres"] = centres
    return art


def capsule_pair():
    """The capsule's two halves alone, side by side (Mo, October 12: the opening's "One bottle" card,
    after Timeline's and Seed's buy boxes): cut from the shipped capsule painting (the halves lie at
    its bottom left and right), each faded to white away from its own ink so no powder or ground
    comes with it, a small gap between them."""
    capsule = Image.open(OUT / f"capsule-{V}.webp").convert("RGB")

    def half(box):
        a = np.asarray(capsule.crop(box)).astype(np.float32)
        ink = (a.mean(axis=2) < 235).astype(np.uint8) * 255
        keep = Image.fromarray(ink).filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(6))
        k = np.asarray(keep).astype(np.float32)[..., None] / 255
        return Image.fromarray(np.clip(a * k + 255 * (1 - k), 0, 255).astype(np.uint8))

    left, right = half((36, 872, 286, 1066)), half((905, 878, 1174, 1074))
    # White air on every side: the halves' ground touches the crop, and the page needs a white rim.
    gap, h, m = 14, max(left.height, right.height), 24
    pair = Image.new("RGB", (left.width + gap + right.width + 2 * m, h + 2 * m), (255, 255, 255))
    pair.paste(left, (m, m + h - left.height))
    pair.paste(right, (m + left.width + gap, m + h - right.height))
    art = finish(pair, "capsule-pair", 320)
    # Saved again as ink on a clear ground (black, its alpha the ink's darkness): over the paper it
    # draws exactly as a multiplied grey painting would, but needs no blend, so it sits inside the
    # opening's words, which settle in with a filter (a stacking context), without a white box.
    path = OUT / f"capsule-pair-{V}.webp"
    grey = np.asarray(Image.open(path).convert("L")).astype(np.float32)
    rgba = np.zeros((*grey.shape, 4), np.uint8)
    rgba[..., 3] = np.clip(255 - grey, 0, 255).astype(np.uint8)
    Image.fromarray(rgba, "RGBA").save(path, "WEBP", quality=90, method=6)
    return art


# Chapter 5 since October 26, 2026: Dr. Liu in "the view west" (Mo picked idea A, the Berkeley story,
# then A2, round 2; mockups reference/ink-pages/mockups/nuricell-liu/). His shipped portrait (liu-v1,
# his real face, never generated) stands on the Berkeley hills over the bay, the Golden Gate in the
# fog: a Codex landscape behind him (take v2b; v2a is a spare) and a Codex band of dry grass in front
# of his foot, kept clear of his hands. One wide plate for two columns (the words sit in its sky) and
# a plate of its own for phones (the bridge larger, beside him). Positions are pixels on each canvas;
# fades and the grass's window are fractions of it.
# In colour since November 26, 2026 (Mo's goal: the NuriCell page superb): Codex repainted the grey
# landscape (liu-berkeley-west-ink-v2b) and the grey grass (liu-berkeley-grass-v1) in California
# colour, compositions kept (prompts/west-colour.txt, grass-colour.txt). His portrait is untouched.
BERKELEY = {"land": "west-colour-a", "grass": "grass-colour-a"}
# Its own version (the image optimizer caches by URL): v3 since the bridge kept its cables and the
# grass fades out at the right edge too; v4 in colour.
BERKELEY_V = "v4"
BERKELEY_PLATES = {
    "liu-berkeley": {
        "canvas": (2600, 1444),
        "land": {"width": 2600, "x": 0, "y": 150, "fade": (0.04, 0.06, 0.14)},
        "figure": {"width": 940, "x": 1510, "y": 180, "fade": 0.16},
        "grass": {"width": 1500, "x": 1250, "y": 520, "window": (0.5, 0.94), "hands": (0.615, 0.725), "soft": 0.06},
    },
    "liu-berkeley-phone": {
        "canvas": (1500, 1600),
        "land": {"width": 3600, "x": -40, "y": -300, "fade": (0.05, 0.07, 0.14)},
        "figure": {"width": 1040, "x": 370, "y": 110, "fade": 0.16},
        "grass": {"width": 1300, "x": 260, "y": 760, "window": (0.25, 0.94), "hands": (0.306, 0.534), "soft": 0.08},
    },
}
# The colour takes as painted (the grey takes were warmed a little: their hills read grey
# otherwise); the grass at 85% so it seats him without hiding his jacket.
LAND_SAT, GRASS_SAT, GRASS_INK = 1.0, 1.0, 0.85


def smooth_ramp(n, length, reverse=False):
    """0 -> 1 over `length` px (smoothstep), then 1; or the other way round."""
    x = np.clip(np.arange(n, dtype=np.float32) / max(length, 1), 0, 1)
    t = x * x * (3 - 2 * x) if length > 0 else np.ones(n, np.float32)
    return t[::-1] if reverse else t


def window(n, a, b, soft):
    """1 between fractions a and b of n, softened over `soft` on each side."""
    x = np.arange(n, dtype=np.float32) / n
    return np.clip((x - (a - soft)) / soft, 0, 1) * np.clip(((b + soft) - x) / soft, 0, 1)


def ink_layer(img, width, sat):
    """A Codex painting as ink amounts (0 on bare paper): paper divided out (not lifted: lifting
    whitened the Golden Gate's faint cables away), its colour warmed by `sat`, the faint paper grain
    dropped, scaled to `width`."""
    flat = np.asarray(bd.divided(img)).astype(np.float32)
    grey = flat.mean(axis=2, keepdims=True)
    flat = np.clip(grey + (flat - grey) * sat, 0, 255)
    ink = 255.0 - np.asarray(Image.fromarray(flat.astype(np.uint8)).resize((width, round(img.height * width / img.width)), Image.LANCZOS)).astype(np.float32)
    ink[ink.max(axis=2) < 8] = 0
    return ink


def placed(layer, canvas, x, y):
    """`layer` (h, w[, c]) pasted on a zero canvas of `canvas` (w, h) with its corner at x, y."""
    cw, ch = canvas
    out = np.zeros((ch, cw) + layer.shape[2:], np.float32)
    sx, sy, dx, dy = max(0, -x), max(0, -y), max(0, x), max(0, y)
    w, h = min(layer.shape[1] - sx, cw - dx), min(layer.shape[0] - sy, ch - dy)
    out[dy : dy + h, dx : dx + w] = layer[sy : sy + h, sx : sx + w]
    return out


def figure_mask(rgb):
    """Where Dr. Liu's portrait stands, solid (his white shirt and face too), so the landscape behind
    never shows through him: the ink closed into one body and filled, the edge pulled in so the
    ragged brush edge itself sits over the landscape, then feathered."""
    solid = (255 - rgb.min(axis=2).astype(np.int16)) > 18
    solid = cv2.morphologyEx(solid.astype(np.uint8), cv2.MORPH_CLOSE, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (41, 41)))
    n, lab, st, _ = cv2.connectedComponentsWithStats(solid, 8)
    body = (lab == 1 + int(np.argmax(st[1:, cv2.CC_STAT_AREA]))).astype(np.uint8)
    holes = body.copy()
    cv2.floodFill(holes, None, (0, 0), 1)
    body = body | (1 - holes)
    body = cv2.erode(body, cv2.getStructuringElement(cv2.MORPH_ELLIPSE, (23, 23)))
    return np.clip(cv2.GaussianBlur(body.astype(np.float32), (0, 0), 7), 0, 1)


def berkeley():
    """Chapter 5's two plates (BERKELEY_PLATES): the landscape's ink, faded at its sides and foot,
    gives way to paper where he stands; his portrait multiplies over it, drying out toward the foot;
    the grass multiplies in front, kept off his hands."""
    portrait = Image.open(OUT / f"liu-{V}.webp").convert("RGB")
    mask_full = figure_mask(np.asarray(portrait))
    land_img = Image.open(HERE / "originals" / f"{BERKELEY['land']}.png").convert("RGB")
    grass_img = Image.open(HERE / "originals" / f"{BERKELEY['grass']}.png").convert("RGB")
    arts = {}
    for name, p in BERKELEY_PLATES.items():
        cw, ch = p["canvas"]
        land = p["land"]
        lk = ink_layer(land_img, land["width"], LAND_SAT)
        lk *= smooth_ramp(lk.shape[0], int(0.3 * lk.shape[0]))[:, None, None]  # its sky never quite paper
        ink = placed(lk, (cw, ch), land["x"], land["y"])
        left, right, foot = land["fade"]
        fx = smooth_ramp(cw, int(left * cw)) * smooth_ramp(cw, int(right * cw), True)
        ink *= (smooth_ramp(ch, int(foot * ch), True)[:, None] * fx[None, :])[..., None]

        fig = p["figure"]
        fh = round(portrait.height * fig["width"] / portrait.width)
        him = 255.0 - np.asarray(portrait.resize((fig["width"], fh), Image.LANCZOS)).astype(np.float32)
        where = cv2.resize(mask_full, (fig["width"], fh), interpolation=cv2.INTER_AREA)
        dry = smooth_ramp(ch, int(fig["fade"] * ch), True)[:, None]
        him = placed(him, (cw, ch), fig["x"], fig["y"]) * dry[..., None]
        where = placed(where, (cw, ch), fig["x"], fig["y"]) * dry

        g = p["grass"]
        gk = placed(ink_layer(grass_img, g["width"], GRASS_SAT) * GRASS_INK, (cw, ch), g["x"], g["y"])
        gx = window(cw, *g["window"], g["soft"]) * (1 - window(cw, *g["hands"], g["soft"]))
        gk *= (smooth_ramp(ch, int(0.12 * ch), True)[:, None] * gx[None, :])[..., None]

        plate = (255.0 - ink * (1 - where)[..., None]) * (255.0 - him) / 255.0 * (255.0 - gk) / 255.0
        arts[name] = bd.art_of(Image.fromarray(np.clip(np.rint(plate), 0, 255).astype(np.uint8)), f"{name}-{BERKELEY_V}", cw)
    return arts["liu-berkeley"], arts["liu-berkeley-phone"]


# Chapter 6 since October 27, 2026 (Mo picked "the same formula for about 20 years" over a painted
# California day, round 3 of reference/ink-pages/mockups/nuricell-daily/): the cut end of a young
# redwood, one ring laid in gold leaf. A Codex painting (prompts/daily-rings-b1.txt). RING is the
# clearest ring round the whole log (its profile averaged over every direction), about 20 ring lines
# in from the bark. It is followed round the log within RING_SEARCH of that circle and smoothed; the
# painted line turns gold where it is dark, over a thin leaf of even width so the ring never breaks.
# In colour since November 26, 2026 (Mo's goal: the NuriCell page superb): Codex repainted the round
# (daily-rings-b1) as redwood is, red-brown bark, salmon heartwood, a green sword fern
# (rings-colour-a, prompts/rings-colour.txt). Its pith and its ring were found again on the repaint
# (the grey take's: PITH 650, 605 and RING 142 on its 1254px picture).
RINGS = "rings-colour-a"
RINGS_V = "colour-v1"
PITH = (530.0, 498.0)
RING, RING_SEARCH = 115.0, 5.0
# DESIGN.md's gold-leaf (196, 154, 58) lifted a step: on the colour round's salmon heartwood the
# token itself read olive, not gold.
GOLD_LEAF = np.array([224, 178, 66], np.float32)


def rings():
    from scipy.ndimage import gaussian_filter, gaussian_filter1d, map_coordinates

    img = Image.open(HERE / "originals" / f"{RINGS}.png").convert("RGB")
    flat = np.asarray(gentle(bd.divided(img))).astype(np.float32)
    grey = gaussian_filter(flat.mean(axis=2), 1.2)
    cx, cy = PITH
    angles = np.radians(np.arange(0, 360, 0.5))
    radii = []
    for t in angles:
        rr = np.arange(RING - RING_SEARCH, RING + RING_SEARCH + 0.5, 0.5)
        profile = map_coordinates(grey, [cy + rr * np.sin(t), cx + rr * np.cos(t)], order=1)
        radii.append(rr[int(np.argmin(profile))])
    radii = gaussian_filter1d(np.array(radii), 16, mode="wrap")

    h, w, _ = flat.shape
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    theta = np.mod(np.arctan2(yy - cy, xx - cx), 2 * np.pi)
    around = lambda values: np.interp(theta, np.mod(angles, 2 * np.pi), values, period=2 * np.pi)
    dist = np.abs(np.hypot(xx - cx, yy - cy) - around(radii))
    rng = np.random.default_rng(7)
    # A torn edge: the leaf's half-width wanders a little round the ring, and its rim breaks up.
    half = 5.4 + 1.6 * around(gaussian_filter1d(rng.normal(0, 1, angles.size), 6, mode="wrap"))
    leaf = np.clip((half - dist) / 1.8 + 0.5 * gaussian_filter(rng.normal(0, 1, (h, w)), 1.0), 0, 1)
    line = np.clip((215 - grey) / 90, 0, 1) * np.clip((11 - dist) / 3, 0, 1)
    cover = np.maximum(0.8 * leaf, line)
    # Leaf is flat metal: a little lighter and darker in patches, never a glow.
    patch = gaussian_filter(rng.normal(0, 1, (h, w)), 14)
    gold = GOLD_LEAF[None, None, :] * (1 + 0.16 * (patch / (np.abs(patch).max() + 1e-6))[..., None])
    plate = flat * (1 - cover[..., None]) + gold * cover[..., None]

    box = bd.ink_box(flat.astype(np.uint8), pad=0.04)
    painted = Image.fromarray(np.clip(np.rint(plate), 0, 255).astype(np.uint8)).crop(box)
    art = bd.art_of(bd.feathered(painted, EDGE), f"rings-{RINGS_V}", 1100)
    # The leaf as the kit's light mask (as ba.gold_mask writes them): the redwood's warm brown would
    # pass gold_mask's hue test, so the mask is the ring itself.
    mask = Image.fromarray(np.rint(cover * 255).astype(np.uint8), "L").crop(box)
    mask = mask.resize((1000, round(mask.height * 1000 / mask.width)), Image.LANCZOS)
    white = Image.new("L", mask.size, 255)
    path = OUT / f"rings-{RINGS_V}-gold.webp"
    Image.merge("RGBA", (white, white, white, mask)).save(path, "WEBP", quality=80, method=6)
    print(f"{path.relative_to(REPO)}  {mask.width}x{mask.height}")
    art["gold"] = f"{URL}/rings-{RINGS_V}-gold.webp"
    return art


# Chapter 7 since November 26, 2026 (Mo's goal: the NuriCell page superb): the real bottle stands in
# a patch of the opening's bluff, dry summer grass and a few California poppies, where it stood on
# one black brush stroke (the page's last heavy black ink; the other four products' bottles already
# stand in painted scenes). A Codex watercolour with its middle left empty (buy-bluff-colour-a,
# prompts/buy-bluff-colour.txt), cut from SCENE_TOP of its height. The bottle photo is 90% of the
# picture's width (its glass is the middle 52% of the photo), its glass foot FOOT_IN of the way
# down the band of grass (the rows where paint spans most of the width), so grass lies behind and
# in front of it. The front band is the painting from FRONT_ABOVE of its height above the foot
# down, fading in over FRONT_FADE, cut to the bottle's shape (as Advanced OPC's and Propolis's).
SCENE_TAKE = "buy-bluff-colour-a"
SCENE_TOP = 0.2
BOTTLE = REPO / "public/images/products/nuricell.png"
BOTTLE_WIDTH = 0.9
FOOT_IN = 0.42
FRONT_ABOVE, FRONT_FADE = 0.035, 0.03


def scene():
    img = gentle(bd.divided(Image.open(HERE / "originals" / f"{SCENE_TAKE}.png").convert("RGB")))
    w, h = img.size
    flat = img.crop((0, int(h * SCENE_TOP), w, h))
    art = bd.art_of(bd.feathered(flat, EDGE), "buy-bluff-v1", 1100)
    cw, ch = flat.size
    rows = (np.asarray(flat).min(axis=2) < 235).sum(axis=1)
    band = np.nonzero(rows > cw * 0.5)[0]
    foot = (band.min() + FOOT_IN * (band.max() - band.min())) / ch
    bottle = Image.open(BOTTLE).convert("RGBA")
    alpha = np.asarray(bottle)[..., 3]
    glass_gap = (bottle.height - 1 - np.nonzero(alpha.max(axis=1) > 20)[0].max()) / bottle.height
    pic_h = BOTTLE_WIDTH * cw * bottle.height / bottle.width
    pic_bottom = foot * ch + glass_gap * pic_h
    art["bottle"] = {"width": BOTTLE_WIDTH, "bottom": round((ch - pic_bottom) / ch, 4)}
    if ch - art["bottle"]["bottom"] * ch - pic_h < 0:
        raise SystemExit("the bottle's cap would run over the scene's top: cut from higher")
    art["front"] = scene_front(art, foot)
    print("scene: grass rows", round(band.min() / ch, 3), "to", round(band.max() / ch, 3), "foot", round(foot, 3), art["bottle"])
    return art


def scene_front(art, foot):
    """What of the scene is laid again in front of the bottle: the painting from a little above the
    bottle's foot down (fading in), but only where the bottle photo is, so the grass crosses its foot
    and nothing else is painted twice. White elsewhere, so it multiplies to nothing."""
    scene_img = Image.open(OUT / "buy-bluff-v1.webp").convert("RGB")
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
    rows = np.clip((yy - (foot - FRONT_ABOVE - FRONT_FADE)) / FRONT_FADE, 0, 1)
    m = (alpha * rows)[..., None]
    paint = np.asarray(scene_img).astype(np.float32)
    front = Image.fromarray(np.clip(255 - (255 - paint) * m, 0, 255).astype(np.uint8))
    path = OUT / "buy-bluff-front-v1.webp"
    front.save(path, "WEBP", quality=88, method=6)
    print(f"{path.relative_to(REPO)}  {w}x{h}  {path.stat().st_size // 1024} KB")
    return f"{URL}/buy-bluff-front-v1.webp"


def write_ts(art):
    head = [
        "// Generated by reference/ink-pages/nuricell/build_nuricell.py. Do not edit by hand: change",
        "// the script (or its TAKES) and run it again. NuriCell's ink paintings (October 9, 2026): GPT",
        "// Image 2.5 on rice paper, the paper divided out so each multiplies onto the page's own paper;",
        "// gold leaf as a light mask (`gold`). sum.centres: its three numbers, as fractions of its width.",
        "// In California colour since November 26, 2026 (Codex repaints of the approved paintings): the",
        "// lighthouse, Dr. Liu's view west, the redwood round; scene: the grass and poppies the real",
        "// bottle stands in (scene.bottle: where it stands, as fractions of the painting; scene.front: the",
        "// painting's foot where the bottle stands, laid again in front of it).",
        "",
    ]
    TS.parent.mkdir(parents=True, exist_ok=True)
    TS.write_text("\n".join(head) + f"export const nuricellArt = {json.dumps(art, indent=2)} as const;\n", encoding="utf-8", newline="\n")
    prettier = REPO / "node_modules/prettier/bin/prettier.cjs"
    subprocess.run(["node", str(prettier), "--write", str(TS)], cwd=REPO, check=True, capture_output=True)
    print(TS.relative_to(REPO))


if __name__ == "__main__":
    unlit, lit = lantern()
    liu = finish(cropped("liu"), "liu", 1000)
    liu_berkeley, liu_berkeley_phone = berkeley()
    write_ts(
        {
            "lanternUnlit": unlit,
            "lanternLit": lit,
            "capsule": gilded("capsule", 1200),
            "capsulePair": capsule_pair(),
            "books": bookshelf(),
            "liu": liu,
            "liuBerkeley": liu_berkeley,
            "liuBerkeleyPhone": liu_berkeley_phone,
            "breakfast": gilded("breakfast", 1100),
            "sum": brushed_sum(),
            "rings": rings(),
            "stroke": finish(cropped("stroke", pad=0.08), "stroke", 1400),
            "scene": scene(),
        }
    )
