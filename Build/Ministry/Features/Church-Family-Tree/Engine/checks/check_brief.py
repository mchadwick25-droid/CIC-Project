"""Count one brief against the standard's counted lines.

    python checks/check_brief.py <brief folder or brief file>

A folder named for its slug holds `<slug>.brief.txt`, or `<slug>.part1.txt`,
`<slug>.part2.txt` and so on. Parts are joined, in order, into `<slug>.brief.txt`.

Exit 1 when a hard limit is broken: reading grade past 10 or reading ease
under 60, names left out (standard/accessibility.md, Reading level). Each
sentence past 25 words is listed for the source checker (standard/telling.md,
Sentences). A grade under 8 or an average sentence under 12 words is an alarm
(standard/accessibility.md, The floor). Every other line is for the author.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

REPO = next(p for p in Path(__file__).resolve().parents if (p / "engine" / "m1" / "profile_readability.py").exists())
sys.path.insert(0, str(REPO))
from engine.m1.profile_readability import grade_profile_text  # noqa: E402

MEAN_LOW, MEAN_HIGH = 12, 20
LISTED_PAST = 25
SHORT, SHORT_RUN = 8, 3
PARAGRAPH_MAX = 4
GRADE_ALARM = 8.0
PART_WORDS = 525

SENTENCE_END = re.compile(r"(?<=[.!?])[\"”’]?\s+")
QUOTED = re.compile(r"\"[^\"]*\"|“[^”]*”")
REPORTING = re.compile(r"\b(?:wrote|writes|told|tells|said|says|reported|reports|recorded|records|described|describes)\b", re.I)
TELLS = {
    "stock word": re.compile(r"\b(?:legacy|profound(?:ly)?|testament|tapestry|enduring|remarkabl[ey])\b", re.I),
    "not X but Y": re.compile(r"\bnot\b[^.;:!?]{1,60}?,?\s+but\b", re.I),
    "dash": re.compile(r"(?<!\d)[—–](?!\d)|\s-\s"),
    "question": re.compile(r"\?"),
    "the Jews": re.compile(r"\bthe Jews\b"),
}


def sentences(text: str) -> list[str]:
    return [s.strip() for s in SENTENCE_END.split(text.strip()) if s.strip()]


def paragraphs(text: str) -> list[str]:
    return [p.strip() for p in re.split(r"\n\s*\n", text) if p.strip()]


def check(text: str) -> tuple[list[str], list[str], list[str]]:
    """Return (hard limits broken, alarms, lines to look at); the first line to look at is the summary."""
    sents = sentences(text)
    lengths = [len(s.split()) for s in sents]
    mean = sum(lengths) / len(lengths) if lengths else 0.0
    score = grade_profile_text(text)
    failures = list(score.failures) if score else []
    alarms: list[str] = []
    looks: list[str] = []
    if score and score.fk_names_out < GRADE_ALARM:
        alarms.append(f"reading grade {score.fk_names_out:.1f} is under {GRADE_ALARM}: ask whether it talks down")
    if mean < MEAN_LOW:
        alarms.append(f"sentences average {mean:.1f} words, under {MEAN_LOW}: ask whether it talks down")
    elif mean > MEAN_HIGH:
        looks.append(f"sentences average {mean:.1f} words (target {MEAN_LOW} to {MEAN_HIGH})")
    for n, s in zip(lengths, sents):
        if n > LISTED_PAST:
            looks.append(f"sentence of {n} words, for the source checker: {s[:70]}...")
    run = 0
    for s in sents:
        run = run + 1 if len(s.split()) < SHORT else 0
        if run == SHORT_RUN:
            looks.append(f"run of {SHORT_RUN} short sentences ending: {s[:70]}")
    for i, paragraph in enumerate(paragraphs(text), 1):
        count = len(sentences(paragraph))
        if count > PARAGRAPH_MAX:
            looks.append(f"paragraph {i} has {count} sentences (target 1 to {PARAGRAPH_MAX})")
    unquoted = sentences(QUOTED.sub("", text))
    for s in unquoted:
        for label, pattern in TELLS.items():
            if pattern.search(s):
                looks.append(f"{label}: {s[:70]}")
    summary = f"{len(text.split())} words, {len(sents)} sentences, mean {mean:.1f}"
    if score:
        summary += f", grade {score.fk_names_out:.1f}, ease {score.fre_names_out:.1f} (names left out)"
    summary += f", {sum(1 for s in unquoted if REPORTING.search(s))} sentences with a reporting verb"
    return failures, alarms, [summary] + looks


def parts_of(target: Path) -> tuple[Path, list[tuple[str, str]]]:
    """Return the whole-brief path and each part as (label, text). Joins part files where there are any."""
    if target.is_file():
        return target, [("the brief", target.read_text(encoding="utf-8"))]
    slug = target.name
    whole = target / f"{slug}.brief.txt"
    part_files = sorted(target.glob(f"{slug}.part*.txt"), key=lambda p: int(re.search(r"part(\d+)", p.name).group(1)))
    if not part_files:
        return whole, [("the brief", whole.read_text(encoding="utf-8"))]
    texts = [p.read_text(encoding="utf-8").strip() for p in part_files]
    whole.write_text("\n\n".join(texts) + "\n", encoding="utf-8")
    return whole, [(f"part {i}", t) for i, t in enumerate(texts, 1)]


def run(target: Path) -> tuple[bool, list[str]]:
    """Return (a hard limit is broken, the printed lines)."""
    _, parts = parts_of(target)
    failed = False
    lines: list[str] = []
    for label, text in parts:
        failures, alarms, looks = check(text)
        failed = failed or bool(failures)
        lines.append(f"{label}: {looks[0]}")
        if len(text.split()) > PART_WORDS:
            lines.append(f"look  {label} has {len(text.split())} words (a part runs up to about {PART_WORDS})")
        lines += [f"FAIL  {line}" for line in failures]
        lines += [f"ALARM {line}" for line in alarms]
        lines += [f"look  {line}" for line in looks[1:]]
    return failed, lines


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    failed, lines = run(Path(argv[1]))
    print("\n".join(lines))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
