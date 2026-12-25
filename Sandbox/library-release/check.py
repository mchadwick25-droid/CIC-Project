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
REACH = 6
PER_FILE = {"same volume": 8, "other edition": 5}   # places kept from one book; three from any other
PER_SEARCH = PER_CLAIM = 40
SHARE = {"same volume": 8, "other edition": 6, "same author": 4, "same tradition": 4, "scholarship": 10}
CARDS, CARD = 36, 90  # places offered for one claim, and characters shown of each
OPEN, PLACE = 6, 380   # places a reader may open, and characters printed of each
SIGNPOSTS = 8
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


def find(job: tuple[Path, list[dict], dict[str, str]]) -> list[dict]:
    """Places where the point stands near a name, ranked by the rarity of the words met, with seats kept for each kind of book."""
    folded, searches, relation = job
    home = [n for n, kind in relation.items() if kind in PER_FILE and (folded / n).exists()]
    best: dict[tuple[str, int], dict] = {}
    for number, s in enumerate(searches):
        who, point, rival = ([f for t in s.get(k) or [] if len(f := words.fold(t.replace("*", ""))) > 2]
                             for k in ("who", "point", "rival"))
        if not who or not point + rival:
            continue
        part = s.get("part") or ""
        files = [p.name for p in folded.iterdir() if part in p.name] if part else None
        kinds = {**dict.fromkeys(point, 1.0), **dict.fromkeys(rival, 1.6)}
        found = words.places(folded, who, files)
        near_home = [n for n in home if part in n]
        for name, places in (words.places(folded, list(kinds), near_home) if near_home else {}).items():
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
    return sorted(chosen, key=lambda w: -w["score"])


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

    def cards(self, claims: list[dict], searches: dict[str, list[dict]]) -> dict[str, list[dict]]:
        """For each claim, the numbered places a reader may open: our records' own first, then what the searches found."""
        jobs, signs = [], {}
        for c in claims:
            _, signs[c["id"]] = self.known(c)
            jobs.append((self.folded, searches.get(c["id"], []), self.links.relations(c["file"], c["title"], c["row_ids"])))
        with ProcessPoolExecutor(4) as pool:
            found = dict(zip(signs, pool.map(find, jobs)))
        out = {}
        for cid, places in found.items():
            told = [{"file": f, "lines": [a, min(b, a + 6)], "card": f"R {s['says'][:140]}",
                     "also": [{"file": g, "lines": [x, min(y, x + 6)]} for g, x, y in s["places"][1:3]]}
                    for s in signs[cid] for f, a, b in s["places"][:1]]
            new = [p for p in places if not any(p["file"] == t["file"] and p["lines"][0] <= t["lines"][1] and t["lines"][0] <= p["lines"][1]
                                                for t in told)]
            out[cid] = (told + [{**p, "card": card(p)} for p in new])[:CARDS]
        return out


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
        for p in find((args.work / "folded", [search], {}))[:10]:
            print(f"--- {p['file']} ({', '.join(p['terms'])})\n{window(p['file'], p['lines'][0] - 1, p['lines'][1] + 1)}")
        return 0
    claims = load(args.claims)
    if args.command == "missing":
        gone = unanswered(claims, args.answers)
        print("\n".join(gone) or "every claim is answered")
        return 1 if gone else 0
    if args.command == "asks":
        items = [f"{c['id']} | WORK: {c['title']} (text: {c['file']})\n{wording(c['claim'])}" for c in claims]
        write(args.out, SEEK, items, 25, "\n\n")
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
