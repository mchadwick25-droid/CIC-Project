"""Count one brief against the standard's counted lines (standard/accessibility.md, Length.md).

    python checks/check_brief.py <brief folder or brief file>

A folder named for its slug holds `<slug>.brief.txt`, or `<slug>.part1.txt`,
`<slug>.part2.txt` and so on. Parts are joined, in order, into `<slug>.brief.txt`.

Exit 1 when a hard limit is broken: reading grade past 10 or reading ease
under 60, names left out. Every sentence past 25 words is listed for the
reviewer. An average under 12 words or a grade under 8 is an alarm for the
talks-down question. Everything else is listed for the author to look at.
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

REPO = next(p for p in Path(__file__).resolve().parents if (p / "engine" / "m7" / "readability.py").exists())
sys.path.insert(0, str(REPO))
from engine.m7.readability import measure  # noqa: E402

MEAN_LOW, MEAN_HIGH = 12, 20
LISTED_PAST = 25
SHORT, SHORT_RUN = 8, 3
PARAGRAPH_MAX = 4
GRADE_MAX, EASE_MIN, GRADE_ALARM = 10.0, 60.0, 8.0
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


def names_out(text: str) -> str:
    """Drop every word that appears capitalised somewhere other than at the start of a sentence."""
    names: set[str] = set()
    for sentence in sentences(text):
        for word in re.findall(r"[A-Za-z']+", sentence)[1:]:
            if word[0].isupper():
                names.add(word)
    return re.sub(r"[A-Za-z']+", lambda m: "" if m.group(0) in names else m.group(0), text)


def figures(text: str) -> dict:
    sents = sentences(text)
    lengths = [len(s.split()) for s in sents]
    level = measure(names_out(text))
    return {
        "words": len(text.split()),
        "sentences": len(sents),
        "mean": sum(lengths) / len(lengths) if lengths else 0.0,
        "grade": level.get("fk_grade"),
        "ease": level.get("fre"),
        "long": [(n, s) for s, n in zip(sents, lengths) if n > LISTED_PAST],
        "reporting": sum(1 for s in sentences(QUOTED.sub("", text)) if REPORTING.search(s)),
    }


def check(text: str) -> tuple[list[str], list[str], list[str]]:
    """Return (hard limits broken, alarms, lines to look at); the first line to look at is the summary."""
    fig = figures(text)
    failures: list[str] = []
    alarms: list[str] = []
    looks: list[str] = []
    if fig["grade"] is not None:
        if fig["grade"] > GRADE_MAX:
            failures.append(f"reading grade {fig['grade']} (limit {GRADE_MAX}), names left out")
        if fig["ease"] < EASE_MIN:
            failures.append(f"reading ease {fig['ease']} (limit {EASE_MIN}), names left out")
        if fig["grade"] < GRADE_ALARM:
            alarms.append(f"reading grade {fig['grade']} is under {GRADE_ALARM}: ask whether it talks down")
    if fig["mean"] < MEAN_LOW:
        alarms.append(f"sentences average {fig['mean']:.1f} words, under {MEAN_LOW}: ask whether it talks down")
    elif fig["mean"] > MEAN_HIGH:
        looks.append(f"sentences average {fig['mean']:.1f} words (aim {MEAN_LOW} to {MEAN_HIGH})")
    for n, s in fig["long"]:
        looks.append(f"sentence of {n} words, for the reviewer: {s[:70]}...")
    run = 0
    for s in sentences(text):
        run = run + 1 if len(s.split()) < SHORT else 0
        if run == SHORT_RUN:
            looks.append(f"run of {SHORT_RUN} short sentences ending: {s[:70]}")
    for i, paragraph in enumerate((p for p in re.split(r"\n\s*\n", text) if p.strip()), 1):
        count = len(sentences(paragraph))
        if count > PARAGRAPH_MAX:
            looks.append(f"paragraph {i} has {count} sentences (aim 1 to {PARAGRAPH_MAX})")
    for s in sentences(QUOTED.sub("", text)):
        for label, pattern in TELLS.items():
            if pattern.search(s):
                looks.append(f"{label}: {s[:70]}")
    summary = f"{fig['words']} words, {fig['sentences']} sentences, mean {fig['mean']:.1f}"
    if fig["grade"] is not None:
        summary += f", grade {fig['grade']}, ease {fig['ease']} (names left out)"
    summary += f", {fig['reporting']} sentences with a reporting verb"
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


def main(argv: list[str]) -> int:
    if len(argv) != 2:
        print(__doc__)
        return 2
    whole, parts = parts_of(Path(argv[1]))
    failed = False
    for label, text in parts:
        failures, alarms, looks = check(text)
        failed = failed or bool(failures)
        print(f"{label}: {looks[0]}")
        if len(text.split()) > PART_WORDS:
            print(f"look  {label} has {len(text.split())} words (a part runs up to about {PART_WORDS})")
        for line in failures:
            print("FAIL ", line)
        for line in alarms:
            print("ALARM", line)
        for line in looks[1:]:
            print("look ", line)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
