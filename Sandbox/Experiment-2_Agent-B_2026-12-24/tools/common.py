"""Shared pieces of Experiment 2: the pinned lpc world, December's saved turn inputs, and the arms. No model call.

Production files are only read. The proposed engine line is applied in memory to a copy of engine/m4/evidence.py.
"""
import copy
import json
import sys
import types
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parents[1]
REPO = HERE.parents[1]
sys.path.insert(0, str(REPO))

from engine.m1.loader import load_fleet_records  # noqa: E402
from engine.m1.registry import load_registry  # noqa: E402
from engine.m4 import evidence, subquestion_routing as routing  # noqa: E402
from engine.m4.world_loader import LazyWorldLoader  # noqa: E402

FINDING = REPO / "Build/Ministry/Features/Passage-Finding"
TEST = FINDING / "answer-test/lpc"
REPOSITORY = REPO / "Build/Ministry/Features/Question-Coverage/Repository"
PATCH = HERE / "proposed/evidence_sub_question_no_fill.patch"
ADDITIONS = HERE / "proposed/sidecar_additions.yaml"
SIDECAR = REPO / "Build/worlds/lpc/build/lpc_Answers_Sidecar.yaml"


def patched_source() -> str:
    """evidence.py with the patch's one hunk applied; fails if the line it replaces is not there exactly once."""
    lines = [l for l in PATCH.read_text().splitlines() if not l.startswith(("---", "+++", "@@"))]
    old = "\n".join(l[1:] for l in lines if l[:1] in "- ")
    new = "\n".join(l[1:] for l in lines if l[:1] in "+ ")
    source = Path(evidence.__file__).read_text(encoding="utf-8")
    if source.count(old) != 1:
        raise SystemExit("the proposed patch no longer matches engine/m4/evidence.py")
    return source.replace(old, new)


def patched_evidence() -> types.ModuleType:
    module = types.ModuleType("engine.m4.evidence_experiment2")
    module.__package__ = "engine.m4"
    module.__file__ = evidence.__file__
    sys.modules[module.__name__] = module
    exec(compile(patched_source(), "evidence_experiment2.py", "exec"), module.__dict__)
    return module


def additions() -> list[dict]:
    return yaml.safe_load(ADDITIONS.read_text(encoding="utf-8"))["additions"]


def with_additions(sidecar: dict, rows: list[dict]) -> dict:
    out = copy.deepcopy(sidecar)
    for row in rows:
        records = out["subquestions"][row["sub_question"]].setdefault("records", [])
        if row["record"] not in records:
            records.append(row["record"])
    return out


class World:
    def __init__(self):
        pin = load_registry()["lpc"]["package"]
        self.loaded, _ = LazyWorldLoader().load("lpc", package_dir=REPO / pin["location"], expected_manifest_hash=pin["manifest_hash"])
        self.records = evidence.repository_records_by_id(self.loaded.repository)
        self.canon = load_fleet_records()
        self.thin = evidence.thin_topics_for(self.records)
        self.patched = patched_evidence()
        self.sidecar = routing.load_sidecar(SIDECAR)
        rows = additions()
        self.coverage = {
            "none": self.loaded.coverage,
            "existing": self._merged(self.sidecar),
            "nineteen": self._merged(with_additions(self.sidecar, [r for r in rows if r["from"] == "passage-finding"])),
            "proposed": self._merged(with_additions(self.sidecar, rows)),
        }

    def _merged(self, sidecar):
        return {**self.loaded.coverage, **routing.coverage_entries(sidecar, self.records)}

    def offer(self, *, message, asks=None, reader_kind=None, sub_question=None, coverage="none", patched=False, word_cells=2, extra=None):
        module = self.patched if patched else evidence
        kind = evidence.resolve_kind(reader_kind, message=message, asks=asks, history=None, previous_kind=None,
                                     canon_questions=self.canon, repository_records=self.records)
        table = {**self.coverage[coverage], **(extra or {})}
        result = module.assemble_evidence(message=message, asks=asks, canon_questions=self.canon, coverage=table,
                                          repository_records=self.records, thin_topics=self.thin, kind=kind,
                                          sub_question=sub_question, top_n_cells=word_cells)
        return result, module.render_evidence_block(result)


def december() -> list[dict]:
    """The 20 questions with the reader and safety output each December after-arm run saved."""
    rows = []
    for q in json.loads((TEST / "questions.json").read_text())["questions"]:
        saved = json.loads((TEST / "answers/after" / f"{q['id']}.json").read_text())
        before = json.loads((TEST / "answers/before" / f"{q['id']}.json").read_text())
        rows.append({**q, "gate": saved["gate"], "asks": saved["gate"]["asks"], "reader_kind": saved["gate"]["directive"]["kind"],
                     "saved_offer": saved["offered"], "saved_offer_before": before["offered"]})
    return rows


# arm -> how the offer is made. "oracle" routing uses the question's own sub-question id from questions.json.
ARMS = {
    "A0_baseline": dict(coverage="none"),
    "A1_routing_existing_map": dict(coverage="existing", routed=True),
    "A2_routing_plus_19": dict(coverage="nineteen", routed=True),
    "A3_existing_map_no_fill": dict(coverage="existing", routed=True, patched=True),
    "B_proposed": dict(coverage="proposed", routed=True, patched=True),
    "C_proposed_one_word_cell": dict(coverage="proposed", routed=True, patched=True, word_cells=1),
    "H_hint_match_no_reader": dict(coverage="none", hint=True, patched=True),
}

_SCAFFOLD = {"participant", "asks", "asking", "whether", "about", "people", "wants", "says", "your"}


def hint_records(world: World, message: str, limit: int = 2) -> list[str]:
    """Alternative with no reader: records one of whose own retrieve_when lines is mostly said by the question."""
    from engine.prose import content_words
    asked = content_words(message)
    scored = []
    for rid, record in world.records.items():
        best = 0.0
        for line in (record.get("retrieval") or {}).get("retrieve_when") or []:
            words = content_words(line) - _SCAFFOLD
            shared = asked & words
            if len(shared) >= 2 and words:
                best = max(best, len(shared) / len(words))
        if best >= 0.5:
            scored.append((-best, rid))
    return [rid for _, rid in sorted(scored)[:limit]]


def run_arm(world: World, arm: str, *, message, asks=None, reader_kind=None, sub_question=None):
    spec = dict(ARMS[arm])
    routed, hint = spec.pop("routed", False), spec.pop("hint", False)
    extra = None
    if hint:
        found = hint_records(world, message)
        extra = routing.coverage_entries({"subquestions": {"C0.S0": {"records": found}}}, world.records)
        sub_question = "C0.S0" if extra else None
    elif not routed:
        sub_question = None
    return world.offer(message=message, asks=asks, reader_kind=reader_kind, sub_question=sub_question, extra=extra, **spec)
