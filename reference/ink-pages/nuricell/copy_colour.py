"""NuriCell's picture descriptions for its colour paintings (November 26, 2026).

The site keys every translated line by its English source text (src/i18n/copy-keys.json maps the
English to a message id, messages/<locale>.json hold the words). NuriCell's chapter paintings went
from grey ink to California colour, and its capsule lost its powder heaps, so three descriptions
changed and the buy chapter's new painting needs one. This script keeps the catalogs in step with
src/components/product/products/nuricell.ts:

- RENAMES: a description keeps its id; its English changes, and so do the other four languages
  (draft translations, not checked by native speakers).
- ADDS: a new line gets a fixed id (so a re-run, or a re-run after another session's lines have
  landed in the catalogs, gives the same result).

Re-running is safe. Run from the repo root:
    python -X utf8 reference/ink-pages/nuricell/copy_colour.py
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
KEYS = ROOT / "src/i18n/copy-keys.json"
PRODUCT = ROOT / "src/components/product/products/nuricell.ts"
LOCALES = ["en", "cns", "kr", "vn", "jp"]

# id: the old English (any of them), then the words in en, cns, kr, vn, jp.
RENAMES = {
    "m904": (
        ["A lighthouse on the California coast whose light comes on, painted in ink"],
        [
            "A lighthouse on the California coast whose light comes on, painted in watercolor",
            "加州海岸的一座灯塔亮起灯光，以水彩绘成。",
            "불이 켜지는 캘리포니아 해안의 등대를 수채로 그린 그림.",
            "Ngọn hải đăng trên bờ biển California sáng đèn, vẽ bằng màu nước.",
            "明かりがともるカリフォルニアの海岸の灯台を水彩で描いた絵。",
        ],
    ),
    "m603": (
        ["An opened capsule with its four powders in a row and gold sparks rising, painted in ink"],
        [
            "A white capsule pulled open, flakes of gold leaf rising from between its two halves, painted in watercolor",
            "一粒打开的白色胶囊，金箔碎片从两半之间升起，以水彩绘成。",
            "열린 흰 캡슐의 두 반쪽 사이에서 금박 조각이 피어오르는 모습을 수채로 그린 그림.",
            "Một viên nang trắng được mở ra, những mảnh vàng lá bay lên từ giữa hai nửa, vẽ bằng màu nước.",
            "開いた白いカプセルの二つの半分のあいだから金箔のかけらが立ちのぼる様子を、水彩で描いた絵。",
        ],
    ),
    "m965": (
        [
            "The cut end of a young redwood log, one ring about 20 years in from the bark laid in gold leaf, painted in ink"
        ],
        [
            "The cut end of a young redwood log, one ring about 20 years in from the bark laid in gold leaf, painted in watercolor",
            "水彩画：一段年轻红杉原木的截面，距树皮约20圈的一道年轮贴着金箔",
            "어린 레드우드 통나무의 단면을 그린 수채화. 껍질에서 약 20번째 안쪽 나이테에 금박이 입혀져 있다",
            "Tranh màu nước vẽ mặt cắt một khúc gỗ redwood non, một vòng gỗ cách lớp vỏ khoảng 20 vòng được dát vàng lá",
            "若いレッドウッドの丸太の切り口を描いた水彩画。樹皮から約20本内側の年輪に金箔が施されている",
        ],
    ),
}
ADDS = {
    "m1300": [
        "Dry summer grass and California poppies, painted in watercolor",
        "夏日的干草与加州罂粟花，以水彩绘成。",
        "여름의 마른 풀과 캘리포니아 양귀비를 수채로 그린 그림.",
        "Cỏ khô mùa hè và hoa anh túc California, vẽ bằng màu nước.",
        "夏の枯れ草とカリフォルニアポピーを水彩で描いた絵。",
    ],
}


def dump(path: Path, data: dict) -> None:
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")


def main() -> None:
    keys: dict[str, str] = json.loads(KEYS.read_text(encoding="utf-8"))
    product = PRODUCT.read_text(encoding="utf-8")
    words = {key: value[1] for key, value in RENAMES.items()} | ADDS
    for key, lines in words.items():
        if lines[0] not in product:
            sys.exit(f"{key}: nuricell.ts does not say {lines[0]!r}")
    by_id = {value: source for source, value in keys.items()}
    for key, (olds, lines) in RENAMES.items():
        source = by_id.get(key)
        if source != lines[0] and source not in olds:
            sys.exit(f"{key}: its English is now {source!r}, not what this script renames")
    for key in ADDS:
        if key in by_id and by_id[key] != ADDS[key][0]:
            sys.exit(f"{key} is taken by {by_id[key]!r}: give this script's line another id")
    renamed = {source: key for source, key in keys.items() if key not in RENAMES}
    out: dict[str, str] = {}
    for source, key in keys.items():
        out[words[key][0] if key in RENAMES else source] = key
    for key, lines in ADDS.items():
        out[lines[0]] = key
    assert len(renamed) + len(RENAMES) + len(set(ADDS) - set(by_id)) == len(out)
    dump(KEYS, out)
    for index, locale in enumerate(LOCALES):
        path = ROOT / "messages" / f"{locale}.json"
        catalog = json.loads(path.read_text(encoding="utf-8"))
        for key, lines in words.items():
            catalog["Copy"][key] = lines[index]
        dump(path, catalog)
    print(f"{len(RENAMES)} descriptions renamed, {len(ADDS)} added, in {len(LOCALES)} catalogs")


if __name__ == "__main__":
    main()
