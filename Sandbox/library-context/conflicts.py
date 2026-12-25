"""Find held texts that disagree with a claim. Code finds the places; a reader judges them; code checks the quotes.

  python Sandbox/library-context/conflicts.py fold <work folder>
  python Sandbox/library-context/conflicts.py asks <claims.json> <output folder>
  python Sandbox/library-context/conflicts.py search <work folder> <claims.json> <searches.json> <windows.json>
  python Sandbox/library-context/conflicts.py look <work folder> --who a,b --point c,d [--rival e,f] [--part file-name-part]
  python Sandbox/library-context/conflicts.py packets <claims.json> <windows.json> <output folder>
  python Sandbox/library-context/conflicts.py mends <claims.json> <findings.json> <out.txt>

`asks`, `packets --again` and `mends` print what a reader is asked, with the evidence. A reader who finds nothing answers
"none_found": the search met no disagreement, which is never evidence that there is none.

`fold` writes a plain copy of the Library (no case, accents, v/u or i/j) so that one search reaches every text.
A search names who or what it is about, the point at issue, and the words a rival view would use.
"""
from __future__ import annotations

import argparse
import functools
import json
import math
import os
import re
import subprocess
import sys
import unicodedata
from collections import Counter, defaultdict
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import yaml

REPO = Path(__file__).resolve().parents[2]
TEXTS = REPO / "cic" / "texts"
MAP = REPO / "cic" / "corpus-map"
REACH = 6
BYTES = 450
PER_FILE = {"same volume": 8, "other edition": 5}
PER_SEARCH = 40
PER_CLAIM = 40
SHOWN = 500
SHARE = {"same volume": 8, "other edition": 6, "same author": 4, "same tradition": 4, "scholarship": 10}
MAX_LINES = 400_000
SCHOLAR_ROLES = {"context"}
SEEK = """Write the searches that would find a rival view.

You are given claims about old Christian texts. Each is one item from a finding aid. The Library holds about 3,400 texts: the works themselves, and many scholarly editions, introductions, notes, church histories and reference works, mostly printed 1700 to 1935, in English, Latin, German, French, Greek and some others.

For each claim, ask: on what point could another scholar or source say something different? Think of the date, the author or genuineness, the place, a person's dates or office, who did what, a number, the order of events, what a passage means, how a phrase is translated, whether a document is authentic, whether a rule was applied so. Use everything you know about the scholarly debate to guess the rival view and its wording. Your guesses are only search leads.

Write two to four searches for each claim. Split a claim with several checkable points into separate searches. Cover the point most likely to be disputed first. Each search has:

- `who`: 2 to 6 names for the person, work, council or place the point is about, in the spellings an English, Latin, German and French book would use. These decide where the search looks, so make them as narrow as the point allows: the work's own title or a minor person's name is better than a famous author's name. If only the famous name will do, use it.
- `point`: 4 to 12 words or short phrases for the point at issue, in English, Latin, German and French (Greek too if useful). One of these, or a rival word, must stand within six lines of a `who` name.
- `rival`: 2 to 10 words or numbers a differing source would print: other dates, other names, other places, other counts, "spurious", "unecht", "supposititius".

A term matches from the start of a word and runs on, so give stems: `athanas` finds Athanasius, Athanasii, Athanase. Case, accents, v/u and i/j do not matter. Phrases match across spaces and punctuation. Keep phrases to one to three words; scans are poor. Years as plain digits.

Write one JSON object: {"<claim id>": [{"who": [], "point": [], "rival": []}, ...], ...} with every claim id present.
"""
ASK = """Does a held text disagree with any of these claims? Each claim is followed by its own anchors and by places a
search found. Most places are noise, and many claims have no conflict to find.

A CONFLICT: a source, editor or scholar gives a different answer to a point the claim makes (date, author, genuineness,
place, number, person, order of events, reading, translation, what happened), or openly doubts it, and the claim does not
tell the reader. It counts even when the claim is correctly credited to one editor, and when both sides stand in one volume.
NOT a conflict: the claim already tells it; another person, work, event or edition of a like name; a vaguer or fuller
statement that can also be true; a scan fault; a view reported only to be rejected; a dispute you know of but cannot show here.
Try to explain each conflict away before you report it. Read the Latin, German, French and Greek closely; watch for negatives.

Keep three voices apart and name the one that speaks: "witness" (the old text itself, or another old text), "editor" (an
edition's editor or translator, dated), "scholar" (a later study, dated). An editor's note is never the old author's word.

Write a JSON list, one object for each claim:
{"id": "", "verdict": "conflict" | "told" | "none_found", "weight": "misleads" | "detail", "point": "what is disputed",
 "other_side": "who says what instead", "voice": "witness" | "editor" | "scholar",
 "quotes": [{"file": "", "line": 123, "words": "the other side's exact words, under 25"}], "more": [the same form, if any]}
"misleads": a reader would take a disputed thing as settled on the claim's main point. "detail": a side point or weak rival.
For "told" and "none_found" give only id and verdict. "none_found" means only that this search met no disagreement. It never
means that scholars agree, and must not be reported so.
"""
AGAIN = """
You may ask for more searches before you decide. Do so when scholars or sources are likely to differ on the claim's point
and the places shown do not settle it; use what they taught you (which book discusses this, in what language and words).
Do not ask for a plain description of the text with nothing to dispute. For such a claim answer
{"id": "", "verdict": "search", "searches": [{"who": [], "point": [], "rival": [], "part": ""}]} with one to three searches.
`who`: names near the place. `point`, `rival`: 4 to 12 words or numbers the place would print, in the book's own language.
Terms are word beginnings. `part`: a piece of a file name, to search one book closely; otherwise "".
"""
MEND = """
A first reader says a held text disagrees with each claim below. Try to refute it from the lines shown: is it the same
point, person, work and event? Can both be true? Does the claim already tell the reader? Is the rival view only reported to
be rejected, or a scan fault? Reject it if the claim would mislead nobody without it.

Where the disagreement stands, reword the item so that a reader sees it: who says what, each voice named for what it is
(the old text, a dated editor, a dated scholar). Keep what was right, add nothing the lines do not show, and stay plain. A
claim's `statement`, or a passage's `establishes` and `limit`, may have at most 35 words each. Mark a claim Contested when
the held texts disagree on its point; give a statement of two points only what the lines support.

Write a JSON list, one object for each claim:
{"id": "", "stands": true, "why": "one sentence", "statement": "", "confidence": ""}
For a passage give "establishes" and "limit" in place of the last two. For one you reject, give only id, stands and why.
"""
CUES = re.compile(r"\b(spurious|spuri|genuin|authentic|forge|falsel?y?\b|wrongly|erroneous|mistak|doubt|dubi|disput|question"
                  r"|contra(ry|dict)|disagree|rather than|not by|ascribed|attribut|supposititi|suppositi|perperam|immerito"
                  r"|falso|errat|errauit|negat|non est|unecht|echtheit|faelsch|irrig|bestreit|zweifel|nicht uon|mit unrecht"
                  r"|a tort|apocryph|contest|doute|errone|n est pas|falsament|critics|scholars|others (say|think|hold|place))")
WORD = re.compile(r"\w+")
TRANSLATE = str.maketrans({"æ": "ae", "œ": "oe", "ſ": "s", "ß": "ss", "ﬁ": "fi", "ﬂ": "fl", "j": "i", "v": "u", "ς": "σ",
                           "’": "'", "‘": "'"})


def fold(text: str) -> str:
    """Plain words with one space before each, so that ` athanas` is a word beginning."""
    plain = unicodedata.normalize("NFKD", text.lower().translate(TRANSLATE))
    return "".join(f" {w}" for w in WORD.findall("".join(c for c in plain if not unicodedata.combining(c))))


def _fold_file(job: tuple[Path, Path]) -> None:
    source, target = job
    text = source.read_text(encoding="utf-8", errors="replace")
    target.write_text("\n".join(fold(line) for line in text.split("\n")), encoding="utf-8")


def fold_library(work: Path) -> int:
    out = work / "folded"
    out.mkdir(parents=True, exist_ok=True)
    jobs = [(p, out / p.name) for p in sorted(TEXTS.iterdir(), key=lambda p: -p.stat().st_size)
            if p.suffix in (".txt", ".xml") and not (out / p.name).exists()]
    with ProcessPoolExecutor(4) as pool:
        for _ in pool.map(_fold_file, jobs, chunksize=4):
            pass
    return len(jobs)


def _places(folded: Path, terms: list[str], files: list[str] | None = None) -> dict[str, list[tuple[int, int]]]:
    """Line and byte where the longest word of a term stands, by file. The caller confirms the whole term."""
    keys = sorted({" " + max(t.split(), key=len) for t in terms})
    run = subprocess.run(["rg", "-F", "-o", "-n", "-b", "--no-heading", "--with-filename", "-j", "2",
                          *(x for k in keys for x in ("-e", k)), *(files or ["."])],
                         cwd=folded, capture_output=True, text=True, errors="replace")
    found: dict[str, list[tuple[int, int]]] = defaultdict(list)
    for row in run.stdout.split("\n")[:MAX_LINES]:
        bits = row.split(":", 3)
        if len(bits) == 4:
            found[bits[0].removeprefix("./")].append((int(bits[1]), int(bits[2])))
    return found


def shelves() -> dict[str, list[dict]]:
    """What the corpus map says about each text: author, work, role and tradition."""
    rows: dict[str, list[dict]] = defaultdict(list)
    for path in sorted(MAP.glob("*.yaml")):
        if not path.name[0].isupper():
            for row in yaml.load(path.read_text(encoding="utf-8"), Loader=yaml.CSafeLoader).get("works") or []:
                rows[row["source_file"]].append({"entry": path.stem, "id": row["row_id"], "author": row["author"],
                                                 "work": row["work"], "role": row["role"]})
    return rows


def _title(text: str) -> set[str]:
    return {w[:6] for w in fold(text).split() if len(w) > 4}


def relations(claim: dict, rows: dict[str, list[dict]], names: list[str]) -> dict[str, str]:
    """How each held text stands to the claim's work. A text the map says nothing of is left out, not guessed."""
    own = [r for r in rows.get(claim["file"], []) if r["id"] in claim.get("row_ids", [])]
    authors = {r["author"] for r in own}
    title = _title(claim["title"]) | {w for r in own for w in _title(r["work"])}
    title -= {w for a in authors for w in _title(a.replace("-", " "))}
    entries = {r["entry"] for r in own}
    out = {}
    for name in names:
        here = rows.get(name, [])
        by_author = [r for r in here if r["author"] in authors] or name.split("_")[0] in authors
        named = _title(name.replace("_", " ").replace("-", " ")) | {w for r in here if r["author"] in authors for w in _title(r["work"])}
        if name == claim["file"]:
            out[name] = "same volume"
        elif by_author:
            out[name] = "other edition" if title & named else "same author"
        elif here and all(r["role"] in SCHOLAR_ROLES for r in here):
            out[name] = "scholarship"
        elif entries & {r["entry"] for r in here}:
            out[name] = "same tradition"
    return out


def _search(job: tuple[Path, str, list[dict], dict[str, str]]) -> tuple[str, list[dict]]:
    folded, claim_id, searches, relation = job
    home = [n for n, kind in relation.items() if kind in PER_FILE and (folded / n).exists()]
    best: dict[tuple[str, int], dict] = {}
    for number, s in enumerate(searches):
        who, point, rival = ([f for t in s.get(k) or [] if len(f := fold(t.replace("*", ""))) > 2]
                             for k in ("who", "point", "rival"))
        if not who or not point + rival:
            continue
        part = s.get("part") or ""
        files = [p.name for p in folded.iterdir() if part in p.name] if part else None
        kinds = {**dict.fromkeys(point, 1.0), **dict.fromkeys(rival, 1.6)}
        found = _places(folded, who, files)
        near_home = [n for n in home if part in n]
        for name, places in (_places(folded, list(kinds), near_home) if near_home else {}).items():
            found[name] = sorted({*found.get(name, []), *places})
        rows, seen = [], Counter()
        for name, places in found.items():
            last = -BYTES
            with (folded / name).open("rb") as handle:
                for at, byte in places:
                    if byte - last < BYTES // 2:
                        continue
                    start = max(0, byte - BYTES)
                    raw = os.pread(handle.fileno(), byte - start + BYTES, start).decode("utf-8", "ignore")
                    text = raw.replace("\n", "")
                    hit = [t for t in kinds if t in text]
                    if not (any(w in text for w in who) or name in home and len(hit) > 1):
                        continue
                    last = byte
                    if hit:
                        seen.update(hit)
                        rows.append((name, at, hit, raw, at - raw[:len(raw) // 2].count("\n")))
        total = len(rows) + 1
        weight = {t: kinds[t] * math.log(1 + total / n) for t, n in seen.items()}
        rows = sorted(((sum(weight[t] for t in hit) + 0.5 * min(len(CUES.findall(raw)), 3), name, at, hit, raw, first)
                       for name, at, hit, raw, first in rows), key=lambda r: (-r[0], r[1], r[2]))
        used: Counter = Counter()
        kept: Counter = Counter()
        for score, name, at, hit, raw, first in rows:
            kind = relation.get(name, "other")
            if used[name] >= PER_FILE.get(kind, 3) or kept[kind] >= PER_SEARCH:
                continue
            used[name] += 1
            kept[kind] += 1
            lines = raw.split("\n")
            marks = [first + n for t in sorted(hit, key=lambda t: -weight[t])[:3]
                     for n, line in enumerate(lines) if t in line][:3] + [at]
            near = next((k for k in best if k[0] == name and abs(k[1] - at) <= REACH), None)
            if near:
                best[near]["score"] += score / 2
                best[near]["lines"] = [min(*marks, best[near]["lines"][0]), max(*marks, best[near]["lines"][1])]
            else:
                best[(name, at)] = {"file": name, "line": at, "lines": [min(marks), max(marks)], "relation": kind,
                                    "score": round(score, 2), "search": number, "terms": [t.strip() for t in hit]}
    ranked = sorted(best.values(), key=lambda w: -w["score"])
    chosen = [w for kind, n in SHARE.items() for w in [x for x in ranked if x["relation"] == kind][:n]]
    chosen += [w for w in ranked if w not in chosen][:max(0, PER_CLAIM - len(chosen))]
    return claim_id, sorted(chosen, key=lambda w: -w["score"])


def search(work: Path, claims: list[dict], searches: dict[str, list[dict]], workers: int = 4) -> dict[str, list[dict]]:
    rows = shelves()
    names = sorted(p.name for p in (work / "folded").iterdir())
    jobs = [(work / "folded", c["id"], searches[c["id"]], relations(c, rows, names)) for c in claims if c["id"] in searches]
    with ProcessPoolExecutor(workers) as pool:
        return dict(pool.map(_search, jobs))


@functools.lru_cache(maxsize=8)
def _raw(name: str) -> tuple[str, ...]:
    return tuple((TEXTS / name).read_text(encoding="utf-8", errors="replace").split("\n"))


def window(name: str, first: int, last: int, limit: int = SHOWN) -> str:
    lines = _raw(name)
    rows, used = [], 0
    for n in range(max(1, first), min(len(lines), last) + 1):
        text = " ".join(re.sub(r"<[^>]*>", " ", lines[n - 1]).split())
        if text:
            used += len(text)
            rows.append(f"{n}: {text[:limit]}")
        if used > limit:
            break
    return "\n".join(rows)


def wording(item: dict) -> str:
    if "statement" in item:
        return f"[{item['field']}; {item['confidence']}] {item['statement']}"
    return f"[passage: {item['label']}; {item.get('ref') or ''}; speaker {item['speaker']}] {item['establishes']} LIMIT: {item['limit']}"


def packet(claim: dict, windows: list[dict], top: int) -> str:
    item = claim["claim"]
    own = item.get("anchors") or [item["anchor"]]
    parts = [f"CLAIM {claim['id']}", f"WORK: {claim['title']} (text: {claim['file']})", wording(item), "", "ITS OWN ANCHORS"]
    parts += [f"--- {a.get('file', claim['file'])}\n{window(a.get('file', claim['file']), a['line'] - 2, a['line'] + 5)}" for a in own[:3]]
    parts += ["", "PLACES FOUND IN HELD TEXTS"]
    parts += [f"--- [{n}] {w['file']} ({w['relation']})\n{window(w['file'], w['lines'][0] - 1, w['lines'][1] + 1)}" for n, w in enumerate(windows[:top], 1)]
    if len(windows) > top:
        parts += ["", "ALSO MET, NOT SHOWN: " + "; ".join(dict.fromkeys(f"{w['file']} ({w['relation']})" for w in windows[top:]))]
    return "\n".join(parts) + "\n"


def mending(claim: dict, finding: dict) -> str:
    """The claim, its own lines, and the lines around each quote that the code could find in the text."""
    parts = [packet(claim, [], 0).rsplit("\n\n", 1)[0], "", "THE FIRST READER'S FINDING"]
    for f in [finding] + (finding.get("more") or []):
        good = [q for q in f.get("quotes") or [] if not quote_problem(q["file"], q["line"], q["words"])]
        if good:
            parts.append(f"{f.get('point', '')} OTHER SIDE ({f.get('voice', '')}): {f.get('other_side', '')}")
            parts += [f"--- {q['file']} (quoted: {q['words']})\n{window(q['file'], q['line'] - 9, q['line'] + 12, 1500)}" for q in good[:3]]
    return "\n".join(parts) + "\n"


def quote_problem(name: str, line: int, words: str, reach: int = 12) -> str | None:
    path = TEXTS / name
    if not path.is_file():
        return f"no such text {name}"
    if len(fold(words)) < 12:
        return "quote too short"
    lines = path.read_text(encoding="utf-8", errors="replace").split("\n")
    around = re.sub(r"<[^>]*>", " ", " ".join(lines[max(0, line - 1 - reach):line + reach]))
    squash = lambda t: fold(t).replace(" ", "")
    parts = [p for p in re.split(r"\.\.\.|…", words) if len(squash(p)) > 5]
    return None if parts and all(squash(p) in squash(around) for p in parts) else f"words not found at {name}:{line}"


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Find held texts that disagree with a claim.")
    sub = parser.add_subparsers(dest="command", required=True)
    sub.add_parser("fold").add_argument("work", type=Path)
    for name, args in (("asks", ("claims", "out")), ("search", ("work", "claims", "searches", "out")), ("packets", ("claims", "windows", "out")), ("mends", ("claims", "findings", "out"))):
        one = sub.add_parser(name)
        for a in args:
            one.add_argument(a, type=Path)
    one = sub.add_parser("look")
    one.add_argument("work", type=Path)
    for name in ("--who", "--point", "--rival", "--part"):
        one.add_argument(name, default="")
    one.add_argument("--top", type=int, default=12)
    sub.choices["packets"].add_argument("--top", type=int, default=12)
    sub.choices["packets"].add_argument("--each", type=int, default=25, help="claims in one packet")
    sub.choices["packets"].add_argument("--again", action="store_true", help="let the reader ask for more searches")
    args = parser.parse_args(argv)
    if args.command == "fold":
        print(fold_library(args.work), "texts folded")
    elif args.command == "search":
        found = search(args.work, json.loads(args.claims.read_text(encoding="utf-8")),
                       json.loads(args.searches.read_text(encoding="utf-8")))
        args.out.write_text(json.dumps(found, ensure_ascii=False, indent=1), encoding="utf-8")
        print(len(found), "claims,", sum(map(len, found.values())), "places")
    elif args.command == "asks":
        args.out.mkdir(parents=True, exist_ok=True)
        claims = json.loads(args.claims.read_text(encoding="utf-8"))
        for n, at in enumerate(range(0, len(claims), 25), 1):
            items = [f"{c['id']} | WORK: {c['title']} (text: {c['file']})\n{wording(c['claim'])}" for c in claims[at:at + 25]]
            (args.out / f"{n:03d}.txt").write_text("\n\n".join([SEEK, *items]), encoding="utf-8")
    elif args.command == "look":
        words = {k: [t for t in getattr(args, k).split(",") if t.strip()] for k in ("who", "point", "rival")}
        for w in _search((args.work / "folded", "", [words | {"part": args.part}], {}))[1][:args.top]:
            print(f"--- {w['file']}:{w['line']} ({', '.join(w['terms'])})\n{window(w['file'], w['lines'][0] - 1, w['lines'][1] + 1)}")
    elif args.command == "packets":
        args.out.mkdir(parents=True, exist_ok=True)
        found = json.loads(args.windows.read_text(encoding="utf-8"))
        claims = json.loads(args.claims.read_text(encoding="utf-8"))
        for n, at in enumerate(range(0, len(claims), args.each), 1):
            parts = [ASK + AGAIN * args.again] + [packet(c, found.get(c["id"], []), args.top) for c in claims[at:at + args.each]]
            (args.out / f"{n:03d}.txt").write_text(("\n" + "=" * 60 + "\n").join(parts), encoding="utf-8")
    else:
        claims = {c["id"]: c for c in json.loads(args.claims.read_text(encoding="utf-8"))}
        found = [f for f in json.loads(args.findings.read_text(encoding="utf-8")) if f["verdict"] == "conflict"]
        sound = [f for f in found if any(not quote_problem(q["file"], q["line"], q["words"]) for q in f.get("quotes") or [])]
        args.out.write_text(("\n" + "=" * 60 + "\n").join([MEND] + [mending(claims[f["id"]], f) for f in sound]), encoding="utf-8")
        print(len(found), "findings,", len(found) - len(sound), "dropped: quote not in the text")
    return 0


if __name__ == "__main__":
    sys.exit(main())
