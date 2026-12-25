"""Find held texts that disagree with a claim. The Library proposes places, a reader judges them, code checks the quotes.

  python Sandbox/library-release/check.py <release> <work> asks    <claims.json> <folder>
  python Sandbox/library-release/check.py <release> <work> cards   <claims.json> <searches.json> <cards.json> <folder>
  python Sandbox/library-release/check.py <release> <work> open    <claims.json> <cards.json> <choices.json> <folder>
  python Sandbox/library-release/check.py <release> <work> mends   <claims.json> <findings.json> <out.txt>
  python Sandbox/library-release/check.py <release> <work> missing <claims.json> <answers folder>
  python Sandbox/library-release/check.py <release> <work> look    --who a,b --point c,d [--rival e,f] [--part file-name-part]

<release> comes from build.py and <work> from words.py. A claim is {"id", "file", "title", "row_ids", "claim", "hide"?}.
The four printed instructions are the only place where a model's work is described, and any reader can follow them.
A reader who finds nothing answers "none_found": the search met no disagreement, which is never evidence that there is none.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import re
import sys
from collections import Counter
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import links
import store
import words

BYTES = 450            # how far around a hit its neighbours are read
PER_FILE = 3           # places kept from one book; a linked book may keep more
PER_LINKED = 6
CARDS, CARD = 34, 90  # places offered for one claim, and characters shown of each
OPEN, PLACE = 6, 380   # places a reader may open, and characters printed of each
SIGNPOSTS = 6
SEEK = """Write the searches that would find a rival view.

You are given claims about old Christian texts. Each is one item from a finding aid. The Library holds about 3,400 texts: the works themselves, and many scholarly editions, introductions, notes, church histories and reference works, mostly printed 1700 to 1935, in English, Latin, German, French, Greek and some others.

For each claim, ask: on what point could another scholar or source say something different? Think of the date, the author or genuineness, the place, a person's dates or office, who did what, a number, the order of events, what a passage means, how a phrase is translated, whether a document is authentic, whether a rule was applied so. Use everything you know about the scholarly debate to guess the rival view and its wording. Your guesses are only search leads.

Under each claim stands what the Library already knows: books linked to this work or passage, and statements our records make about them. Use them. A book named there is the best place to look: name it in `part` and write its search in that book's own language.

Write three to five searches for each claim: two or three over the whole Library from what you know of the debate, and one or two inside linked books. Split a claim with several checkable points into separate searches. Cover the point most likely to be disputed first. Each search has:

- `who`: 2 to 6 names for the person, work, council or place the point is about, in the spellings an English, Latin, German and French book would use. These decide where the search looks, so make them as narrow as the point allows: the work's own title or a minor person's name is better than a famous author's name. If only the famous name will do, use it.
- `point`: 4 to 12 words or short phrases for the point at issue, in English, Latin, German and French (Greek too if useful). One of these, or a rival word, must stand within six lines of a `who` name.
- `part`: a piece of one file name, to search that book closely. Use it for the linked books most likely to hold a rival view. Leave it "" to search the whole Library.
- `rival`: 2 to 10 words or numbers a differing source would print: other dates, other names, other places, other counts, "spurious", "unecht", "supposititius".

A term matches from the start of a word and runs on, so give stems: `athanas` finds Athanasius, Athanasii, Athanase. Case, accents, v/u and i/j do not matter. Phrases match across spaces and punctuation. Keep phrases to one to three words; scans are poor. Years as plain digits.

Write one JSON object: {"<claim id>": [{"who": [], "point": [], "rival": [], "part": ""}, ...], ...} with every claim id present.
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
CHOOSE = """Which of these places should be opened? Each claim is followed by its own lines and by numbered cards. A card is one line
from a held text, or a statement our records make about one (marked R). Somewhere among them may stand a source, editor or
scholar who gives a different answer to a point the claim makes, or who doubts it. Most cards are noise.

For each claim choose the cards most likely to open on such a difference, best first, six at most, fewer when fewer are
promising. Prefer a card that speaks of this very work, person or event and touches the point at issue. Look for another date,
name, number, reading or judgment, in any language. A record's statement that already tells of a difference is a strong lead.
Choose from what is on the card, not from what you know, and never settle the question here.
If the cards miss the point that is likely to be disputed, add one search in the form
{"who": [], "point": [], "rival": [], "part": ""}: names, words and numbers the place would print, as word beginnings;
`part` is a piece of a file name, or "".

Write one JSON object: {"<claim id>": {"open": [numbers], "search": null or one search}, ...} with every claim id present.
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


def stem(term: str) -> str:
    """The last word loses its ending, so that Eranistes also finds Eranistem, and Papias Papia."""
    head, _, last = term.rpartition(" ")
    if last.isalpha() and len(last) > 5:
        last = last[:-2] if len(last) > 7 else last[:-1]
    return f"{head} {last}"


def terms(search: dict, key: str) -> list[str]:
    given = [words.fold(str(t).replace("*", "")) for t in search.get(key) or []]
    return list(dict.fromkeys(stem(t) for t in given if len(t) > 2))


def find(folded: Path, search: dict, linked: dict[str, float], top: int = 40) -> list[dict]:
    """Places where the point stands near a name. In a book linked to the work the name may be left unsaid."""
    who, point, rival = (terms(search, k) for k in ("who", "point", "rival"))
    kinds = {**dict.fromkeys(point, 1.0), **dict.fromkeys(rival, 1.6)}
    part = search.get("part") or ""
    files = sorted(p.name for p in folded.iterdir() if part in p.name) if part else None
    if part and not files or not kinds:
        return []
    near = files if files and len(files) <= 3 else [n for n in linked if (folded / n).exists() and part in n]
    found = words.places(folded, who, files) if who else {}
    for name, places in (words.places(folded, list(kinds), near) if near else {}).items():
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
                named = any(w in text for w in who)
                if not hit or not (named or name in near and len(hit) > 1):
                    continue
                last = byte
                seen.update(hit)
                rows.append((name, at, hit, named, raw, at - raw[:len(raw) // 2].count("\n")))
    total = len(rows) + 1
    weight = {t: kinds[t] * math.log(1 + total / n) for t, n in seen.items()}
    scored = sorted(((sum(weight[t] for t in hit) + 0.5 * min(len(CUES.findall(raw)), 3) + 0.5 * named
                      + 0.6 * math.log1p(linked.get(name, 0)), name, at, hit, raw, first)
                     for name, at, hit, named, raw, first in rows), key=lambda r: (-r[0], r[1], r[2]))
    used, out = Counter(), []
    for score, name, at, hit, raw, first in scored:
        if used[name] >= (PER_LINKED if name in near else PER_FILE):
            continue
        used[name] += 1
        lines = raw.split("\n")
        marks = [first + n for t in sorted(hit, key=lambda t: -weight[t])[:3] for n, line in enumerate(lines) if t in line][:3] + [at]
        out.append({"file": name, "lines": [min(marks), max(marks)], "score": score, "terms": [t.strip() for t in hit]})
        if len(out) >= top:
            break
    return out


def merge(lists: list[list[dict]]) -> list[dict]:
    """The searches take turns, best first, so that no search is crowded out. Neighbouring places become one."""
    out: list[dict] = []
    for rank in range(max(map(len, lists), default=0)):
        for places in lists:
            if rank < len(places):
                p = places[rank]
                near = next((q for q in out if q["file"] == p["file"] and q["lines"][0] - 6 <= p["lines"][1]
                             and p["lines"][0] - 6 <= q["lines"][1]), None)
                if near:
                    near["lines"] = [min(near["lines"][0], p["lines"][0]), max(near["lines"][1], p["lines"][1])]
                else:
                    out.append(dict(p))
    return out


def window(name: str, first: int, last: int, limit: int = 500) -> str:
    held = store.lines(name)
    rows, used = [], 0
    for n in range(max(1, first), min(len(held), last) + 1):
        if text := store.plain(held[n - 1]):
            rows.append(f"{n}: {text[:limit]}")
            used += len(text)
        if used > limit:
            break
    return "\n".join(rows)


def wording(item: dict) -> str:
    if "statement" in item:
        return f"[{item['field']}; {item['confidence']}] {item['statement']}"
    return f"[passage: {item['label']}; {item.get('ref') or ''}; speaker {item['speaker']}] {item['establishes']} LIMIT: {item['limit']}"


def anchors(claim: dict) -> list[tuple[str, int]]:
    item = claim["claim"]
    return [(a.get("file", claim["file"]), a["line"]) for a in item.get("anchors") or [item["anchor"]]]


class Checker:
    def __init__(self, release: Path, work: Path) -> None:
        self.links = links.Links(release)
        self.folded = work / "folded"

    def known(self, claim: dict) -> tuple[dict, list[dict]]:
        hide = claim.get("hide", "")
        books = self.links.books(claim["file"], anchors(claim), claim["row_ids"], hide)
        return books, self.links.signposts(f"{claim['title']} {wording(claim['claim'])}", books, hide, SIGNPOSTS)

    def ask(self, claim: dict) -> str:
        books, signs = self.known(claim)
        top = sorted(books, key=lambda e: (-books[e][0], e))[:5]
        parts = [f"{claim['id']} | WORK: {claim['title']} (text: {claim['file']})", wording(claim["claim"]),
                 "  linked books: " + "; ".join(f"{self.links.file[e]} ({books[e][1]})" for e in top)]
        parts += [f"  our records say: {s['says'][:170]} [{s['places'][0][0][:40]}]" for s in signs[:2]]
        return "\n".join(parts)

    def cards(self, claims: list[dict], searches: dict[str, list[dict]]) -> dict[str, list[dict]]:
        """For each claim, the numbered places a reader may open: our records' own first, then what the searches found."""
        jobs, signs = [], {}
        for c in claims:
            books, signs[c["id"]] = self.known(c)
            jobs.append((self.folded, searches.get(c["id"], []), {self.links.file[e]: w for e, (w, _) in books.items() if w >= 1}))
        with ProcessPoolExecutor(4) as pool:
            found = dict(zip(signs, pool.map(_find_all, jobs)))
        out = {}
        for cid, places in found.items():
            told = [{"file": f, "lines": [a, min(b, a + 6)], "card": f"R {s['says'][:140]}",
                     "also": [{"file": g, "lines": [x, min(y, x + 6)]} for g, x, y in s["places"][1:3]]}
                    for s in signs[cid] for f, a, b in s["places"][:1]]
            new = [p for p in places if not any(p["file"] == t["file"] and p["lines"][0] <= t["lines"][1] and t["lines"][0] <= p["lines"][1]
                                                for t in told)]
            out[cid] = (told + [{**p, "card": card(p)} for p in new])[:CARDS]
        return out


def _find_all(job: tuple[Path, list[dict], dict[str, float]]) -> list[dict]:
    folded, searches, linked = job
    return merge([find(folded, s, linked) for s in searches])


def card(place: dict) -> str:
    """The printed line that carries most of the words sought, with the start of the next."""
    first, last = place["lines"]
    held = [store.plain(x) for x in store.lines(place["file"])[first - 1:last + 2]]
    score = lambda n: sum(f" {t}" in words.fold(f"{held[n]} {held[n + 1]}") for t in place["terms"])
    best = max(range(max(1, len(held) - 1)), key=score, default=0) if len(held) > 1 else 0
    text = " ".join(held[best:best + 3])
    at = min((i for t in place["terms"] if (i := text.lower().find(t[:4])) >= 0), default=0)
    return text[max(0, at - 30):][:CARD]


def head(claim: dict, own_places: int, limit: int) -> str:
    own = [f"--- {f}\n{window(f, n - 1, n + 4, limit)}" for f, n in dict.fromkeys(anchors(claim))][:own_places]
    return "\n".join([f"CLAIM {claim['id']}", f"WORK: {claim['title']} (text: {claim['file']})", wording(claim["claim"]), "ITS OWN LINES", *own])


def choice(claim: dict, cards: list[dict]) -> str:
    books: dict[str, list[str]] = {}
    for n, c in enumerate(cards, 1):
        books.setdefault(c["file"], []).append(f"{n} {c['card']}")
    return "\n".join([head(claim, 2, 240), "CARDS", *(f"[{name.rsplit('.', 1)[0][:52]}]\n" + "\n".join(held) for name, held in books.items())]) + "\n"


def opened(claim: dict, cards: list[dict], numbers: list[int], extra: list[dict]) -> str:
    """The source lines behind the chosen cards. What the reader sees here is text, never a card."""
    picks = [cards[n - 1] for n in numbers[:OPEN] if isinstance(n, int) and 0 < n <= len(cards)] + extra[:2]
    parts = [head(claim, 1, 220), "", "PLACES OPENED IN HELD TEXTS"]
    for n, p in enumerate(picks, 1):
        rest = p.get("also") or []
        parts += [f"--- [{n}] {q['file']}\n{window(q['file'], q['lines'][0] - 2, q['lines'][1] + 3, 240 if rest else PLACE)}" for q in [p, *rest]]
    return "\n".join(parts) + "\n"


def quote_problem(name: str, line: int, quoted: str, reach: int = 12) -> str | None:
    if name not in store.names():
        return f"no such text {name}"
    squash = lambda t: words.fold(t).replace(" ", "")
    around = squash(" ".join(store.plain(x) for x in store.lines(name)[max(0, line - 1 - reach):line + reach]))
    parts = [p for p in re.split(r"\.\.\.|…", quoted) if len(squash(p)) > 5]
    return None if len(squash(quoted)) > 11 and all(squash(p) in around for p in parts) and parts else f"words not found at {name}:{line}"


def mending(claim: dict, finding: dict) -> str:
    """The claim, its own lines, and the lines around each quote that code could find in the text."""
    parts = [f"CLAIM {claim['id']}", f"WORK: {claim['title']} (text: {claim['file']})", wording(claim["claim"]), "", "ITS OWN LINES"]
    parts += [f"--- {f}\n{window(f, n - 2, n + 5)}" for f, n in anchors(claim)[:3]] + ["", "THE FIRST READER'S FINDING"]
    for f in [finding] + (finding.get("more") or []):
        good = [q for q in f.get("quotes") or [] if not quote_problem(q["file"], q["line"], q["words"])]
        if good:
            parts.append(f"{f.get('point', '')} OTHER SIDE ({f.get('voice', '')}): {f.get('other_side', '')}")
            parts += [f"--- {q['file']} (quoted: {q['words']})\n{window(q['file'], q['line'] - 9, q['line'] + 12, 1500)}" for q in good[:3]]
    return "\n".join(parts) + "\n"


def load(path: str):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def unanswered(claims: list[dict], folder: str) -> list[str]:
    """Readers sometimes pass over a claim in silence. Code notices, so that silence is never taken for an answer."""
    given: set[str] = set()
    for path in Path(folder).glob("*.json"):
        held = load(str(path))
        given |= set(held) if isinstance(held, dict) else {x["id"] for x in held}
    return [c["id"] for c in claims if c["id"] not in given]


def write(folder: str, head: str, items: list[str], each: int, gap: str) -> None:
    Path(folder).mkdir(parents=True, exist_ok=True)
    for n, at in enumerate(range(0, len(items), each), 1):
        (Path(folder) / f"{n:03d}.txt").write_text(gap.join([head, *items[at:at + each]]), encoding="utf-8")


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Find held texts that disagree with a claim.")
    parser.add_argument("release", type=Path)
    parser.add_argument("work", type=Path)
    sub = parser.add_subparsers(dest="command", required=True)
    for name, given in (("asks", ("claims", "out")), ("cards", ("claims", "searches", "held", "out")),
                        ("open", ("claims", "held", "choices", "out")), ("mends", ("claims", "findings", "out")), ("missing", ("claims", "answers"))):
        one = sub.add_parser(name)
        for a in given:
            one.add_argument(a)
    one = sub.add_parser("look")
    for name in ("--who", "--point", "--rival", "--part"):
        one.add_argument(name, default="")
    args = parser.parse_args(argv)
    line = "\n" + "=" * 60 + "\n"
    if args.command == "look":
        search = {k: getattr(args, k).split(",") for k in ("who", "point", "rival")} | {"part": args.part}
        for p in find(args.work / "folded", search, {})[:10]:
            print(f"--- {p['file']} ({', '.join(p['terms'])})\n{window(p['file'], p['lines'][0] - 1, p['lines'][1] + 1)}")
        return 0
    claims = load(args.claims)
    if args.command == "missing":
        gone = unanswered(claims, args.answers)
        print("\n".join(gone) or "every claim is answered")
        return 1 if gone else 0
    if args.command == "asks":
        checker = Checker(args.release, args.work)
        write(args.out, SEEK, [checker.ask(c) for c in claims], 25, "\n\n")
    elif args.command == "cards":
        held = Checker(args.release, args.work).cards(claims, load(args.searches))
        Path(args.held).write_text(json.dumps(held, ensure_ascii=False), encoding="utf-8")
        write(args.out, CHOOSE, [choice(c, held[c["id"]]) for c in claims], 15, line)
    elif args.command == "open":
        held, chosen = load(args.held), load(args.choices)
        extra = {c: [v["search"]] for c, v in chosen.items() if v.get("search")}
        found = Checker(args.release, args.work).cards([c for c in claims if c["id"] in extra], extra)
        new = {c: [p for p in places if not p["card"].startswith("R ")] for c, places in found.items()}
        write(args.out, ASK, [opened(c, held[c["id"]], chosen.get(c["id"], {}).get("open", []), new.get(c["id"], [])) for c in claims], 15, line)
    else:
        by_id = {c["id"]: c for c in claims}
        found = [f for f in load(args.findings) if f["verdict"] == "conflict"]
        sound = [f for f in found if any(not quote_problem(q["file"], q["line"], q["words"]) for q in f.get("quotes") or [])]
        Path(args.out).write_text(line.join([MEND] + [mending(by_id[f["id"]], f) for f in sound]), encoding="utf-8")
        print(len(found), "findings,", len(found) - len(sound), "dropped: quote not in the text")
    return 0


if __name__ == "__main__":
    sys.exit(main())
