"""Round three (November 27, 2026): photograph the spots an outside review's fixes touch, on a
desktop and a phone: the opening card ("1 capsule a day"), "Why green propolis" (why it is
green), the "What's inside" heading ("one main ingredient") with its one line and the label
card, and the 2016 and 2018 trials opened (their amounts beside one capsule's).

usage: python -X utf8 reference/ink-pages/mockups/propolis-superb/shoot_round3.py <base-url> [round]
Pictures: scripts/qa/out/propolis-superb/<round>/{card,why,inside,trials}-{1440,390}.jpg (git-ignored)
"""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:3006"
ROUND = sys.argv[2] if len(sys.argv) > 2 else "round3"
OUT = Path(__file__).resolve().parents[4] / "scripts/qa/out/propolis-superb" / ROUND
OUT.mkdir(parents=True, exist_ok=True)

OPEN_TRIALS = """() => {
  for (const d of document.querySelectorAll('[data-chapter="research"] [data-study] details')) {
    if (/type 2 diabetes|high altitude/.test(d.textContent)) d.open = true;
  }
}"""

with sync_playwright() as p:
    browser = p.chromium.launch()
    for width, height in ((1440, 900), (390, 844)):
        phone = width < 600
        ctx = browser.new_context(
            viewport={"width": width, "height": height},
            device_scale_factor=2 if phone else 1,
            is_mobile=phone,
            has_touch=phone,
        )
        page = ctx.new_page()
        page.goto(BASE + "/en/products/green-bee-propolis", wait_until="networkidle")
        page.wait_for_timeout(1500)
        page.screenshot(path=str(OUT / f"card-{width}.jpg"), type="jpeg", quality=88)
        for name, chapter in (("why", "why"), ("inside", "inside"), ("trials", "research")):
            target = page.locator(f'[data-chapter="{chapter}"]')
            target.scroll_into_view_if_needed()
            page.wait_for_timeout(1200)
            if name == "trials":
                page.evaluate(OPEN_TRIALS)
                page.wait_for_timeout(500)
            target.screenshot(path=str(OUT / f"{name}-{width}.jpg"), type="jpeg", quality=88)
        print(width, "done")
        ctx.close()
    browser.close()
