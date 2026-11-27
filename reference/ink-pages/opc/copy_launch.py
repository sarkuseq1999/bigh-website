"""Advanced OPC Formula's launch pass (November 26, 2026): its new lines into the catalogs.

usage: python -X utf8 reference/ink-pages/opc/copy_launch.py   (from the repository root)

Adds each new English line to src/i18n/copy-keys.json and its draft translations to the five
catalogs (en, kr, jp, cns, vn; not checked by native speakers). The page's body lines stay English
in every language, as the rest of the page's do; these are a heading, the label card's values and a
study's kind, the kinds of lines the other product pages translate. Keys m1400 and up (Green Bee
Propolis's pass took m1274-m1289 and NuriCell's m1300). Running it again changes nothing.
"""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
LINES = {
    "m1400": {
        "en": "Five studies, in plain words.",
        "kr": "다섯 편의 연구, 쉬운 말로.",
        "jp": "5つの研究を、わかりやすい言葉で。",
        "cns": "五项研究，用平实的话讲。",
        "vn": "Năm nghiên cứu, bằng lời giản dị.",
    },
    "m1401": {
        "en": "Rice flour, magnesium stearate and silica",
        "kr": "쌀가루, 스테아린산마그네슘, 실리카",
        "jp": "米粉、ステアリン酸マグネシウム、シリカ",
        "cns": "米粉、硬脂酸镁和二氧化硅",
        "vn": "Bột gạo, magie stearat và silica",
    },
    "m1402": {
        "en": "Vegetarian: hydroxypropyl methylcellulose (HPMC)",
        "kr": "식물성: 하이드록시프로필메틸셀룰로오스(HPMC)",
        "jp": "植物性：ヒドロキシプロピルメチルセルロース（HPMC）",
        "cns": "素食胶囊：羟丙基甲基纤维素（HPMC）",
        "vn": "Dùng được cho người ăn chay: hydroxypropyl methylcellulose (HPMC)",
    },
    "m1403": {
        "en": "Vegan, non-GMO and gluten free",
        "kr": "비건, Non-GMO, 글루텐 프리",
        "jp": "ヴィーガン、非遺伝子組み換え、グルテンフリー",
        "cns": "纯素，非转基因，不含麸质",
        "vn": "Thuần chay, không biến đổi gen, không chứa gluten",
    },
    "m1404": {
        "en": "U.S.A.",
        "kr": "미국",
        "jp": "アメリカ",
        "cns": "美国",
        "vn": "Hoa Kỳ",
    },
    "m1405": {
        "en": "Systematic review",
        "kr": "체계적 문헌고찰",
        "jp": "システマティックレビュー",
        "cns": "系统综述",
        "vn": "Tổng quan hệ thống",
    },
    "m1406": {
        "en": "{cost} a day, at {price} a bottle.",
        "kr": "하루 {cost}, 한 병 {price}일 때.",
        "jp": "1日 {cost}（1本 {price} の場合）。",
        "cns": "每天 {cost}，按每瓶 {price} 计。",
        "vn": "{cost} mỗi ngày, với giá {price} một chai.",
    },
    "m1407": {
        "en": "1 to 2 a day",
        "kr": "하루 1~2캡슐",
        "jp": "1日1〜2カプセル",
        "cns": "每日1至2粒",
        "vn": "1 đến 2 viên mỗi ngày",
    },
    "m1408": {
        "en": "Antioxidants: how they work in the body",
        "kr": "항산화 물질은 몸에서 어떻게 작용할까",
        "jp": "抗酸化物質は体の中でどう働くのか",
        "cns": "抗氧化物质在体内如何起作用",
        "vn": "Chất chống oxy hóa hoạt động thế nào trong cơ thể",
    },
}


def write(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


keys_path = ROOT / "src" / "i18n" / "copy-keys.json"
keys = json.loads(keys_path.read_text(encoding="utf-8"))
for key, line in LINES.items():
    owner = keys.get(line["en"])
    if owner not in (None, key):
        raise SystemExit(f"{line['en']!r} already has {owner}")
    taken = [text for text, k in keys.items() if k == key and text != line["en"]]
    if taken:
        raise SystemExit(f"{key} already names {taken[0]!r}")
    keys[line["en"]] = key
write(keys_path, keys)

for locale in ["en", "kr", "jp", "cns", "vn"]:
    path = ROOT / "messages" / f"{locale}.json"
    catalog = json.loads(path.read_text(encoding="utf-8"))
    for key, line in LINES.items():
        catalog["Copy"][key] = line[locale]
    write(path, catalog)
print("added", ", ".join(LINES))
