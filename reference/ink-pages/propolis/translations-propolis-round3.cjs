// Adds the two new catalog strings of Green Bee Propolis's round three (November 27, 2026) to
// the five catalogs: the "What's inside" heading ("one main ingredient", over a card that lists
// the other ingredients) and the opening card's "1 capsule a day" (it sits under the price on a
// desktop, where "1 a day" could be read as a dollar a day). DRAFT translation, not
// native-reviewed. In the four other languages the card's line already names the capsule, so
// its translation is the one "{count} a day" gives. Keys m1291 and m1292: main left m1291 to
// m1299 free for this page. hken.json stays {} (/hken redirects to /cns). Run from the repo root:
//   node reference/ink-pages/propolis/translations-propolis-round3.cjs
// Row order: [key, en, cns (Simplified Chinese), kr, vn, jp]
const fs = require("node:fs");
const entries = [
  [
    "m1291",
    "Inside every capsule, one main ingredient.",
    "每粒胶囊，只有一种主要成分。",
    "캡슐 하나에 주성분 하나.",
    "Mỗi viên nang, một thành phần chính.",
    "1カプセルに、主成分はひとつ。",
  ],
  ["m1292", "1 capsule a day", "每日1粒", "하루 1캡슐", "1 viên mỗi ngày", "1日1カプセル"],
];
const path = "src/i18n/copy-keys.json";
const keys = JSON.parse(fs.readFileSync(path, "utf8"));
const locales = ["en", "cns", "kr", "vn", "jp"];
const catalogs = locales.map((l) => JSON.parse(fs.readFileSync("messages/" + l + ".json", "utf8")));
const taken = new Set(Object.values(keys));
for (const [key, ...row] of entries) {
  if (keys[row[0]] === undefined && taken.has(key)) throw new Error(key + " is taken");
  keys[row[0]] = keys[row[0]] ?? key;
  row.forEach((value, i) => {
    catalogs[i].Copy[keys[row[0]]] = value;
  });
  console.log(keys[row[0]] + " " + row[0]);
}
fs.writeFileSync(path, JSON.stringify(keys, null, 2) + "\n");
locales.forEach((l, i) =>
  fs.writeFileSync("messages/" + l + ".json", JSON.stringify(catalogs[i], null, 2) + "\n"),
);
