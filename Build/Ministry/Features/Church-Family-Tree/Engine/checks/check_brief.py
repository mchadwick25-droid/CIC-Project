"""Count one brief against the standard's counted lines.

    python checks/check_brief.py <brief folder or brief file>

A folder named for its slug holds `<slug>.brief.txt`, or `<slug>.part1.txt`,
`<slug>.part2.txt` and so on. Parts are joined, in order, into `<slug>.brief.txt`.

Exit 1 when a hard limit is broken: reading grade past 10 or reading ease
under 60, names left out (standard/accessibility.md, Reading level). Each
sentence past 25 words is listed for the source checker (standard/telling.md,
Sentences). Each likely tell (standard/craft.md, Nothing machine-made) is listed
for the claims check to rule on (steps/claims-check.md). A grade under 8 or an
average sentence under 12 words is an alarm (standard/accessibility.md, The floor). Each word on the
research file's Words to explain that a part uses with no plain word near its first use there is
listed for the source checker (bar 21). Every other line is for the author.
"""
from __future__ import annotations

import json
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
STORY_WORDS = 700
SCOPED = ("person", "story", "council", "era", "river")

SENTENCE_END = re.compile(r"(?<=[.!?])[\"”’]?\s+")
QUOTED = re.compile(r"\"[^\"]*\"|“[^”]*”")
QUOTE_MARK = "[quote]"
REPORTING = re.compile(r"\b(?:wrote|writes|told|tells|said|says|reported|reports|recorded|records|described|describes)\b", re.I)
TELLS = {
    "stock word": re.compile(r"\b(?:legacy|profound(?:ly)?|testament|tapestry|enduring|remarkabl[ey])\b", re.I),
    "not X but Y": re.compile(r"\bnot\b[^.;:!?]{1,60}?,?\s+but\b", re.I),
    "dash": re.compile(r"(?<!\d)[—–](?!\d)|\s-\s"),
    "question": re.compile(r"\?"),
    "the Jews": re.compile(r"\bthe Jews\b"),
    "filler word": re.compile(r"\b(?:simply|indeed|in fact|truly|very|really|actually|quite|clearly|certainly|of course|ultimately|deeply)\b", re.I),
    "summing-up opener": re.compile(r"^(?:So|Thus|In short|In the end|In this way|(?:That|This|Such) (?:is|was|were))\b(?! that\b)"),
}
LIST_ITEM = 12
OPENS_SETTING = re.compile(r"^(?:at|in|on|from|under|after|before|around|about|early|late|later|when|by|across|generations|centuries|half|writing)\b", re.I)
WORD = re.compile(r"[A-Za-z0-9][A-Za-z0-9'’-]*")
STOP = set("""a an the and or but nor so yet for of to in on at by from with as into onto upon over under about after before
around across through than then that this these those there here it its he his him she her they them their we our us you your
i me my who whom whose which what when where why how is was were be been being are am has had have do did does not no
all any each every some such one also only own same other others more most very can could would should may might must shall
will said says say wrote writes told tells""".split())
SAID_AGAIN = 4
DATE_WORDS = {"year", "years", "emperor", "reign", "century"}
BARE = 9
REPORT_TAG = re.compile(r"^(?:\S+ ){0,3}(?:wrote|writes|said|says|added|replied|reports|answered)$|^(?:by (?:his|her|their) own account|in (?:his|her|their) words)$", re.I)
OPENS_CLAUSE = re.compile(r"^(?:who|whom|whose|which|where|when|since|because|though|although|while|if|as)\b", re.I)


def unquote(text: str) -> str:
    """The narrator's own words: each quote set to a mark, keeping the stop that ends it."""
    return QUOTED.sub(lambda m: QUOTE_MARK + (m.group(0)[-2] if m.group(0)[-2:-1] in ".!?" else ""), text)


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
    unquoted = sentences(unquote(text))
    for s in unquoted:
        for label, pattern in TELLS.items():
            if pattern.search(s):
                looks.append(f"{label}: {s[:70]}")
        if is_list_of_three(s):
            looks.append(f"pattern of three: {s[:70]}")
        if is_bare(s):
            looks.append(f"short line with no one in it: {s[:70]}")
    summary = f"{len(text.split())} words, {len(sents)} sentences, mean {mean:.1f}"
    if score:
        summary += f", grade {score.fk_names_out:.1f}, ease {score.fre_names_out:.1f} (names left out)"
    summary += f", {sum(1 for s in unquoted if REPORTING.search(s))} sentences with a reporting verb"
    return failures, alarms, [summary] + looks


def content(sentence: str) -> set[str]:
    """The sentence's own words, cut to their first five letters."""
    return {w.lower()[:5] for w in WORD.findall(sentence) if w.lower() not in STOP}


def is_list_of_three(sentence: str) -> bool:
    """Three in a row (standard/craft.md, Nothing machine-made): short items, "X, Y and Z", or three clauses, "A, B, and C"."""
    segments = [seg.strip() for seg in re.split(r"[,;:]", sentence.replace(QUOTE_MARK, "").rstrip(".!?")) if seg.strip() and not REPORT_TAG.match(seg.strip())]
    for i in range(len(segments) - 1):
        first, second = segments[i], segments[i + 1]
        third = segments[i + 2] if i + 2 < len(segments) else ""
        pair = re.fullmatch(r"(\S+(?: \S+){0,3}) (?:and|or) (\S+(?: \S+){0,4})", second)
        if pair and not (i == 0 and OPENS_SETTING.match(first)):
            return True
        if len(second.split()) <= 4 and re.fullmatch(r"(?:and|or) \S+(?: \S+){0,4}", third) and not (i == 0 and OPENS_SETTING.match(first)):
            return True
        clauses = (first, second, third[4:] if third.startswith("and ") else "")
        if all(3 <= len(c.split()) <= LIST_ITEM for c in clauses) and not OPENS_CLAUSE.match(first):
            return True
    return False


def is_bare(sentence: str) -> bool:
    """A short line with no name, number or quote in it: a signpost, a filler or a moral more often than an act."""
    words = sentence.split()
    return len(words) < BARE and QUOTE_MARK not in sentence and not re.search(r"\d", sentence) and not any(w[:1].isupper() for w in words[1:])


def said_again(parts: list[tuple[str, str]]) -> list[str]:
    """Each run of SAID_AGAIN words or more in the narrator's voice that an earlier sentence already used."""
    seen: set[tuple[str, ...]] = set()
    looks: list[str] = []
    for label, text in parts:
        for s in sentences(unquote(text)):
            words = [w.lower() for w in WORD.findall(s.replace(QUOTE_MARK, " "))]
            grams = [tuple(words[i:i + SAID_AGAIN]) for i in range(len(words) - SAID_AGAIN + 1)]
            runs: list[list[int]] = []
            for i in (i for i, g in enumerate(grams) if g in seen):
                if runs and i <= runs[-1][1]:
                    runs[-1][1] = i + SAID_AGAIN
                else:
                    runs.append([i, i + SAID_AGAIN])
            runs = [r for r in runs if sum(w not in STOP | DATE_WORDS for w in words[r[0]:r[1]]) >= 2]
            if runs:
                said = "; ".join(" ".join(words[a:b]) for a, b in runs)
                looks.append(f"phrase used again in {label} ({said}): {s[:70]}")
            seen |= set(grams)
    return looks


def openings_and_closes(parts: list[tuple[str, str]]) -> list[str]:
    """Each later part's first sentence beside part one's first minute, and each part's last sentence."""
    looks: list[str] = []
    first_minute = content(" ".join(parts[0][1].split()[:150])) if parts else set()
    for i, (label, text) in enumerate(parts):
        sents = sentences(text)
        if not sents:
            continue
        if i:
            shared = sorted(content(sents[0]) & first_minute)
            looks.append(f"{label} opens (words of part one's first minute: {', '.join(shared) or 'none'}): {sents[0][:70]}")
        looks.append(f"{label} closes: {sents[-1][:70]}")
    return looks


KNOWN = {"bishop", "deacon", "scripture", "gospel", "church"}  # standard/accessibility.md, A new word


def words_to_explain(research: str) -> list[tuple[list[str], str]]:
    """Each row of Words to explain: its terms (a one-word gloss in brackets counts as one) and the plain word."""
    found = re.search(r"(?m)^#+\s+Words to explain.*$", research)
    rows: list[tuple[list[str], str]] = []
    for line in (research[found.end():] if found else "").splitlines():
        line = line.strip()
        if re.match(r"^#+\s", line) or (rows and not line.startswith("|")):
            break
        cells = [c.strip() for c in line.strip("|").split("|")]
        if not line.startswith("|") or len(cells) < 2 or re.fullmatch(r"[\s:|-]+", line) or cells[0].lower() == "word":
            continue
        head, _, bracket = cells[0].partition("(")
        terms = [t.strip() for t in head.split(",") if t.strip()]
        inner = bracket.rstrip(")").strip()
        if inner and " " not in inner and inner[:1].islower():
            terms.append(inner)
        rows.append(([t for t in terms if t.lower() not in KNOWN], cells[1]))
    return rows


def gloss_lines(folder: Path, parts: list[tuple[str, str]]) -> list[str]:
    """Each word to explain whose first use in a part has no plain word in that sentence or the one on either side."""
    research = folder / "Research.md"
    if not research.exists():
        return []
    out: list[str] = []
    for terms, plain in words_to_explain(research.read_text(encoding="utf-8")):
        stems = {w.lower()[:5] for w in WORD.findall(plain) if len(w) > 3 and w.lower() not in STOP}
        for label, text in parts:
            sents = sentences(text)
            for term in terms:
                hit = next((i for i, s in enumerate(sents) if re.search(rf"\b{re.escape(term)}(?:s|es)?\b", s, re.I)), None)
                if hit is None:
                    continue
                near = {w.lower()[:5] for s in sents[max(hit - 1, 0):hit + 2] for w in WORD.findall(s)}
                if stems and not stems & near:
                    out.append(f"gloss {label}: \"{term}\" first comes with no plain word near it ({plain[:40]}): {sents[hit][:70]}")
                break
    return out


LIBRARIES = ("Tradition-Briefs", "Council-Briefs", "Era-Briefs", "River-Briefs", "Gap-Stories")


def briefs_under(root: Path, marker: str) -> list[Path]:
    """Each brief folder holding `marker`, at any depth: in each brief library when `root` holds them (steps/thread.md), else under `root`."""
    libraries = [root / name for name in LIBRARIES if (root / name).is_dir()] or [root]
    return sorted(path.parent for library in libraries for path in library.rglob(marker))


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
    record = target / "Record.json" if target.is_dir() else None
    kind = json.loads(record.read_text(encoding="utf-8")).get("kind") if record and record.exists() else None
    story = kind == "story"
    top = STORY_WORDS if story else PART_WORDS
    failed = False
    lines: list[str] = []
    for label, text in parts:
        failures, alarms, looks = check(text)
        failed = failed or bool(failures)
        lines.append(f"{label}: {looks[0]}")
        if len(text.split()) > top and kind in SCOPED:
            lines.append(f"look  {label} has {len(text.split())} words, past the flag of about {top}: each part shows it earns its place, and nothing is cut to fit (Length.md)")
        elif len(text.split()) > top:
            lines.append(f"look  {label} has {len(text.split())} words ({'a story' if story else 'a part'} runs up to about {top})")
        lines += [f"FAIL  {line}" for line in failures]
        lines += [f"ALARM {line}" for line in alarms]
        lines += [f"look  {line}" for line in looks[1:]]
    lines += [f"look  {line}" for line in openings_and_closes(parts) + said_again(parts)]
    if target.is_dir():
        lines += [f"look  {line}" for line in gloss_lines(target, parts)]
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
