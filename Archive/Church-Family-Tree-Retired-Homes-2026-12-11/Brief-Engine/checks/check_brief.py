"""Check one brief's sentence lengths, reading level and tells (Standard.md).

    python checks/check_brief.py <brief.txt>

Exit 1 when a hard limit is broken: a sentence past 30 words, reading grade
past 10, or reading ease under 60, names left out. Everything else is listed
as a warning for the author to look at.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

REPO = next(p for p in Path(__file__).resolve().parents if (p / "engine" / "m7" / "readability.py").exists())
sys.path.insert(0, str(REPO))
from engine.m7.readability import measure  # noqa: E402

MEAN_LOW, MEAN_HIGH = 14, 18
MOST_UNDER, HARD_MAX = 25, 30
SHORT, SHORT_RUN = 8, 3
PARAGRAPH_MAX = 5
GRADE_MAX, EASE_MIN = 10.0, 60.0

SENTENCE_END = re.compile(r"(?<=[.!?])[\"”’]?\s+")
QUOTED = re.compile(r"\"[^\"]*\"|“[^”]*”")
TELLS = {
    "stock word": re.compile(r"\b(?:legacy|profound(?:ly)?|testament|tapestry|enduring|remarkabl[ey])\b", re.I),
    "not X but Y": re.compile(r"\bnot\b[^.;:!?]{1,60}?,?\s+but\b", re.I),
    "dash": re.compile(r"(?<!\d)[—–](?!\d)|\s-\s"),
    "question": re.compile(r"\?"),
    "the Jews": re.compile(r"\bthe Jews\b"),
}


def sentences(text: str) -> list[str]:
    return [s.strip() for s in SENTENCE_END.split(text.strip()) if s.strip()]


def names_out(text: str) -> str:
    """Drop capitalised words that do not open a sentence, and any word that appears capitalised mid-sentence."""
    names: set[str] = set()
    for sentence in sentences(text):
        for word in re.findall(r"[A-Za-z']+", sentence)[1:]:
            if word[0].isupper():
                names.add(word)
    return re.sub(r"[A-Za-z']+", lambda m: "" if m.group(0) in names else m.group(0), text)


def check(text: str) -> tuple[list[str], list[str]]:
    failures: list[str] = []
    warnings: list[str] = []
    sents = sentences(text)
    lengths = [len(s.split()) for s in sents]
    mean = sum(lengths) / len(lengths)
    over_most = [s for s, n in zip(sents, lengths) if MOST_UNDER < n <= HARD_MAX]
    for s, n in zip(sents, lengths):
        if n > HARD_MAX:
            failures.append(f"sentence of {n} words (limit {HARD_MAX}): {s[:70]}...")
    if not MEAN_LOW <= mean <= MEAN_HIGH:
        warnings.append(f"sentences average {mean:.1f} words (aim {MEAN_LOW} to {MEAN_HIGH})")
    if len(over_most) > len(sents) / 5:
        warnings.append(f"{len(over_most)} of {len(sents)} sentences run past {MOST_UNDER} words")
    run = 0
    for s, n in zip(sents, lengths):
        run = run + 1 if n < SHORT else 0
        if run == SHORT_RUN:
            warnings.append(f"run of {SHORT_RUN} short sentences ending: {s[:70]}")
    for i, paragraph in enumerate((p for p in re.split(r"\n\s*\n", text) if p.strip()), 1):
        count = len(sentences(paragraph))
        if count > PARAGRAPH_MAX:
            warnings.append(f"paragraph {i} has {count} sentences (usually 2 to {PARAGRAPH_MAX})")
    level = measure(names_out(text))
    if level["scored"]:
        if level["fk_grade"] > GRADE_MAX:
            failures.append(f"reading grade {level['fk_grade']} (limit {GRADE_MAX}), names left out")
        if level["fre"] < EASE_MIN:
            failures.append(f"reading ease {level['fre']} (limit {EASE_MIN}), names left out")
    narrator = QUOTED.sub("", text)
    for s in sentences(narrator):
        for label, pattern in TELLS.items():
            if pattern.search(s):
                warnings.append(f"{label}: {s[:70]}")
    summary = f"{len(text.split())} words, {len(sents)} sentences, mean {mean:.1f}"
    if level["scored"]:
        summary += f", grade {level['fk_grade']}, ease {level['fre']} (names left out)"
    return failures, [summary] + warnings


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    failures, notes = check(Path(argv[1]).read_text(encoding="utf-8"))
    print(notes[0])
    for line in failures:
        print("FAIL ", line)
    for line in notes[1:]:
        print("look ", line)
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
