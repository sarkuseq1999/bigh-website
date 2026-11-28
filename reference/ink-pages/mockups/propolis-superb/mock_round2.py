"""Mockups only (November 26, 2026, round two): two ideas an independent reviewer raised that are
Mo's to decide, drawn on the built page by script. Nothing on the site changes.

  opening   the first buy box as built (A: its capsule yellow since Mo's "Yes, yellow" of the
            same day), and with the scientists' credit under the first Add to cart, as under the
            last (C)
  why       "Why green propolis" as built (A), and ending on one sourced study sentence (C): the
            2021 trial in which artepillin C reached the blood (PubMed 33543484; the page's study
            list already tells it)

usage: python -X utf8 reference/ink-pages/mockups/propolis-superb/mock_round2.py <base-url>
Pictures: reference/ink-pages/mockups/propolis-superb/round2/{opening,why}-{a,c}-{1440,390}.jpg
"""

import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
BASE = sys.argv[1] if len(sys.argv) > 1 else "http://localhost:3006"
OUT = HERE / "round2"
OUT.mkdir(parents=True, exist_ok=True)
CREDIT = "Developed under the direction and guidance of Dr. Jiankang Liu and Dr. Iris Wang."
STUDY = "In a 2021 trial of 133 healthy adults, it showed up in the blood of almost everyone who took Brazilian green propolis."

OPENING_C = """(credit) => {
  const refund = [...document.querySelectorAll('[data-chapter="overview"] p')].find((p) => p.textContent.includes('Send it back'));
  const line = refund.cloneNode(false);
  line.textContent = credit;
  line.style.color = 'var(--ink)';
  line.style.marginTop = '8px';
  refund.after(line);
}"""

WHY_C = """(study) => {
  const words = document.querySelector('[data-chapter="why"] [data-words]');
  const lines = [...words.querySelectorAll(':scope > p')].filter((p) => !p.textContent.startsWith('Sources') && p.previousElementSibling && p.previousElementSibling.tagName !== 'H2' || p.textContent.startsWith('That resin'));
  const last = [...words.querySelectorAll(':scope > p')].find((p) => p.textContent.startsWith('That resin') || p.textContent.startsWith('The tips they take'));
  const more = last.cloneNode(false);
  more.textContent = study;
  last.after(more);
  const source = [...words.querySelectorAll('p')].find((p) => p.textContent.trim().startsWith('Sources:'));
  source.textContent = source.textContent.replace(/\\.$/, '') + '; Ding et\\u00a0al.\\u00a02021.';
}"""


def clip_of(page, selector, pad, width, extra=0):
    box = page.locator(selector).first.bounding_box()
    return {"x": max(0, box["x"] - pad), "y": max(0, box["y"] - pad),
            "width": min(width - max(0, box["x"] - pad), box["width"] + 2 * pad), "height": box["height"] + 2 * pad + extra}


with sync_playwright() as p:
    browser = p.chromium.launch()
    for width, height in [(1440, 900), (390, 844)]:
        phone = width < 600
        for part in ("opening", "why"):
            for letter in ("a", "c"):
                ctx = browser.new_context(viewport={"width": width, "height": 1400 if part == "why" else height},
                                          device_scale_factor=2, is_mobile=phone, has_touch=phone,
                                          reduced_motion="reduce")
                page = ctx.new_page()
                page.goto(BASE + "/en/products/green-bee-propolis", wait_until="networkidle")
                page.evaluate("document.fonts.ready")
                page.wait_for_timeout(1500)
                if part == "opening":
                    if letter == "c":
                        page.evaluate(OPENING_C, CREDIT)
                        page.wait_for_timeout(300)
                    target = '[data-chapter="overview"] [class*="purchase"]'
                    page.locator(target).first.scroll_into_view_if_needed()
                    page.wait_for_timeout(400)
                    clip = clip_of(page, target, 22, width)
                else:
                    if letter == "c":
                        page.evaluate(WHY_C, STUDY)
                    target = '[data-chapter="why"] [data-words]'
                    page.locator(target).evaluate("e => window.scrollTo({top: e.getBoundingClientRect().top + window.scrollY - 150, behavior: 'instant'})")
                    page.wait_for_timeout(600)
                    clip = clip_of(page, target, 22, width)
                page.screenshot(path=str(OUT / f"{part}-{letter}-{width}.jpg"), type="jpeg", quality=88, clip=clip)
                print(part, letter, width, {k: round(v) for k, v in clip.items()}, flush=True)
                ctx.close()
    browser.close()
