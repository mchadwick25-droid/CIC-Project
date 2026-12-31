import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

import check_card_containment as ccc  # noqa: E402

CLAIM = "The lapsed who do penance and confess before the bishop may be received back into the church after the trial"
CARD = {"passage_id": "cic:x.txt:section1#01", "claims": [{"text": CLAIM, "anchor": "lapsi"}], "doing": {"toward": "x"},
        "not_for": ["short"], "questions": ["Can I come back?"], "use": "curation-search-only"}


def _tree(tmp_path: Path) -> Path:
    cards = tmp_path / "Build/Ministry/Features/Answering-From-Sources/Reading-Card-Pilot/gate-data"
    cards.mkdir(parents=True)
    (cards / "final_cards.jsonl").write_text(json.dumps(CARD) + "\n", encoding="utf-8")
    (tmp_path / "records/lpc/quote").mkdir(parents=True)
    (tmp_path / "records/lpc/quote/a.md").write_text("---\nid: a\n---\nA record of its own words.\n", encoding="utf-8")
    (tmp_path / "engine/m4").mkdir(parents=True)
    (tmp_path / "engine/m4/turn.py").write_text("import json\n", encoding="utf-8")
    (tmp_path / "packages/lpc/2026-01-01").mkdir(parents=True)
    (tmp_path / "packages/lpc/2026-01-01/manifest.json").write_text(
        json.dumps({"files": {"compiled/capsule.md": "sha256:0"}}), encoding="utf-8")
    return tmp_path


def test_a_clean_tree_passes(tmp_path):
    assert ccc.check(_tree(tmp_path)) == []


def test_a_card_line_copied_into_a_record_fails(tmp_path):
    root = _tree(tmp_path)
    (root / "records/lpc/quote/a.md").write_text(f"---\nid: a\n---\nuse_note: {CLAIM.lower()}.\n", encoding="utf-8")
    hits = ccc.check(root)
    assert len(hits) == 1 and hits[0].startswith("text: records/lpc/quote/a.md")


def test_engine_code_naming_the_cards_fails(tmp_path):
    root = _tree(tmp_path)
    (root / "engine/m4/turn.py").write_text("from curation_cards import cards\n", encoding="utf-8")
    assert any(h.startswith("names: engine/m4/turn.py") for h in ccc.check(root))


def test_a_package_listing_a_card_file_fails(tmp_path):
    root = _tree(tmp_path)
    (root / "packages/lpc/2026-01-01/manifest.json").write_text(
        json.dumps({"files": {"compiled/curation_cards/x.json": "sha256:0"}}), encoding="utf-8")
    assert any(h.startswith("manifests:") for h in ccc.check(root))


def test_short_stock_phrases_do_not_count(tmp_path):
    root = _tree(tmp_path)
    (root / "records/lpc/quote/a.md").write_text("in the name of the Father, the Son and the Holy Spirit\n", encoding="utf-8")
    assert ccc.check(root) == []


def test_the_repository_holds_no_leak():
    assert ccc.check(ccc.REPO) == []


SCHOLAR = ("Cyprian was elected by the voice of the whole people while still a neophyte and the older presbyters "
           "resisted the choice for many months after it was made")


def _scholar(root: Path, with_file: bool = True) -> Path:
    registry = root / "cic/engine/passage_finding/signposts"
    registry.mkdir(parents=True)
    (registry / "scholars.py").write_text('Scholar("s", "S", "T", 1897,\n    "scholar_book_1897.txt", 2, 3, "arabic", False)\n',
                                          encoding="utf-8")
    if with_file:
        (root / "cic/texts").mkdir(parents=True)
        (root / "cic/texts/scholar_book_1897.txt").write_text(f"Title page\n{SCHOLAR}\nmore of the chapter\nIndex\n",
                                                              encoding="utf-8")
    return root


def test_a_run_of_scholar_text_in_a_record_fails(tmp_path):
    root = _scholar(_tree(tmp_path))
    assert ccc.check(root) == []
    (root / "records/lpc/quote/a.md").write_text(f"---\nid: a\n---\nsetting: {SCHOLAR.lower()}\n", encoding="utf-8")
    hits = ccc.check(root)
    assert len(hits) == 1 and hits[0].startswith("scholars: records/lpc/quote/a.md")


def test_a_missing_scholar_file_fails_rather_than_skips(tmp_path):
    hits = ccc.check(_scholar(_tree(tmp_path), with_file=False))
    assert hits == ["scholars: scholar_book_1897.txt is not present, so its text cannot be checked"]


def test_a_signpost_note_copied_into_a_record_fails(tmp_path):
    root = _tree(tmp_path)
    notes = root / "Build/Ministry/Features/Passage-Finding/signposts"
    notes.mkdir(parents=True)
    note = "The bishop wrote that the confessors must not grant peace to the lapsed before the persecution ends"
    (notes / "lpc.jsonl").write_text(json.dumps({"passage_id": "cic:y.txt:3", "note": note}) + "\n", encoding="utf-8")
    (root / "records/lpc/quote/a.md").write_text(f"---\nid: a\n---\nmeans: {note}\n", encoding="utf-8")
    assert any(h.startswith("text: records/lpc/quote/a.md") for h in ccc.check(root))
