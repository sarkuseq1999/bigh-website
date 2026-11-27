// Adds the strings of Green Bee Propolis's November 26, 2026 pass to the five catalogs: the
// research heading, the "Also on the label" card (NuriCell's card uses four of the same strings,
// which were English in every language until now), the daily chapter's lead, cost line and
// storage line. DRAFT translation, not native-reviewed: the site's understated voice, no new
// claims. hken.json stays {} (/hken redirects to /cns). Run from the repo root:
//   node reference/ink-pages/propolis/translations-propolis-superb.cjs
// Row order: [en, cns (Simplified Chinese), kr, vn, jp]
const fs = require("node:fs");
const entries = [
  [
    "Seven studies, in plain words.",
    "七项研究，用平实的话讲。",
    "일곱 편의 연구, 쉬운 말로.",
    "Bảy nghiên cứu, bằng lời giản dị.",
    "7つの研究を、わかりやすい言葉で。",
  ],
  ["Also on the label", "标签上还写着", "라벨에 함께 적힌 내용", "Cũng có trên nhãn", "ラベルにはほかに"],
  ["Other ingredients", "其他成分", "기타 성분", "Thành phần khác", "その他の成分"],
  [
    "Rice flour, silicon dioxide and magnesium stearate",
    "米粉、二氧化硅和硬脂酸镁",
    "쌀가루, 이산화규소, 스테아린산마그네슘",
    "Bột gạo, silic dioxit và magie stearat",
    "米粉、二酸化ケイ素、ステアリン酸マグネシウム",
  ],
  ["Capsule", "胶囊", "캡슐", "Vỏ nang", "カプセル"],
  [
    "Vegetarian: hypromellose, titanium dioxide and yellow iron oxide",
    "素食胶囊：羟丙甲纤维素、二氧化钛和黄色氧化铁",
    "식물성: 히프로멜로스, 이산화티타늄, 황색산화철",
    "Dùng được cho người ăn chay: hypromellose, titan dioxit và oxit sắt vàng",
    "植物性：ヒプロメロース、二酸化チタン、黄色酸化鉄",
  ],
  ["Dietary", "饮食说明", "식이 정보", "Chế độ ăn", "食事面"],
  [
    "Non-GMO and gluten free",
    "非转基因，不含麸质",
    "Non-GMO, 글루텐 프리",
    "Không biến đổi gen, không chứa gluten",
    "非遺伝子組み換え、グルテンフリー",
  ],
  ["Made in", "产地", "제조국", "Sản xuất tại", "製造国"],
  [
    "U.S.A., with propolis from Brazil",
    "美国，蜂胶来自巴西",
    "미국 (프로폴리스 원료: 브라질)",
    "Hoa Kỳ, với keo ong từ Brazil",
    "アメリカ（プロポリスはブラジル産）",
  ],
  [
    "A mug of tea with one yellow capsule beside it, painted in watercolor",
    "一杯茶，旁边一粒黄色胶囊，以水彩绘成。",
    "차 한 잔과 그 옆의 노란 캡슐 하나를 수채로 그린 그림.",
    "Một cốc trà và một viên nang màu vàng bên cạnh, vẽ bằng màu nước.",
    "お茶の入ったマグと、その横の黄色いカプセルひとつを水彩で描いた絵。",
  ],
  [
    "A day, at {price} a bottle.",
    "每天，按每瓶 {price} 计。",
    "하루 기준, 한 병 {price}일 때.",
    "Mỗi ngày, với giá {price} một chai.",
    "1日あたり（1本 {price} の場合）。",
  ],
  ["{cost} a day", "每天 {cost}", "하루 {cost}", "{cost} mỗi ngày", "1日あたり {cost}"],
  [
    "Store in a cool, dry place.",
    "请存放于阴凉干燥处。",
    "서늘하고 건조한 곳에 보관하세요.",
    "Bảo quản nơi khô ráo, thoáng mát.",
    "涼しく乾燥した場所に保管してください。",
  ],
  [
    "Ingredient research does not establish the effects of the finished product.",
    "成分研究并不能证明成品的功效。",
    "성분에 관한 연구가 완제품의 효과를 입증하는 것은 아닙니다.",
    "Nghiên cứu về thành phần không khẳng định tác dụng của sản phẩm hoàn chỉnh.",
    "成分に関する研究は、最終製品の効果を示すものではありません。",
  ],
  [
    "Take 1 capsule a day, or as your healthcare professional advises.",
    "每日 1 粒，或遵医嘱。",
    "하루 1캡슐, 또는 전문 의료인의 안내에 따라 드세요.",
    "Uống 1 viên mỗi ngày, hoặc theo hướng dẫn của chuyên gia y tế.",
    "1日1カプセル、または医療専門家の指示に従ってお飲みください。",
  ],
];
const path = "src/i18n/copy-keys.json";
const keys = JSON.parse(fs.readFileSync(path, "utf8"));
const locales = ["en", "cns", "kr", "vn", "jp"];
const catalogs = locales.map((l) => JSON.parse(fs.readFileSync("messages/" + l + ".json", "utf8")));
let next = Math.max(...Object.values(keys).map((k) => Number(k.slice(1)))) + 1;
const added = [];
for (const row of entries) {
  const key = keys[row[0]] ?? "m" + next++;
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
console.log("next id m" + next);
