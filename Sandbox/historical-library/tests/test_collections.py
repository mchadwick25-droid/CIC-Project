"""The lists of the wider Library agree with each other."""
import json
import re
from pathlib import Path

import pytest

PLACE = Path(__file__).resolve().parents[3] / "Build/Ministry/Features/Historical-Library/collections"
if not PLACE.exists():
    pytest.skip("the lists are not here", allow_module_level=True)


def rows(name):
    return [json.loads(line) for line in open(PLACE / (name + ".jsonl"), encoding="utf-8")]


def test_every_link_joins_things_that_are_listed():
    known = {r["id"] for name in ("tree", "research", "recordings", "films", "pictures", "people", "works") for r in rows(name)}
    sources = {json.loads(line)["id"] for line in open(PLACE.parent / "catalogue/entries.jsonl", encoding="utf-8")}
    lost = set()
    for link in rows("relationships"):
        assert link["state"] in ("recorded", "proposed") and link["basis"]
        for end in (link["from"], link["to"]):
            kind, name = end.split(":", 1)
            if kind == "source":
                ok = name in sources
            elif kind in ("passage", "witness"):
                ok = name.rsplit(":", 1)[0] in sources and re.search(r":\d+-\d+$", name)
            else:
                ok = end in known or kind in ("finding", "world")
            if not ok:
                lost.add(end)
    assert not lost


def test_no_id_is_used_twice():
    for name in ("tree", "research", "recordings", "films", "pictures", "people", "works", "site_images"):
        ids = [r["id"] for r in rows(name)]
        assert len(ids) == len(set(ids)), name


def test_every_picture_says_what_kind_of_evidence_it_is_and_where_it_came_from():
    for r in rows("pictures"):
        assert r["evidence"] in ("from the time", "later art", "place today", "modern copy or reconstruction", "made by AI") and r["credit"] and r["source"]
