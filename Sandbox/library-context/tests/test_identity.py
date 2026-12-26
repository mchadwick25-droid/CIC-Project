import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import identity
import sheets


def setup(tmp_path, monkeypatch):
    monkeypatch.setattr(sheets, "TEXTS", tmp_path)
    (tmp_path / "a.txt").write_text("one", encoding="utf-8")
    return {"editions": {}, "works": {}}, {"a/letter": {"file": "a.txt", "title": "A letter", "row_ids": ["r1"]}}


def test_an_identity_is_minted_once_and_outlives_a_rename(tmp_path, monkeypatch):
    register, records = setup(tmp_path, monkeypatch)
    assert identity.mint(register, records) == 1 and identity.mint(register, records) == 0
    (tmp_path / "a.txt").rename(tmp_path / "b.txt")
    assert identity.problems(register, records)
    assert identity.moved(register, "a.txt", "b.txt") == "ED-0001"
    assert identity.problems(register, records) == [] and list(register["works"]) == ["LW-00001"]


def test_a_rename_nobody_reported_is_known_by_its_fingerprint(tmp_path, monkeypatch):
    register, records = setup(tmp_path, monkeypatch)
    identity.mint(register, records)
    (tmp_path / "a.txt").rename(tmp_path / "b.txt")
    records["a/second"] = {"file": "b.txt", "title": "Second", "row_ids": []}
    identity.mint(register, records)
    assert register["editions"]["ED-0001"]["file"] == "b.txt" and register["works"]["LW-00002"]["edition"] == "ED-0001"


def test_a_corrected_text_keeps_its_identity(tmp_path, monkeypatch):
    register, records = setup(tmp_path, monkeypatch)
    identity.mint(register, records)
    (tmp_path / "a.txt").write_text("one, corrected", encoding="utf-8")
    assert identity.mint(register, records) == 0 and list(register["editions"]) == ["ED-0001"]
