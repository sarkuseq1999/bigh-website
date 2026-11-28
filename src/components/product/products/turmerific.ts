import { turmerificArt } from "../ink/turmerific-art";
import { questionsArt } from "../ink/questions-art";
import type { ProductPage, ProductStudy } from "../product-types";
import { studies } from "./studies";
import { summaries } from "./summaries";

const turmerificSummary = summaries.find((item) => item.slug === "turmerific")!;

const P = "https://pubmed.ncbi.nlm.nih.gov/";

// Longvida studies that are not in the homepage's research list, each checked at PubMed on
// September 28, 2026 (abstracts read; the retracted SLCP mouse papers are left out on purpose).
// Doses are stated so a reader can compare them with Turmerific's serving. Drafts for Mo.
const longvidaStudies: ProductStudy[] = [
  {
    year: "2010",
    kind: "Human study",
    title: "Longvida curcumin in the blood",
    journal: "J Agric Food Chem",
    note: "Gota and colleagues measured curcumin in the blood of healthy volunteers after 650 mg of the Longvida form. After the same amount of ordinary curcumin extract, none was detected. It measured absorption, not health effects.",
    url: `${P}20092313/`,
  },
  {
    year: "2017",
    kind: "Human trial",
    title: "Longvida and blood vessel function",
    journal: "Aging",
    note: "39 healthy adults aged 45 to 74 took 2,000 mg of Longvida a day, or a placebo, for 12 weeks. Blood vessels widened more readily in the Longvida group. Twice Turmerific’s serving; a small study.",
    url: `${P}28070018/`,
  },
  {
    year: "2018",
    kind: "Human trial",
    title: "The same trial: movement and thinking",
    journal: "Nutr Healthy Aging",
    // The dose added on November 26, 2026 (the abstract: 2,000 mg a day, 20 on Longvida and 19 on
    // placebo), so every human study here says how much people took.
    note: "In the same 39 adults, 12 weeks of 2,000 mg of Longvida a day did not change strength, balance, memory or processing speed. Shown here beside the studies that found changes.",
    url: `${P}29951592/`,
  },
  {
    year: "2020",
    kind: "Human trial",
    // A new trial with new people, which its authors call a partial replication of the 2015 study,
    // not a follow-up of it (title changed November 26, 2026; "A second trial in older adults" read
    // as a counting slip as the fourth trial in the list, November 27). The abstract compares the
    // blood sugar with the placebo group's.
    title: "The 2015 trial, partly repeated",
    journal: "Nutrients",
    // Its dose beside Turmerific's, as the 2017 note does (November 27, 2026): 400 mg is less than
    // one 500 mg capsule.
    note: "80 adults aged 50 to 80 took 400 mg of Longvida a day, or a placebo. After 12 weeks the Longvida group did better on working-memory tasks and reported less fatigue. Its blood sugar was also higher than the placebo group’s. Less than one Turmerific capsule a day; a small study.",
    url: `${P}32512782/`,
  },
];

// Turmerific. Approved copy (BRAND-CHEATSHEET.md, September 21): the headline, the purpose (the
// homepage card's description). Never name the ingredient's maker, and
// never say UCLA developed, tested or endorsed Turmerific itself (Mo, September 21).
// Label facts: BiGH's own 2020 Turmerific label (supplement facts, suggested use, other
// ingredients, precaution and caution), read from bighnow.com on September 28; Mo confirmed on
// September 29 that it is still the current label. Mo approved every new line on September 29, and
// on October 2 the Why story, the eyebrow and the source line ("A yes, B yes, C yes"). A
// liver-safety answer (NCCIH, April 2025) is left out until Mo has researched it himself; he chose
// to go live without it ("E 1").
const turmerific: ProductPage = {
  ...turmerificSummary,
  eyebrow: "From turmeric root",
  headlineLines: ["Turmeric,", "advanced by neuroscience."],
  // "Turme | rific" was lopsided: in Switzer the first half is 1.9 times as wide as the second.
  // "Turm | erific" is 1.1 (Mo, October 2, 2026: "doesn't look balanced").
  nameHalves: ["Turm", "erific"],
  purpose:
    "Featuring Longvida® curcumin, developed with neuroscientists at the University of California, Los Angeles. Its specialized delivery system is designed to improve how your body absorbs turmeric’s active compound.",
  highlights: ["Longvida® curcumin", "Designed for absorption"],
  // The range credit (BRAND-CHEATSHEET.md, September 28, as the Science page shows), placed under
  // Add to cart like NuriCell's (Mo, October 2, 2026: "D 1"). "Dr.\u00a0" (a no-break space, as on
  // Nature Calm) keeps each title on the same line as its name.
  credit:
    "Developed under the direction and guidance of Dr.\u00a0Jiankang Liu and Dr.\u00a0Iris Wang.",
  accent: "#e98b2a",
  serving: {
    capsules: 2,
    perBottle: 60,
    days: 30,
    use: "Take 1 to 2 capsules a day, or as your healthcare professional advises.",
    supply: "60 vegetarian capsules · 30 servings",
    // The opening card says the label's range (November 27, 2026: "2 a day" read as another
    // direction), in Advanced OPC Formula's words (m1407). "1 to 2 capsules a day" was tried: on a
    // desktop it squeezed "60 vegetarian capsules" onto two lines beside it.
    perDay: "1 to 2 a day",
  },
  // Sources: NCCIH, "Turmeric" (updated April 2025): curcumin gives turmeric its colour; Nelson
  // et al., J Med Chem 2017: curcumin is poorly absorbed; Gota et al. 2010: solid lipid particles.
  // One picture per line (Mo, October 2, 2026: the same picture under every line "doesn't look that
  // interesting"; Timeline's How it works changes its picture as you scroll): the roots light up
  // gold; powder sinks in a glass of water (curcumin barely dissolves in water); tiny golden droplets
  // of oil ("tiny particles of fat"); the lit roots again under the title. Gemini renders, prompts in
  // reference/product-pages/turmerific/originals/, made with scripts/product-pages/why_turmerific.py.
  why: {
    label: "Why the form matters",
    title: "A golden compound. A hard one to absorb.",
    lines: [
      "Curcumin is the compound that gives turmeric its golden color.",
      "On its own, very little of it reaches your bloodstream.",
      "Longvida® carries curcumin in tiny particles of fat, designed to help your body absorb it.",
    ],
    visual: {
      src: "/images/products/turmerific/why-root-off.webp",
      width: 2752,
      height: 1536,
      alt: "Fresh turmeric roots, cut open, on a dark background",
      lit: { src: "/images/products/turmerific/why-root-on.webp", width: 2752, height: 1536 },
    },
    scenes: [
      {
        src: "/images/products/turmerific/why-glass-on.webp",
        width: 2752,
        height: 1536,
        from: 1,
        ripple: 0.003,
      },
      {
        src: "/images/products/turmerific/why-drops-on.webp",
        width: 2752,
        height: 1536,
        from: 2,
        ripple: 0.0025,
      },
      { src: "/images/products/turmerific/why-root-on.webp", width: 2752, height: 1536, from: 3 },
    ],
    source:
      // No-break spaces keep the journal whole (a phone broke "J / Med Chem", November 27, 2026).
      "Sources: NIH (NCCIH); Nelson and colleagues, J Med Chem 2017; Gota and colleagues, J Agric Food Chem 2010.",
  },
  ingredients: [
    {
      key: "longvida",
      name: "Longvida® curcumin",
      form: "Longvida® Optimised Curcumin Extract (Curcuma longa) (rhizome)",
      amount: 1000,
      unit: "mg",
      role: "Curcumin from turmeric root, in a form designed to be absorbed. The amount is the weight of the whole extract, not of pure curcumin.",
    },
  ],
  otherIngredients:
    "Other ingredients: rice flour, vegetable oil powder, vegetable cellulose (capsule), sunflower lecithin, stearic acid, maltodextrin, ascorbyl palmitate (vitamin C) and silicon dioxide.",
  // The ink page shows the label's other lines as a card (November 26, 2026), as NuriCell's and
  // Green Bee Propolis's do: three grey notes under one ingredient read as loose ends. Every line
  // is on the label: its other ingredients (the capsule, "vegetable cellulose (capsule)", given
  // its own line), "60 VEGETARIAN CAPSULES" and the front's "NON GMO Project VERIFIED" seal. The
  // side panel's smaller badges are not legible on the approved bottle photo, so none is claimed.
  labelCard: [
    {
      term: "Other ingredients",
      value:
        "Rice flour, vegetable oil powder, sunflower lecithin, stearic acid, maltodextrin, ascorbyl palmitate (vitamin C) and silicon dioxide",
    },
    { term: "Capsule", value: "Vegetarian: vegetable cellulose" },
    { term: "Seal", value: "Non-GMO Project Verified" },
  ],
  studies: [...studies(["25277322/", "28074653/"]), ...longvidaStudies],
  // One ingredient, so not "The research on the ingredients" (November 26, 2026, as on Green Bee
  // Propolis). Six is the length of `studies` (qa_turmerific_ink checks the two agree).
  // "In every serving": the 1,000 mg under the heading is two capsules' worth (the label's
  // serving), and the card under it lists the other ingredients, so "Inside every capsule, one
  // ingredient." read as 1,000 mg a capsule and as a slip (an outside review, November 27, 2026;
  // Green Bee Propolis said "one main ingredient" first).
  insideTitle: "In every serving, one main ingredient.",
  // A no-break space keeps "in plain" together, so the heading breaks after the comma.
  researchTitle: "Six studies, in\u00a0plain words.",
  // No People chapter: Mo chose the credit line alone (October 2, 2026: "D 1").
  people: [],
  faq: [
    // Where it is made, first (November 27, 2026): the first question is open from the start,
    // just under the buy chapter's "How to take it", where the direction was said again. Mo
    // confirmed on September 25, 2026 that BiGH's products are made in California by a
    // GMP-certified maker (about-content.ts says it the same way); NuriCell asks the same question
    // in the same words.
    {
      question: "Where is Turmerific made?",
      answer:
        "In California, by a GMP-certified manufacturer. GMP means Good Manufacturing Practice: the rules for making supplements with care.",
      art: questionsArt.turmerific.made,
    },
    // What one capsule holds first (the label: 1,000 mg in 2 capsules), for a reader choosing 1
    // or 2; "1 or 2" kept together on a phone.
    {
      question: "How do I take Turmerific?",
      answer:
        "Each capsule holds 500 mg of Longvida® curcumin extract. Take 1 or 2 a day, or as your healthcare professional advises.",
      art: questionsArt.turmerific.take,
    },
    {
      question: "How long does one bottle last?",
      answer:
        "Each bottle holds 60 vegetarian capsules: 30 days at 2 capsules a day, or 60 days at 1.",
      art: questionsArt.turmerific.month,
    },
    // The label gives the extract's weight, not its share of curcumin, so the answer says so and
    // gives the one figure a study on this page states (PubMed 32512782, read November 27, 2026:
    // "400 mg daily containing 80 mg curcumin"); "one part of it" alone read as a dodge.
    {
      question: "Is the 1,000 mg all curcumin?",
      answer:
        "No. The 1,000 mg is the weight of the whole Longvida® extract in 2 capsules, and the label doesn’t say how much of it is curcumin. In the 2020 trial on this page, 400 mg of Longvida® held 80 mg of curcumin: about a fifth.",
      art: questionsArt.turmerific.part,
    },
    // A plain "No" first (November 26, 2026): the answer used to start with what the research is
    // about, which a reader could take for a dodge. It also said every study is about Longvida;
    // Nelson 2017 reviews curcumin in general.
    {
      question: "Has Turmerific itself been tested in a clinical trial?",
      answer:
        "No. The studies we share gave people Longvida®, the curcumin extract in Turmerific, or review curcumin in general. None tested the finished product.",
      art: questionsArt.turmerific.studied,
    },
    {
      question: "Can I take it with medicines, before surgery or during pregnancy?",
      answer:
        "Ask your doctor first. The label advises this especially if you are pregnant or nursing, have surgery planned, take medicines regularly or are under medical care.",
      art: questionsArt.turmerific.doctor,
    },
    // The 45 days as the returns page and the Support page state them (legal-content.ts,
    // support-content.ts): a full refund, no questions asked; shipping costs are not refunded.
    {
      question: "What if Turmerific isn’t right for me?",
      answer:
        "You have 45 days to decide. If it isn’t right for you, send it back for a full refund, no questions asked. Shipping costs aren’t refunded.",
      art: questionsArt.turmerific.refund,
    },
  ],
  caution:
    "As with any supplement, ask your doctor before taking Turmerific, especially if you are pregnant or nursing, have surgery planned, take medicines regularly or are under medical care. Keep out of reach of children. Do not use if the seal under the cap is broken.",
  notes: {
    label: "Amount per serving of 2 capsules, as printed on the Turmerific label.",
    // Under the label card, "This line describes..." read as if it spoke of the card (November 26,
    // 2026, as on Green Bee Propolis).
    science: "Ingredient research does not establish the effects of the finished product.",
    // True of each study since November 26, 2026: one of the six (Nelson 2017) is a review of
    // curcumin in general, and the 2015 and 2018 notes now give their doses.
    research:
      "Five of these studies gave people Longvida®, the curcumin extract in Turmerific. One reviews curcumin in general. None tested the finished product.",
    fda: "These statements have not been evaluated by the Food and Drug Administration. This product is not intended to diagnose, treat, cure, or prevent any disease.",
  },
  // The ink page (Mo, October 16, 2026: "Why A and Buy A"; paintings and picks in
  // reference/ink-pages/turmerific/). Its own signature: the slice turns gold and the gold soaks
  // out into the paper, the way watercolour soaks into rice paper (absorption, the chapter's point).
  ink: {
    why: {
      unlit: turmerificArt.rootPlain,
      lit: turmerificArt.rootGold,
      soak: turmerificArt.soak,
      alt: "A turmeric root and a slice cut from it, the gold soaking out into the paper, painted in watercolor and gold leaf",
    },
    inside: {
      ...turmerificArt.spoon,
      alt: "A wooden spoon of golden curcumin powder and two capsules, painted in watercolor",
    },
    research: {
      ...turmerificArt.notebook,
      alt: "Reading glasses on an open notebook, a turmeric leaf as a bookmark, painted in watercolor",
    },
    daily: {
      picture: {
        ...turmerificArt.glass,
        alt: "A glass of water and two gold capsules, painted in watercolor",
      },
      sum: turmerificArt.sum,
      // The heading and the lead say what the sum means for the label's "1 to 2" (November 27,
      // 2026, after two outside reviews): the direction itself, said here, stood twice on one
      // screen with the buy chapter's "How to take it"; "2 capsules a day" read as a contradiction
      // of it; and "One bottle, one month." held for 2 a day only. No-break spaces: a phone never
      // ends a line on "a" or "At".
      title: "One bottle, one to two months.",
      lead: "Two capsules make a\u00a0full serving. At\u00a0one a\u00a0day, a\u00a0bottle lasts two months.",
    },
    buy: {
      scene: {
        ...turmerificArt.scene,
        alt: "A turmeric plant in flower painted in watercolor, gold slices of its root at its foot",
      },
    },
    supply: turmerificArt.capsules,
    // The 45 days and the refund again at the page's last Add to cart (November 26, 2026).
    buyPromise: true,
  },
  related: ["nuricell", "green-bee-propolis", "advanced-opc", "nature-calm"],
};

export default turmerific;
