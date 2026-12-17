"""Steps 1 to 3 up to the reading: find the scholar's sections on the topic,
read their leads, resolve each lead to primary passages on the shelf.

Output, in <out>/curation_cards/:
  sections.json   every scholar section with its topic score and whether chosen
  leads.jsonl     every lead read in a chosen section, with its resolution
"""
from __future__ import annotations

import json
from dataclasses import asdict
from pathlib import Path

from index import catalog

from cic.engine.passage_finding.signposts import leads as leads_mod
from cic.engine.passage_finding.signposts import resolve, scholars

from . import topic


def window_end(world: str) -> int:
    """The world's own time_window.end, from its world_core record."""
    import yaml
    for path in sorted((catalog.REPO_ROOT / "records" / world / "world_core").glob("*.md")):
        text = path.read_text(encoding="utf-8")
        if text.startswith("---"):
            front = yaml.safe_load(text.split("---", 2)[1]) or {}
            if (front.get("time_window") or {}).get("end"):
                return int(front["time_window"]["end"])
    raise SystemExit(f"{world} has no world_core record with a time_window")


def work_dir(out_dir: Path) -> Path:
    return out_dir / "curation_cards"


def shelf_files(world: str) -> frozenset[str]:
    shelves = catalog.load_shelves()
    return frozenset(e.file for e in catalog.world_files(shelves, world))


def run(out_dir: Path, world: str = "lpc") -> dict:
    target = work_dir(out_dir)
    target.mkdir(parents=True, exist_ok=True)
    on_shelf = shelf_files(world)
    section_rows, lead_rows = [], []
    for scholar in scholars.SCHOLARS.values():
        if scholar.file not in on_shelf:
            raise SystemExit(f"{scholar.file} is not on {world}'s shelf; it may not signpost")
        lines = list(scholars.lines_of(scholar.file))
        secs = scholars.sections(scholar, out_dir)
        scores = topic.score_sections(lines, secs)
        for s in scores:
            if scholar.whole_stretch:
                s.chosen = True
            section_rows.append({"scholar": scholar.key, **asdict(s), "per_thousand": round(s.per_thousand, 2),
                                 "median": round(topic.median_rate(scores), 2)})
            if not s.chosen:
                continue
            for lead in leads_mod.find_leads(lines, s.first_line, s.last_line, scholar.key, scholar.file, s.locus,
                                             scholar.style):
                row = lead.to_json()
                row["page"] = scholars.page_at(scholar.file, lead.line)
                row["resolutions"] = []
                if lead.status == "read":
                    for group in lead.numbers:
                        res = resolve.resolve_group(lead.work, group, out_dir, on_shelf)
                        row["resolutions"].append({"numbers": group, "status": res.status, "reason": res.reason,
                                                   "targets": [asdict(t) for t in res.targets]})
                lead_rows.append(row)
    (target / "sections.json").write_text(json.dumps(section_rows, indent=1, ensure_ascii=False), encoding="utf-8")
    with open(target / "leads.jsonl", "w", encoding="utf-8") as handle:
        for row in lead_rows:
            handle.write(json.dumps(row, ensure_ascii=False) + "\n")
    return {"sections": len(section_rows), "chosen": sum(r["chosen"] for r in section_rows), "leads": len(lead_rows)}


def read_leads(out_dir: Path) -> list[dict]:
    path = work_dir(out_dir) / "leads.jsonl"
    return [json.loads(line) for line in path.read_text(encoding="utf-8").splitlines() if line.strip()]


def targets(lead_rows: list[dict]) -> dict[str, dict]:
    """Distinct resolved targets, each with the leads that point to it."""
    out: dict[str, dict] = {}
    for row in lead_rows:
        for res in row["resolutions"]:
            if res["status"] != "resolved":
                continue
            for t in res["targets"]:
                key = f"{t['work']}:{'+'.join(t['loci'])}"
                entry = out.setdefault(key, {**t, "key": key, "leads": []})
                entry["leads"].append(row["lead_id"])
    return out
