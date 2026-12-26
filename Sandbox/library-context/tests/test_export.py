import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import export
import identity
import manifest
import packs
import sheets
from test_sheets import record  # noqa: F401


def test_a_tradition_s_years_are_never_given_as_the_work_s(record, tmp_path, monkeypatch):  # noqa: F811
    census = tmp_path / "census.json"
    census.write_text(json.dumps({"movements": [{"id": "rome", "era": 1, "regions": ["Mediterranean"], "start": 200,
                                                 "end": 260}], "edges": []}), encoding="utf-8")
    states = tmp_path / "manifest.json"
    states.write_text(json.dumps({"works": {}}), encoding="utf-8")
    monkeypatch.setattr(export, "CENSUS", census)
    monkeypatch.setattr(manifest, "MANIFEST", states)
    monkeypatch.setattr(identity, "load", lambda: {"works": {"LW-00001": {"record": "a/letter", "edition": "ED-0001"}}})
    monkeypatch.setattr(identity, "held_records", lambda: {"a/letter": {**record, "row_ids": ["r1"]}})
    monkeypatch.setattr(packs, "map_rows", lambda: {"a.txt": [{"row_id": "r1", "entry": "rome", "role": "tradition",
                                                              "confidence": "assigned", "author": "someone"}]})
    works, passages, claims, _ = export.documents()
    assert works[0]["tradition_years"] == [{"tradition": "rome", "start": 200, "end": 260}] and works[0]["work_years"] == []
    assert passages[0]["passage_id"] == "LW-00001/p1" and claims[0]["claim_id"] == "LW-00001/c1"
    assert passages[0]["source_text"].startswith("To the brothers in Rome")
