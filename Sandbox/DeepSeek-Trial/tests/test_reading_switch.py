"""The harness's reading-context switch gives the turn path's one evidence-block call the world and the reading
mapping, and leaves the reading path's own inner calls bare, so the block equals the engine's reading render."""
import dataclasses
import sys
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from engine.m1.loader import RECORDS_ROOT
from engine.m1.registry import load_registry
from engine.m4 import evidence as m4_evidence
from engine.m4 import reading_context
from engine.m4.reading_cards import load_reading_context
from engine.m4.world_loader import LazyWorldLoader
from run_trial import REPO_ROOT, reading_render


@pytest.fixture(scope="module")
def world():
    entry = load_registry()["syr"]
    loaded, _ = LazyWorldLoader().load("syr", package_dir=REPO_ROOT / entry["package"]["location"],
                                       expected_manifest_hash=entry["package"]["manifest_hash"])
    return dataclasses.replace(loaded, frame={**loaded.frame, reading_context.READING_CONTEXT: True})


def _evidence(world):
    records = m4_evidence.repository_records_by_id(world.repository)
    ids = [rid for rid, r in records.items() if r["record_type"] in ("quote", "story")][:4]
    return {"candidates": [{"id": rid, "record_type": records[rid]["record_type"], "head": "", "speaker": "S"} for rid in ids],
            "thin_ground": [], "figures_already_named": []}


def test_the_switch_renders_what_the_engine_renders_with_reading_on(world, monkeypatch):
    reading = load_reading_context(RECORDS_ROOT, "syr")
    ev = _evidence(world)
    expected = m4_evidence.render_evidence_block(ev, world=world, reading=reading)
    monkeypatch.setattr(m4_evidence, "render_evidence_block", reading_render(m4_evidence.render_evidence_block, world, reading))
    got = m4_evidence.render_evidence_block(ev)
    assert got == expected
    monkeypatch.undo()
    assert got != m4_evidence.render_evidence_block(ev)
    assert "CONTEXT" in got or "context" in got.lower()


def test_inner_calls_stay_bare():
    seen = []

    def fake(block, **kwargs):
        seen.append(sorted(kwargs))
        if block == "outer":
            wrapped("inner")
        return "x"
    wrapped = reading_render(fake, "W", {"r": 1})
    wrapped("outer")
    assert seen == [["reading", "world"], []] or seen == [[], ["reading", "world"]]
