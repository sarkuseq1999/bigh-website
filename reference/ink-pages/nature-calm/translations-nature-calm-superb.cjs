// Adds the strings of Nature Calm's November 26, 2026 launch pass to the five catalogs: the two
// ingredient groups' headings, the label card's values, the research heading, the daily chapter's
// lead and the science note under the card (the same kinds of lines Green Bee Propolis's pass
// translated; the page's questions, study notes and ingredient lines are English in every language,
// so the two new questions stay English beside them). DRAFT translation, not native-reviewed: the
// site's understated voice, no new claims. Keys from m1400 up, clear of the other product pages'
// passes being built the same day (they take the next free keys from m1290). Round two (the same
// day) reworded two lines; their earlier English keys are taken out first (`retired`), so no
// catalog keeps a line the page no longer shows. Run from the repo root:
//   node reference/ink-pages/nature-calm/translations-nature-calm-superb.cjs
// Row order: [en, cns (Simplified Chinese), kr, vn, jp]
const fs = require("node:fs");
const entries = [
  [
    "Eight ingredients at the heart of the formula",
    "配方核心的八种成分",
    "포뮬러의 중심이 되는 여덟 가지 성분",
    "Tám thành phần cốt lõi của công thức",
    "処方の中心となる8つの成分",
  ],
  [
    "Vitamins A, C and E, six B vitamins (B1, B3, B5, B6, B12 and folate) and calcium.",
    "维生素 A、C 和 E，六种 B 族维生素（B1、B3、B5、B6、B12 和叶酸），以及钙。",
    "비타민 A, C, E와 비타민 B군 여섯 가지(B1, B3, B5, B6, B12, 엽산), 그리고 칼슘.",
    "Vitamin A, C và E, sáu loại vitamin nhóm B (B1, B3, B5, B6, B12 và folate) cùng canxi.",
    "ビタミンA・C・E、6種のビタミンB群（B1、B3、B5、B6、B12、葉酸）、そしてカルシウム。",
  ],
  ["Show their amounts", "查看含量", "함량 보기", "Xem hàm lượng", "含有量を見る"],
  ["Hide their amounts", "收起含量", "함량 숨기기", "Ẩn hàm lượng", "含有量を閉じる"],
  [
    "With nine vitamins and calcium",
    "另含九种维生素和钙",
    "여기에 비타민 아홉 가지와 칼슘",
    "Cùng chín loại vitamin và canxi",
    "さらに9種のビタミンとカルシウム",
  ],
  [
    "Rice flour, silicon dioxide, magnesium stearate and cellulose",
    "米粉、二氧化硅、硬脂酸镁和纤维素",
    "쌀가루, 이산화규소, 스테아린산마그네슘, 셀룰로스",
    "Bột gạo, silic dioxit, magie stearat và cellulose",
    "米粉、二酸化ケイ素、ステアリン酸マグネシウム、セルロース",
  ],
  ["Vegetable cellulose", "植物纤维素", "식물성 셀룰로스", "Cellulose thực vật", "植物性セルロース"],
  [
    "Seven studies on stress and the ingredients.",
    "关于压力和成分的七项研究。",
    "스트레스와 성분에 관한 연구 일곱 편.",
    "Bảy nghiên cứu về căng thẳng và các thành phần.",
    "ストレスと成分に関する7つの研究。",
  ],
  [
    "Take 3 capsules once\u00a0a\u00a0day, with\u00a0or\u00a0after\u00a0a\u00a0meal, or\u00a0as\u00a0your\u00a0healthcare professional\u00a0advises.",
    "每日一次，每次 3 粒，随餐或餐后服用，或遵医嘱。",
    "하루 한 번 3캡슐을 식사와 함께 또는 식후에 드시거나, 전문 의료인의 안내에 따라 드세요.",
    "Uống 3 viên mỗi ngày một lần, trong hoặc sau bữa ăn, hoặc theo hướng dẫn của chuyên gia y tế.",
    "1日1回3カプセルを、食事と一緒に、または食後にお飲みください。医療専門家の指示がある場合はそれに従ってください。",
  ],
  [
    "Each ingredient’s line describes it in general. Ingredient research does not establish the effects of the finished product.",
    "每种成分的说明只是一般性介绍。成分研究并不能证明成品的功效。",
    "각 성분 설명은 일반적인 내용입니다. 성분에 관한 연구가 완제품의 효과를 입증하는 것은 아닙니다.",
    "Dòng mô tả mỗi thành phần chỉ mang tính chung. Nghiên cứu về thành phần không khẳng định tác dụng của sản phẩm hoàn chỉnh.",
    "各成分の説明は一般的な内容です。成分に関する研究は、最終製品の効果を示すものではありません。",
  ],
  // November 27, 2026: the buy scene's new painting (meadow grass, no lavender).
  [
    "Tall grass in a high Sierra meadow, painted in watercolor",
    "内华达山脉高山草甸上的高草，水彩绘成。",
    "시에라네바다 고산 초원의 키 큰 풀을 수채로 그린 그림.",
    "Cỏ cao trên một đồng cỏ núi cao Sierra, vẽ bằng màu nước.",
    "シエラネバダの高原の草地に伸びる草を水彩で描いた絵。",
  ],
];
const retired = [
  "Rows of lavender in a California field, painted in watercolor",
  "Eight nutrients at the heart of the formula",
  "Take 3 capsules once a day, with or after a meal, or as your healthcare professional advises.",
  "Take 3 capsules once a day, with or after a meal, or as your\u00a0healthcare professional advises.",
];
const path = "src/i18n/copy-keys.json";
const keys = JSON.parse(fs.readFileSync(path, "utf8"));
const locales = ["en", "cns", "kr", "vn", "jp"];
const catalogs = locales.map((l) => JSON.parse(fs.readFileSync("messages/" + l + ".json", "utf8")));
for (const text of retired) {
  const key = keys[text];
  if (!key) continue;
  delete keys[text];
  catalogs.forEach((catalog) => delete catalog.Copy[key]);
}
const used = new Set(Object.values(keys));
let next = 1400;
const added = [];
for (const row of entries) {
  let key = keys[row[0]];
  if (!key) {
    while (used.has("m" + next)) next++;
    key = "m" + next++;
    used.add(key);
  }
  keys[row[0]] = key;
  added.push(key + " " + row[0]);
  row.forEach((value, i) => {
    catalogs[i].Copy[key] = value;
  });
}
fs.writeFileSync(path, JSON.stringify(keys, null, 2) + "\n");
locales.forEach((l, i) =>
  fs.writeFileSync("messages/" + l + ".json", JSON.stringify(catalogs[i], null, 2) + "\n"),
);
console.log(added.join("\n"));
