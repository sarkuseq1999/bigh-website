"""Turmerific's launch-pass strings (November 26, 2026) in the five catalogs. DRAFT translations, not
native-reviewed: the site's understated voice, no new claims. Only the lines that sit beside words
already translated (the label card, the research heading); the page's questions and chapter lines
are English in every language until a native pass, as before.

Turmerific's keys are m740-m779 (reference/ink-pages/turmerific/translations-turmerific.cjs), so new
keys start at m745, never at the highest key, and are written right after m744 in every file, so
this never collides with another page's new keys at the end of the catalogs.

usage (from the repo root): python -X utf8 reference/ink-pages/turmerific/translations_superb.py
"""

import json
from pathlib import Path

FIRST, LAST = 745, 779
LOCALES = ["en", "cns", "kr", "vn", "jp"]
# Row order: [en, cns (Simplified Chinese), kr, vn, jp]
ENTRIES = [
    [
        "Rice flour, vegetable oil powder, sunflower lecithin, stearic acid, maltodextrin, ascorbyl palmitate (vitamin C) and silicon dioxide",
        "大米粉、植物油粉、葵花籽卵磷脂、硬脂酸、麦芽糊精、抗坏血酸棕榈酸酯（维生素C）和二氧化硅",
        "쌀가루, 식물성 오일 분말, 해바라기 레시틴, 스테아르산, 말토덱스트린, 아스코빌 팔미테이트(비타민 C), 이산화규소",
        "Bột gạo, bột dầu thực vật, lecithin hướng dương, axit stearic, maltodextrin, ascorbyl palmitate (vitamin C) và silicon dioxit",
        "米粉、植物油粉末、ひまわりレシチン、ステアリン酸、マルトデキストリン、パルミチン酸アスコルビル（ビタミンC）、二酸化ケイ素",
    ],
    [
        "Vegetarian: vegetable cellulose",
        "素食胶囊：植物纤维素",
        "식물성: 식물성 셀룰로오스",
        "Dùng được cho người ăn chay: cellulose thực vật",
        "植物性：植物性セルロース",
    ],
    ["Seal", "认证标志", "인증 마크", "Dấu chứng nhận", "認証マーク"],
    [
        "Non-GMO Project Verified",
        "Non-GMO Project 非转基因认证",
        "Non-GMO Project 인증",
        "Được Non-GMO Project xác nhận",
        "Non-GMO Project 認証済み",
    ],
    [
        "Six studies, in\u00a0plain words.",
        "六项研究，用平实的话讲。",
        "여섯 편의 연구, 쉬운 말로.",
        "Sáu nghiên cứu, bằng lời giản dị.",
        "6つの研究を、わかりやすい言葉で。",
    ],
    # Round two (November 27, 2026, after an outside review of the live page): the inside heading
    # (the 1,000 mg is a serving of two capsules), worded as Green Bee Propolis's m1291.
    [
        "In every serving, one main ingredient.",
        "每份用量，只有一种主要成分。",
        "1회분에 주성분 하나.",
        "Mỗi khẩu phần, một thành phần chính.",
        "1回分に、主成分はひとつ。",
    ],
]

# Existing keys whose English changed: the 2015 Longvida study (shared with the homepage's research
# list and the Science page) now gives its dose, 400 mg a day (the abstract, read November 26, 2026),
# and since November 27 sets it beside Turmerific's capsule (500 mg), as the 2017 note does.
UPDATES = {
    "m511": [
        "Cox and colleagues gave 400 mg of the Longvida curcumin preparation a day, or a placebo, to 60 healthy adults aged 60 to 85 for four weeks and reported changes in attention, working memory and mood. The same preparation Turmerific uses, at less than one of its capsules a day; a small, short study.",
        "Cox 及同事让 60 名 60 至 85 岁的健康成年人每天服用 400 毫克 Longvida 姜黄素制剂或安慰剂，为期四周，报告了注意力、工作记忆和情绪的变化。这正是 Turmerific 所用的制剂，每日用量不到其一粒胶囊；研究规模小、时间短。",
        "Cox와 동료들은 60~85세 건강한 성인 60명에게 Longvida 커큐민 제제 하루 400mg 또는 위약을 4주간 주고 주의력, 작업 기억, 기분의 변화를 보고했습니다. Turmerific이 쓰는 것과 같은 제제로, 하루 양은 그 캡슐 한 알보다 적습니다. 작고 짧은 연구입니다.",
        "Cox và cộng sự cho 60 người trưởng thành khỏe mạnh từ 60 đến 85 tuổi dùng 400 mg chế phẩm curcumin Longvida mỗi ngày, hoặc giả dược, trong bốn tuần và báo cáo thay đổi về sự chú ý, trí nhớ làm việc và tâm trạng. Cùng chế phẩm Turmerific sử dụng, với lượng mỗi ngày ít hơn một viên của sản phẩm; một nghiên cứu nhỏ và ngắn.",
        "Cox らは 60〜85 歳の健康な成人 60 人に、Longvida クルクミン製剤を 1 日 400 mg、またはプラセボを 4 週間与え、注意力・作業記憶・気分の変化を報告しました。Turmerific が使うのと同じ製剤で、1 日の量はそのカプセル 1 粒より少なく、小規模かつ短期の研究です。",
    ],
}


def insert_after(mapping: dict, anchor: str, items: list[tuple[str, str]]) -> dict:
    """A copy of `mapping` with `items` placed right after the entry whose key or value is `anchor`
    (items already present are updated in place)."""
    out: dict = {}
    pending = [(k, v) for k, v in items if k not in mapping]
    updates = dict(items)
    for k, v in mapping.items():
        out[k] = updates.get(k, v)
        if anchor in (k, v):
            for nk, nv in pending:
                out[nk] = nv
    return out


root = Path(__file__).resolve().parents[3]
keys_path = root / "src/i18n/copy-keys.json"
keys = json.loads(keys_path.read_text(encoding="utf-8"))
catalogs = {l: json.loads((root / f"messages/{l}.json").read_text(encoding="utf-8")) for l in LOCALES}
used = set(keys.values())
nxt = FIRST
new_keys: list[tuple[str, str]] = []
for row in ENTRIES:
    key = keys.get(row[0])
    if not key:
        while f"m{nxt}" in used:
            nxt += 1
        if nxt > LAST:
            raise SystemExit("Turmerific's keys m740-m779 are used up")
        key = f"m{nxt}"
        used.add(key)
    new_keys.append((row[0], key))
    print(key, row[0])

# The latest key in Turmerific's range already in the files is the anchor.
anchor = max((k for k in keys.values() if FIRST - 5 <= int(k[1:]) <= LAST and k not in dict(new_keys).values()),
             key=lambda k: int(k[1:]))
keys = insert_after(keys, anchor, new_keys)
# An updated key keeps its place; only its English source (the lookup) changes.
keys = {(UPDATES[v][0] if v in UPDATES else k): v for k, v in keys.items()}
missing = set(UPDATES) - set(keys.values())
if missing:
    raise SystemExit(f"keys to update not found: {sorted(missing)}")
keys_path.write_text(json.dumps(keys, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")
for i, locale in enumerate(LOCALES):
    copy = catalogs[locale]["Copy"]
    rows = [(key, row[i]) for (_, key), row in zip(new_keys, ENTRIES)]
    copy = insert_after(copy, anchor, rows)
    for key, row in UPDATES.items():
        copy[key] = row[i]
    catalogs[locale]["Copy"] = copy
    (root / f"messages/{locale}.json").write_text(
        json.dumps(catalogs[locale], ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n"
    )
print("after", anchor, "; updated", ", ".join(UPDATES))
