import { propolisArt } from "../ink/propolis-art";
import { questionsArt } from "../ink/questions-art";
import type { ProductPage, ProductStudy } from "../product-types";
import { studies } from "./studies";
import { summaries } from "./summaries";

const propolisSummary = summaries.find((item) => item.slug === "green-bee-propolis")!;

const P = "https://pubmed.ncbi.nlm.nih.gov/";

// Studies checked on PubMed on September 29, 2026 (abstracts read; full text where free), beside
// the two propolis reviews from the homepage's checked list. Titles and notes are drafts for Mo.
const moreStudies: ProductStudy[] = [
  {
    year: "2004",
    kind: "Lab study",
    title: "Artepillin C, traced to the alecrim shrub",
    journal: "J Agric Food Chem",
    note: "Researchers found artepillin C in both green propolis and the resin of alecrim, the shrub the bees gather from. It was the most plentiful compound measured in each.",
    url: `${P}14995105/`,
  },
  {
    year: "2005",
    kind: "Field study",
    title: "Watching bees gather the resin",
    journal: "Evid Based Complement Alternat Med",
    note: "In Minas Gerais, researchers watched bees snip resin from alecrim shoot tips and pack it on their legs, then found traces of the shrub in the propolis.",
    url: `${P}15841282/`,
  },
  {
    year: "2016",
    kind: "Human trial",
    title: "Antioxidant markers over 18 weeks",
    journal: "Int J Environ Res Public Health",
    // The amounts stand beside what one capsule holds, so no reader takes a trial's result for
    // one capsule's (an outside review, November 27, 2026). Checked that day: 900 mg/day here
    // (PubMed abstract); 0.83 g in the 2018 trial (its abstract; "0.83 g/day" in the American
    // Botanical Council's HerbClip summary of the paper); the 2021 abstract gives no amount.
    note: "65 adults with type 2 diabetes took 900 mg of Brazilian green propolis a day, or none. Antioxidant markers in the blood improved; blood sugar did not change. One Green Bee Propolis capsule holds 200 mg.",
    url: `${P}27187435/`,
  },
  {
    year: "2018",
    kind: "Human trial",
    title: "Two years in older adults",
    journal: "J Alzheimers Dis",
    note: "60 adults, average age 73, living at high altitude took 830 mg of Brazilian green propolis a day or a placebo for two years. Scores on a memory and thinking test held up better with propolis. One small study; one Green Bee Propolis capsule holds 200 mg.",
    url: `${P}29630549/`,
  },
  {
    year: "2021",
    kind: "Human trial",
    title: "Artepillin C reaches the blood",
    journal: "J Sci Food Agric",
    note: "133 healthy adults took Brazilian green propolis or a placebo each day. Artepillin C showed up in the blood of almost everyone taking propolis, and of no one taking the placebo.",
    url: `${P}33543484/`,
  },
];

// Green Bee Propolis (September 29, 2026). Approved copy (BRAND-CHEATSHEET.md, September 21): the
// headline and the description. Everything else is a draft for Mo. Label facts (serving, amount,
// other ingredients, directions, caution): the 2019 label, from the old site's bottle pictures
// (old-storage/previous-site/.../2019/03/1140_1183_propolis_2-1.png and 3-1.png), confirmed
// current by Mo on September 29, 2026.
const greenBeePropolis: ProductPage = {
  ...propolisSummary,
  eyebrow: "Made by bees",
  // The opening's name as a lockup (Mo, October 16, 2026): "Green" | "Bee" over "Propolis".
  nameLockup: { left: "Green", right: ["Bee", "Propolis"] },
  // The full approved headline (Mo, September 29: "2B", over a shorter two-line draft).
  headlineLines: ["Distinctive green propolis", "from Minas Gerais, Brazil."],
  purpose:
    "Bees produce this green propolis from local plant resins. Its characteristic compounds include artepillin C—one reason researchers study Brazilian green propolis for its antioxidant properties.",
  highlights: ["Minas Gerais, Brazil", "Artepillin C"],
  // The range credit (BRAND-CHEATSHEET.md, September 28, as the Science page shows), placed under
  // Add to cart (Mo, October 2, 2026, with Turmerific's: "Propolis yes"). "Dr.\u00a0" keeps each
  // title on the same line as its name.
  credit:
    "Developed under the direction and guidance of Dr.\u00a0Jiankang Liu and Dr.\u00a0Iris Wang.",
  accent: "#d9a21b",
  serving: {
    capsules: 1,
    perBottle: 60,
    days: 60,
    use: "Take 1 capsule a day.",
    supply: "60 vegetarian capsules · 60-day supply",
    // On the opening card this line sits under the price on a desktop, where "1 a day" under
    // "$36" could be read as a dollar a day (an outside review, November 27, 2026).
    perDay: "1 capsule a day",
  },
  // Drafts (September 29, 2026). Sources: resin gathering, Teixeira et al., Evid Based Complement
  // Alternat Med 2005 (bees in Minas Gerais took 7 minutes on average from starting to collect to
  // packing a resin load on the leg); hive use, Simone-Finstrom et al., Insects 2017 (bees line the
  // hive's walls with propolis and seal cracks); artepillin C in the shrub's resin, Park et al.,
  // J Agric Food Chem 2004. The picture is a render made for this chapter (see its sidecar in
  // reference/product-pages/green-bee-propolis/originals/).
  why: {
    label: "Why green propolis",
    title: "Gathered by bees, from one Brazilian shrub.",
    // Since November 27, 2026 the chapter answers its own title (an outside review: it said how
    // bees make propolis, never why this one is green or how it differs): in Europe the resin
    // comes mainly from poplar buds; here bees collect young, chlorophyll-containing buds and
    // unexpanded leaves of alecrim, which is why the propolis is green (Salatino, Teixeira, Negri
    // and Message, Evid Based Complement Alternat Med 2005, PubMed 15841276; full text read).
    // Artepillin C is called what it is, a plant compound, the one time it is introduced.
    lines: [
      "Bees make propolis from the resin they gather from plants. They line their hive with it and seal its cracks.",
      "In Europe, that resin comes mostly from poplar buds. In Minas Gerais, bees snip it from the shoot tips of one shrub, alecrim-do-campo, and carry it home on their legs.",
      "The tips they take are young and still green, which is why this propolis is green. Their resin carries artepillin C, a plant compound green propolis is known for.",
    ],
    visual: {
      src: "/images/products/green-bee-propolis/why-bee-off.webp",
      width: 2752,
      height: 1536,
      alt: "A honeybee gathering resin at the green shoot tip of a shrub, on a dark background",
      lit: {
        src: "/images/products/green-bee-propolis/why-bee-on.webp",
        width: 2752,
        height: 1536,
      },
    },
    facts: [
      { figure: 7, unit: "", line: "Minutes, on average, for one bee to gather a load of resin." },
    ],
    source:
      // Each citation on one line ("Park et" / "al. 2004." read as a slip): no-break spaces.
      "Sources: Teixeira et\u00a0al.\u00a02005 (Minas\u00a0Gerais); Salatino et\u00a0al.\u00a02005; Simone-Finstrom et\u00a0al.\u00a02017; Park et\u00a0al.\u00a02004.",
  },
  ingredients: [
    {
      key: "propolis",
      name: "Green propolis extract",
      form: "Green Bee Propolis Extract",
      amount: 200,
      unit: "mg",
      // One sentence since November 27, 2026: its second ("Green propolis is known for artepillin
      // C, a compound in that resin.") was the Why chapter's last line turned round, one screen
      // after it.
      role: "Made by bees from the resin of alecrim, a shrub that grows in Minas Gerais.",
    },
  ],
  // "One ingredient" stood right over the card that lists rice flour and the rest (two outside
  // reviews read it as a slip). The label's own split: one propolis extract, then "Other
  // ingredients".
  insideTitle: "Inside every capsule, one main ingredient.",
  // The 2019 label spells it "silicone dioxide"; the web page of that year listed a plain
  // hydroxypropyl methylcellulose capsule. The bottle's own panel is followed here.
  otherIngredients:
    "Other ingredients: rice flour, silicon dioxide and magnesium stearate. Capsule: hypromellose, titanium dioxide and yellow iron oxide.",
  // The ink page shows the label's other lines as a card (November 26, 2026), as NuriCell's does:
  // three grey notes under one ingredient read as loose ends. Every line is on the 2019 label
  // (its supplement facts panel, its side badges "NON GMO" and "GLUTEN FREE", "MADE IN U.S.A.").
  // Left out on purpose: the label's "VEGAN" badge (propolis is made by bees; the capsule itself
  // is vegetarian) and "No artificial flavor, color..." (the capsule is colored with titanium
  // dioxide and yellow iron oxide).
  labelCard: [
    { term: "Other ingredients", value: "Rice flour, silicon dioxide and magnesium stearate" },
    {
      term: "Capsule",
      value: "Vegetarian: hypromellose, titanium dioxide and yellow iron oxide",
    },
    { term: "Dietary", value: "Non-GMO and gluten free" },
    { term: "Made in", value: "U.S.A., with propolis from Brazil" },
  ],
  studies: [...moreStudies, ...studies(["33152464/", "34444688/"])],
  // One ingredient, so not "The research on the ingredients"; its numbered label over it already
  // says "The research". Seven is the length of `studies` (qa_propolis_ink checks the two agree).
  researchTitle: "Seven studies, in plain words.",
  people: [],
  // The order (November 26, 2026): the questions open on their first answer, and "Take 1
  // capsule a day" is already said three times above them, so they open on what the page has
  // not said yet (the bee allergy, the trial), and end on the two practical ones.
  faq: [
    {
      question: "I’m allergic to bee products. Can I take it?",
      answer:
        "Propolis is made by bees. The label advises caution if you are allergic to bee products, so ask your doctor first.",
      art: questionsArt.propolis.bees,
    },
    {
      question: "Has Green Bee Propolis itself been tested in a clinical trial?",
      answer:
        "The research we share is about propolis, most of it Brazilian green propolis, not the finished product. Each study says what kind of study it was.",
      art: questionsArt.propolis.studied,
    },
    {
      question: "What is the capsule made of?",
      answer:
        "The capsule is vegetarian: hypromellose, which is made from plant cellulose, with titanium dioxide and yellow iron oxide for its color. The other ingredients are rice flour, silicon dioxide and magnesium stearate.",
      art: questionsArt.propolis.capsule,
    },
    {
      question: "Can I take it during pregnancy?",
      answer: "No. The label advises not to take it if you are pregnant or breastfeeding.",
      art: questionsArt.propolis.pregnancy,
    },
    {
      question: "How do I take Green Bee Propolis?",
      answer: "Take 1 capsule a day, or as your healthcare professional advises.",
      art: questionsArt.propolis.take,
    },
    {
      question: "How long does one bottle last?",
      answer: "Each bottle holds 60 vegetarian capsules: a 60-day supply at 1 capsule a day.",
      art: questionsArt.propolis.month,
    },
  ],
  caution:
    "As with any supplement, ask your doctor before taking Green Bee Propolis, especially if you have a health condition. Do not take if pregnant or breastfeeding. Use with caution if you are allergic to bee products. Keep out of reach of children.",
  notes: {
    label: "Amount per serving of 1 capsule, as printed on the Green Bee Propolis label.",
    // Under the label card since November 26, 2026: "Each line describes what the ingredient
    // does in general." before it read as if it spoke of the card's lines (rice flour...), and
    // the one ingredient's line says where it comes from, not what it does.
    science: "Ingredient research does not establish the effects of the finished product.",
    research:
      "These studies are about propolis, not the finished product. Each one says what kind of study it was.",
    fda: "These statements have not been evaluated by the Food and Drug Administration. This product is not intended to diagnose, treat, cure, or prevent any disease.",
  },
  related: ["nuricell", "advanced-opc", "turmerific", "nature-calm"],
  // The ink page (Mo, October 13-14, 2026; paintings and picks in reference/ink-pages/propolis/).
  // Alt texts are drafts for Mo.
  ink: {
    why: {
      unlit: propolisArt.hiveOpen,
      lit: propolisArt.hiveGold,
      spread: propolisArt.hiveSpread,
      alt: "An old tree where wild bees live, its cracks filling with gold, painted in watercolor and gold leaf",
    },
    inside: {
      ...propolisArt.resin,
      alt: "Pieces of raw green propolis in a small dish, one yellow capsule beside it, painted in watercolor",
    },
    research: {
      ...propolisArt.specimen,
      alt: "A sprig of alecrim pressed on a botanist’s specimen sheet, painted in watercolor",
    },
    // "Take 1 capsule a day" alone was thin for a chapter (the buy box under it and the first
    // question say it too; Mo found the same on NuriCell, October 27, 2026). Since November 26,
    // 2026 it carries what the page said nowhere else: the label's direction in full, what a day
    // costs (from the shop's price, never typed here) and how to keep the bottle.
    daily: {
      picture: {
        ...propolisArt.mug,
        alt: "A mug of tea with one yellow capsule beside it, painted in watercolor",
      },
      lead: "Take 1 capsule a day, or as your healthcare professional advises.",
      costLine: "A day, at {price} a bottle.",
      note: "Store in a cool, dry place.",
    },
    buy: {
      scene: {
        ...propolisArt.scene,
        alt: "Sprigs of alecrim and fallen golden ipê blossoms painted in watercolor, a bee flying above",
      },
    },
    supply: propolisArt.capsule,
    // The 45 days and the refund again at the page's last Add to cart (November 26, 2026).
    buyPromise: true,
  },
};

export default greenBeePropolis;
