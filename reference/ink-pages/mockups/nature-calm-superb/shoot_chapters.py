"""One picture per chapter of Nature Calm, for quick looks while building (November 26, 2026).

Each chapter is scrolled into the window, left to bloom, then photographed whole (the menu bar is
hidden for these, so it never covers a tall chapter's middle). The visitor's view, menu bar and
all, is shoot.py.

usage: python -X utf8 reference/ink-pages/mockups/nature-calm-superb/shoot_chapters.py <base-url> <round> [chapters] [--widths=1440,390] [--path=/en/products/nature-calm]
  chapters: comma-separated from overview,why,inside,research,people,daily,buy,questions,more (default: all)
Pictures: scripts/qa/out/nature-calm-superb/<round>/<width>-<chapter>.jpg (git-ignored)
"""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
OPTS = dict(a[2:].split("=", 1) for a in sys.argv[1:] if a.startswith("--") and "=" in a)
BASE = ARGS[0] if ARGS else "http://localhost:3007"
ROUND = ARGS[1] if len(ARGS) > 1 else "work"
ALL = ["overview", "why", "inside", "research", "people", "daily", "buy", "questions", "more"]
CHAPTERS = ARGS[2].split(",") if len(ARGS) > 2 else ALL
WIDTHS = [int(w) for w in OPTS.get("widths", "1440,390").split(",")]
PATH = OPTS.get("path", "/en/products/nature-calm")
OUT = Path(__file__).resolve().parents[4] / "scripts/qa/out/nature-calm-superb" / ROUND
OUT.mkdir(parents=True, exist_ok=True)
HEIGHTS = {1920: 1080, 1536: 864, 1440: 900, 1280: 800, 1024: 768, 960: 800, 768: 1024, 390: 844, 360: 780}


def selector(chapter):
    return f"#{chapter}" if chapter in ("questions", "more") else f'[data-chapter="{chapter}"]'


with sync_playwright() as p:
    browser = p.chromium.launch()
    for width in WIDTHS:
        phone = width < 600
        ctx = browser.new_context(
            viewport={"width": width, "height": HEIGHTS.get(width, 900)},
            device_scale_factor=2 if phone else 1,
            is_mobile=phone,
            has_touch=phone,
        )
        page = ctx.new_page()
        errors = []
        page.on("pageerror", lambda e: errors.append(str(e)))
        page.on("console", lambda m: errors.append(m.text) if m.type == "error" else None)
        page.goto(BASE + PATH, wait_until="networkidle")
        page.evaluate("document.fonts.ready")
        page.wait_for_timeout(2500)
        page.add_style_tag(content="header, [data-site-header] { visibility: hidden !important; }")
        for chapter in CHAPTERS:
            box = page.locator(selector(chapter)).first
            box.evaluate("e => window.scrollTo({top: e.getBoundingClientRect().top + window.scrollY - 40, behavior: 'instant'})")
            page.wait_for_timeout(1200)
            # Walk down a tall chapter so every painting in it blooms before the picture is taken.
            tall = box.evaluate("e => e.getBoundingClientRect().height")
            seen = 0
            while seen < tall:
                page.wait_for_timeout(2600)
                page.evaluate("h => window.scrollBy({top: h, behavior: 'instant'})", int(HEIGHTS.get(width, 900) * 0.7))
                seen += HEIGHTS.get(width, 900) * 0.7
            page.wait_for_timeout(2600)
            box.screenshot(path=str(OUT / f"{width}-{chapter}.jpg"), type="jpeg", quality=84)
            print(f"{width}-{chapter}  {round(tall)}px tall", flush=True)
        print({"width": width, "errors": errors[:5]}, flush=True)
        ctx.close()
    browser.close()
