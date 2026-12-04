"""List what repeats from brief to brief in one batch (steps/seats.md, The batch, heard in a row).

    python checks/check_batch.py <brief folder> <brief folder> ...

It never fails a batch. It counts, and the skeptic's seat judges.
"""
from __future__ import annotations

import re
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_brief import names_out, sentences  # noqa: E402

PHRASE = 4


def words(text: str) -> list[str]:
    return re.findall(r"[a-z']+", names_out(text).lower())


def phrases(text: str) -> set[str]:
    w = words(text)
    return {" ".join(w[i:i + PHRASE]) for i in range(len(w) - PHRASE + 1)}


def frame(sentence: str) -> str:
    return " ".join(words(sentence)[:3])


def report(briefs: dict[str, str]) -> list[str]:
    share = max(2, (len(briefs) + 1) // 2)
    lines: list[str] = []
    found: dict[str, list[str]] = defaultdict(list)
    for slug, text in briefs.items():
        for phrase in phrases(text):
            found[phrase].append(slug)
    for phrase, slugs in sorted(found.items(), key=lambda kv: (-len(kv[1]), kv[0])):
        if len(slugs) >= share:
            lines.append(f'phrase in {len(slugs)} briefs: "{phrase}" ({", ".join(sorted(slugs))})')
    for label, pick in (("opening", 0), ("ending", -1)):
        frames: dict[str, list[str]] = defaultdict(list)
        for slug, text in briefs.items():
            frames[frame(sentences(text)[pick])].append(slug)
        for start, slugs in frames.items():
            if len(slugs) >= 2 and start:
                lines.append(f'{label} starts alike in {len(slugs)} briefs: "{start}" ({", ".join(sorted(slugs))})')
    shapes = {slug: [len(sentences(p)) for p in re.split(r"\n\s*\n", text) if p.strip()] for slug, text in briefs.items()}
    for slug, shape in shapes.items():
        lines.append(f"paragraphs in {slug}: {len(shape)}, sentences in each {shape}")
    return lines


def main(argv: list[str]) -> int:
    if len(argv) < 3:
        print(__doc__)
        return 2
    briefs = {}
    for folder in map(Path, argv[1:]):
        briefs[folder.name] = (folder / f"{folder.name}.brief.txt").read_text(encoding="utf-8")
    for line in report(briefs):
        print(line)
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
