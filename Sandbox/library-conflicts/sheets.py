"""Print a record's items as they stood before the audit's mends, for a reader who has not seen the audit.

python Sandbox/library-conflicts/sheets.py <development|held_back> <out folder> [--clean N] [--minor N]

Every record with a serious logged dispute is taken, then N seeded records with only minor ones and N with none.
Sheets carry neutral numbers. key.json, which holds the answers, goes beside the out folder and never in it.
"""
import argparse
import json
import pathlib
import random

import cases

FIELDS = ("statement", "field", "basis", "confidence", "label", "ref", "speaker", "establishes", "limit")


def before(key, disputes):
    """The record at the newest commit that holds a logged item's faulty wording, so without what the mend added."""
    path = f"{cases.HOME}/candidates/{key}.json"
    now = json.loads((cases.ROOT / path).read_text())
    if not disputes:
        return now
    faulty = {c["item"]: c["entry"] for c in disputes}
    commits = {c["commit"] for c in disputes}
    newest = next(h for h in cases.git("log", "--format=%h", "HEAD", "--", path).split() if h in commits)
    old = json.loads(cases.git("show", f"{newest}:{path}"))
    for group in ("claims", "passages"):
        old[group] = [faulty.get(e["id"], e) for e in old[group]]
    return old


def sheet(record):
    out = [f"TEXT: {record['file']}", f"WORK: {record['title']}", f"LINES OF THE WORK: {record.get('work_lines')}", ""]
    for entry in record["claims"] + record["passages"]:
        out.append(f"[{entry['id']}]")
        out += [f"  {f}: {entry[f]}" for f in FIELDS if entry.get(f)]
        anchors = entry.get("anchors") or [{**entry["anchor"], "lines": entry.get("lines")}]
        out += [f"  at {a.get('file', record['file'])} line {a['line']}: {a['words']}" for a in anchors]
    return "\n".join(out) + "\n"


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("side", choices=("development", "held_back"))
    parser.add_argument("out", type=pathlib.Path)
    parser.add_argument("--clean", type=int, default=0)
    parser.add_argument("--minor", type=int, default=0)
    args = parser.parse_args()
    found = json.loads((cases.OUT / f"{args.side}.json").read_text())
    disputes = {}
    for case in found:
        if case["type"] == "dispute" and case["entry"]:
            disputes.setdefault(case["record"], []).append(case)
    told = {c["record"] for c in found if c["type"] == "sound"}
    serious = sorted(k for k, cs in disputes.items() if any(c["severity"] == "serious" for c in cs))
    rng = random.Random(cases.SEED)
    minor = rng.sample(sorted((set(disputes) - set(serious)) & told), args.minor)
    clean = rng.sample(sorted(told - {c["record"] for c in found if c["type"] == "dispute"}), args.clean)
    chosen = serious + minor + clean
    rng.shuffle(chosen)
    args.out.mkdir(parents=True, exist_ok=True)
    key = {}
    for n, name in enumerate(chosen, 1):
        record = before(name, disputes.get(name, []))
        (args.out / f"R{n:02}.txt").write_text(sheet(record))
        key[f"R{n:02}"] = {"record": name, "items": [e["id"] for e in record["claims"] + record["passages"]],
                           "logged": {c["item"]: {"severity": c["severity"], **c["error"]} for c in disputes.get(name, [])}}
    args.out.with_name(args.out.name + "_key.json").write_text(json.dumps(key, ensure_ascii=False, indent=1))
    print(len(chosen), "records:", len(serious), "serious,", len(minor), "minor only,", len(clean), "clean;",
          sum(len(v["items"]) for v in key.values()), "items;",
          *(f"{sum(e['severity'] == s for v in key.values() for e in v['logged'].values())} {s}" for s in ("serious", "minor")))


if __name__ == "__main__":
    main()
