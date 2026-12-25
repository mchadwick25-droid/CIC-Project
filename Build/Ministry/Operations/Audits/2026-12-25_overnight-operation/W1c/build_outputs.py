"""Build findings.jsonl, examined-correct.jsonl and candidates/ from data_*.py. Reads records/, writes only this folder.
Run from the repository root: python3 <this folder>/build_outputs.py"""
import glob
import importlib.util
import json
import pathlib
import re

import yaml

HERE = pathlib.Path(__file__).parent
ROOT = pathlib.Path("records")


class Dumper(yaml.SafeDumper):
    pass


def _str(d, v):
    return d.represent_scalar("tag:yaml.org,2002:str", v, style="|" if "\n" in v else None)


Dumper.add_representer(str, _str)


def load(rid):
    world = rid.split(".", 1)[0]
    path = next(ROOT.glob(f"{world}/*/{rid}.md"))
    raw = path.read_text(encoding="utf-8")
    front, body = raw[4:].split("\n---", 1)
    return path, yaml.safe_load(front), body.lstrip("\n")


def replace_in(value, old, new):
    """Replace old with new in every string inside value; return (value, hits)."""
    if isinstance(value, str):
        flat = re.sub(r"[ \t]+", " ", value)
        return (flat.replace(old, new), flat.count(old))
    if isinstance(value, list):
        out = [replace_in(v, old, new) for v in value]
        return [o[0] for o in out], sum(o[1] for o in out)
    if isinstance(value, dict):
        out = {k: replace_in(v, old, new) for k, v in value.items()}
        return {k: o[0] for k, o in out.items()}, sum(o[1] for o in out.values())
    return value, 0


def build(rid, spec):
    """spec: edits [(field, old, new)], set {field: value}, sources [..], new (full record), body."""
    world = rid.split(".", 1)[0]
    if "new" in spec:
        rec, body = dict(spec["new"]), spec.get("body", "")
    else:
        _, rec, body = load(rid)
        for field, old, new in spec.get("edits", []):
            rec[field], hits = replace_in(rec[field], old, new)
            if hits != 1:
                raise SystemExit(f"{rid}.{field}: {hits} hits for {old[:70]!r}")
        for field, value in spec.get("set", {}).items():
            rec[field] = value
        rec["sources"] = (rec.get("sources") or []) + spec.get("sources", [])
        if "add_relations" in spec:
            rec["relations"] = (rec.get("relations") or []) + spec["add_relations"]
        body = spec.get("body", body)
        for old, new in spec.get("body_edits", []):
            if body.count(old) != 1:
                raise SystemExit(f"{rid} body: {body.count(old)} hits")
            body = body.replace(old, new)
    rec["status"] = "draft"
    if "use_note" in rec:
        rec["use_note"]["status"] = "provisional"
    out = HERE / "candidates" / world / f"{rid}.md"
    out.parent.mkdir(parents=True, exist_ok=True)
    text = yaml.dump(rec, Dumper=Dumper, sort_keys=False, allow_unicode=True, width=100)
    out.write_text(f"---\n{text}---\n{body}", encoding="utf-8")
    return str(out.relative_to(HERE))


def main():
    findings, correct, specs = [], [], {}
    for f in sorted(glob.glob(str(HERE / "data_*.py"))):
        mod_spec = importlib.util.spec_from_file_location(pathlib.Path(f).stem, f)
        mod = importlib.util.module_from_spec(mod_spec)
        mod_spec.loader.exec_module(mod)
        findings += mod.FINDINGS
        correct += getattr(mod, "CORRECT", [])
        for rid, spec in mod.CANDIDATES.items():
            if rid in specs:
                raise SystemExit(f"two candidates for {rid}")
            specs[rid] = spec
    built = {rid: build(rid, spec) for rid, spec in specs.items()}
    keys = ("id world record_id original_claim problem defect_type severity source_file source_lines source_passage "
            "supporting_evidence conflicting_evidence proposed_wording confidence remaining_uncertainty dependencies "
            "known_or_new status candidate_file").split()
    with open(HERE / "findings.jsonl", "w", encoding="utf-8") as fh:
        for i, row in enumerate(findings, 1):
            row = dict(row, id=f"W1c-{i:03d}", world=row["record_id"].split(".", 1)[0])
            row["candidate_file"] = built.get(row["record_id"], "")
            row.setdefault("status", "candidate_prepared" if row["candidate_file"] else "source_verified")
            row.setdefault("known_or_new", "new")
            fh.write(json.dumps({k: row.get(k, "") for k in keys}, ensure_ascii=False) + "\n")
    with open(HERE / "examined-correct.jsonl", "w", encoding="utf-8") as fh:
        for row in correct:
            fh.write(json.dumps(row, ensure_ascii=False) + "\n")
    print(len(findings), "findings;", len(built), "candidates;", len(correct), "examined correct")


if __name__ == "__main__":
    main()
