import { opcArt } from "../ink/opc-art";
import { questionsArt } from "../ink/questions-art";
import type { ProductPage } from "../product-types";
import { studies } from "./studies";
import { summaries } from "./summaries";

const opcSummary = summaries.find((item) => item.slug === "advanced-opc")!;
// Round photos of the plant sources (Mo, September 28: "A"); prompts in
// reference/product-pages/advanced-opc/originals/ingredients.json.
const PLANTS = "/images/products/advanced-opc/ingredients";

// Advanced OPC Formula (docs/advanced-opc-page.md). Approved copy (BRAND-CHEATSHEET.md, September
// 21, 2026): the headline, the purpose and "free radicals—unstable molecules that can damage cells"
// from the homepage card; "Making energy also makes a few free radicals", "Antioxidants keep them in
// balance" and "Your body also makes its own antioxidants" from the homepage's science section.
// Label facts: the 2019 label and usage card from the old site (old-storage/.../uploads/2019/04/
// sup_opc.png, ser_opc.png), confirmed current by Mo on September 28, 2026. Credit: Mo, the same
// day. Everything else is a draft for Mo.
// This page's notes for three studies it shares with the homepage's research list (see `studies`).
const OWN_NOTES: Record<string, { note: string; title?: string; journal?: string }> = {
  "21802563": {
    note: "Nine trials, pooled: grape seed extract lowered systolic blood pressure, the top number, by about 1.5 points, and heart rate by about 1.4 beats a minute. Cholesterol did not change. Small effects, in short trials at their own doses, not this formula’s 25 mg.",
  },
  "20876405": {
    note: "130 adults with raised heart risk took 200 mg of pine bark extract a day, eight times the pine bark in this formula, or a placebo, for 12 weeks. Their blood pressure, cholesterol and other heart-risk markers did not improve. Shown for balance.",
  },
  "37714962": {
    title: "Antioxidants: how they work in the body",
    journal: "Nat Rev Mol Cell Biol",
    note: "A review of how antioxidants work in the body, and where the evidence still has gaps. Free radicals also do useful jobs, and more antioxidant is not automatically better.",
  },
};

const advancedOpc: ProductPage = {
  ...opcSummary,
  // Short on purpose: on phones the eyebrow must fit one line above the giant name (360px wide).
  eyebrow: "From nature",
  // The name round the bottle (Mo, October 16, 2026, "1C"): "Advanced" small over "OPC", the bottle,
  // then "Formula" at the same size as "OPC".
  nameHalves: ["OPC", "Formula"],
  nameLead: "Advanced",
  headlineLines: ["Nature’s antioxidant power.", "Focused on your cells."],
  purpose:
    "A diverse blend of concentrated plant extracts, bringing together antioxidant compounds from grape seeds, pine bark, and other botanical sources.",
  highlights: ["Nine plant extracts", "Vegetarian capsules"],
  // Mo, September 28, 2026: "Formulated by the guidance of Dr. Iris Wang" (worded here as "under").
  credit: "Formulated under the guidance of Dr. Iris Wang.",
  accent: "#d9785f",
  serving: {
    capsules: 2,
    perBottle: 120,
    days: 60,
    use: "Take 1 to 2 capsules once a day, with or after a meal.",
    supply: "120 vegetarian capsules · 60 servings",
    // The label says "1-2 capsules": the opening card said "2 a day" (review, November 26, 2026).
    perDay: "1 to 2 a day",
  },
  // A still life of the plant sources (reference/product-pages/advanced-opc/originals/plants.jpeg).
  photo: {
    src: "/images/products/advanced-opc/plants.webp",
    width: 2752,
    height: 1536,
    alt: "Grapes, grape seeds, pine bark, bilberries, tea leaves, an orange slice and a marigold on pink linen",
    line: "Nine plant extracts. One formula.",
  },
  // The grapes, dark then lit: the light comes on with the antioxidants. Sources for the lines:
  // NCCIH "Antioxidant supplements: what you need to know" (cells make reactive oxygen substances
  // in normal activity; the body has its own defenses), MedlinePlus "Antioxidants" (fruits and
  // vegetables are rich sources), Cochrane 2020 (pine bark is rich in proanthocyanidins, which are
  // antioxidants) and NCCIH "Grape seed extract" (it contains proanthocyanidins).
  why: {
    label: "Why antioxidants matter",
    title: "A balance worth keeping.",
    lines: [
      "Making energy also makes a few free radicals—unstable molecules that can damage cells.",
      "Antioxidants keep them in balance. Your body makes its own, and plants are full of them.",
      "Grape seeds and pine bark are rich in OPCs, plant compounds that act as antioxidants.",
    ],
    visual: {
      src: "/images/products/advanced-opc/why-grapes-off.webp",
      width: 2752,
      height: 1536,
      alt: "A bunch of red grapes hanging in the dark",
      lit: { src: "/images/products/advanced-opc/why-grapes-on.webp", width: 2752, height: 1536 },
    },
    source: "Sources: NIH (NCCIH, MedlinePlus); Cochrane review of pine bark extract, 2020.",
  },
  // Plants first (Mo, September 21: vitamins C and E should not lead), then the vitamins and
  // selenium. Amounts, units and label forms exactly as printed.
  ingredients: [
    {
      key: "grape-seed",
      name: "Grape seed extract",
      form: "Grape seed extract (Vitis vinifera, 95% polyphenols)",
      amount: 25,
      unit: "mg",
      role: "Made from grape seeds, a rich source of OPCs.",
      picture: { src: `${PLANTS}/grape-seed.webp`, width: 320, height: 320 },
    },
    {
      key: "pine-bark",
      name: "Pine bark extract",
      form: "Pine bark (Pinus pinaster, 95% polyphenol)",
      amount: 25,
      unit: "mg",
      role: "From the bark of the maritime pine, also rich in OPCs.",
      picture: { src: `${PLANTS}/pine-bark.webp`, width: 320, height: 320 },
    },
    {
      key: "red-wine",
      name: "Red wine extract",
      form: "Red wine 10:1",
      amount: 25,
      unit: "mg",
      role: "The plant compounds of red wine, concentrated.",
      picture: { src: `${PLANTS}/red-wine.webp`, width: 320, height: 320 },
    },
    {
      key: "bilberry",
      name: "Bilberry",
      form: "Bilberry (fruit) extract (Vaccinium myrtillus, 25% anthocyanosides)",
      amount: 25,
      unit: "mg",
      role: "A small dark berry that looks like a blueberry. Natural pigments called anthocyanins give it its deep color.",
      picture: { src: `${PLANTS}/bilberry.webp`, width: 320, height: 320 },
    },
    {
      key: "tea",
      name: "Tea blend",
      // "green tea 45%": the supplement facts card prints "45" with no percent sign; the bottle's
      // own back label (old-storage/.../2019/03/1140_1183_opc_2.png) prints "45%" (November 26, 2026).
      form: "Tea (leaf) extract blend from white tea 30%, green tea 45% and black tea 20% polyphenols, Camellia sinensis",
      amount: 40,
      unit: "mg",
      role: "White, green and black tea: three teas from the same plant, each with its own polyphenols.",
      picture: { src: `${PLANTS}/tea.webp`, width: 320, height: 320 },
    },
    {
      key: "citrus",
      name: "Citrus bioflavonoids",
      form: "Citrus bioflavonoids (fruit) 25%",
      amount: 100,
      unit: "mg",
      role: "Flavonoids, a large family of plant compounds, from citrus fruit.",
      picture: { src: `${PLANTS}/citrus.webp`, width: 320, height: 320 },
    },
    {
      key: "noni",
      name: "Noni",
      form: "Noni concentrate (fruit) (Morinda citrifolia 5:1)",
      amount: 25,
      unit: "mg",
      role: "Concentrated from the fruit of noni, a small evergreen tree of the Pacific Islands and Southeast Asia.",
      picture: { src: `${PLANTS}/noni.webp`, width: 320, height: 320 },
    },
    {
      key: "lutein",
      name: "Lutein",
      form: "Lutein (marigold petal extract 5% from flower)",
      amount: 3,
      unit: "mg",
      role: "A yellow plant pigment that collects in the retina, at the back of your eye.",
      picture: { src: `${PLANTS}/lutein.webp`, width: 320, height: 320 },
    },
    {
      key: "melilotus",
      name: "Sweet clover",
      form: "LymphaSelect (flower) (Melilotus officinalis extract)",
      amount: 20,
      unit: "mg",
      role: "An extract of sweet clover, a yellow-flowered plant of the pea family.",
      picture: { src: `${PLANTS}/melilotus.webp`, width: 320, height: 320 },
    },
    {
      key: "vitamin-c",
      name: "Vitamin C",
      form: "Vitamin C (from ascorbic acid)",
      amount: 300,
      unit: "mg",
      role: "A water-soluble antioxidant. Your body also needs it to make collagen.",
    },
    {
      key: "vitamin-e",
      name: "Vitamin E",
      form: "Vitamin E (as d-alpha-tocopherol succinate, natural E)",
      amount: 20,
      unit: "IU",
      role: "A fat-soluble antioxidant, in its natural form.",
    },
    {
      key: "gamma-tocopherol",
      name: "Gamma-tocopherol",
      form: "Gamma-tocopherol",
      amount: 5,
      unit: "mg",
      // Not "most common in vegetable oils": olive and sunflower oil are mostly alpha (copy edit,
      // November 26, 2026); NIH ODS: gamma is the most common form in the American diet.
      role: "Another natural form of vitamin E, the most common one in American diets, mostly from vegetable oils such as soybean and corn oil.",
    },
    {
      key: "selenium",
      name: "Selenium",
      form: "Selenium (as selenomethionine)",
      amount: 10,
      unit: "mcg",
      role: "A trace mineral your body needs to make DNA and to help protect cells.",
    },
  ],
  otherIngredients:
    "Other ingredients: rice flour, magnesium stearate and silica. Capsule: hydroxypropyl methylcellulose (HPMC).",
  // The label's other lines as one card under the full list (its launch pass, November 26, 2026; as
  // on NuriCell and Green Bee Propolis), in place of two loose grey notes. From the bottle's own
  // label (old-storage/.../2019/03/1140_1183_opc_2.png and _3.png): its other ingredients, the HPMC
  // capsule, the "VEGAN", "NON GMO" and "GLUTEN FREE" badges and "MADE IN U.S.A.". Its "Organic" and
  // "100% natural" are left out (claims the page cannot show), and so are its "Supports ..." lines
  // (Mo's and his lawyer's call, as on Green Bee Propolis).
  labelCard: [
    { term: "Other ingredients", value: "Rice flour, magnesium stearate and silica" },
    {
      term: "Capsule",
      value: "Vegetarian: hydroxypropyl methylcellulose (HPMC)",
    },
    { term: "Dietary", value: "Vegan, non-GMO and gluten free" },
    { term: "Made in", value: "U.S.A." },
  ],
  // Five is the length of `studies` (qa_opc_ink checks the two agree), said as Green Bee Propolis
  // says its seven (November 26, 2026).
  researchTitle: "Five studies, in plain words.",
  studies: [
    // The three shared studies' notes as this page says them (its launch pass, November 26, 2026,
    // after a copy edit; abstracts read at Europe PMC): who took part, the dose beside this
    // formula's, the result in plain numbers. The homepage keeps its own wording (research-data.ts).
    ...studies(["21802563/", "20876405/", "37714962/"]).map((study) => ({
      ...study,
      ...OWN_NOTES[study.url.split("/").at(-2) ?? ""],
    })),
    // Checked at PubMed on September 28, 2026 (abstracts read).
    {
      year: "2008",
      kind: "Human trial",
      title: "Pine bark extract and memory in older adults",
      journal: "J Psychopharmacol",
      note: "101 healthy adults aged 60 to 85 took pine bark extract or a placebo for three months. The extract group did better on working memory and showed less of a marker of oxidative damage. They took 150 mg a day, six times the pine bark in this formula.",
      url: "https://pubmed.ncbi.nlm.nih.gov/18701642/",
    },
    {
      year: "2020",
      // Not "Cochrane review": the line read "Cochrane review · Cochrane" (November 26, 2026).
      kind: "Systematic review",
      title: "Pine bark extract: what 27 trials can tell us",
      journal: "Cochrane",
      note: "A review of 27 trials in 1,641 people with 10 long-term conditions. The trials were small and often poorly reported, so the authors could draw no firm conclusions. Shown for balance.",
      url: "https://pubmed.ncbi.nlm.nih.gov/32990945/",
    },
  ],
  // Text only: Dr. Wang asked for no photograph. Her public name only (BRAND-CHEATSHEET.md). Her
  // research with Dr. Liu on oxidative damage: RESEARCH-NOTES.md (1994 and 1996 animal studies).
  people: [
    {
      name: "Dr. Iris Wang",
      title: "Formulation guidance",
      // Her face is never generated (text only, by her wish): a painting of her work stands beside
      // her words on the ink page (Mo, October 16, 2026), captioned "Illustration".
      painting: {
        ...opcArt.mortar,
        alt: "A stone mortar and pestle with a few marigold petals beside it, painted in watercolor",
      },
      paintingOf: "work",
      // Her research first: under "Formulation guidance", "formulated under Dr. Wang's guidance"
      // read twice in a row (copy edit, November 26, 2026); her studies were in the 1990s.
      lines: [
        "With Dr. Jiankang Liu, BiGH’s chief scientific advisor, she studied oxidative damage in animals in the 1990s: the harm free radicals can do inside cells.",
        "Advanced OPC Formula was formulated under her guidance.",
      ],
    },
  ],
  faq: [
    {
      question: "What does OPC mean?",
      answer:
        "OPC stands for oligomeric proanthocyanidins: small chains of plant compounds found in grape seeds and pine bark. Both are in this formula.",
      art: questionsArt.opc.what,
    },
    // "How do I take Advanced OPC Formula?" is gone (review, November 26, 2026): its answer was
    // word for word the daily chapter's lead, with the buy box's line between them.
    {
      question: "How long does one bottle last?",
      answer:
        "Each bottle holds 120 vegetarian capsules: 60 days at 2 capsules a day, or 120 days at 1.",
      art: questionsArt.opc.month,
    },
    {
      question: "What is the capsule made of?",
      answer:
        "The capsule is vegetarian: hydroxypropyl methylcellulose (HPMC), made from plant cellulose. The other ingredients are rice flour, magnesium stearate and silica.",
      art: questionsArt.opc.capsule,
    },
    // Where it is made (its launch pass, November 26, 2026): Mo confirmed on September 25, 2026
    // that BiGH's products are made in California by a GMP-certified maker (About says it the same
    // way); the bottle's label says "MADE IN U.S.A.". Painting: a wild grapevine on a split-rail
    // fence in the golden hills (reference/ink-pages/questions/, `paint_new_opc.sh`).
    {
      question: "Where is Advanced OPC Formula made?",
      answer:
        "In California, by a GMP-certified manufacturer. GMP means Good Manufacturing Practice: the rules for making supplements with care.",
      art: questionsArt.opc.made,
    },
    {
      question: "Has Advanced OPC Formula itself been tested in a clinical trial?",
      answer:
        "The research we share is about its ingredients, not the finished product. Each study says what kind of study it was.",
      art: questionsArt.opc.studied,
    },
    {
      question: "Can I take it with medicines or other supplements?",
      answer:
        "Ask your doctor first, especially if you have a health condition, take medicines, or are pregnant or breastfeeding.",
      art: questionsArt.opc.doctor,
    },
    // The 45 days as the returns page and the Support page state them (legal-content.ts,
    // support-content.ts): a full refund, no questions asked; shipping costs are not refunded.
    // Painting: a parcel tied with twine beside a grape leaf.
    {
      question: "What if Advanced OPC Formula isn’t right for me?",
      answer:
        "You have 45 days to decide. If it isn’t right for you, send it back for a full refund, no questions asked. Shipping costs aren’t refunded.",
      art: questionsArt.opc.refund,
    },
  ],
  caution:
    "As with any supplement, ask your doctor before taking Advanced OPC Formula, especially if you have a health condition, take medicines, or are pregnant or breastfeeding. Keep out of reach of children.",
  notes: {
    label: "Amounts per serving of 2 capsules, as printed on the Advanced OPC Formula label.",
    science:
      "Each line describes the ingredient in general. Ingredient research does not establish the effects of the finished product.",
    research:
      "These studies are about antioxidants and this formula’s ingredients, not the finished product. Each one says what kind of study it was.",
    fda: "These statements have not been evaluated by the Food and Drug Administration. This product is not intended to diagnose, treat, cure, or prevent any disease.",
  },
  related: ["nuricell", "green-bee-propolis", "turmerific", "nature-calm"],
  // The ink page (Mo, October 16, 2026, "1C 2A 3A2"; paintings and picks in reference/ink-pages/opc/).
  // Alt texts are drafts for Mo.
  ink: {
    // Why (Mo picked B, November 17, 2026; it replaced the grey grapes lit gold, whose gold sat in
    // a yellow haze): a few grapes and one grape cut in half; as you arrive its plain brown seeds
    // turn to gold leaf, spreading from the seeds (OPCs come from grape seeds).
    why: {
      unlit: opcArt.grapesUnlit,
      lit: opcArt.grapesLit,
      spread: opcArt.grapesSpread,
      alt: "A few ripe grapes on their stem and one grape cut in half, its seeds in gold leaf, painted in watercolor",
    },
    // What's inside (Mo picked B, November 17, 2026): the formula's nine plant sources in color.
    inside: {
      ...opcArt.plants,
      alt: "The nine plant sources: grapes, grape seeds, pine bark, bilberries, white, green and black tea leaves, an orange slice, a noni fruit, a marigold and sweet clover, painted in watercolor",
    },
    research: {
      ...opcArt.lens,
      alt: "A magnifying glass over a few grape seeds and a sliver of pine bark, painted in watercolor",
    },
    // The sum, then (its launch pass, November 26, 2026, as on Green Bee Propolis) the label's
    // direction in full in place of its short form (the buy box says that one), what a day costs at
    // the sum's 2 capsules (from the shop's price, never typed here) and how to keep the bottle.
    daily: {
      picture: {
        ...opcArt.plate,
        alt: "An empty plate with the knife and fork laid together, a glass of water and two capsules, painted in watercolor",
      },
      sum: opcArt.sum,
      lead: "Take 1 to 2 capsules once a day, with or after a meal, or as your healthcare professional advises.",
      costLine: "{cost} a day, at {price} a bottle.",
      note: "Store in a cool, dry place.",
    },
    buy: {
      scene: {
        ...opcArt.scene,
        alt: "Grapevine leaves and a bunch of grapes painted in ink and watercolor",
      },
    },
    supply: opcArt.capsules,
    // The 45 days and the refund again at the page's last Add to cart (November 26, 2026).
    buyPromise: true,
  },
};

export default advancedOpc;
