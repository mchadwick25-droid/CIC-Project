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
