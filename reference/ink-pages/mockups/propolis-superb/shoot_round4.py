"""Round four (November 28, 2026, Mo: "Your picks"): photograph the two changes on the built
page. The scientists' credit under the opening's first Add to cart (the first screen on a
desktop and a phone, the purchase block alone at seven widths, and in Korean), and the questions
with four in place of six.

usage: python -X utf8 reference/ink-pages/mockups/propolis-superb/shoot_round4.py <base-url> [round]
Pictures: scripts/qa/out/propolis-superb/<round>/ (git-ignored):
  first-{1440,390}.jpg       the first screen
  buy-<width>.jpg            the purchase block, 22px of paper round it
  buy-kr-{1440,390}.jpg      the same in Korean
  questions-{1440,390}.jpg   the questions, first answer open
  questions-last-{1440,390}.jpg  the same, last answer open
"""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:3006"
ROUND = sys.argv[2] if len(sys.argv) > 2 else "round4"
OUT = Path(__file__).resolve().parents[4] / "scripts/qa/out/propolis-superb" / ROUND
OUT.mkdir(parents=True, exist_ok=True)
BLOCK = '[data-chapter="overview"] [class*="purchase"]'
WIDTHS = ((1920, 1080), (1440, 900), (1280, 800), (1024, 768), (768, 1024), (390, 844), (360, 740))


def clip_of(page, selector, pad, width):
    box = page.locator(selector).first.bounding_box()
    x = max(0, box["x"] - pad)
    return {"x": x, "y": max(0, box["y"] - pad), "width": min(width - x, box["width"] + 2 * pad), "height": box["height"] + 2 * pad}


def opened(browser, width, height, locale="en"):
    phone = width < 600
    ctx = browser.new_context(viewport={"width": width, "height": height}, device_scale_factor=2 if phone else 1,
                              is_mobile=phone, has_touch=phone, reduced_motion="reduce")
    page = ctx.new_page()
    page.goto(f"{BASE}/{locale}/products/green-bee-propolis", wait_until="networkidle")
    page.evaluate("document.fonts.ready")
    page.wait_for_timeout(1500)
    return ctx, page


with sync_playwright() as p:
    browser = p.chromium.launch()
    for width, height in WIDTHS:
        ctx, page = opened(browser, width, height)
        if width in (1440, 390):
            page.screenshot(path=str(OUT / f"first-{width}.jpg"), type="jpeg", quality=88)
        page.locator(BLOCK).first.scroll_into_view_if_needed()
        page.wait_for_timeout(400)
        page.screenshot(path=str(OUT / f"buy-{width}.jpg"), type="jpeg", quality=88, clip=clip_of(page, BLOCK, 22, width))
        lines = page.evaluate("""() => { const c = document.querySelector('[data-opening-credit]'); const r = document.createRange();
                                     r.selectNodeContents(c); const rows = {};
                                     for (const b of r.getClientRects()) rows[Math.round(b.top)] = Math.round((rows[Math.round(b.top)] || 0) + b.width);
                                     return Object.values(rows); }""")
        print(width, "credit line widths", lines, flush=True)
        if width in (1440, 390):
            section = page.locator("#questions")
            section.scroll_into_view_if_needed()
            page.wait_for_timeout(1200)
            section.screenshot(path=str(OUT / f"questions-{width}.jpg"), type="jpeg", quality=88)
            page.locator("#questions ol > li > h3 button").last.click()
            page.wait_for_timeout(900)
            section.screenshot(path=str(OUT / f"questions-last-{width}.jpg"), type="jpeg", quality=88)
        ctx.close()
    for width, height in ((1440, 900), (390, 844)):
        ctx, page = opened(browser, width, height, "kr")
        page.locator(BLOCK).first.scroll_into_view_if_needed()
        page.wait_for_timeout(400)
        page.screenshot(path=str(OUT / f"buy-kr-{width}.jpg"), type="jpeg", quality=88, clip=clip_of(page, BLOCK, 22, width))
        ctx.close()
    browser.close()
