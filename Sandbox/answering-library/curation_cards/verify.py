"""Step 3, the reading: does each resolved passage hold what the scholar cites
it for, and does it bear on the question?

Packets are written for in-session readers (no API call). One packet holds a
batch of targets; for each, the primary passage and every lead that points to
it, with the scholar's own lines. The reader answers in a JSON file beside the
packet. Import refuses an answer file that names a target or lead not in its
packet, leaves one out, or gives a value outside the allowed sets.

A lead is kept when its reader says the passage holds the cited point ("yes"
or "partly"). A target is kept when at least one lead holds and the passage
bears on at least one sub-question of the topic. Everything dropped is kept in
the log with its reason.
"""
from __future__ import annotations

import json
import random
from pathlib import Path

import yaml

from index.catalog import REPO_ROOT

from cic.engine.passage_finding.signposts import resolve, scholars

from . import gather

HOLDS = ("yes", "partly", "no", "unclear")
SECTION_BATCH = 22
WHOLE_BATCH = 5
SUBQUESTIONS = REPO_ROOT / "Build" / "Ministry" / "Features" / "Question-Coverage" / "Repository" / "07-subquestions.yaml"
TOPIC_CLUSTER = "C4"

INSTRUCTION = """You are checking leads for a library pilot. A modern scholar ({scholars}) cites primary passages in footnotes. For each target below you get the primary passage (Latin or English, from our own vendored edition) and the scholar's whole printed page for each citation, at the end of the packet (OCR text; footnotes sit at the foot of the page and may be jumbled across two columns; the body text the footnote supports is on the same page, marked by a footnote sign that the OCR may garble).

For each target, answer:
1. For each lead: what is the scholar citing this passage for (at most 20 words, your paraphrase of the scholar's point, or "unclear" if the OCR lines don't show it), and does the primary passage hold that point? holds = "yes" | "partly" | "no" | "unclear". Judge from the primary text only. "no" when the passage does not say what it is cited for (for example the citation points to the wrong letter or section). Give a short note (at most 25 words) when holds is not "yes".
2. "sections": only for a target marked WHOLE LETTER, list the one or two section loci (as printed, e.g. "letter55.section13") that hold the scholar's point; [] if none does. For other targets give [].
3. "bears_on": which of the sub-questions listed below the passage itself bears on, judged from what the primary text says (for a whole letter, from the sections you named). [] if none. Do not count a bare mention: the passage must say something about it.
4. "reason": at most 25 words on why it bears on them, or why not.

Sub-questions ({cluster}: "{question}"):
{subquestions}

Answer with one JSON object, and nothing else, written to the reply path you were given:
{{"targets": [{{"target": "<target key>", "leads": [{{"lead_id": "<id>", "cited_for": "...", "holds": "yes", "note": ""}}], "sections": [], "bears_on": ["C4.S1"], "reason": "..."}}]}}
Every target and every lead below must appear exactly once.
"""


def subquestion_labels(cluster: str = TOPIC_CLUSTER) -> dict[str, str]:
    data = yaml.safe_load(SUBQUESTIONS.read_text(encoding="utf-8"))
    return {s["id"]: s["label"] for s in data["subquestions"] if s["id"].startswith(cluster + ".")}


def _passage_text(out_dir: Path, file: str, passage_ids) -> list[tuple[str, str]]:
    by_id = {p.passage_id: p for p in resolve.file_passages(str(out_dir), file)}
    return [(by_id[i].division_locus, " ".join(by_id[i].text.split())) for i in passage_ids if i in by_id]


def letter_opening(out_dir: Path, file: str, locus: str, words: int = 45) -> str | None:
    """The salutation of the letter a section belongs to: who writes to whom."""
    letter = locus.split(".")[0]
    if not letter.startswith("letter") or locus.endswith(".section1"):
        return None
    for p in resolve.body(resolve.file_passages(str(out_dir), file)):
        if p.division_locus.split("/")[0] == f"{letter}.section1":
            return " ".join(p.text.split()[:words])
    return None


def export(out_dir: Path, seed: int = 7) -> list[Path]:
    rows = gather.read_leads(out_dir)
    by_id = {r["lead_id"]: r for r in rows}
    targets = list(gather.targets(rows).values())
    random.Random(seed).shuffle(targets)
    labels = subquestion_labels()
    directory = gather.work_dir(out_dir) / "verify"
    directory.mkdir(parents=True, exist_ok=True)
    batches: list[list[dict]] = []
    for scope, size in (("section", SECTION_BATCH), ("whole", WHOLE_BATCH)):
        group = [t for t in targets if t["scope"] == scope]
        batches += [group[i:i + size] for i in range(0, len(group), size)]
    paths = []
    for number, batch in enumerate(batches, 1):
        scholars_named = sorted({by_id[l]["scholar"].title() for t in batch for l in t["leads"]})
        parts = [INSTRUCTION.format(scholars=", ".join(scholars_named), cluster=TOPIC_CLUSTER,
                                    question="What did they believe about salvation?",
                                    subquestions="\n".join(f"- {k}: {v}" for k, v in labels.items()))]
        manifest = []
        pages: dict[tuple, str] = {}
        for t in batch:
            work = resolve.WORKS[t["work"]]
            head = f"\n## TARGET {t['key']}" + ("  (WHOLE LETTER: name the sections)" if t["scope"] == "whole" else "")
            parts.append(head)
            parts.append(f"Work: {work.title}; author: {work.author}; file: {work.file}")
            opening = letter_opening(out_dir, t["file"], t["loci"][0] + (".section2" if t["scope"] == "whole" else ""))
            if opening and t["scope"] != "whole":
                parts.append(f"Opening of this letter (for who writes to whom): {opening}")
            for locus, text in _passage_text(out_dir, t["file"], t["passage_ids"]):
                parts.append(f"[{locus}] {text}")
            for lead_id in dict.fromkeys(t["leads"]):
                lead = by_id[lead_id]
                span = scholars.page_span(lead["scholar_file"], lead["line"])
                page_key = (lead["scholar"], span)
                if page_key not in pages:
                    pages[page_key] = f"P{len(pages) + 1}"
                parts.append(f"LEAD {lead_id}: {lead['scholar'].title()}, printed page {lead['page'] or '?'} "
                             f"(see SCHOLAR PAGE {pages[page_key]}), line {lead['line']}, reads \"{lead['raw']}\"")
            manifest.append({"target": t["key"], "leads": list(dict.fromkeys(t["leads"])), "scope": t["scope"],
                             "loci": [locus for locus, _ in _passage_text(out_dir, t["file"], t["passage_ids"])]})
        parts.append("\n# SCHOLAR PAGES (OCR; each line starts with its line number in the vendored file)")
        for (scholar_key, (first, last)), label in pages.items():
            file = scholars.SCHOLARS[scholar_key].file
            text = scholars.lines_of(file)
            body = "\n".join(f"{n} {text[n - 1].strip()}" for n in range(first, last + 1) if text[n - 1].strip())
            parts.append(f"\n## SCHOLAR PAGE {label}: {scholars.SCHOLARS[scholar_key].name}, lines {first}-{last}\n{body}")
        packet = directory / f"batch{number:02d}.in.md"
        packet.write_text("\n".join(parts) + "\n", encoding="utf-8")
        (directory / f"batch{number:02d}.manifest.json").write_text(json.dumps(manifest, indent=1), encoding="utf-8")
        paths.append(packet)
    return paths


class ImportError_(ValueError):
    pass


def validate(manifest: list[dict], answer: dict, labels: set[str]) -> list[str]:
    problems = []
    expected = {m["target"]: m for m in manifest}
    seen = set()
    for item in answer.get("targets", []):
        key = item.get("target")
        if key not in expected:
            problems.append(f"unknown target {key}")
            continue
        if key in seen:
            problems.append(f"target {key} repeated")
        seen.add(key)
        want = set(expected[key]["leads"])
        got = [l.get("lead_id") for l in item.get("leads", [])]
        if set(got) != want or len(got) != len(want):
            problems.append(f"{key}: leads {sorted(got)} != {sorted(want)}")
        for l in item.get("leads", []):
            if l.get("holds") not in HOLDS:
                problems.append(f"{key}: holds '{l.get('holds')}'")
        for s in item.get("bears_on", []):
            if s not in labels:
                problems.append(f"{key}: bears_on '{s}'")
        for s in item.get("sections", []):
            if s not in expected[key]["loci"]:
                problems.append(f"{key}: section '{s}' not in the packet")
        if expected[key]["scope"] != "whole" and item.get("sections"):
            problems.append(f"{key}: sections given for a section target")
    for key in set(expected) - seen:
        problems.append(f"target {key} missing")
    return problems


def import_all(out_dir: Path) -> dict:
    directory = gather.work_dir(out_dir) / "verify"
    labels = set(subquestion_labels())
    results, problems = [], {}
    for manifest_path in sorted(directory.glob("batch*.manifest.json")):
        stem = manifest_path.name.replace(".manifest.json", "")
        reply = directory / f"{stem}.out.json"
        if not reply.is_file():
            problems[stem] = ["no answer file"]
            continue
        manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        try:
            answer = json.loads(reply.read_text(encoding="utf-8"))
        except json.JSONDecodeError as error:
            problems[stem] = [f"not JSON: {error}"]
            continue
        found = validate(manifest, answer, labels)
        if found:
            problems[stem] = found
            continue
        for item in answer["targets"]:
            item["batch"] = stem
            results.append(item)
    (directory / "verified.json").write_text(json.dumps(results, indent=1, ensure_ascii=False), encoding="utf-8")
    return {"targets": len(results), "refused": problems}


def kept(out_dir: Path) -> dict[str, dict]:
    """Verified targets that pass: a lead holds and the passage bears on the topic."""
    path = gather.work_dir(out_dir) / "verify" / "verified.json"
    out = {}
    for item in json.loads(path.read_text(encoding="utf-8")):
        holds = any(l["holds"] in ("yes", "partly") for l in item["leads"])
        if holds and item["bears_on"]:
            out[item["target"]] = item
    return out
