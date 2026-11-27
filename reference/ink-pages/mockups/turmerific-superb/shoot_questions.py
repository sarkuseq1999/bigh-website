"""For the review page (November 26, 2026): Turmerific's two new questions opened, on a computer and a
phone (questions-after/), and where to cut the phone chapter pictures so a small change can be read
(cuts.txt: the research heading with the line under it, the last Add to cart with the lines under
it), measured on the live page (before) and the build (after).

usage: python -X utf8 reference/ink-pages/mockups/turmerific-superb/shoot_questions.py <before-base> <after-base>
Pictures: scripts/qa/out/turmerific-superb/questions-after/ and cuts.txt (git-ignored)
"""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
BEFORE, AFTER = sys.argv[1], sys.argv[2]
PATH = "/en/products/turmerific"
SHOTS = Path(__file__).resolve().parents[4] / "scripts/qa/out/turmerific-superb"
OUT = SHOTS / "questions-after"
OUT.mkdir(parents=True, exist_ok=True)
PHONE = dict(viewport={"width": 390, "height": 844}, device_scale_factor=2, is_mobile=True, has_touch=True)
COMPUTER = dict(viewport={"width": 1440, "height": 900}, device_scale_factor=1)

# Rows (CSS px from the chapter's top) of a phone chapter picture worth showing on its own.
CUT = """(id) => {
  const ch = document.querySelector(`[data-chapter="${id}"]`), top = ch.getBoundingClientRect().top;
  const rel = (e, side) => e.getBoundingClientRect()[side] - top;
  if (id === 'research') {
    const h = document.querySelector('#chapter-research-title'), s = ch.querySelector('[data-study]');
    return [rel(h, 'top') - 28, rel(s, 'top') + 4];
  }
  const words = ch.querySelector('[data-words]') || ch;
  const button = [...ch.querySelectorAll('a, button')].find((b) => /Add to cart/.test(b.textContent));
  return [rel(button, 'top') - 28, rel(words.lastElementChild, 'bottom') + 28];
}"""

with sync_playwright() as p:
    browser = p.chromium.launch()
    lines = []
    for kind, base in (("before", BEFORE), ("after", AFTER)):
        ctx = browser.new_context(**PHONE)
        page = ctx.new_page()
        page.goto(base + PATH, wait_until="networkidle")
        page.evaluate("document.fonts.ready")
        for chapter in ("research", "buy"):
            top, bottom = page.evaluate(CUT, chapter)
            lines.append(f"{kind} {chapter} {round(top * 2)} {round(bottom * 2)}")
        ctx.close()
    (SHOTS / "cuts.txt").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print("\n".join(lines))
    for size, options in (("1440", COMPUTER), ("390", PHONE)):
        ctx = browser.new_context(**options)
        page = ctx.new_page()
        page.goto(AFTER + PATH, wait_until="networkidle")
        page.evaluate("document.fonts.ready")
        page.add_style_tag(content="header, [data-site-header] { visibility: hidden !important; }")
        for key, question in (("made", "Where is Turmerific made?"), ("refund", "What if Turmerific isn’t right for me?")):
            button = page.locator("#questions ol > li > h3 button", has_text=question)
            button.scroll_into_view_if_needed()
            if button.get_attribute("aria-expanded") != "true":
                button.click()
            page.wait_for_timeout(1500)
            item = button.locator("xpath=ancestor::li[1]")
            # On a computer the answer sits beside the list: take the whole questions part; on a
            # phone the answer opens in place: take that question with its painting and answer.
            target = page.locator("#questions") if size == "1440" else item
            target.scroll_into_view_if_needed()
            page.wait_for_timeout(800)
            target.screenshot(path=str(OUT / f"{key}-{size}.jpg"), type="jpeg", quality=84)
            print(f"{key}-{size}", flush=True)
        ctx.close()
    browser.close()
