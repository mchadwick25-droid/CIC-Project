"""Grades are the fourth reviewer's where given; first_severity keeps W1e's own. Turn findings_<world>.py into findings.jsonl, examined-correct.jsonl and fault-rate.json. Run from the repository root."""
import importlib.util, json, pathlib
H = pathlib.Path(__file__).parent
fo, co, rate, n = [], [], {}, 0
REVIEW = json.loads((H / "review4_verdicts.json").read_text(encoding="utf-8"))
first = {}
KEYS = "record_id severity original_claim problem defect_type source_file source_lines source_passage supporting_evidence conflicting_evidence proposed_wording remaining_uncertainty dependencies root".split()
for w in ("rzg", "witt"):
    p = H / f"findings_{w}.py"
    if not p.exists(): continue
    s = importlib.util.spec_from_file_location("f", p); m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
    seen, roots, by = {}, {}, {}
    extra = getattr(m, "EXTRA", [])
    for t in m.F + extra + getattr(m, "LATE", []):
        assert len(t) == len(KEYS), t[0]
        d = dict(zip(KEYS, t)); n += 1; rid = d["record_id"]
        if t in extra:
            d["root_fault"] = d.pop("root") or f"W1e-{n:03d}"
            fo.append({"id": f"W1e-{n:03d}", "world": w, **d, "confidence": "Documented", "known_or_new": "raised by the reviewer of W1c", "status": "source_verified", "candidate_file": "", "not_counted_in_rate": True})
            continue
        rev = REVIEW.get(f"W1e-{n:03d}", {})
        d["first_severity"] = "" if t in getattr(m, "LATE", []) else d["severity"]
        if rev: d["severity"] = rev["severity_after_review"]
        rec = next(iter(pathlib.Path("records", w).glob(f"*/{rid}.md")), None)
        assert rec, rid
        cand = H / "candidates" / w / f"{rid}.md"
        held_back = (H / "on-hold" / w / f"{rid}.md")
        if held_back.exists(): cand = held_back
        if d["severity"] != "minor" or cand.exists(): assert cand.exists(), "no candidate " + rid
        out = {"id": f"W1e-{n:03d}", "world": w, **d, "confidence": "Documented", "known_or_new": getattr(m, "KNOWN", {}).get(rid, "new"),
               "status": "candidate_prepared" if cand.exists() else "source_verified", "candidate_file": str(cand.relative_to(H)) if cand.exists() else ""}
        if not out["proposed_wording"]: out["proposed_wording"] = "See candidate."
        if held_back.exists(): out["status"], out["on_hold"] = "unresolved", rev["candidate_check"]
        out["review"] = {"by": "fourth review", **rev} if rev else ({"by": "fourth review", "verdict": "found by the reviewer"} if not d["first_severity"] else {"by": "fourth review", "verdict": "not checked"})
        if d["first_severity"] in ("major", "blocking"): first[w] = first.get(w, 0) + 1
        root = out.pop("root"); out["root_fault"] = root or out["id"]
        fo.append(out)
        rank = {"minor": 1, "major": 2, "blocking": 3}
        if rank[d["severity"]] > rank.get(seen.get(rid), 0): seen[rid] = d["severity"]
        roots[root or out["id"]] = 1
        by.setdefault(rec.parent.name, [set(), set(), set()])[0].add(rid)
    for t in m.C:
        rid = t[0]; assert rid not in seen, rid
        rec = next(iter(pathlib.Path("records", w).glob(f"*/{rid}.md")), None); assert rec, rid
        by.setdefault(rec.parent.name, [set(), set(), set()])[1].add(rid)
        co.append(dict(zip(("item", "claims_checked", "source_file", "source_lines", "note"), t)))
    held = {t[0] for t in m.C}
    ser = [r for r, v in seen.items() if v != "minor"]
    N = len(seen) + len(held)
    rate[w] = {"source_opened": N, "held": len(held), "any_fault": len(seen), "any_fault_pct": round(100 * len(seen) / N), "serious_fault": len(ser), "serious_fault_pct": round(100 * len(ser) / N),
               "serious_fault_as_first_graded": first.get(w, 0), "blocking": sum(v == "blocking" for v in seen.values()), "major": sum(v == "major" for v in seen.values()), "minor": sum(v == "minor" for v in seen.values()),
               "separate_faults_new_here": len([r for r in roots if not r.startswith("W1c-")]), "faults_repeating_a_W1c_finding": len([r for r in roots if r.startswith("W1c-")]),
               "by_type": {k: {"faulty": len(v[0]), "held": len(v[1])} for k, v in sorted(by.items())}}
for name, rows in (("findings.jsonl", fo), ("examined-correct.jsonl", co)):
    (H / name).write_text("".join(json.dumps(r, ensure_ascii=False) + "\n" for r in rows), encoding="utf-8")
(H / "fault-rate.json").write_text(json.dumps(rate, indent=1) + "\n", encoding="utf-8"); print(json.dumps(rate, indent=1))
