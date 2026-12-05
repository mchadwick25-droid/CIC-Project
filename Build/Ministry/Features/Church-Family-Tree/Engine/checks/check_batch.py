"""List what repeats from brief to brief (steps/batch.md, When a batch ends).

    python checks/check_batch.py <brief folder> ... [--earlier <brief folder> ...]

The folders before `--earlier` are the batch, in the order written. Those after
it are the kind's earlier briefs. It never fails a batch. It lists, and the
skeptic's seat judges.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_brief import REPO, paragraphs, sentences  # noqa: E402

sys.path.insert(0, str(REPO))
from engine.m1.profile_readability import proper_name_forms  # noqa: E402

PHRASE = 4


def words(text: str) -> list[str]:
    names = proper_name_forms(text)
    return [w.lower() for w in re.findall(r"[A-Za-z']+", text) if w not in names]


def phrases(text: str) -> set[str]:
    w = words(text)
    return {" ".join(w[i:i + PHRASE]) for i in range(len(w) - PHRASE + 1)}


def report(batch: dict[str, str], earlier: dict[str, str] | None = None) -> list[str]:
    """`batch` is in the order written; a repeat is listed under the later brief that holds it."""
    lines: list[str] = []
    for slug, text in batch.items():
        sents = sentences(text)
        lines.append(f"first sentence of {slug}: {sents[0]}")
        lines.append(f"last sentence of {slug}: {sents[-1]}")
        lines.append(f"paragraphs in {slug}: sentences in each {[len(sentences(p)) for p in paragraphs(text)]}")
    seen: dict[str, str] = {}
    for slug, text in (earlier or {}).items():
        for phrase in phrases(text):
            seen.setdefault(phrase, slug)
    for slug, text in batch.items():
        mine = phrases(text)
        for phrase in sorted(mine):
            if phrase in seen:
                lines.append(f'repeat in {slug}: "{phrase}" (first in {seen[phrase]})')
        for phrase in mine:
            seen.setdefault(phrase, slug)
    return lines


def load(folders: list[str]) -> dict[str, str]:
    return {Path(f).name: (Path(f) / f"{Path(f).name}.brief.txt").read_text(encoding="utf-8") for f in folders}


def main(argv: list[str]) -> int:
    args = argv[1:]
    cut = args.index("--earlier") if "--earlier" in args else len(args)
    if not args[:cut]:
        print(__doc__)
        return 2
    print("\n".join(report(load(args[:cut]), load(args[cut + 1:]))))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
