// Adds one catalog string for Green Bee Propolis's round four (November 28, 2026): the
// scientists' credit. It now also stands under the opening's first Add to cart (Mo: "Your
// picks"), where an English line beside translated ones would read as a slip in the four other
// languages. Until now the line had no key, so it showed in English under the last Add to cart
// in every language. Turmerific's credit is the same sentence, so its last line is translated
// too. DRAFT translation, not native-reviewed. The names follow each catalog's own habit
// ("刘健康博士" in Simplified Chinese; Dr. Wang's name stays in Latin letters everywhere: no
// other spelling of it is on record). Key m1293: main left m1291 to m1299 free for this page.
// hken.json stays {} (/hken redirects to /cns). Run from the repo root:
//   node reference/ink-pages/propolis/translations-propolis-round4.cjs
// Row order: [key, en, cns (Simplified Chinese), kr, vn, jp]
const fs = require("node:fs");
const entries = [
  [
    "m1293",
    "Developed under the direction and guidance of Dr. Jiankang Liu and Dr. Iris Wang.",
    // No-break spaces keep each name whole and with its title (a phone broke "Iris Wang / 박사").
    "在刘健康博士与Iris Wang博士的指导下开发。",
    "Jiankang Liu 박사와 Iris Wang 박사의 지도 아래 개발했습니다.",
    "Được phát triển dưới sự chỉ đạo và hướng dẫn của Tiến sĩ Jiankang Liu và Tiến sĩ Iris Wang.",
    "Jiankang Liu博士とIris Wang博士の指導のもとで開発しました。",
  ],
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
