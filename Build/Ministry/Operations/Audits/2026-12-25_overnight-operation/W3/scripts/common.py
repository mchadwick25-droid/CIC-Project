"""Shared pieces: engine variants, maps, and the offer call. No model call, no network.

CIC_TREE must name a scratch copy of the repository whose packages have been restored (see REPRODUCE.md).
Nothing in that tree is changed: each engine variant is evidence.py patched in a temporary folder and loaded under its own name.
"""
import copy, importlib.util, json, os, re, shutil, subprocess, sys, tempfile
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parents[1]
TREE = Path(os.environ["CIC_TREE"]).resolve()
sys.path.insert(0, str(TREE))
from engine.m1.loader import load_fleet_records  # noqa: E402
from engine.m4 import evidence as base_evidence, subquestion_routing as routing  # noqa: E402
from engine.m4.rhythm import asks_for_the_words  # noqa: E402

COVERAGE = TREE / "Build/Ministry/Features/Question-Coverage"
TEST = TREE / "Build/Ministry/Features/Passage-Finding/answer-test/lpc"
CROSS = TREE / "Build/Ministry/Features/Answering-From-Sources/Cross-World-Test_2026-11-02"
HELD = {"syr.term.qyama", "alx.dw.original-sin", "alx.dw.empire"}  # under blind review: never judged
WORLDS = ["alx", "cappadocian", "desert", "don", "gallic", "hal", "ijc", "pahc", "rzg", "syr", "witt"]
CANON = load_fleet_records()


def held(rid: str) -> bool:
    return rid in HELD or bool(re.search(r"easter|quartodeciman|pasch", rid))


def variant(name: str, *patches: str):
    """evidence.py with patches applied, loaded as a separate module."""
    if not patches:
        return base_evidence
    tmp = Path(tempfile.mkdtemp(prefix="w3-"))
    (tmp / "engine/m4").mkdir(parents=True)
    shutil.copy(TREE / "engine/m4/evidence.py", tmp / "engine/m4/evidence.py")
    for p in patches:
        subprocess.run(["patch", "-p1", "-s", "-i", str(HERE / "inputs" / p)], cwd=tmp, check=True)
    spec = importlib.util.spec_from_file_location(f"engine.m4.evidence_{name}", tmp / "engine/m4/evidence.py")
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return module


ENGINES = {
    "today": variant("today"),
    "A": variant("A", "A_selection.patch"),
    "AF": variant("AF", "A_selection.patch", "A_neighbour-filter.patch"),
    "B": variant("B", "B_no_fill.patch"),
}


def map_a(sidecar: dict, judged: bool = True) -> dict:
    p, out = yaml.safe_load((HERE / "inputs/A_proposed-mapping.yaml").read_text()), copy.deepcopy(sidecar)
    subs = out["subquestions"]
    for sid, split in p["splits"].items():
        subs[sid] = {**subs[split["parent"]], "label": split["label"], "records": []}
    for block in ("from_finding", "judged") if judged else ("from_finding",):
        for sid, ids in p[block].items():
            subs[sid]["records"] = list(dict.fromkeys([*(subs[sid].get("records") or []), *ids]))
    return out


def map_b(sidecar: dict) -> dict:
    out = copy.deepcopy(sidecar)
    for row in yaml.safe_load((HERE / "inputs/B_sidecar_additions.yaml").read_text())["additions"]:
        records = out["subquestions"][row["sub_question"]].setdefault("records", [])
        if row["record"] not in records:
            records.append(row["record"])
    return out


AS_BUILT = ("RENDERED", "R*")                 # tools/build_answers_sidecar.py today
FIXED = re.compile(r"(RENDERED|R)\b.*|R\*")   # every code the maps' own legends define as "a record speaks to it"


def built_map(world: str, repository: dict, fixed: bool) -> dict:
    """The mechanical map the tool builds, with its layer rule as built or with every rendered code accepted."""
    subs = {s["id"]: {"cluster": s["c"], "label": s["label"], "records": []}
            for s in yaml.safe_load((COVERAGE / "Repository/07-subquestions.yaml").read_text())["subquestions"]}
    for path in sorted(COVERAGE.glob("Coverage-Maps/C*-coverage.json")):
        cluster = path.name.split("-")[0]
        for key, entry in ((json.loads(path.read_text()).get("worlds") or {}).get(world) or {}).items():
            sid = f"{cluster}.{key}"
            if not isinstance(entry, dict) or sid not in subs:
                continue
            layer = entry.get("layer") or ""
            if not (FIXED.fullmatch(layer) if fixed else layer in AS_BUILT):
                continue
            for item in entry.get("records") or []:
                rid = (item.get("id") if isinstance(item, dict) else item) or ""
                rid = rid.split(" (", 1)[0]
                if rid in repository and rid not in subs[sid]["records"]:
                    subs[sid]["records"].append(rid)
    return {"world": world, "subquestions": subs}


class World:
    def __init__(self, code: str):
        self.code = code
        location = yaml.safe_load((TREE / f"records/worlds/{code}.yaml").read_text())
        location = (location.get(code) or location)["package"]["location"]
        compiled = TREE / location / "compiled"
        self.records = base_evidence.repository_records_by_id(json.loads((compiled / "repository.json").read_text()))
        self.coverage = json.loads((compiled / "coverage.json").read_text())
        self.thin = base_evidence.thin_topics_for(self.records)

    def merged(self, sidecar: dict | None) -> dict:
        return self.coverage if sidecar is None else {**self.coverage, **routing.coverage_entries(sidecar, self.records)}

    def offer(self, engine: str, coverage: dict, text: str, asks, kind: str, sub_question: str | None) -> dict:
        module = ENGINES[engine]
        result = module.assemble_evidence(
            message=text, asks=asks, canon_questions=CANON, coverage=coverage, repository_records=self.records,
            thin_topics=self.thin, kind=kind, rhythm=None, words_asked=asks_for_the_words(kind, text), sub_question=sub_question)
        return {"ids": [c["id"] for c in result["candidates"]],
                "filled": [c["id"] for c in result["candidates"] if c.get("retrieval_fill")],
                "cells": [m["cell"] for m in result["cells"]], "capped": result.get("capped", []),
                "chars": len(module.render_evidence_block(result))}


def december() -> list[dict]:
    rows = []
    for q in json.loads((TEST / "questions.json").read_text())["questions"]:
        saved = json.loads((TEST / f"answers/after/{q['id']}.json").read_text())
        d = saved["gate"]["directive"]
        rows.append({"id": q["id"], "text": q["text"], "sub": q["subquestion"], "asks": d["asks"], "kind": d["kind"], "saved": saved["offered"]})
    return rows


def reviewed_lpc() -> dict:
    return routing.load_sidecar(TREE / "Build/worlds/lpc/build/lpc_Answers_Sidecar.yaml")
