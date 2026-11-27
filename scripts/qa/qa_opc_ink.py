"""QA for Advanced OPC Formula's ink page (Mo, October 16, 2026; picks and paintings in
reference/ink-pages/opc/README.md). The template is NuriCell's (qa_nuricell_ink.py); this checks
what Advanced OPC brings: "Advanced" small over "OPC" round the bottle with "Formula", the cut
grape's seeds turning to gold leaf, thirteen ingredients, a painting of Dr. Wang's work (no face), the
painted sum 2 × 60 = 120, the real bottle inside the vine scene.

Sections (all, or --only=a,b):
  shell       200 in the ink look, one h1 (Advanced OPC Formula), the real bottle, no canvas, no console
              errors (1440x900, 390x844)
  name        1920 to 360: "Advanced" small over "OPC" and as wide as it, both halves inside the wrap and
              clear of the bottle, on one row from 960px, side by side over the bottle below; vi too
  vineyard    the opening's painting, a vineyard at harvest (Mo picked B, November 16, 2026), 2560 to
              360: drawn and multiplied behind the name, the window's width and up to its top, the
              bottle's foot on its ground with its own grass in front, the name over the hills from
              960px (above the vines where the painting is drawn as wide as the window), the words
              under the last grass, no sideways scroll; without scripts too; Green Bee Propolis keeps
              its own opening
  chapters    overview, why, inside, research, people, daily, buy; each its own painting; "thirteen
              ingredients"; 300 mg; What's inside as a field guide (November 19, 2026): the nine plants
              each on its own plate, and since its launch pass (November 26) no label, index or third
              grape bunch over it, the amounts in the title face, the label's other lines as one card;
              Dr. Wang's words with a work painting captioned Illustration; the painted sum, then the
              label's direction, the day's cost as a plain line (one big figure) and the storage line;
              "Five studies, in plain words." over five studies; the 45 days at the last Add to cart;
              the questions, their eight paintings in colour (where it is made, the refund)
  spread      the Why painting (Mo picked B, November 17, 2026: grapes and a cut grape): the gold
              waits, then spreads from the seeds; plain brown seeds before, gold leaf after, and no
              gold anywhere but the seeds; reduced motion and no script: gold from the first paint;
              no band of light on the seeds (plain gold leaf at rest)
  multiply    every painting multiplies onto the paper with no box (What's inside: its nine plates)
  buy         the real bottle (advanced-opc.png) stands inside the scene, centred; the front layer
              multiplies over its foot and changes nothing beside it; captioned; Add to cart
  size        both bottles exactly NuriCell's size (1440, 1024, 390)
  layout      sizes 1536 to 360: no sideways scroll, painting on its own side of its words from 960px (alternating) and above
              them below, text 15px+
  deep_links  #chapter-<id> lands its heading under the menu bar
  languages   kr, jp, cns, vn: 200, no console errors, the new strings translated
  sum         the shared sum (from qa_nuricell_ink.py, October 27, 2026): set in type (?ink-sum=type,
              ?ink-sum=odd, dev server only) each caption sits under its own numeral; in jp and cns
              no caption breaks inside its capsule word
Pictures: scripts/qa/out/opc-ink/.

usage: python -X utf8 scripts/qa/qa_opc_ink.py [base-url] [--only=shell,name,...]
"""

import io
import re
import sys
from pathlib import Path

from PIL import Image
from playwright.sync_api import sync_playwright

sys.stdout.reconfigure(encoding="utf-8")
import stall_guard  # noqa: E402,F401  (ends a frozen run; see stall_guard.py)
ARGS = [a for a in sys.argv[1:] if not a.startswith("--")]
BASE = ARGS[0] if ARGS else "http://localhost:3052"
ONLY = next((a.split("=", 1)[1].split(",") for a in sys.argv[1:] if a.startswith("--only=")), None)
REPO = Path(__file__).resolve().parents[2]
OUT = REPO / "scripts/qa/out/opc-ink"
OUT.mkdir(parents=True, exist_ok=True)
SLUG = "advanced-opc"
PATH = f"/en/products/{SLUG}"
CHAPTERS = ["overview", "why", "inside", "research", "people", "daily", "buy"]
# What's inside has no chapter painting since November 19, 2026: its nine plants are plates.
PAINTED = ["why", "research", "people", "daily"]
PREFETCH_CSS = re.compile(r"was preloaded using link preload but not used")
# next dev (Turbopack, Next 16.2.6) logs a 404 for one chunk preload on old-template pages; this page
# has none, but the dev server is excused the same way qa_nuricell_ink.py excuses it.
CHUNK_404 = re.compile(r"/_next/static/chunks/.*404")
SIZES = [(1920, 1080), (1536, 864), (1440, 900), (1280, 800), (1024, 768), (960, 800), (900, 900), (768, 1024), (390, 844), (360, 780)]
results = []


def check(name, ok, detail=""):
    results.append((name, bool(ok), detail))
    print(f"{'PASS' if ok else 'FAIL'} {name}" + (f"  ({detail})" if detail else ""), flush=True)


def opened(browser, w, h, path=PATH, reduced=False, js=True):
    ctx = browser.new_context(
        viewport={"width": w, "height": h},
        reduced_motion="reduce" if reduced else "no-preference",
        java_script_enabled=js,
    )
    page = ctx.new_page()
    errors = []
    page.on("console", lambda m: errors.append(m.text) if m.type == "error" and not PREFETCH_CSS.search(m.text) and not CHUNK_404.search(m.text) else None)
    page.on("pageerror", lambda e: errors.append(str(e)))
    response = page.goto(BASE + path, wait_until="networkidle")
    if js:
        page.evaluate("document.documentElement.style.scrollBehavior = 'auto'")
    return ctx, page, response, errors


def development(response):
    """The dev server (next dev) answers every page with no-cache; a built site does not, whether
    `next start` (s-maxage) or Vercel (public, max-age=0, must-revalidate). Only the dev server
    honours the dev-only fixtures."""
    cache = (response.headers.get("cache-control") or "") if response is not None else ""
    return "no-cache" in cache or "no-store" in cache


def bring(page, selector, top=140):
    page.evaluate(
        "([s, t]) => { const e = document.querySelector(s); window.scrollBy(0, e.getBoundingClientRect().top - t); }",
        [selector, top],
    )


def patch(img, x, y, n=10):
    px = [img.getpixel((min(xx, img.width - 1), min(yy, img.height - 1))) for xx in range(x, x + n) for yy in range(y, y + n)]
    return tuple(round(sum(c[i] for c in px) / len(px), 1) for i in range(3))


def shell(browser):
    for w, h in [(1440, 900), (390, 844)]:
        ctx, page, response, errors = opened(browser, w, h)
        tag = f"shell {w}x{h}"
        check(f"{tag}: 200", response is not None and response.status == 200)
        check(f"{tag}: the ink look", page.locator('[data-look="ink"][data-page="products"]').count() == 1)
        check(f"{tag}: the ink page for Advanced OPC", page.locator(f'[data-product-ink="{SLUG}"]').count() == 1)
        check(f"{tag}: one h1", page.locator("h1").count() == 1)
        check(
            f"{tag}: the h1's accessible name is Advanced OPC Formula",
            page.get_by_role("heading", level=1, name="Advanced OPC Formula", exact=True).count() == 1,
        )
        check(f"{tag}: the real bottle in the opening", page.locator(f'[data-chapter="overview"] img[src*="{SLUG}.png"]').count() >= 1)
        check(f"{tag}: no canvas", page.locator("canvas").count() == 0)
        check(f"{tag}: no console errors", not errors, "; ".join(errors[:3]))
        page.wait_for_timeout(2500)
        page.screenshot(path=str(OUT / f"shell-{w}.png"))
        ctx.close()


NAME_BOXES = """() => {
  const h = document.querySelector('h1#product-name');
  const wrap = h.parentElement.getBoundingClientRect();
  const style = getComputedStyle(h.parentElement);
  const inner = [wrap.left + parseFloat(style.paddingLeft), wrap.right - parseFloat(style.paddingRight)];
  const box = (el) => { const r = el.getBoundingClientRect(); return { l: r.left, r: r.right, t: r.top, b: r.bottom }; };
  const first = h.querySelector('[class*=first]'), second = h.querySelector('[class*=second]');
  const lead = h.querySelector('[class*=lead]');
  // The bottle photo itself: since November 16, 2026 the bottle's box also holds the vineyard
  // painting, its side pieces and its front grass (opc-opening.tsx).
  const bottle = h.querySelector('[class*=stand] img[class*=bottle]');
  // The bottle's glass: the photo has a wide transparent margin (its visible part is 51.5% of its
  // width, centred).
  const b = box(bottle), mid = (b.l + b.r) / 2, half = (b.r - b.l) * 0.515 / 2;
  // The first half's own word ("OPC"): the first cell's box less the lead's.
  const range = document.createRange();
  const word = [...first.childNodes].find(n => n.nodeType === 3 && n.textContent.trim());
  let opc = null;
  if (word) { range.selectNodeContents(word); const r = range.getBoundingClientRect(); opc = { l: r.left, r: r.right, t: r.top, b: r.bottom }; }
  return { inner, first: box(first), second: box(second), opc,
           lead: lead ? { ...box(lead), size: parseFloat(getComputedStyle(lead).fontSize), text: lead.textContent.trim() } : null,
           size: parseFloat(getComputedStyle(h).fontSize),
           glass: { l: mid - half, r: mid + half, t: b.t, b: b.b } };
}"""


def name(browser):
    for locale in ["en", "vn"]:
        for w, h in SIZES:
            if locale == "vn" and w not in (1440, 1024, 390):
                continue
            ctx, page, _, _ = opened(browser, w, h, f"/{locale}/products/{SLUG}", reduced=True)
            page.evaluate("document.fonts.ready")
            page.wait_for_timeout(300)
            m = page.evaluate(NAME_BOXES)
            tag = f"name {locale} {w}x{h}"
            lo, hi = m["inner"]
            inside = m["first"]["l"] >= lo - 1 and m["second"]["r"] <= hi + 1 and m["first"]["r"] <= hi + 1 and m["second"]["l"] >= lo - 1
            check(f"{tag}: both halves inside the wrap", inside, f"wrap {lo:.0f}-{hi:.0f}, first {m['first']['l']:.0f}-{m['first']['r']:.0f}, second {m['second']['l']:.0f}-{m['second']['r']:.0f}")
            lead, opc = m["lead"], m["opc"]
            # The lead's box is its line box (line-height 0.86) and OPC's its glyph box, which reaches
            # above the line: the lead is over OPC when its box ends within a third of a size of OPC's top.
            over = lead is not None and opc is not None and lead["b"] <= opc["t"] + 0.34 * m["size"] and (lead["t"] + lead["b"]) < (opc["t"] + opc["b"])
            check(f"{tag}: Advanced over OPC, small", lead is not None and lead["text"] == "Advanced" and lead["size"] < 0.6 * m["size"] and over,
                  f"lead {lead['size']:.0f}px of {m['size']:.0f}px, lead bottom {lead['b']:.0f} vs OPC top {opc['t'] if opc else -1:.0f}" if lead else "no lead")
            if lead and opc:
                lw, ow = lead["r"] - lead["l"], opc["r"] - opc["l"]
                check(f"{tag}: Advanced as wide as OPC", abs(lw - ow) <= max(4, 0.06 * ow) and abs(lead["l"] - opc["l"]) <= 2, f"{lw:.0f} vs {ow:.0f}, left {lead['l']:.0f} vs {opc['l']:.0f}")
            if w >= 960:
                row = abs((m["first"]["t"] + m["first"]["b"]) / 2 - (m["second"]["t"] + m["second"]["b"]) / 2) < 0.35 * m["size"]
                clear = m["first"]["r"] <= m["glass"]["l"] + 1 and m["second"]["l"] >= m["glass"]["r"] - 1
                check(f"{tag}: one row, clear of the bottle's glass", row and clear,
                      f"first ends {m['first']['r']:.0f}, glass {m['glass']['l']:.0f}-{m['glass']['r']:.0f}, second starts {m['second']['l']:.0f}")
            else:
                beside = m["second"]["l"] >= m["first"]["r"] + 2 and m["glass"]["t"] >= max(m["first"]["b"], m["second"]["b"]) - 30
                check(f"{tag}: Advanced-OPC beside Formula over the bottle", beside,
                      f"first {m['first']['l']:.0f}-{m['first']['r']:.0f}, second {m['second']['l']:.0f}-{m['second']['r']:.0f}, bottle top {m['glass']['t']:.0f}")
            if locale == "en" and w in (1440, 1024, 390):
                page.screenshot(path=str(OUT / f"name-{w}.png"))
            ctx.close()


GONE = ['Why antioxidants matter', 'What’s inside', 'The people behind the formula']

EXPECT = [
    "A balance worth keeping.",
    "Making energy also makes a few free radicals",
    "Inside every capsule, 13 ingredients.",
    "Grape seed extract",
    "Selenium",
    "Amounts per serving of 2 capsules, as printed on the Advanced OPC Formula label.",
    "Each line describes the ingredient in general.",
    "green tea 45% and black tea 20% polyphenols",
    "Also on the label",
    "Rice flour, magnesium stearate and silica",
    "Vegetarian: hydroxypropyl methylcellulose (HPMC)",
    "Vegan, non-GMO and gluten free",
    "Natural pigments called anthocyanins give it its deep color.",
    "A fat-soluble antioxidant, in its natural form.",
    "the most common one in American diets",
    "Five studies, in plain words.",
    "These studies are about antioxidants and this formula",
    "Systematic review",
    "Nine trials, pooled: grape seed extract lowered systolic blood pressure, the top number, by about 1.5 points",
    "130 adults with raised heart risk took 200 mg of pine bark extract a day, eight times the pine bark in this formula",
    "1,641 people with 10 long-term conditions",
    "Nat Rev Mol Cell Biol",
    "Dr. Iris Wang",
    "Formulation guidance",
    "chief scientific advisor, she studied oxidative damage in animals in the 1990s",
    "Vitamins & selenium",
    "Antioxidants: how they work in the body",
    "Small effects, in short trials at their own doses, not this formula’s 25 mg.",
    "1 to 2 a day",
    "Advanced OPC Formula was formulated under her guidance.",
    "60 days at 2 capsules a day, or 120 days at 1.",
    "hydroxypropyl methylcellulose (HPMC), made from plant cellulose. The other ingredients",
    "Each study says what kind of study it was.",
    "Keep out of reach of children.",
    "One bottle, two months.",
    "Take 1 to 2 capsules once a day, with or after a meal, or as your healthcare professional advises.",
    "$1.08 a day, at $65 a bottle.",
    "Store in a cool, dry place.",
    "Take 1 to 2 capsules once a day, with or after a meal.",
    "45 days to decide. Not right for you? Send it back for a refund.",
    "Formulated under the guidance of Dr. Iris Wang.",
    "What does OPC mean?",
    "Where is Advanced OPC Formula made?",
    "In California, by a GMP-certified manufacturer.",
    "What if Advanced OPC Formula isn’t right for me?",
    "You have 45 days to decide. If it isn’t right for you, send it back for a full refund",
    "These statements have not been evaluated by the Food and Drug Administration.",
]
# Off the page since its launch pass (November 26, 2026): the typewriter label over What's inside
# (the product's name), its "In this chapter" index, the green tea line without its percent sign,
# the research list's "Cochrane review · Cochrane"; then the copy edit's slips (a count under 10 in
# words, an answer about animal studies on a page that shows none, jargon).
GONE_LAUNCH = [
    "How do I take Advanced OPC Formula?",
    "how they really work",
    "Vitamins & minerals",
    "In this chapter",
    "Vitis vinifera\n",
    "green tea 45 and",
    "Cochrane review · Cochrane",
    "ten long-term",
    "in people or in animals",
    "A null result",
    "or longer if you take 1",
]


def chapters(browser):
    ctx, page, _, _ = opened(browser, 1440, 900, reduced=True)
    found = page.evaluate("() => [...document.querySelectorAll('[data-chapter]')].map(c => c.dataset.chapter)")
    check("chapters: in order, with people", found == CHAPTERS, ", ".join(found))
    srcs = page.evaluate(
        """(ids) => ids.map(id => { const i = document.querySelector(`[data-chapter="${id}"] figure[data-picture] img`);
             return i ? decodeURIComponent(i.currentSrc || i.src) : null; })""",
        PAINTED + ["buy"],
    )
    check("chapters: each its own painting", all(srcs) and len(set(srcs)) == len(srcs), "; ".join(s or "none" for s in srcs))
    check("chapters: Advanced OPC's own paintings", all(f"{SLUG}/ink/" in s for s in srcs if s), "")
    rows = page.locator('[data-chapter="inside"] tbody tr').count()
    check("chapters: thirteen ingredient rows", rows == 13, f"{rows}")
    check("chapters: 300 mg", page.locator('[data-chapter="inside"]').get_by_text("300").count() >= 1)
    # What's inside as a field guide (November 19, 2026): the nine plant sources (Mo picked B,
    # November 17) each on its own plate.
    plates = page.evaluate("""() => [...document.querySelectorAll('[data-chapter="inside"] ol li img')]
        .map((i) => decodeURIComponent(i.currentSrc || i.src).split('url=').pop().split('&')[0])""")
    check("chapters: What's inside paints the nine plants, each on its own plate",
          len(plates) == 9 and len(set(plates)) == 9 and all("/field-v1/" in s for s in plates), ", ".join(plates))
    # Its launch pass (November 26, 2026): no label over its heading (Mo, November 16), no index,
    # no third bunch of grapes beside the heading; the amounts and numerals in the title face; the
    # label's other lines as one card.
    field = page.evaluate("""() => { const c = document.querySelector('[data-chapter="inside"]');
        const h = c.querySelector('h2'); const before = [];
        for (let e = h.previousElementSibling; e; e = e.previousElementSibling) before.push(e.textContent.trim());
        const fonts = [...c.querySelectorAll('*')].map((e) => getComputedStyle(e).fontFamily);
        const ink = getComputedStyle(h).color;
        const amounts = [...c.querySelectorAll('[class*=amount]')].map((e) => getComputedStyle(e).color);
        const weights = [...new Set([...c.querySelectorAll('*')].filter((e) => e.childNodes.length && [...e.childNodes].some((n) => n.nodeType === 3 && n.textContent.trim()))
          .map((e) => getComputedStyle(e).fontWeight))];
        const coloured = [...c.querySelectorAll('h2 *, h3, h3 *, h4, p, dt, dd, summary, summary *, th, td')]
          .filter((e) => e.offsetParent && !e.closest('[class*=gold]') && ![ink, getComputedStyle(c.querySelector('p[class*=intro]')).color].includes(getComputedStyle(e).color))
          .map((e) => e.textContent.trim().slice(0, 20));
        const toggle = c.querySelector('summary [class*=toggle]');
        const card = c.querySelector('[data-label-card]');
        return { before, nav: c.querySelectorAll('nav').length, grapes: c.querySelectorAll('img[src*="grape-study"]').length,
                 courier: fonts.filter((f) => /courier|monospace|georgia/i.test(f)).length,
                 amounts: amounts.length, inInk: amounts.filter((col) => col === ink).length, weights, coloured,
                 toggle: toggle ? getComputedStyle(toggle).borderRadius : null,
                 edges: card ? [card.getBoundingClientRect().left, h.getBoundingClientRect().left] : null,
                 terms: card ? [...card.querySelectorAll('dt')].map((e) => e.textContent.trim()) : null,
                 made: card ? card.querySelector('dt:last-of-type + dd')?.textContent.trim() : null }; }""")
    check("chapters: What's inside starts with its heading (no label over it)", not field["before"], "; ".join(field["before"]))
    check("chapters: What's inside has no index and no third grape bunch", field["nav"] == 0 and field["grapes"] == 0, f"nav {field['nav']}, grapes {field['grapes']}")
    check("chapters: What's inside uses no typewriter or Georgia type", field["courier"] == 0, f"{field['courier']}")
    # The site's type (DESIGN.md: Switzer at 400, 450 and 500; the Ink Interface Rule): after an
    # independent review, November 26, 2026 (weight 740 headings, ochre amounts and toggle before).
    check("chapters: What's inside's type at weights 400 to 500", set(field["weights"]) <= {"400", "450", "500"}, ", ".join(field["weights"]))
    check("chapters: the amounts in ink", field["amounts"] == 13 and field["inInk"] == 13, f"{field['inInk']} of {field['amounts']}")
    check("chapters: no colour in What's inside's type but the heading's gold", not field["coloured"], "; ".join(field["coloured"][:4]))
    check("chapters: the full list opens with the round toggle", field["toggle"] == "50%", f"{field['toggle']}")
    # The built site honours the shared card's justify-self: center (November 26, 2026): the card
    # must start at the chapter's left edge, under the heading.
    check("chapters: the label card at the chapter's left edge", field["edges"] and abs(field["edges"][0] - field["edges"][1]) <= 2, f"{field['edges']}")
    check("chapters: the label card's four lines",field["terms"] == ["Other ingredients", "Capsule", "Dietary", "Made in"] and field["made"] == "U.S.A.", f"{field['terms']} {field['made']}")
    heading = page.locator("#chapter-research-title").inner_text().strip()
    count = page.locator("[data-study]").count()
    words = {"Five": 5, "Six": 6, "Seven": 7, "Four": 4}
    check("chapters: the research heading counts its studies", heading == "Five studies, in plain words." and words.get(heading.split()[0]) == count, f"{heading} / {count}")
    # How to take it: one big figure (the painted sum); the day's cost a plain line, from the price.
    daily = page.evaluate("""() => { const c = document.querySelector('[data-chapter="daily"]'); const d = c.querySelector('[data-day-cost]');
        return { tag: d && d.tagName, text: d && d.textContent.trim(), figures: c.querySelectorAll('[class*=figureNumber]').length }; }""")
    check("chapters: the day's cost is a plain line under the sum", daily["tag"] == "P" and daily["figures"] == 0 and daily["text"] == f"${65 / 60:.2f} a day, at $65 a bottle.", f"{daily}")
    promise = page.locator('[data-chapter="buy"] [data-buy-promise]')
    check("chapters: the 45 days at the last Add to cart", promise.count() == 1 and "45 days" in promise.inner_text(), "")
    people = page.locator('[data-chapter="people"]')
    check("chapters: Dr. Wang's painting is of her work, captioned Illustration",
          people.locator("figure[data-picture] figcaption").inner_text().strip() == "Illustration"
          and "mortar" in people.locator("figure[data-picture] img").get_attribute("alt"),
          people.locator("figure[data-picture] figcaption").inner_text().strip())
    check("chapters: no photograph of Dr. Wang", people.locator("img[src*='.jpg'], img[src*='.jpeg'], img[src*='photo']").count() == 0)
    s = page.locator("[data-sum]")
    check("chapters: the painted sum", s.count() == 1 and s.get_attribute("data-sum-kind") == "painted", s.get_attribute("data-sum-kind") if s.count() else "none")
    labels = page.evaluate("() => [...document.querySelectorAll('[data-sum-label]')].map(e => e.textContent.trim())")
    check("chapters: a caption under each number", labels == ["capsules a day", "days", "capsules in each bottle"], ", ".join(labels))
    check("chapters: the sum reads 2 for 60 days, 120", "2 capsules a day for 60 days: 120 capsules" in page.locator("[data-sum-text]").inner_text())
    page.evaluate("""() => { document.querySelector('[data-chapter="research"] button[aria-expanded="false"]')?.click();
                         document.querySelectorAll('main details').forEach(d => { d.open = true; }); }""")
    page.wait_for_timeout(300)
    # The questions show one answer at a time: each is one click away, so pick each and read it.
    text = page.evaluate(
        """async () => { const answers = [];
             for (const b of document.querySelectorAll('#questions ol > li > h3 button')) {
               if (b.getAttribute('aria-expanded') !== 'true') b.click();
               await new Promise((r) => setTimeout(r, 60));
               answers.push(b.closest('li').querySelector('[role=region]').innerText); }
             return (document.body.innerText + ' ' + answers.join(' ')).replace(/\\s+/g, ' '); }"""
    )
    missing = [e for e in EXPECT if e not in text]
    check("chapters: the page's words", not missing, "; ".join(missing))
    # The question paintings are in colour (v2, Mo picked A, November 17, 2026; the capsule one two
    # closed capsules on a leaf, no powder); two more since the launch pass (November 26): where it
    # is made and the refund.
    qs = page.evaluate("""() => [...document.querySelectorAll('#questions img')].map((i) => decodeURIComponent(i.currentSrc || i.src).split('/').pop().split('&')[0])""")
    old_q = [q for q in qs if not q.endswith("-v2.webp")]
    # Seven since the review (the dose question repeated the daily chapter word for word).
    check("chapters: the seven question paintings in colour", len(set(qs)) == 7 and not old_q and {"q-made-v2.webp", "q-refund-v2.webp"} <= set(qs) and "q-take-v2.webp" not in qs, ", ".join(sorted(set(qs))))
    # No small label over a chapter's heading (Mo, November 16, 2026; NuriCell's since October 26):
    # each chapter starts with its heading; the buy chapter's line is the product's tagline.
    labels = page.evaluate("""() => [...document.querySelectorAll('[data-chapter]:not([data-chapter="overview"]):not([data-chapter="buy"]) [data-words] > p[class*="label"]')].map((p) => p.textContent.trim())""")
    check("chapters: no small label over the chapters' headings", not labels, "; ".join(labels))
    gone = [g for g in GONE if g in text]
    check("chapters: the old labels are gone", not gone, "; ".join(gone))
    gone = [g for g in GONE_LAUNCH if g in text]
    check("chapters: the launch pass's leftovers are gone", not gone, "; ".join(gone))
    studies = page.locator("[data-study]").count()
    check("chapters: all five studies", studies == 5, f"{studies}")
    alts = page.evaluate("() => [...document.querySelectorAll('main figure img[alt]')].map(i => i.alt).filter(Boolean)")
    check("chapters: every painting described", len(alts) >= 6, "; ".join(a[:30] for a in alts))
    capsules = page.locator('[data-chapter="overview"] img[src*="capsules-"]').count()
    check("chapters: the two capsules on the One bottle card", capsules == 1, f"{capsules}")
    ctx.close()


SPREAD = """() => { const f = document.querySelector('[data-chapter="why"] figure[data-spread]');
  const lit = f && f.querySelector('img[data-lit]'); const gold = f && f.querySelector('[class*=litGold]');
  return f ? { light: f.dataset.light, spread: getComputedStyle(lit).getPropertyValue('--spread').trim(),
               bloom: f.querySelector('img:not([data-lit])').dataset.bloom,
               mask: getComputedStyle(lit).maskImage || getComputedStyle(lit).webkitMaskImage,
               glint: gold ? Number(getComputedStyle(gold).opacity) : null } : null; }"""


def gold_of(img):
    """The share of a picture that is gold leaf: warm, strongly saturated and bright. The violet
    grapes, the olive leaf, the pale flesh, the stem and the plain brown seeds are not (measured on
    the shipped pictures over the paper: 0.06% before the moment, 1.1% after)."""
    a = img.convert("RGB")
    px = a.getdata()
    gold = 0
    for r, g, b in px:
        hi, lo = max(r, g, b), min(r, g, b)
        if hi <= 170 or not (r >= g > b) or (hi - lo) / hi <= 0.5:
            continue
        hue = 60 * (g - b) / (hi - lo)
        if 22 < hue < 60:
            gold += 1
    return gold / len(px)


def gold_share(page):
    return gold_of(Image.open(io.BytesIO(page.locator('[data-chapter="why"] figure').screenshot())))


def spread(browser):
    ctx, page, _, _ = opened(browser, 1440, 900)
    first = page.evaluate(SPREAD)
    check("spread: the Why figure spreads its gold (not the lantern)", first is not None and page.locator("[data-lantern]").count() == 0)
    if first is None:
        ctx.close()
        return
    check("spread: off before the chapter is seen", first["light"] == "off" and first["spread"] == "-14%", str(first))
    check("spread: radial from the seeds", "radial-gradient" in (first["mask"] or ""), (first["mask"] or "")[:80])
    bring(page, '[data-chapter="why"] figure', 120)
    # Before the light: the bloom has started, the seeds still plain (the light waits 1.8 s).
    page.wait_for_timeout(900)
    before = gold_share(page)
    seen = []
    for _ in range(14):
        page.wait_for_timeout(500)
        seen.append(page.evaluate(SPREAD))
    mids = [s["spread"] for s in seen if s["light"] == "on"]
    partial = [m for m in mids if m not in ("-14%", "115%")]
    check("spread: comes on once seen", seen[-1]["light"] == "on", str(seen[-1]))
    check("spread: passes through partly filled", len(partial) >= 2, ", ".join(mids[:8]))
    check("spread: ends filled", seen[-1]["spread"] == "115%", seen[-1]["spread"])
    after = gold_share(page)
    check("spread: the seeds turn to gold leaf", before < 0.003 and after > 0.006, f"gold {before:.4f} before, {after:.4f} after")
    page.wait_for_timeout(3000)
    glint = page.evaluate(SPREAD)["glint"]
    # No band of light on the seeds (November 17): it rested on them while their words were read.
    check("spread: no band of light over the seeds (plain gold leaf at rest)", glint is None, str(glint))
    page.screenshot(path=str(OUT / "spread-1440.png"))
    ctx.close()
    for label, kwargs in [("reduced motion", {"reduced": True}), ("no script", {"js": False})]:
        ctx, page, _, _ = opened(browser, 1440, 900, **kwargs)
        page.locator('[data-chapter="why"] figure').scroll_into_view_if_needed()
        page.wait_for_timeout(300)
        state = page.evaluate(SPREAD) if kwargs.get("js", True) else None
        if state is not None:
            check(f"spread {label}: filled from the first paint", state["spread"] == "115%", str(state))
        else:
            shot = OUT / "spread-nojs.png"
            page.locator('[data-chapter="why"] figure').screenshot(path=str(shot))
            gold = gold_of(Image.open(shot))
            check(f"spread {label}: the gold shows", gold > 0.006, f"{gold:.4f} of pixels gold")
        ctx.close()


def multiply(browser):
    ctx, page, _, _ = opened(browser, 1440, 900, reduced=True)
    for chapter in PAINTED + ["buy"]:
        sel = f'[data-chapter="{chapter}"] figure[data-picture]'
        bring(page, sel, 160)
        page.wait_for_timeout(300)
        box = page.locator(sel).bounding_box()
        shot = OUT / f"multiply-{chapter}.png"
        page.screenshot(path=str(shot))
        img = Image.open(shot).convert("RGB")
        x, y = int(box["x"]), int(box["y"])
        inside, outside = patch(img, x + 2, y + 2), patch(img, max(0, x - 14), y + 2)
        diff = max(abs(a - b) for a, b in zip(inside, outside))
        check(f"multiply {chapter}: no box at its corner", diff <= 6, f"{inside} vs {outside}")
    blends = page.evaluate("""() => [...document.querySelectorAll('[data-chapter="inside"] ol li img')].map((i) => getComputedStyle(i).mixBlendMode)""")
    check("multiply inside: the nine plates multiply onto the paper", len(blends) == 9 and set(blends) == {"multiply"}, ", ".join(blends))
    ctx.close()


BUY = """() => { const f = document.querySelector('[data-chapter="buy"] figure[data-scene]');
  if (!f) return null;
  const stage = f.querySelector('[class*=sceneStage]'), fr = stage.getBoundingClientRect();
  const bottle = f.querySelector('img[class*=buyBottle]'), b = bottle.getBoundingClientRect();
  const front = f.querySelector('[data-scene-front]');
  return { src: decodeURIComponent(bottle.currentSrc || bottle.src), alt: bottle.alt,
           figure: [fr.left, fr.right, fr.top, fr.bottom], bottle: [b.left, b.right, b.top, b.bottom],
           front: front ? { blend: getComputedStyle(front).mixBlendMode, after: !!(bottle.compareDocumentPosition(front) & Node.DOCUMENT_POSITION_FOLLOWING),
                            hidden: front.getAttribute('aria-hidden') === 'true' && front.alt === '' } : null,
           caption: f.querySelector('figcaption')?.textContent.trim(),
           button: !!document.querySelector('[data-chapter="buy"] button') }; }"""


def front_only_on_bottle(page, m, tag):
    """The front layer changes the picture only over the bottle (it is cut to the bottle's shape):
    the stage drawn with and without it, every changed pixel inside the bottle's box."""
    fl, fr, ft, fb = m["figure"]
    clip = {"x": fl, "y": ft, "width": fr - fl, "height": fb - ft}
    with_front = Image.open(io.BytesIO(page.screenshot(clip=clip))).convert("RGB")
    page.evaluate("() => { document.querySelector('[data-scene-front]').style.visibility = 'hidden'; }")
    page.wait_for_timeout(200)
    without = Image.open(io.BytesIO(page.screenshot(clip=clip))).convert("RGB")
    page.evaluate("() => { document.querySelector('[data-scene-front]').style.visibility = ''; }")
    bl, br, bt, bb = m["bottle"]
    a, b = with_front.load(), without.load()
    outside = inside = 0
    for y in range(with_front.height):
        for x in range(with_front.width):
            if max(abs(c1 - c2) for c1, c2 in zip(a[x, y], b[x, y])) > 10:
                px, py = fl + x, ft + y
                if bl - 3 <= px <= br + 3 and bt - 3 <= py <= bb + 3:
                    inside += 1
                else:
                    outside += 1
    check(f"{tag}: the front layer touches only the bottle", outside == 0 and inside > 0, f"{inside} px on the bottle, {outside} beside it")


def buy(browser):
    for w, h in [(1440, 900), (1024, 768), (390, 844)]:
        ctx, page, _, _ = opened(browser, w, h, reduced=True)
        bring(page, '[data-chapter="buy"]', 100)
        page.wait_for_timeout(300)
        m = page.evaluate(BUY)
        tag = f"buy {w}x{h}"
        check(f"{tag}: a painted scene", m is not None)
        if m is None:
            ctx.close()
            continue
        check(f"{tag}: the real bottle photo", f"{SLUG}.png" in m["src"], m["src"][:90])
        check(f"{tag}: the bottle named", "Advanced OPC Formula" in m["alt"], m["alt"])
        fl, fr, ft, fb = m["figure"]
        bl, br, bt, bb = m["bottle"]
        centre = ((bl + br) / 2 - (fl + fr) / 2) / (fr - fl)
        check(f"{tag}: the bottle centred in the scene", abs(centre) < 0.02, f"{centre:+.3f}")
        check(f"{tag}: the bottle inside the scene", bt >= ft - 1 and bb <= fb + 1, f"bottle {bt:.0f}-{bb:.0f}, figure {ft:.0f}-{fb:.0f}")
        front = m["front"]
        check(f"{tag}: the front layer multiplies, over the bottle, unannounced", front is not None and front["blend"] == "multiply" and front["after"] and front["hidden"],
              str(front))
        front_only_on_bottle(page, m, tag)
        check(f"{tag}: captioned Illustration", m["caption"] == "Illustration", str(m["caption"]))
        check(f"{tag}: Add to cart", m["button"])
        page.locator('[data-chapter="buy"]').screenshot(path=str(OUT / f"buy-{w}.png"))
        ctx.close()


SIZE = """() => { const w = (s) => Math.round(document.querySelector(s)?.getBoundingClientRect().width ?? -1);
  return [w('[data-chapter=overview] img[class*=bottle]'), w('[data-chapter=buy] img[class*=buyBottle]')]; }"""


def bottle_size(browser):
    """Both bottles exactly NuriCell's size (Mo: as big as NuriCell's), at a laptop, a tablet and a phone."""
    for w, h in [(1440, 900), (1024, 768), (390, 844)]:
        sizes = {}
        for slug in ["nuricell", SLUG]:
            ctx, page, _, _ = opened(browser, w, h, f"/en/products/{slug}", reduced=True)
            sizes[slug] = page.evaluate(SIZE)
            ctx.close()
        a, b = sizes["nuricell"], sizes[SLUG]
        check(f"size {w}x{h}: the opening bottle as big as NuriCell's", abs(a[0] - b[0]) <= 2, f"{b[0]} vs {a[0]}")
        check(f"size {w}x{h}: the Buy bottle as big as NuriCell's", abs(a[1] - b[1]) <= 2, f"{b[1]} vs {a[1]}")


# From 960px the chapters alternate sides (November 18, 2026; AGENTS.md "Even rhythm"): these
# have their painting right of their words, the others left.
RIGHT_SIDE = ['inside', 'people', 'buy']


def layout(browser):
    for w, h in SIZES[1:]:
        ctx, page, _, _ = opened(browser, w, h, reduced=True)
        tag = f"layout {w}x{h}"
        wide = page.evaluate("() => document.documentElement.scrollWidth - window.innerWidth")
        check(f"{tag}: no sideways scroll", wide <= 0, f"{wide}px")
        bad = page.evaluate(
            """([two, right]) => [...document.querySelectorAll('[data-chapter]:not([data-chapter="overview"])')].map(c => {
                 const figure = c.querySelector('figure[data-picture]');
                 if (!figure) return c.dataset.chapter === 'inside' ? null : c.dataset.chapter;
                 const f = figure.getBoundingClientRect();
                 const t = c.querySelector('[data-words]').getBoundingClientRect();
                 const ok = !two ? f.bottom <= t.top + 1
                   : right.includes(c.dataset.chapter) ? t.right <= f.left + 1 : f.right <= t.left + 1;
                 return ok ? null : c.dataset.chapter; }).filter(Boolean)""",
            [w >= 960, RIGHT_SIDE],
        )
        check(f"{tag}: each painting {'on its own side of' if w >= 960 else 'above'} its words", not bad, ", ".join(bad))
        small = page.evaluate(
            """() => [...document.querySelectorAll('main p, main li, main dd, main dt, main td, main th, main figcaption')]
                 .filter(e => e.offsetParent && e.textContent.trim() && parseFloat(getComputedStyle(e).fontSize) < 15)
                 .map(e => e.textContent.trim().slice(0, 30))"""
        )
        check(f"{tag}: text 15px or larger", not small, "; ".join(small[:3]))
        ctx.close()


def deep_links(browser):
    for w, h in [(1440, 900), (390, 844)]:
        for chapter in CHAPTERS[1:]:
            ctx, page, _, _ = opened(browser, w, h, f"{PATH}#chapter-{chapter}", reduced=True)
            page.wait_for_timeout(400)
            top = page.evaluate(f"() => document.getElementById('chapter-{chapter}-title').getBoundingClientRect().top")
            bar = page.evaluate("() => document.querySelector('header').getBoundingClientRect().bottom")
            check(f"deep link {w} #{chapter}: heading under the bar, in the window", bar <= top <= h - 80, f"top {top:.0f}, bar {bar:.0f}")
            ctx.close()


# The Inside heading is English in every language today, as NuriCell's "four" is (the product data
# strings are not yet translated site-wide); the six painting descriptions are
# (reference/ink-pages/opc/translations-opc.cjs, drafts m700-m705).
HEADING = "Inside every capsule, 13 ingredients."


def languages(browser):
    for locale in ["kr", "jp", "cns", "vn"]:
        ctx, page, response, errors = opened(browser, 1440, 900, f"/{locale}/products/{SLUG}", reduced=True)
        tag = f"languages {locale}"
        check(f"{tag}: 200", response is not None and response.status == 200)
        check(f"{tag}: no console errors", not errors, "; ".join(errors[:2]))
        # Its two halves are blocks since November 19, 2026 (a line break, not a space, between them).
        heading = " ".join(page.locator("#chapter-inside-title").inner_text().split())
        check(f"{tag}: the thirteen-ingredient heading as NuriCell's (English for now)", heading == HEADING, heading)
        english = page.evaluate("() => [...document.querySelectorAll('main figure img[alt]')].map(i => i.alt).filter(a => /painted in/.test(a))")
        check(f"{tag}: the paintings described in {locale}", not english, "; ".join(english[:2]))
        # The launch pass's heading and label card (November 26, 2026) in the page's language.
        research = page.locator("#chapter-research-title").inner_text().strip()
        card = page.locator('[data-chapter="inside"] [data-label-card] dd').all_inner_texts()
        check(f"{tag}: the research heading and the label card translated",
              research != "Five studies, in plain words." and len(card) == 4 and "U.S.A." not in card and "Rice flour, magnesium stearate and silica" not in card,
              f"{research} / {card}")
        ctx.close()


SUM_CAPTIONS = ["capsules a day", "days", "capsules in each bottle"]

# The shared sum (daily.tsx) moved here from qa_nuricell_ink.py on October 27, 2026, when
# NuriCell's chapter became the redwood round: Advanced OPC still shows a painted sum.
# Each caption's centre against its numeral's box, the caption below it, and nothing outside the sum.
SUM_TYPE_GEOMETRY = """() => {
  const figure = document.querySelector('[data-sum]').getBoundingClientRect();
  return [...document.querySelectorAll('[data-sum] [data-sum-type] > span')]
    .filter((cell) => cell.querySelector('[data-sum-numeral]')).map((cell) => {
      const n = cell.querySelector('[data-sum-numeral]').getBoundingClientRect();
      const c = cell.querySelector('[data-sum-label]').getBoundingClientRect();
      return { offset: c.left + c.width / 2 - (n.left + n.width / 2), half: n.width / 2, below: c.top - n.bottom,
               inside: c.left >= figure.left - 1 && c.right <= figure.right + 1 && n.left >= figure.left - 1 && n.right <= figure.right + 1,
               text: cell.querySelector('[data-sum-numeral]').textContent };
    });
}"""


def sum_type(browser):
    """The sum set in type (the dev-only ?ink-sum=type and ?ink-sum=odd fixtures; a painting whose
    numbers are not the serving's gets this): a caption directly under its own numeral, the x and =
    only when the numbers make that sum."""
    for fixture, numerals, operators in [("type", ["2", "60", "120"], True), ("odd", ["2", "60", "121"], False)]:
        for w, h in [(1440, 900), (390, 844)]:
            tag = f"sum type ({fixture}) {w}"
            ctx, page, response, errors = opened(browser, w, h, f"{PATH}?ink-sum={fixture}", reduced=True)
            if not development(response):
                # The fixtures are development only (daily.tsx): a built site (next start or the
                # demo) shows the product as given, the painted sum, for each of them.
                kind = page.locator("[data-sum]").get_attribute("data-sum-kind")
                check(f"sum type ({fixture}): a built site ignores ?ink-sum={fixture} (the painted sum)", kind == "painted", str(kind))
                print(f"NOTE sum type ({fixture}) skipped: a built site ignores ?ink-sum (run it against the dev server)")
                ctx.close()
                break
            try:
                page.wait_for_selector('[data-sum-kind="type"]', timeout=15000)
            except Exception:
                pass
            kind = page.locator("[data-sum]").get_attribute("data-sum-kind")
            check(f"{tag}: the type branch shows, no painting", kind == "type" and page.locator("[data-sum] img").count() == 0, str(kind))
            check(f"{tag}: no centres claimed", page.locator("[data-sum]").get_attribute("data-centres") is None)
            bring(page, "[data-sum]", 200)
            page.wait_for_timeout(300)
            cells = page.evaluate(SUM_TYPE_GEOMETRY)
            check(f"{tag}: three numerals {numerals}", [c["text"] for c in cells] == numerals, str([c["text"] for c in cells]))
            shown = page.locator("[data-sum] [data-sum-type]").inner_text()
            check(
                f"{tag}: the × and = {'shown' if operators else 'left out'}",
                ("×" in shown and "=" in shown) if operators else ("×" not in shown and "=" not in shown),
                repr(shown),
            )
            captions = page.locator("[data-sum] [data-sum-label]")
            check(f"{tag}: the visible captions are the three words", captions.all_inner_texts() == SUM_CAPTIONS and all(c.is_visible() for c in captions.all()), str(captions.all_inner_texts()))
            within = all(abs(c["offset"]) <= c["half"] for c in cells)
            check(f"{tag}: each caption's centre within its numeral", len(cells) == 3 and within, ", ".join(f"{c['offset']:.1f}/{c['half']:.1f}" for c in cells))
            check(f"{tag}: each caption under its numeral, all inside the figure", len(cells) == 3 and all(c["below"] >= -1 and c["inside"] for c in cells), str([(round(c["below"]), c["inside"]) for c in cells]))
            check(f"{tag}: no console errors", not errors, "; ".join(errors[:3]))
            page.screenshot(path=str(OUT / f"sum-type-{fixture}-{w}.png"))
            ctx.close()


# Each sum caption's lines: whole, and the word capsule (カプセル / 胶囊) alone, as the lines of its
# glyph rects (a word split across two lines has rects at two heights); inside the sum's figure.
SUM_CAPTION_LINES = """() => {
  const figure = document.querySelector('[data-sum]').getBoundingClientRect();
  const lines = (node, a, b) => {
    const r = document.createRange(); r.setStart(node, a); r.setEnd(node, b);
    const tops = [...r.getClientRects()].filter((x) => x.width > 0).map((x) => x.top).sort((p, q) => p - q);
    return tops.reduce((n, t, i) => (i === 0 || t - tops[i - 1] > 4 ? n + 1 : n), 0);
  };
  return [...document.querySelectorAll('[data-sum] [data-sum-label]')].map((el) => {
    const node = el.firstChild;
    const text = node.data;
    const word = ['カプセル', '胶囊'].find((w) => text.includes(w)) ?? null;
    const box = el.getBoundingClientRect();
    return { text, word, lines: lines(node, 0, text.length),
             wordLines: word ? lines(node, text.indexOf(word), text.indexOf(word) + word.length) : 0,
             inside: box.left >= figure.left - 1 && box.right <= figure.right + 1,
             wide: document.documentElement.scrollWidth > window.innerWidth };
  });
}"""


def sum_captions_whole(browser, locale, w, h):
    """jp and cns break anywhere between characters, which split カプセル and 胶囊 across two lines
    (1日のカ / プセル数): the captions keep their words whole and stay inside the figure."""
    ctx, page, _, _ = opened(browser, w, h, f"/{locale}/products/{SLUG}", reduced=True)
    bring(page, "[data-sum]", 200)
    page.wait_for_timeout(300)
    caps = page.evaluate(SUM_CAPTION_LINES)
    tag = f"languages {locale} {w}"
    having = [c for c in caps if c["word"]]
    check(f"{tag}: three sum captions", len(caps) == 3, str([c["text"] for c in caps]))
    check(
        f"{tag}: no caption breaks inside its capsule word",
        len(having) == 2 and all(c["wordLines"] == 1 for c in having),
        str([(c["text"], c["wordLines"]) for c in caps]),
    )
    check(f"{tag}: the captions stay inside the sum, no sideways scroll", all(c["inside"] and not c["wide"] for c in caps), str([(c["text"], c["inside"], c["wide"]) for c in caps]))
    ctx.close()


def sum_section(browser):
    sum_type(browser)
    for locale in ["jp", "cns"]:
        for w, h in [(1440, 900), (390, 844)]:
            sum_captions_whole(browser, locale, w, h)


VINEYARD = """() => {
  const sec = document.querySelector('[data-chapter="overview"]');
  const v = sec.querySelector('[data-opening-painting]');
  if (!v) return null;
  const css = getComputedStyle(sec);
  const num = (n) => parseFloat(css.getPropertyValue(n));
  const box = (el) => { const r = el.getBoundingClientRect(); return { l: r.left, r: r.right, t: r.top, b: r.bottom }; };
  const img = v.querySelector('picture img');
  const bottle = sec.querySelector('h1 img[class*=bottle]'), b = box(bottle), bh = b.b - b.t;
  const front = sec.querySelector('img[class*=paintingFront]');
  const second = sec.querySelector('h1 [class*=second]');
  const probe = document.createElement('span');
  Object.assign(probe.style, { display: 'inline-block', width: '0', height: '0', verticalAlign: 'baseline' });
  second.append(probe); const baseline = probe.getBoundingClientRect().top; probe.remove();
  const p = box(v), rows = num('--paint-rows');
  const at = (row) => p.t + (row / rows) * (p.b - p.t);
  return { src: decodeURIComponent(img.currentSrc || img.src), decoded: img.complete && img.naturalWidth > 1,
           blend: getComputedStyle(v).mixBlendMode, z: getComputedStyle(v).zIndex,
           painting: p, W: document.documentElement.clientWidth,
           sideways: document.documentElement.scrollWidth - document.documentElement.clientWidth,
           hills: at(num('--paint-hills')), ground: at(num('--paint-ground')), end: at(num('--paint-end')),
           foot: b.t + (1242 / 1278) * bh, bottleH: bh, glassMid: (b.l + b.r) / 2,
           front: front ? { ...box(front), z: getComputedStyle(front).zIndex, decoded: front.complete && front.naturalWidth > 1 } : null,
           baseline, size: parseFloat(getComputedStyle(sec.querySelector('h1')).fontSize),
           words: sec.querySelector('h1 + div').getBoundingClientRect().top };
}"""

VINE_SIZES = [(2560, 1300), (1920, 1080), (1536, 864), (1440, 900), (1440, 700), (1280, 800), (1024, 768), (960, 800), (768, 1024), (390, 844), (360, 780)]


def vineyard(browser):
    """The opening's vineyard at harvest (Mo picked B, November 16, 2026): one painting behind the
    name and the bottle, multiplied, the window's width (with its side pieces where it needs them)
    and up to the window's top, the bottle's foot on its ground with its own grass in front, the
    name's foot over the hills from 960px, the words on bare paper under the last grass."""
    for w, h in VINE_SIZES:
        ctx, page, _, errors = opened(browser, w, h, reduced=True)
        page.wait_for_function("() => [...document.querySelectorAll('[data-chapter=\"overview\"] img')].every((i) => i.complete)")
        page.wait_for_timeout(300)
        m = page.evaluate(VINEYARD)
        tag = f"vineyard {w}x{h}"
        if m is None:
            check(f"{tag}: the painting is there", False)
            ctx.close()
            continue
        wide = w >= 960
        want = "opening-vines-v1" if wide else "opening-vines-phone-v1"
        check(f"{tag}: the painting ({'whole' if wide else 'its closer middle'}) is drawn", m["decoded"] and want in m["src"], m["src"][-70:])
        check(f"{tag}: it multiplies behind the name and the bottle", m["blend"] == "multiply" and m["z"] == "-1", f"{m['blend']}, z {m['z']}")
        left, right = m["painting"]["l"], m["painting"]["r"]
        check(f"{tag}: it spans the window's width", left <= 0.5 and right >= m["W"] - 0.5, f"{left:.0f} to {right:.0f} of {m['W']}")
        check(f"{tag}: its sky reaches the window's top", m["painting"]["t"] <= 0, f"top {m['painting']['t']:.0f}")
        sink = (m["foot"] - m["ground"]) / m["bottleH"]
        check(f"{tag}: the bottle's foot stands on its ground", 0 <= sink <= 0.03, f"foot {sink * 100:.1f}% of the bottle under the ground")
        f = m["front"]
        check(f"{tag}: its own grass lies over the bottle's foot", f is not None and f["decoded"] and f["z"] == "1"
              and f["t"] < m["foot"] < f["b"] and f["l"] < m["glassMid"] < f["r"],
              f"grass {f['t']:.0f}-{f['b']:.0f}, foot {m['foot']:.0f}" if f else "no grass")
        if wide:
            # Where the painting is drawn at the name's size (wider than the window) the name's foot
            # rests over the hills with a strip of sky; where it is drawn as wide as the window (a
            # window wider than about 1600px, or a short one) it stands on the bottle's foot and its
            # hills rise a little behind the name, but the name stays above the vines (its baseline
            # in the upper half between the hills' row and the ground).
            at_name = m["painting"]["r"] - m["painting"]["l"] > m["W"] + 20
            if at_name:
                check(f"{tag}: the name's foot over the hills (a strip of sky)", m["baseline"] <= m["hills"] - 0.05 * m["size"],
                      f"baseline {m['baseline']:.0f}, hills {m['hills']:.0f}")
            else:
                check(f"{tag}: the name above the vines (the painting as wide as the window)",
                      m["baseline"] <= m["hills"] + 0.5 * (m["ground"] - m["hills"]),
                      f"baseline {m['baseline']:.0f}, hills {m['hills']:.0f}, ground {m['ground']:.0f}")
        check(f"{tag}: the words on bare paper under the last grass", m["words"] >= m["end"] + 8, f"words {m['words']:.0f}, grass ends {m['end']:.0f}")
        check(f"{tag}: no sideways scroll", m["sideways"] <= 0, f"{m['sideways']}px")
        check(f"{tag}: no console errors", not errors, "; ".join(errors[:2]))
        if w in (1440, 390, 2560):
            page.screenshot(path=str(OUT / f"vineyard-{w}x{h}.png"))
        ctx.close()
    # Without scripts the painting is there all the same (it is the page's markup, not a script's).
    for w, h in [(1440, 900), (390, 844)]:
        ctx, page, _, _ = opened(browser, w, h, js=False)
        page.wait_for_timeout(800)
        shown = page.evaluate("() => { const i = document.querySelector('[data-opening-painting] picture img'); return !!i && i.complete && i.naturalWidth > 1; }")
        check(f"vineyard {w}x{h} no script: the painting is drawn", shown)
        ctx.close()
    # Green Bee Propolis keeps its own opening (Mo's approved lockup, its own painting since
    # November 18, 2026: qa_propolis_ink `opening`), never the shared painted opening.
    ctx, page, _, _ = opened(browser, 1440, 900, "/en/products/green-bee-propolis")
    check("vineyard: Green Bee Propolis keeps its own opening", page.locator("[data-name-left]").count() == 1 and page.locator("h1 [data-half]").count() == 0 and page.locator("[data-opening-painting] picture").count() == 0)
    ctx.close()


SECTIONS = {
    "shell": shell,
    "name": name,
    "vineyard": vineyard,
    "chapters": chapters,
    "spread": spread,
    "multiply": multiply,
    "buy": buy,
    "size": bottle_size,
    "layout": layout,
    "deep_links": deep_links,
    "languages": languages,
    "sum": sum_section,
}

if __name__ == "__main__":
    with sync_playwright() as p:
        browser = p.chromium.launch()
        for section, run in SECTIONS.items():
            if ONLY is None or section in ONLY:
                run(browser)
        browser.close()
    failed = [r for r in results if not r[1]]
    print(f"\n{len(results) - len(failed)}/{len(results)} passed")
    sys.exit(1 if failed else 0)
