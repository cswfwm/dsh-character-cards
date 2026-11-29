#!/usr/bin/env python3
"""重建 index.json —— 扫描 cards/ 下的所有 V2 卡。"""
import json, glob, os

cards = []
for f in sorted(glob.glob("cards/*.json")):
    with open(f, encoding="utf-8") as fh:
        data = json.load(fh).get("data", {})
    cards.append({
        "id": os.path.basename(f)[:-5],
        "name": data.get("name", ""),
        "tags": data.get("tags", []),
        "description": data.get("description", "")[:120],
        "file": f,
        "raw": f"https://raw.githubusercontent.com/cswfwm/dsh-character-cards/main/{f}",
    })

index = {
    "schema": 1,
    "updatedAt": "2026-11-29",
    "license": "CC0-1.0",
    "count": len(cards),
    "cards": cards,
}
with open("index.json", "w", encoding="utf-8") as fh:
    json.dump(index, fh, ensure_ascii=False, indent=2)
print(f"index.json: {len(cards)} cards")
