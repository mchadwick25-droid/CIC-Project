"""List what repeats from brief to brief (steps/batch.md, When a batch ends).

    python checks/check_batch.py <brief folder> ... [--earlier <brief folder> ...]

The folders before `--earlier` are the batch, in the order written. Those after
it are the kind's earlier briefs. It never fails a batch. It lists, and the
skeptic's seat judges. Each list is set brief beside brief: each part's opening,
each center, the joining moves `check_brief.py` lists, glosses given more than
once, and four-word phrases shared between parts or briefs.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_brief import REPO, glossed_again, glosses, joining_moves, paragraphs, parts_of, sentences  # noqa: E402

sys.path.insert(0, str(REPO))
from engine.m1.profile_readability import proper_name_forms  # noqa: E402

PHRASE = 4


def words(text: str) -> list[str]:
    names = proper_name_forms(text)
    return [w.lower() for w in re.findall(r"[A-Za-z']+", text) if w not in names]


def phrases(text: str) -> set[str]:
    w = words(text)
    return {" ".join(w[i:i + PHRASE]) for i in range(len(w) - PHRASE + 1)}


Brief = str | list[tuple[str, str]]


def as_parts(brief: Brief) -> list[tuple[str, str]]:
    return [("the brief", brief)] if isinstance(brief, str) else brief


def whole(brief: Brief) -> str:
    return "\n\n".join(text for _, text in as_parts(brief))


def side_by_side(batch: dict[str, Brief], centers: dict[str, str]) -> list[str]:
    """Each list brief beside brief, so a move every brief makes is seen at once."""
    lines: list[str] = []
    for slug, brief in batch.items():
        for label, text in as_parts(brief):
            sents = sentences(text)
            if sents:
                lines.append(f"{label} of {slug} opens: {sents[0]}")
    lines += [f"center of {slug}: {centers[slug]}" for slug in batch if centers.get(slug)]
    moves = {slug: joining_moves(as_parts(brief)) for slug, brief in batch.items()}
    order = list(dict.fromkeys(move for found in moves.values() for move, _, _ in found))
    for move in order:
        for slug, found in moves.items():
            lines += [f"{move} in {slug}, {label}: {what}" for m, label, what in found if m == move]
    found = [(f"{slug} {label}", head, gloss) for slug, brief in batch.items() for label, head, gloss in glosses(as_parts(brief))]
    lines += glossed_again(found)
    for slug, brief in batch.items():
        parts = as_parts(brief)
        for i, (label, text) in enumerate(parts):
            for earlier_label, earlier_text in parts[:i]:
                for phrase in sorted(phrases(text) & phrases(earlier_text)):
                    lines.append(f'repeat between parts of {slug}: "{phrase}" ({earlier_label}, {label})')
    return lines


def report(batch: dict[str, Brief], earlier: dict[str, Brief] | None = None, centers: dict[str, str] | None = None) -> list[str]:
    """`batch` is in the order written, each brief its text or its parts; a repeat is listed under the later brief that holds it."""
    lines: list[str] = []
    for slug, brief in batch.items():
        text = whole(brief)
        sents = sentences(text)
        lines.append(f"first sentence of {slug}: {sents[0]}")
        lines.append(f"last sentence of {slug}: {sents[-1]}")
        lines.append(f"paragraphs in {slug}: sentences in each {[len(sentences(p)) for p in paragraphs(text)]}")
    lines += side_by_side(batch, centers or {})
    seen: dict[str, str] = {}
    for slug, brief in (earlier or {}).items():
        for phrase in phrases(whole(brief)):
            seen.setdefault(phrase, slug)
    for slug, brief in batch.items():
        text = whole(brief)
        mine = phrases(text)
        for phrase in sorted(mine):
            if phrase in seen:
                lines.append(f'repeat in {slug}: "{phrase}" (first in {seen[phrase]})')
        for phrase in mine:
            seen.setdefault(phrase, slug)
    return lines


def load(folders: list[str]) -> dict[str, Brief]:
    return {Path(f).name: parts_of(Path(f))[1] for f in folders}


def centers_of(folders: list[str]) -> dict[str, str]:
    return {Path(f).name: (Path(f) / "Center.txt").read_text(encoding="utf-8").strip() for f in folders if (Path(f) / "Center.txt").exists()}


def main(argv: list[str]) -> int:
    args = argv[1:]
    cut = args.index("--earlier") if "--earlier" in args else len(args)
    if not args[:cut]:
        print(__doc__)
        return 2
    print("\n".join(report(load(args[:cut]), load(args[cut + 1:]), centers_of(args[:cut]))))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
