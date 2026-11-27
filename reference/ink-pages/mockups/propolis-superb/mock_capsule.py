"""A mockup only (November 26, 2026): the opening's "One bottle" card with the capsule as it is
painted everywhere else on the page (yellow: the label's yellow iron oxide), beside today's pale one
(Mo's pick of October 16, 2026, "for now"). Nothing on the site changes: the yellow capsule is cut
from the shipped dish painting and swapped in by script for the photograph.

usage: python -X utf8 reference/ink-pages/mockups/propolis-superb/mock_capsule.py <base-url>
Pictures: reference/ink-pages/mockups/propolis-superb/capsule/{a-pale,b-yellow}-{1440,390}.jpg
"""

import base64
import io
import sys
from pathlib import Path

import numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
REPO = HERE.parents[3]
BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:3006"
OUT = HERE / "capsule"
OUT.mkdir(parents=True, exist_ok=True)
# The capsule in the shipped dish painting (1100 x 716), with a little paper round it.
BOX = (806, 452, 1066, 644)


def yellow_capsule():
    """The painted capsule as ink on a clear ground (as the card's own picture is), 150px wide."""
    dish = Image.open(REPO / "public/images/products/green-bee-propolis/ink/resin-colour-v1.webp").convert("RGB")
    rgb = np.asarray(dish.crop(BOX)).astype(np.float32)
    # Fade the crop's edge to paper so no box shows.
    h, w = rgb.shape[:2]
    yy, xx = np.mgrid[0:h, 0:w].astype(np.float32)
    edge = np.clip(np.minimum(np.minimum(xx, w - 1 - xx), np.minimum(yy, h - 1 - yy)) / 14, 0, 1)[..., None]
    rgb = rgb * edge + 255 * (1 - edge)
    img = Image.fromarray(rgb.astype(np.uint8)).resize((150, round(h * 150 / w)), Image.LANCZOS)
    rgb = np.asarray(img).astype(np.float32)
    alpha = np.clip(255 - rgb.min(axis=2), 0, 255)
    colour = np.where(alpha[..., None] > 0, 255 - (255 - rgb) * 255 / np.maximum(alpha[..., None], 1), 255)
    rgba = Image.fromarray(np.dstack([np.clip(colour, 0, 255), alpha]).astype(np.uint8), "RGBA")
    rgba.save(OUT / "capsule-yellow-mock.png")
    buffer = io.BytesIO()
    rgba.save(buffer, "PNG")
    return "data:image/png;base64," + base64.b64encode(buffer.getvalue()).decode()


SWAP = """(src) => { const img = document.querySelector('[data-purchase-card] img');
  img.removeAttribute('srcset'); img.src = src; return img.decode(); }"""

with sync_playwright() as p:
    data = yellow_capsule()
    browser = p.chromium.launch()
    for width, height in [(1440, 900), (390, 844)]:
        phone = width < 600
        ctx = browser.new_context(viewport={"width": width, "height": height}, device_scale_factor=2,
                                  is_mobile=phone, has_touch=phone)
        page = ctx.new_page()
        page.goto(BASE + "/en/products/green-bee-propolis", wait_until="networkidle")
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(3000)
        card = page.locator("[data-purchase-card]")
        box = card.bounding_box()
        pad = 26
        clip = {"x": max(0, box["x"] - pad), "y": max(0, box["y"] - pad),
                "width": min(width, box["width"] + 2 * pad), "height": box["height"] + 2 * pad + 70}
        page.screenshot(path=str(OUT / f"a-pale-{width}.jpg"), type="jpeg", quality=88, clip=clip)
        page.evaluate(SWAP, data)
        page.wait_for_timeout(300)
        page.screenshot(path=str(OUT / f"b-yellow-{width}.jpg"), type="jpeg", quality=88, clip=clip)
        print(width, clip, flush=True)
        ctx.close()
    browser.close()
