"""What the Library already links to a question: passages, world records and unreviewed hits, with their limits. No model.

  python Sandbox/library-release/ask.py <release> C3.S2                          a sub-question
  python Sandbox/library-release/ask.py <release> C-I | c-e-01                   a founding cell, or one founding question
  python Sandbox/library-release/ask.py <release> C3.S2 --tradition donatism --era 2 --role tradition --speaker Petilian --limit 20 --json
  python Sandbox/library-release/ask.py <release> --list                         every question that can be asked

A product imports `Subjects` and calls `ask`. What comes back is a signpost: the cited lines are the evidence.
"""
from __future__ import annotations

import argparse
import json
import re
import sqlite3
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import words

RESERVED = "Q:C14.S9"
ROLE = {"tradition": "shelved as the tradition's own work", "antecedent": "an earlier work the tradition argues from",
        "context": "a view from outside; may quote the tradition", "transmission": "kept and passed on by the tradition, not its own work"}
OWN, CARRIES, GIVEN, BOTH, OTHER, UNNAMED, UNSETTLED = (
    "the document's author", "the document's author, reporting, quoting or answering others", "the document's author, as another gives the words",
    "someone else, with the document's author named too", "someone other than the document's author", "an unnamed writer or narrator",
    "not settled by the held data")
QUOTED, TOLD, SCHOLAR, PLAIN, UNSTATED = (
    "quotes words directly, as the record names it", "reports or retells another in the speaker's own words", "an editor's or scholar's words",
    "the speaker's own words", "the record does not say whether the words are quoted or retold")
QUOTING = re.compile(r"\bquot|\bcit(?:es|ing|ed)\b|\bin (?:his|her|their) own words", re.I)
TELLING = re.compile(r"report|summar|paraphras|retell|recount|relat(?:es|ing) |voicing|as .{0,40}(?:tells|gives|reports|records)", re.I)
EDITING = re.compile(r"^(?:the |its |their )?(?:modern |volume |nineteenth-century )?(?:editors?|translators?)\b|^[^,;]+, (?:the |its |an )?(?:modern )?(?:editor|translator)\b", re.I)
CARRYING = re.compile(r"\b(?:quot|report|summar|cit(?:es|ing|ed)\b|record|relat(?:es|ing)|retell|recount|paraphras|reproduc|cop(?:y|ies)|giv(?:es|ing)"
                      r"|tell(?:s|ing) |words? of|in the (?:name|voice|mouth) of|under the name|speaking (?:as|within)|with |answering|then |voicing)|; ", re.I)
GIVEN_BY = re.compile(r"\bas (?:(?-i:[A-Z])\w+ )?(?:quoted|given|gives|reported|reports|told|tells|recorded|records|translated|printed)|\battributed|\binfers", re.I)
GENERIC = re.compile(r"^(?:the |an? |our )?(?:(?!of\b)[\w'\u2019]+ )?(?:author|writer|narrator|preacher|poet|compiler|editor|hagiographer|biographer|chronicler"
                     r"|work|text|rite|document|voice|teacher)\b|^(?:unnamed|anonymous|an unnamed|the unnamed)\b", re.I)
NOBODY = re.compile(r"anonym|unknown|various|unattributed")
SMALL = frozenset("the and for from with his her its their saint bishop pope king abbot brother father mother sister emperor patriarch archbishop".split())


def _names(text: str) -> set[str]:
    return {w for w in words.fold(text.replace("-", " ").replace("_", " ")).split() if len(w) > 2 and w not in SMALL}


def whose(speaker: str | None, author: str | None) -> str:
    """How the named speaker stands to the document's catalogued author, read from the held words alone.
    A first name shared by two people settles nothing."""
    if not speaker:
        return UNSETTLED
    first = CARRYING.split(GIVEN_BY.split(speaker, maxsplit=1)[0].split(",")[0], maxsplit=1)[0]
    rest = speaker[len(first):]
    names = _names(author or "")
    if author and not NOBODY.search(author):
        spoken = _names(" ".join(re.findall(r"[^\W\d_][\w'\u2019\-]*", first)))
        proper = _names(" ".join(w for w in re.findall(r"[\w'\u2019\-]+", first) if w[:1].isupper()))
        if names & spoken:
            if names - spoken and proper - names:
                return UNSETTLED
            return GIVEN if GIVEN_BY.search(rest) else CARRIES if CARRYING.search(speaker) else OWN
        if not GENERIC.match(speaker):
            return BOTH if names & _names(" ".join(w for w in re.findall(r"[\w'\u2019\-]+", rest) if w[:1].isupper())) and CARRYING.search(rest) else OTHER
    if GENERIC.match(speaker):
        return CARRIES if CARRYING.search(speaker) else UNNAMED
    return UNSETTLED


def form(speaker: str | None, stands: str) -> str:
    """How the words reach us, where the record's own phrase says so."""
    if not speaker:
        return UNSTATED
    if EDITING.search(speaker):
        return SCHOLAR
    if QUOTING.search(speaker):
        return QUOTED
    if TELLING.search(speaker):
        return TOLD
    return PLAIN if stands in (OWN, UNNAMED) or stands == CARRIES and re.search(r"answering|narrat", speaker, re.I) else UNSTATED


class Subjects:
    def __init__(self, release: Path | str) -> None:
        self.db = sqlite3.connect(f"file:{release}?mode=ro", uri=True)
        self.label = dict(self.db.execute("SELECT thing_id, label FROM thing"))
        self.kind = dict(self.db.execute("SELECT thing_id, kind FROM thing"))
        self.state = dict(self.db.execute("SELECT thing_id, state FROM thing"))
        self.origin = dict(self.db.execute("SELECT thing_id, origin FROM thing"))
        self.file = dict(self.db.execute("SELECT edition_id, file FROM edition"))
        self.out, self.into = defaultdict(list), defaultdict(list)
        for a, kind, b, detail, state in self.db.execute(
                "SELECT from_id, type, to_id, detail, state FROM relation WHERE type NOT IN ('may be the same work as') ORDER BY from_id, to_id, detail"):
            self.out[a, kind].append((b, detail, state))
            self.into[b, kind].append((a, detail, state))
        self.places = defaultdict(list)
        for thing, edition, first, last in self.db.execute("SELECT * FROM citation ORDER BY 1, 2, 3"):
            self.places[thing].append({"edition": edition, "file": self.file[edition], "lines": [first, last]})
        self.said = {t: r for t, *r in self.db.execute("SELECT thing_id, about_id, field, words, voice, confidence, speaker, limits FROM statement")}
        self.cautions = defaultdict(list)
        for thing, (about, field, said, voice, sure, _, _) in self.said.items():
            if field in ("perspective", "caution", "uncertainty") and self.kind[thing] == "claim":
                self.cautions[about].append({"kind": field, "says": said, "whose word": voice, "confidence": sure})

    # -- names ---------------------------------------------------------------------------------------------------------
    def question(self, name: str) -> str:
        """The one question a name stands for: a sub-question, a founding cell, a founding question, or exact wording."""
        for form in (f"Q:{name.upper()}", f"Q:{name}", f"CELL:{name.upper()}", f"CQ:{name.lower()}"):
            if form in self.label:
                return form
        same = [t for t, words in self.label.items() if self.kind[t] in ("question", "canon_question") and words.lower() == name.lower()]
        if len(same) == 1:
            return same[0]
        raise LookupError(f"no question is called {name!r}; use --list")

    def tradition(self, name: str) -> str:
        if (form := f"CFT:{name}") in self.label:
            return form
        found = [t for t, words in self.label.items() if t.startswith("CFT:") and name.lower() in words.lower()]
        if len(found) != 1:
            raise LookupError(f"{name!r} names {len(found)} entries of the tree: {', '.join(sorted(found)[:8])}")
        return found[0]

    def reach(self, qid: str) -> dict[str, list[str]]:
        """The sub-questions, cells and founding questions one question stands with, as the question bank states it."""
        if qid.startswith("CELL:"):
            canon = [c for c, _, _ in self.into[qid, "in cell"]]
            cells, subs = [qid], [q for q, _, _ in self.into[qid, "touches cell"]]
        elif qid.startswith("CQ:"):
            canon, cells, subs = [qid], [c for c, _, _ in self.out[qid, "in cell"]], [q for q, _, _ in self.out[qid, "asked within"]]
        else:
            subs, cells = [qid], [c for c, _, _ in self.out[qid, "touches cell"]]
            canon = [c for c, _, _ in self.into[qid, "asked within"]]
        return {"sub_questions": sorted(set(subs) - {RESERVED}), "cells": sorted(set(cells)), "canon": sorted(set(canon))}

    # -- what stands behind one passage --------------------------------------------------------------------------------
    def rows(self, work: str) -> set[str]:
        """The shelf rows of a work, with every row that places the same work again."""
        own = {row for row, _, _ in self.out[work, "catalogued as"]}
        first = own | {b for row in own for b, _, _ in self.out[row, "same work placed again"]}
        return first | {a for row in first for a, _, _ in self.into[row, "same work placed again"]}

    def shelves(self, work: str) -> list[dict]:
        rows = {(t, role) for row in self.rows(work) for t, role, _ in self.out[row, "stands to tradition"]}
        return [{"tradition": t, "name": self.label[t], "role": role, "means": ROLE.get(role, role),
                 "era": next((int(e[4:]) for e, _, _ in self.out[t, "in era"]), None),
                 "dates": next((d for _, d, _ in self.out[t, "in era"]), "")} for t, role in sorted(rows)]

    def author(self, work: str) -> str | None:
        names = {self.label[a] for row in self.rows(work) for a, _, _ in self.out[row, "written by"]}
        return names.pop() if len(names) == 1 else None

    def passage(self, pid: str) -> dict:
        work, _, says, voice, sure, speaker, limits = self.said[pid]
        author, shelves = self.author(work), self.shelves(work)
        stands = whose(speaker, author)
        outside = [s["name"] for s in shelves if s["role"] == "context"]
        return {"id": pid, "label": self.label[pid], "says": says, "whose word": voice, "limit": limits,
                "work": {"id": work, "title": self.label[work], "author": author, "shelved as its own by": [s["name"] for s in shelves if s["role"] == "tradition"]},
                "speaker": speaker, "speaker is": stands, "speaker's tradition": "not recorded", "form": form(speaker, stands),
                "outside view of": outside,
                "caution": f"The author speaking of {', '.join(outside)} from outside. Not that tradition's own testimony." if outside and stands == OWN else None,
                "places": self.places[pid], "shelves": shelves,
                "questions": sorted(q for q, _, _ in self.out[pid, "bears on"]),
                "checked": self.state[pid], "confidence": sure, "work cautions": self.cautions.get(work, []), "record": self.origin[pid]}

    def world_record(self, rid: str, how: list[str]) -> dict:
        _, kind, means, _, sure, _, limits = self.said[rid]
        home = next((t for t, _, _ in self.out[rid, "of tradition"]), None)
        return {"id": rid, "type": kind, "means": means, "not for": limits, "confidence": sure, "status": self.state[rid],
                "tradition": home, "linked by": sorted(set(how)), "places": self.places.get(rid, []),
                "works": [{"edition": e, "file": self.file[e], "locus": d} for e, d, _ in self.out[rid, "rests on"]],
                "cells": sorted(c for c, _, _ in self.out[rid, "answers"]),
                "questions": sorted({q for q, _, _ in self.out[rid, "bears on"]}), "record": self.origin[rid]}

    # -- the lookup ----------------------------------------------------------------------------------------------------
    def ask(self, name: str, tradition: str | None = None, era: int | None = None, role: str | None = None,
            speaker: str | None = None, limit: int | None = 20) -> dict:
        qid = self.question(name)
        if qid == RESERVED:
            return {"question": qid, "asked": self.label[qid], "reserved": "Held for the Facilitator. Nothing is looked up for it."}
        reach, home = self.reach(qid), self.tradition(tradition) if tradition else None
        fits = lambda s: (not home or s["tradition"] == home) and (era is None or s["era"] == era) and (not role or s["role"] == role)
        passages, seen = [], set()
        for q in reach["sub_questions"]:
            for thing, _, _ in self.into[q, "bears on"]:
                if self.kind[thing] == "passage" and thing not in seen:
                    seen.add(thing)
                    p = self.passage(thing)
                    p["matched shelves"] = [s for s in p["shelves"] if fits(s)]
                    if (p["matched shelves"] or not (home or era is not None or role)) and (not speaker or speaker.lower() in (p["speaker"] or "").lower()):
                        passages.append(p)
        how = defaultdict(list)
        for q in reach["sub_questions"]:
            for rid, detail, state in self.into[q, "bears on"]:
                if self.kind[rid] == "world_record":
                    how[rid].append(f"{q} ({detail}, {state})")
        for cell in reach["cells"] if not qid.startswith("Q:") else []:
            for rid, _, _ in self.into[cell, "answers"]:
                how[rid].append(f"{cell} (the record's own tag)")
        records = [self.world_record(r, h) for r, h in sorted(how.items())]
        in_era = lambda t: era is None or any(e == f"ERA:{era}" for e, _, _ in self.out[t, "in era"])
        if role in (None, "tradition") and not speaker:
            records = [r for r in records if (not home or r["tradition"] == home) and in_era(r["tradition"])]
        else:
            records = []
        hits = [{"id": h, "words": self.label[h], "places": self.places[h], "found for": next((t for t, _, _ in self.out[h, "found for"]), None), "question": q}
                for q in reach["sub_questions"] for h, _, _ in self.into[q, "bears on"] if self.kind[h] == "search_hit"] if not (role or speaker) else []
        hits = [h for h in hits if (not home or h["found for"] == home) and in_era(h["found for"])]
        notes = [{"tradition": t, "question": q, "says": d} for q in reach["sub_questions"] for t, d, _ in self.into[q, "coverage of"]
                 if (not home or t == home) and in_era(t)]
        shown = self.spread(passages)[:limit]
        return {"question": qid, "asked": self.label[qid], **reach, "filters": {"tradition": home, "era": era, "role": role, "speaker": speaker},
                "found": {"passages": len(passages), "works": len({p["work"]["id"] for p in passages}), "world records": len(records), "unreviewed hits": len(hits)},
                "passages": shown, "world records": records[:limit], "unreviewed hits": hits[:limit], "coverage notes": notes,
                "cannot tell": self.cannot_tell(reach, home, passages, records, hits)}

    @staticmethod
    def spread(passages: list[dict]) -> list[dict]:
        """Audited first, then the more particular; one from each work before a second from any."""
        turn, out = defaultdict(int), []
        for p in sorted(passages, key=lambda p: (p["checked"] != "checked and audited", len(p["questions"]), p["id"])):
            out.append((turn[p["work"]["id"]], p))
            turn[p["work"]["id"]] += 1
        return [p for _, p in sorted(out, key=lambda x: x[0])]

    def cannot_tell(self, reach: dict, home: str | None, passages: list, records: list, hits: list) -> list[str]:
        out = ["Finding little or nothing here is not evidence that nothing is held: a record names a few passages of each work."]
        if passages:
            out.append("The speaker is named as the record names them. The speaker's own tradition is not recorded; a shelf is the document's, not the speaker's.")
            out.append("A passage carries no confidence level of its own. Its limit, its work's cautions and how far its record was checked are given instead.")
            loose = sum(p["speaker is"] in (UNSETTLED, UNNAMED) for p in passages)
            if loose:
                out.append(f"In {loose} of {len(passages)} passages the held data do not settle whether the speaker is the document's author.")
            if home and (shared := sum(any(s["role"] == "tradition" for s in p["matched shelves"])
                                       and any(s["role"] == "tradition" and s["tradition"] != home for s in p["shelves"]) for p in passages)):
                out.append(f"{shared} of {len(passages)} passages come from works that another tradition's shelf also calls its own. An opponent's book can be "
                           "shelved so: read the author and the speaker before giving the words to anyone.")
        if lost := sum(not r["places"] for r in records):
            out.append(f"{lost} of {len(records)} world records name a work but no line.")
        if hits:
            out.append("The unreviewed hits are lines a word search kept in 2026-10. Nobody has confirmed the speaker or the sense.")
        if not reach["sub_questions"]:
            out.append("The question bank ties this founding question to no sub-question in the same words, so no passage is linked. Its cell may reach more.")
        return out

    def questions(self) -> list[tuple[str, str, str]]:
        return [(t, self.kind[t], self.label[t]) for t in sorted(self.label) if self.kind[t] in ("question", "canon_question", "canon_cell")]


def text(found: dict) -> str:
    if "reserved" in found:
        return f"{found['question']}: {found['reserved']}"
    out = [f"{found['question']}  {found['asked']}", "  " + ", ".join(f"{n} {k}" for k, n in found["found"].items())]
    for p in found["passages"]:
        shelf = "; ".join(f"{s['name']} ({s['role']}, era {s['era']})" for s in (p["matched shelves"] or p["shelves"])[:3])
        out += ["", f"{p['id']}  {p['work']['title']}, by {p['work']['author'] or 'author not settled'}",
                f"  speaker: {p['speaker']} [{p['speaker is']}; {p['form']}]",
                *([f"  caution: {p['caution']}"] if p["caution"] else []), f"  says ({p['whose word']}): {p['says']}", f"  limit: {p['limit']}",
                f"  at: {'; '.join(f'''{x['file']}:{x['lines'][0]}-{x['lines'][1]}''' for x in p['places'])}  shelf: {shelf}",
                f"  also bears on: {', '.join(q[2:] for q in p['questions'])}  record: {p['checked']}"]
    for r in found["world records"]:
        out += ["", f"{r['id']} [{r['confidence'] or 'no level'}; {r['status']}] {r['means']}", f"  not for: {r['not for'] or 'none given'}",
                f"  at: {'; '.join(f'''{x['file']}:{x['lines'][0]}''' for x in r['places']) or 'no line; ' + '; '.join(w['file'] for w in r['works'])}"]
    out += [f"\nunreviewed: {h['words'][:160]}  {h['places'][0]['file']}:{h['places'][0]['lines'][0]}" for h in found["unreviewed hits"]]
    out += [""] + [f"coverage note, {n['tradition'][4:]}, {n['question'][2:]}: {n['says']}" for n in found["coverage notes"][:20]]
    return "\n".join(out + [""] + [f"Cannot tell: {c}" for c in found["cannot tell"]])


def main(argv=None) -> int:
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("release", type=Path)
    p.add_argument("question", nargs="?")
    p.add_argument("--tradition")
    p.add_argument("--era", type=int, choices=range(1, 11))
    p.add_argument("--role", choices=sorted(ROLE))
    p.add_argument("--speaker")
    p.add_argument("--limit", type=int, default=20)
    p.add_argument("--json", action="store_true")
    p.add_argument("--list", action="store_true")
    a = p.parse_args(argv)
    held = Subjects(a.release)
    if a.list or not a.question:
        print("\n".join(f"{t.split(':', 1)[1]:8} {words}" for t, _, words in held.questions()))
        return 0
    try:
        found = held.ask(a.question, a.tradition, a.era, a.role, a.speaker, a.limit)
    except LookupError as why:
        print(why)
        return 1
    print(json.dumps(found, ensure_ascii=False, indent=1) if a.json else text(found))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
