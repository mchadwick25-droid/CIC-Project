"""Offline comparison of what evidence is offered, over the 20 saved December questions. No model calls, no network.

    python3 -m engine.m2.cli restore lpc        # once: rebuilds the git-ignored package
    python3 <this folder>/compare.py            # writes results.json beside this file

The engine is copied to a temporary folder and the patches are applied there; the repository's own engine is never changed.
"""
import copy, json, multiprocessing, random, statistics, subprocess, sys, tempfile, time
from pathlib import Path

import yaml

HERE = Path(__file__).resolve().parent
ROOT = next(p for p in HERE.parents if (p / "engine/m4/evidence.py").exists())
TEST = ROOT / "Build/Ministry/Features/Passage-Finding/answer-test/lpc"
FINDING = ROOT / "Build/Ministry/Features/Passage-Finding/runs/lpc/final.json"
SIDECAR = ROOT / "Build/worlds/lpc/build/lpc_Answers_Sidecar.yaml"
PINNED = ROOT / "packages/lpc/2026-12-17T04-28-09Z/compiled"
SPLIT_QUESTIONS = {"lpc-pf-12": "C5.S8a"}
ARMS = {
    "A": "today: no sub-question named",
    "B": "existing router on, reviewed map as it stands",
    "C": "B with the 19 finding-run links",
    "D": "C with the judged additions",
    "E": "D with the short list offered whole and never padded from the rest of the world",
    "F": "E, and word-matched records kept only if mapped in the same cluster or related to a listed record",
}


def patched_root(*patches: str) -> Path:
    tmp = Path(tempfile.mkdtemp(prefix="exp2-"))
    subprocess.run(f"cp -r '{ROOT}/engine' '{tmp}/engine'", shell=True, check=True)
    for name in ("records", "packages", "Build", "tools", "cic", "canon", "fixtures"):
        (tmp / name).symlink_to(ROOT / name)
    for name in patches:
        subprocess.run(["patch", "-p1", "-s", "-i", str(HERE / name)], cwd=tmp, check=True)
    return tmp


def load(root: Path):
    """The evidence and routing modules of one engine tree."""
    for name in [m for m in sys.modules if m == "engine" or m.startswith("engine.")]:
        del sys.modules[name]
    sys.path.insert(0, str(root))
    from engine.m1.loader import load_fleet_records
    from engine.m4 import evidence, subquestion_routing
    from engine.m4.rhythm import asks_for_the_words
    sys.path.pop(0)
    assert Path(evidence.__file__).is_relative_to(root)
    return evidence, subquestion_routing, asks_for_the_words, load_fleet_records()


def overlay(sidecar: dict, *, found: bool, judged: bool) -> dict:
    proposal = yaml.safe_load((HERE / "proposed-mapping.yaml").read_text())
    out = copy.deepcopy(sidecar)
    subs = out["subquestions"]
    for sid, split in (proposal["splits"] if found else {}).items():
        subs[sid] = {**subs[split["parent"]], "label": split["label"], "records": []}
    for on, block in ((found, "from_finding"), (judged, "judged")):
        for sid, ids in (proposal[block] if on else {}).items():
            subs[sid]["records"] = list(dict.fromkeys([*(subs[sid]["records"] or []), *ids]))
    return out


class Bench:
    def __init__(self):
        self.questions = json.loads((TEST / "questions.json").read_text())["questions"]
        self.saved = {q["id"]: json.loads((TEST / f"answers/after/{q['id']}.json").read_text()) for q in self.questions}
        self.repository = json.loads((PINNED / "repository.json").read_text())
        self.coverage = json.loads((PINNED / "coverage.json").read_text())
        self.trees = {"today": load(ROOT), "E": load(patched_root("selection.patch")), "F": load(patched_root("selection.patch", "neighbour-filter.patch"))}
        self.records = self.trees["today"][0].repository_records_by_id(self.repository)
        self.maps = {}
        routing = self.trees["today"][1]
        sidecar = routing.load_sidecar(SIDECAR)
        for arm, (found, judged) in {"B": (0, 0), "C": (1, 0), "D": (1, 1)}.items():
            self.maps[arm] = {**self.coverage, **routing.coverage_entries(overlay(sidecar, found=found, judged=judged), self.records)}
        self.maps["E"] = self.maps["F"] = self.maps["D"]
        self.catalogue = {a: len(routing.reader_catalogue(overlay(sidecar, found=f, judged=f))) for a, f in (("B", 0), ("D", 1))}

    def label(self, q):
        return SPLIT_QUESTIONS.get(q["id"], q["subquestion"])

    def offer(self, arm, q, sub_question=None):
        evidence, _, asks_for_the_words, canon = self.trees.get(arm, self.trees["today"])
        directive = self.saved[q["id"]]["gate"]["directive"]
        start = time.perf_counter()
        result = evidence.assemble_evidence(
            message=q["text"], asks=directive["asks"], canon_questions=canon, coverage=self.coverage if arm == "A" else self.maps[arm],
            repository_records=self.records, thin_topics=evidence.thin_topics_for(self.records), kind=directive["kind"], rhythm=None,
            words_asked=asks_for_the_words(directive["kind"], q["text"]), sub_question=None if arm == "A" else (sub_question or self.label(q)),
        )
        ms = (time.perf_counter() - start) * 1000
        return {"ids": [c["id"] for c in result["candidates"]], "chars": len(evidence.render_evidence_block(result)), "ms": ms}


def score(ids, judgement):
    direct, beside = (set(judgement[k]) & set(ids) for k in ("direct", "beside"))
    return {"direct": sorted(direct), "beside": sorted(beside), "irrelevant": len(set(ids) - direct - beside)}


def totals(offers, judgements):
    scored = {q: score(o["ids"], judgements[q]) for q, o in offers.items()}
    return {
        "direct_records": sum(len(s["direct"]) for s in scored.values()), "beside_records": sum(len(s["beside"]) for s in scored.values()),
        "irrelevant_records": sum(s["irrelevant"] for s in scored.values()), "questions_with_direct": sum(bool(s["direct"]) for s in scored.values()),
        "records": sum(len(o["ids"]) for o in offers.values()), "chars": sum(o["chars"] for o in offers.values()),
    }


def new_records():
    """Question -> the quote the finding run passed for it, for the 15 gained questions."""
    links = yaml.safe_load((HERE / "proposed-mapping.yaml").read_text())["from_finding"]
    return {q: links[s][0] for q, s in ((q["id"], SPLIT_QUESTIONS.get(q["id"], q["subquestion"])) for q in json.loads((TEST / "questions.json").read_text())["questions"]) if s in links}


def wrong_labels(bench, judgements):
    """The reader names the wrong sub-question: every other mapped one in the cluster, and 10 fixed ones elsewhere."""
    global _shared
    _shared = bench, judgements
    with multiprocessing.get_context("fork").Pool(4) as pool:
        return dict(zip("BDEF", pool.map(_wrong_labels_for, "BDEF")))


def _wrong_labels_for(arm):
    bench, judgements = _shared
    mapped = sorted(k for k, v in bench.maps[arm].items() if v and k not in bench.coverage)
    rng, rows = random.Random(20261224), {"same cluster": [], "elsewhere": []}
    for q in bench.questions:
        right, wanted = bench.label(q), judgements[q["id"]]
        if not wanted["direct"]:
            continue
        cluster = right.split(".")[0]
        others = {"same cluster": [k for k in mapped if k.split(".")[0] == cluster and k != right], "elsewhere": rng.sample([k for k in mapped if k.split(".")[0] != cluster], 10)}
        for kind, labels in others.items():
            rows[kind] += [len(score(bench.offer(arm, q, k)["ids"], wanted)["direct"]) / len(wanted["direct"]) for k in labels]
    return {k: {"trials": len(v), "direct_kept": round(statistics.mean(v), 3)} for k, v in rows.items()}


def main():
    bench = Bench()
    judgements = yaml.safe_load((HERE / "judgements.yaml").read_text())
    offers = {arm: {q["id"]: bench.offer(arm, q) for q in bench.questions} for arm in ARMS}
    fits = {q["id"]: set(offers["A"][q["id"]]["ids"]) == {i for ids in bench.saved[q["id"]]["voice_event"]["offered_ids"].values() for i in ids} for q in bench.questions}
    new = new_records()
    summary = {arm: {**totals(o, judgements), "new_record_offered": f"{sum(new[q] in o[q]['ids'] for q in new)}/{len(new)}", "median_ms": round(statistics.median(x["ms"] for x in o.values()), 1)} for arm, o in offers.items()}
    summary["possible"] = {"direct_records": sum(len(j["direct"]) for j in judgements.values()), "beside_records": sum(len(j["beside"]) for j in judgements.values())}
    base_direct = [q for q in judgements if judgements[q]["direct"]]
    baseline_kept = statistics.mean(len(score(offers["A"][q]["ids"], judgements[q])["direct"]) / len(judgements[q]["direct"]) for q in base_direct)
    result = {
        "arms": ARMS, "summary": summary, "baseline_matches_december": fits, "wrong_label": {"A_never_uses_a_label": round(baseline_kept, 3), **wrong_labels(bench, judgements)},
        "reader_catalogue_chars": bench.catalogue,
        "questions": {q["id"]: {"text": q["text"], "sub_question": bench.label(q), "arms": {arm: {"ids": offers[arm][q["id"]]["ids"], "chars": offers[arm][q["id"]]["chars"], **score(offers[arm][q["id"]]["ids"], judgements[q["id"]])} for arm in ARMS},
                                "relevant_lost_from_A": {arm: sorted((set(offers["A"][q["id"]]["ids"]) & {*judgements[q["id"]]["direct"], *judgements[q["id"]]["beside"]}) - set(offers[arm][q["id"]]["ids"])) for arm in "BCDEF"}} for q in bench.questions},
    }
    (HERE / "results.json").write_text(json.dumps(result, indent=1, ensure_ascii=False) + "\n")
    print(json.dumps({k: result[k] for k in ("summary", "wrong_label", "reader_catalogue_chars")}, indent=1))
    print("baseline equals December offer:", sum(fits.values()), "of", len(fits), [q for q, ok in fits.items() if not ok])
    for q, r in result["questions"].items():
        cells = " | ".join(f"{a} {len(r['arms'][a]['direct'])}/{len(r['arms'][a]['beside'])}/{r['arms'][a]['irrelevant']}" for a in ARMS)
        print(q, r["sub_question"], cells, "lost:", {a: [i[4:] for i in v] for a, v in r["relevant_lost_from_A"].items() if v and a in "DEF"})


if __name__ == "__main__":
    main()
