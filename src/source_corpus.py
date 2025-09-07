# src/setup_corpus.py
import json, os, datetime
os.makedirs("data", exist_ok=True)

records = [
  {
    "id": "lol-25.10-ahri-001",
    "game": "League of Legends",
    "source_type": "patch_note",
    "version": "25.10",
    "date": "2025-05-15",
    "title": "Patch 25.10 – Champion Changes – Ahri",
    "section_path": ["Patch 25.10","Champion Changes","Ahri"],
    "entity": ["Ahri","Orb of Deception"],
    "change_type": ["buff"],
    "text": "Orb of Deception: base damage increased slightly; mana cost reduced at early ranks.",
    "url": "https://example.com/lol/patch/25.10"
  },
  {
    "id": "lol-25.11-irelia-001",
    "game": "League of Legends",
    "source_type": "patch_note",
    "version": "25.11",
    "date": "2025-06-01",
    "title": "Patch 25.11 – Champion Changes – Irelia",
    "section_path": ["Patch 25.11","Champion Changes","Irelia"],
    "entity": ["Irelia","Bladesurge"],
    "change_type": ["nerf"],
    "text": "Bladesurge: cooldown slightly increased at early levels; sustain on minion last-hit reduced.",
    "url": "https://example.com/lol/patch/25.11"
  },
  {
    "id": "ow2-s11-tracer-001",
    "game": "Overwatch 2",
    "source_type": "patch_note",
    "version": "S11",
    "date": "2025-06-20",
    "title": "Season 11 – Hero Updates – Tracer",
    "section_path": ["Season 11","Hero Updates","Tracer"],
    "entity": ["Tracer","Pulse Pistols"],
    "change_type": ["adjust"],
    "text": "Pulse Pistols: falloff range adjusted to reduce extreme close-range burst; mid-range consistency improved.",
    "url": "https://example.com/ow2/s11"
  },
  {
    "id": "wiki-lol-crit-001",
    "game": "League of Legends",
    "source_type": "wiki",
    "version": "",
    "date": "2025-01-01",
    "title": "Critical Strike – Mechanics",
    "section_path": ["Mechanics","Combat","Critical Strike"],
    "entity": ["Critical Strike"],
    "change_type": [],
    "text": "Critical Strike multiplies attack damage on hit; many items and runes modify crit chance and damage.",
    "url": "https://example.com/wiki/crit"
  }
]

with open("data/sample_gaming_corpus.jsonl","w",encoding="utf-8") as f:
    for r in records:
        f.write(json.dumps(r, ensure_ascii=False) + "\n")

print("Wrote data/sample_gaming_corpus.jsonl with", len(records), "records.")
