"""The release is built once from the real layers and then questioned."""
import json
import re
import sqlite3
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
import build
import store


@pytest.fixture(scope="module")
def db(tmp_path_factory):
    target = tmp_path_factory.mktemp("release") / "library.sqlite"
    build.build(target)
    return sqlite3.connect(target)


def test_every_permanent_identity_opens_its_place(db):
    register = json.loads((build.CONTEXT / "Identity.json").read_text(encoding="utf-8"))
    editions = dict(db.execute("SELECT edition_id, file FROM edition"))
    assert editions == {k: e["file"] for k, e in register["editions"].items()}
    assert {w for (w,) in db.execute("SELECT thing_id FROM thing WHERE kind = 'work'")} == set(register["works"])
    lost = db.execute("SELECT COUNT(*) FROM thing WHERE kind IN ('passage', 'claim') AND thing_id NOT IN (SELECT thing_id FROM citation)").fetchone()[0]
    assert lost == 0


def test_every_line_cited_by_a_record_or_the_tree_exists(db):
    over = db.execute("SELECT COUNT(*) FROM citation c JOIN edition e USING (edition_id) WHERE c.first_line < 1 OR c.first_line > e.line_count").fetchone()[0]
    assert over == 0


def test_no_relationship_hangs_loose(db):
    assert db.execute("SELECT COUNT(*) FROM relation WHERE from_id NOT IN (SELECT thing_id FROM thing UNION SELECT edition_id FROM edition) "
                      "OR to_id NOT IN (SELECT thing_id FROM thing UNION SELECT edition_id FROM edition)").fetchone()[0] == 0


def test_voices_and_confidence_are_carried_over_not_smoothed(db):
    voices = {v for (v,) in db.execute("SELECT DISTINCT voice FROM statement")}
    assert voices == {"witness", "editor", "other held text", "our inference", "our description"}
    levels = {c for (c,) in db.execute("SELECT DISTINCT confidence FROM statement")}
    assert levels == {None, "Documented", "Widely Accepted", "Dominant Modern Reconstruction", "Contested", "Inferential-Thin"}
    wid, path = db.execute("SELECT thing_id, origin FROM thing WHERE kind = 'work' LIMIT 1").fetchone()
    record = json.loads((store.REPO / path).read_text(encoding="utf-8"))
    held = {t.split("/")[1]: (w, c) for t, w, c in db.execute(
        "SELECT s.thing_id, s.words, s.confidence FROM statement s JOIN thing t USING (thing_id) WHERE about_id = ? AND t.kind = 'claim'", (wid,))}
    assert held == {c["id"]: (c["statement"], c["confidence"]) for c in record["claims"]}


def test_a_link_suggested_by_code_says_so(db):
    assert {s for (s,) in db.execute("SELECT DISTINCT state FROM relation WHERE type LIKE 'may be%'")} == {"proposed"}


def test_the_reserved_safety_question_is_never_linked(db):
    assert db.execute("SELECT COUNT(*) FROM relation WHERE type = 'bears on' AND to_id = 'Q:C14.S9'").fetchone()[0] == 0


def test_the_same_inputs_build_the_same_release(db, tmp_path):
    build.build(tmp_path / "again.sqlite")
    again = sqlite3.connect(tmp_path / "again.sqlite")
    ask = "SELECT value FROM release WHERE name = 'content_sha256'"
    assert db.execute(ask).fetchone() == again.execute(ask).fetchone()


def test_the_library_imports_no_product():
    code = "\n".join(p.read_text(encoding="utf-8") for p in Path(build.__file__).parent.glob("*.py"))
    assert not re.search(r"^\s*(?:from|import)\s+(?:engine|cic|anthropic|boto3|openai)\b", code, re.M)
