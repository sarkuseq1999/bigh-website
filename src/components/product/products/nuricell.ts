import { nuricellArt } from "../ink/nuricell-art";
import { questionsArt } from "../ink/questions-art";
import type { ProductPage } from "../product-types";
import { studies } from "./studies";
import { summaries } from "./summaries";

const nuricellSummary = summaries.find((item) => item.slug === "nuricell")!;

// NuriCell. Approved copy (BRAND-CHEATSHEET.md): headline, purpose, highlights, credit, the "why"
// lines and Dr. Liu's section. Label facts: the 2019 label, confirmed current by Mo on
// September 24, 2026. The ingredient roles and the FAQ are drafts to workshop with Mo.
const nuricell: ProductPage = {
  ...nuricellSummary,
  eyebrow: "Our flagship formula",
  headlineLines: ["Stay sharp.", "Live fully."],
  purpose:
    "Our flagship supplement focuses on the health of your mitochondria—the tiny power plants that supply energy for your brain and body.",
  highlights: ["Mitochondrial health", "Mental energy"],
  credit: "Formulated by Dr. Jiankang Liu.",
  accent: "#eaa43a",
  serving: {
    capsules: 3,
    perBottle: 90,
    days: 30,
    use: "Take 3 capsules once a day, with or after a meal.",
    supply: "90 vegetarian capsules · 30-day supply",
  },
  // No photo moment: the coast photo is a homepage image (Mo, September 25).
  why: {
    label: "Why cellular health matters",
    title: "Tiny power plants. A big part of your health.",
    // One line in place of three (Mo, October 26, 2026: the chapter was too much to read).
    lines: ["Inside many of your cells, mitochondria turn food into the energy you live on."],
    // The glass mitochondrion is a homepage image; a light bulb, off then on, made for this page.
    visual: {
      src: "/images/products/nuricell/why-bulb-off.webp",
      width: 2752,
      height: 1536,
      alt: "A glass light bulb on a dark background",
      lit: { src: "/images/products/nuricell/why-bulb-on.webp", width: 2752, height: 1536 },
    },
    facts: [
      { figure: 2, unit: "%", line: "Your brain is about 2% of your weight." },
      { figure: 20, unit: "%", line: "Yet it uses about 20% of your energy." },
    ],
    comparison: "About 20 watts, day and night. Like a light that never goes out.",
    source: "Brain energy figures: Raichle & Gusnard, PNAS 2002.",
  },
  ingredients: [
    {
      key: "alcar",
      name: "Acetyl-L-carnitine",
      form: "Acetyl-L-carnitine hydrochloride",
      amount: 400,
      unit: "mg",
      role: "A form of carnitine. Carnitine carries fats into your mitochondria, where they are turned into energy.",
    },
    {
      key: "creatine",
      name: "Creatine",
      form: "Creatine monohydrate",
      amount: 400,
      unit: "mg",
      role: "Helps your cells keep a quick reserve of energy.",
    },
    {
      key: "ala",
      name: "Alpha-lipoic acid",
      form: "Alpha-lipoic acid",
      amount: 200,
      unit: "mg",
      role: "Helps your mitochondria turn food into energy. It also works as an antioxidant.",
    },
    {
      key: "choline",
      name: "Choline",
      form: "Choline bitartrate",
      amount: 100,
      unit: "mg",
      role: "Your body uses it to make acetylcholine, a messenger between nerve cells.",
    },
  ],
  otherIngredients:
    "Other ingredients: rice flour, silicon dioxide and magnesium stearate. Capsule: hypromellose and titanium dioxide.",
  // The ink page shows the same two lines as a card (Mo picked the tidier chapter, October 26, 2026).
  labelCard: [
    { term: "Other ingredients", value: "Rice flour, silicon dioxide and magnesium stearate" },
    { term: "Capsule", value: "Hypromellose and titanium dioxide" },
  ],
  studies: studies([
    "11854529/",
    "11854487/",
    "17605107/",
    "29704637/",
    "19664690/",
    "12598816/",
    "12804452/",
  ]),
  people: [
    {
      name: "Dr. Jiankang Liu",
      title: "Chief Scientific Advisor, BiGH",
      photo: {
        src: "/images/jiankang-liu.jpg",
        width: 512,
        height: 768,
        alt: "Portrait of Dr. Jiankang Liu",
      },
      // The view west (Mo picked A2, October 26, 2026): his portrait on the Berkeley hills over the
      // bay, the Golden Gate in the fog; the words tell where his work on two of NuriCell's
      // nutrients was done. Liu et al., PNAS 2002 (PMID 11854529): first author at UC Berkeley,
      // Bruce Ames senior; old rats fed acetyl-L-carnitine and/or R-alpha-lipoic acid. His years in
      // Ames's laboratory were 1994-1997 (science-content.ts), so the study is told as published.
      painting: {
        ...nuricellArt.liuBerkeley,
        alt: "A portrait painting of Dr. Jiankang Liu on a hill above San Francisco Bay, the Golden Gate in the fog, painted in ink and color",
      },
      paintingPhone: nuricellArt.liuBerkeleyPhone,
      lead: "At UC Berkeley, he studied two of NuriCell’s nutrients together.",
      lines: [
        "His study from Bruce Ames’s laboratory, published in 2002, gave acetyl-L-carnitine and alpha-lipoic acid to older animals. Both are in NuriCell, which he formulated.",
      ],
      note: "An animal study, not a test of NuriCell.",
    },
  ],
  faq: [
    {
      question: "How do I take NuriCell?",
      answer: "Take 3 capsules once a day, with or after a meal.",
      art: questionsArt.nuricell.take,
    },
    {
      question: "How long does one bottle last?",
      answer: "Each bottle holds 90 vegetarian capsules: a 30-day supply at 3 capsules a day.",
      art: questionsArt.nuricell.month,
    },
    {
      question: "What is the capsule made of?",
      answer:
        "The capsule is vegetarian: hypromellose, with titanium dioxide for its white color. The other ingredients are rice flour, silicon dioxide and magnesium stearate.",
      art: questionsArt.nuricell.capsule,
    },
    // Where it is made: Mo confirmed on September 25, 2026 that BiGH's products are made in
    // California by a GMP-certified maker (about-content.ts says it the same way).
    {
      question: "Where is NuriCell made?",
      answer:
        "In California, by a GMP-certified manufacturer. GMP means Good Manufacturing Practice: the rules for making supplements with care.",
      art: questionsArt.nuricell.made,
    },
    {
      question: "Has NuriCell itself been tested in a clinical trial?",
      answer:
        "The research we share is about NuriCell’s ingredients, not the finished product. Each study says whether it was done in people or in animals.",
      art: questionsArt.nuricell.studied,
    },
    {
      question: "Can I take it with medicines or other supplements?",
      answer: "Ask your doctor first, especially if you have a health condition or take medicines.",
      art: questionsArt.nuricell.doctor,
    },
    {
      question: "Can I take NuriCell during pregnancy?",
      answer: "No. The label advises not to take it if you are pregnant or breastfeeding.",
      art: questionsArt.nuricell.pregnancy,
    },
    // The 45 days as the returns page and the Support page state them (legal-content.ts,
    // support-content.ts): a full refund, no questions asked; shipping costs are not refunded.
    {
      question: "What if NuriCell isn’t right for me?",
      answer:
        "You have 45 days to decide. If it isn’t right for you, send it back for a full refund, no questions asked. Shipping costs aren’t refunded.",
      art: questionsArt.nuricell.refund,
    },
  ],
  caution:
    "As with any supplement, ask your doctor before taking NuriCell, especially if you have a health condition. Do not take if pregnant or breastfeeding. Keep out of reach of children.",
  notes: {
    label: "Amounts per serving of 3 capsules, as printed on the NuriCell label.",
    science:
      "Each line describes what the nutrient does in the body in general. Ingredient research does not establish the effects of the finished product.",
    research: "These studies are about NuriCell’s ingredients, not the finished product.",
    fda: "These statements have not been evaluated by the Food and Drug Administration. This product is not intended to diagnose, treat, cure, or prevent any disease.",
  },
  signature: "capsule",
  // Drafts (September 28, 2026). Sources: Liu et al. and Hagen et al., PNAS 2002 (old-animal
  // studies: the pair "most effective" / "more than either compound alone"); acetyl-L-carnitine
  // as an acetyl donor for acetylcholine (review, Expert Rev Neurother 2013).
  synergy: {
    title: "Why these four work together",
    // Said once, at the chapter's end, for the ingredients and the pairs (it took in notes.science on
    // the ink page, October 26, 2026).
    note: "How each nutrient works in the body in general, and what researchers have studied. Ingredient research does not establish the effects of NuriCell itself.",
    links: [
      {
        from: "alcar",
        to: "ala",
        title: "Fuel in, energy out",
        gold: "lights",
        line: "Acetyl-L-carnitine carries fuel into your mitochondria. Alpha-lipoic acid helps turn it into energy, and helps clear the wear that making energy leaves behind.",
        evidence:
          "In Dr. Liu’s 2002 animal studies, the two together did more than either one alone.",
      },
      {
        from: "ala",
        to: "creatine",
        title: "Energy on hand",
        gold: "stores",
        line: "Creatine keeps some of that energy in reserve, ready for the moments your brain and muscles need it fast.",
      },
      {
        from: "choline",
        to: "alcar",
        title: "Two halves of a messenger",
        gold: "joins",
        line: "Your body joins choline with an acetyl group, which acetyl-L-carnitine can supply, to make acetylcholine, a messenger between nerve cells.",
      },
    ],
  },
  related: ["green-bee-propolis", "advanced-opc", "turmerific", "nature-calm"],
  // The ink page (Mo, October 9, 2026; spec docs/superpowers/specs/2026-10-09-nuricell-ink-design.md).
  ink: {
    why: {
      unlit: nuricellArt.lanternUnlit,
      lit: nuricellArt.lanternLit,
      alt: "A lighthouse on the California coast whose light comes on, painted in watercolor",
    },
    // The capsule pulled open, gold leaf rising from between its halves: no powder heaps since
    // November 26, 2026 (they read as drugs; nuricell-gold.ts carries the picture and the leaf).
    inside: {
      ...nuricellArt.capsule,
      alt: "A white capsule pulled open, flakes of gold leaf rising from between its two halves, painted in watercolor",
    },
    research: {
      ...nuricellArt.books,
      alt: "Seven clothbound books on a sunlit sill, with a live oak and the Berkeley hills beyond.",
    },
    // Chapter 6 (Mo picked 2 of round 3, October 27, 2026; mockups
    // reference/ink-pages/mockups/nuricell-daily/): "3 capsules a day" was too thin for a chapter
    // and the buy box right under it says it, so the chapter says what has stayed the same. "About
    // 20 years" is Mo's "almost 20-something years" (BRAND-CHEATSHEET.md): no start year is on file.
    daily: {
      picture: {
        ...nuricellArt.rings,
        alt: "The cut end of a young redwood log, one ring about 20 years in from the bark laid in gold leaf, painted in watercolor",
      },
      story: {
        title: "The same formula for about 20 years.",
        lead: "Dr. Liu chose its four nutrients. We haven’t changed them since.",
        note: "The gold ring is about 20 years ago. Each ring outside it is a year with the same four: acetyl-L-carnitine, creatine, alpha-lipoic acid and choline.",
      },
    },
    // The real bottle in a patch of the opening's bluff, dry grass and poppies (November 26, 2026):
    // the black brush stroke under it was the page's last heavy ink.
    buy: {
      scene: {
        ...nuricellArt.scene,
        alt: "Dry summer grass and California poppies, painted in watercolor",
      },
    },
    supply: nuricellArt.capsulePair,
    // The 45 days and the refund again at the page's last Add to cart (November 26, 2026).
    buyPromise: true,
  },
};

export default nuricell;
