"""Batches of works for the workflows: make a list, and print one batch for the agent that takes it.

  python Sandbox/library-context/batches.py make <jobs.json> <out.json> [--size 4]     works with no record yet
  python Sandbox/library-context/batches.py show <batches.json> <n> [<which one>]      a batch, or one work of it
  python Sandbox/library-context/batches.py added <transcripts folder> <out.json>      items a checker wrote, not yet read by another
  python Sandbox/library-context/batches.py show-added <batches.json> <n>
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import manifest
import sheets


def make(jobs: list[dict], size: int) -> list[list[dict]]:
    by_text: dict[str, list[dict]] = defaultdict(list)
    for job in jobs:
        if not (sheets.RECORDS / f"{job['key']}.json").is_file():
            by_text[job["file"]].append({"key": job["key"], "pack": job["pack"]})
    return [works[i:i + size] for works in by_text.values() for i in range(0, len(works), size)]


def grams(text: str) -> set[tuple[str, ...]]:
    words = re.findall(r"\w+", text.lower())
    return {tuple(words[i:i + 3]) for i in range(len(words) - 2)}


def written(transcript: Path) -> set[tuple[str, ...]]:
    """Every three-word run an agent put into a tool call."""
    out: list[str] = []

    def strings(value) -> None:
        if isinstance(value, str):
            out.append(re.sub(r"\\+[nt]", " ", value))
        elif isinstance(value, dict):
            for v in value.values():
                strings(v)
        elif isinstance(value, list):
            for v in value:
                strings(v)

    def calls(value) -> None:
        if isinstance(value, dict):
            if value.get("type") == "tool_use":
                strings(value.get("input"))
            else:
                for v in value.values():
                    calls(v)
        elif isinstance(value, list):
            for v in value:
                calls(v)

    for line in transcript.read_text(encoding="utf-8").splitlines():
        calls(json.loads(line))
    return grams(" ".join(out))


def added(transcripts: Path, share: float = 0.25, size: int = 6) -> list[list[list]]:
    """Items of checked records of which the first writer wrote less than `share`."""
    writers: dict[str, list[Path]] = defaultdict(list)
    for journal in transcripts.glob("*/journal.jsonl"):
        for line in journal.read_text(encoding="utf-8").splitlines():
            entry = json.loads(line)
            result = entry.get("result")
            if entry.get("type") == "result" and isinstance(result, dict):
                for work in result.get("works", []):
                    if "claims" in work:
                        writers[work["key"]].append(journal.parent / f"agent-{entry['agentId']}.jsonl")
    out = []
    for key, reviews in sorted(manifest.ledger().items()):
        path = sheets.RECORDS / f"{key}.json"
        if "check" not in reviews or "audit" in reviews or "second_reading" in reviews or not path.is_file() or key not in writers:
            continue
        old = set().union(*(written(p) for p in writers[key] if p.is_file()))
        record = sheets.load(path)
        new = []
        for item in record["claims"] + record["passages"]:
            own = grams(item.get("statement") or item["establishes"])
            if not own or len(own & old) / len(own) < share:
                new.append(item["id"])
        if new:
            out.append([key, new])
    return [out[i:i + size] for i in range(0, len(out), size)]


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Batches of works for the Library-Context workflows.")
    sub = parser.add_subparsers(dest="command", required=True)
    p = sub.add_parser("make")
    p.add_argument("jobs", type=Path)
    p.add_argument("out", type=Path)
    p.add_argument("--size", type=int, default=4)
    p = sub.add_parser("show")
    p.add_argument("batches", type=Path)
    p.add_argument("n", type=int)
    p.add_argument("which", type=int, nargs="?")
    p = sub.add_parser("added")
    p.add_argument("transcripts", type=Path)
    p.add_argument("out", type=Path)
    p = sub.add_parser("show-added")
    p.add_argument("batches", type=Path)
    p.add_argument("n", type=int)
    args = parser.parse_args(argv)
    place = sheets.RECORDS.relative_to(sheets.REPO)
    if args.command in ("make", "added"):
        found = make(json.loads(args.jobs.read_text(encoding="utf-8")), args.size) if args.command == "make" else added(args.transcripts)
        args.out.write_text(json.dumps(found, ensure_ascii=False), encoding="utf-8")
        print(len(found), "batches,", sum(map(len, found)), "works")
        return 0
    batch = json.loads(args.batches.read_text(encoding="utf-8"))[args.n]
    if args.command == "show-added":
        for key, items in batch:
            print(f"key {key}\n  record {place}/{key}.json\n  items {' '.join(items)}")
        return 0
    for work in batch if args.which is None else [batch[args.which % len(batch)]]:
        print(f"key {work['key']}\n  evidence pack {work['pack']}\n  record {place}/{work['key']}.json")
    return 0


if __name__ == "__main__":
    sys.exit(main())
