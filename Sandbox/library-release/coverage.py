"""How well the held links reach each question, era and tradition. Counts only; no model, no judgement of what the passages say.

  python Sandbox/library-release/coverage.py <release> <report.md> <by-tradition.csv> <by-question.csv>
"""
from __future__ import annotations

import csv
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ask import RESERVED, ROLE, Subjects, whose

THIN = 5      # fewer linked passages than this is called thin


def gather(held: Subjects) -> tuple[list[dict], list[dict], dict]:
    questions = [q for q, k in sorted(held.kind.items()) if k == "question" and q != RESERVED]
    works, shelf, speaks = defaultdict(set), {}, Counter()
    asked = {}
    for p, kind in held.kind.items():
        if kind == "passage":
            work = held.said[p][0]
            if work not in shelf:
                shelf[work] = held.shelves(work)
            asked[p] = [q for q, _, _ in held.out[p, "bears on"]]
            speaks[whose(held.said[p][5], held.author(work))] += 1
            works[work].add(p)
    records = defaultdict(set)
    for r, kind in held.kind.items():
        if kind == "world_record":
            for t, _, _ in held.out[r, "of tradition"]:
                records[t].add(r)
    by_tradition = []
    for t in sorted(k for k in held.kind if k.startswith("CFT:")):
        mine = defaultdict(set)
        for work, places in shelf.items():
            for s in places:
                if s["tradition"] == t:
                    mine[s["role"]].add(work)
        reach = {role: Counter(q for w in ws for p in works[w] for q in asked[p]) for role, ws in mine.items()}
        shelved = {r for r, _, _ in held.into[t, "stands to tradition"]}
        told = {q for r in records[t] for q, _, _ in held.out[r, "bears on"]}
        own, outside = reach.get("tradition", Counter()), sum((c for role, c in reach.items() if role != "tradition"), Counter())
        by_tradition.append({
            "tradition": t[4:], "name": held.label[t], "kind": held.kind[t], "era": next((e[4:] for e, _, _ in held.out[t, "in era"]), ""),
            "shelf rows": len(shelved), "described works, own": len(mine["tradition"]), "described works, other roles": len(set().union(*mine.values()) - mine["tradition"]),
            "passages linked, own": sum(bool(asked[p]) for w in mine["tradition"] for p in works[w]),
            "passages linked, other roles": sum(bool(asked[p]) for w in set().union(*mine.values()) - mine["tradition"] for p in works[w]),
            "questions reached, own": len(own), "questions reached, any role": len(set(own) | set(outside)),
            "world records": len(records[t]), "world records with a line": sum(bool(held.places.get(r)) for r in records[t]), "questions with a world record": len(told)})
    by_question = []
    for q in questions:
        found = held.into[q, "bears on"]
        passages = [p for p, _, _ in found if held.kind[p] == "passage"]
        eras = Counter(e for p in passages for e in {s["era"] for s in shelf[held.said[p][0]] if s["role"] == "tradition"})
        by_question.append({"question": q[2:], "asked": held.label[q], "passages": len(passages), "works": len({held.said[p][0] for p in passages}),
                            "traditions, own works": len({s["tradition"] for p in passages for s in shelf[held.said[p][0]] if s["role"] == "tradition"}),
                            **{f"era {n}": eras.get(n, 0) for n in range(1, 11)},
                            "world records": len({p for p, _, _ in found if held.kind[p] == "world_record"}), "unreviewed hits": sum(held.kind[p] == "search_hit" for p, _, _ in found),
                            "founding questions": len(held.into[q, "asked within"]), "founding cells": len({c for c, _, _ in held.out[q, "touches cell"]})})
    roles = Counter(d for (a, k), v in held.out.items() if k == "stands to tradition" for _, d, _ in v)
    return by_tradition, by_question, {"speaks": speaks, "roles": roles, "unlinked": sum(not a for a in asked.values()), "passages": len(asked)}


def table(rows: list[dict], keys: list[str]) -> str:
    return "\n".join(["| " + " | ".join(keys) + " |", "|" + "---|" * len(keys)] + ["| " + " | ".join(str(r[k]) for k in keys) + " |" for r in rows])


def report(held: Subjects, traditions: list[dict], questions: list[dict], whole: dict) -> str:
    trads = [t for t in traditions if t["kind"] == "tradition"]
    eras = []
    for n in range(1, 11):
        mine = [t for t in trads if t["era"] == str(n)]
        eras.append({"Era": n, "Traditions": len(mine), "With a linked passage of their own": sum(t["passages linked, own"] > 0 for t in mine),
                     "Reached only from outside": sum(t["passages linked, own"] == 0 and t["passages linked, other roles"] > 0 for t in mine),
                     "No linked passage": sum(t["passages linked, own"] + t["passages linked, other roles"] == 0 for t in mine),
                     "Middle tradition reaches, of 148": sorted(t["questions reached, own"] for t in mine)[len(mine) // 2] if mine else 0,
                     "Era's questions reached": sum(q[f"era {n}"] > 0 for q in questions), "Thin questions": sum(0 < q[f"era {n}"] < THIN for q in questions)})
    worlds = sorted((t for t in trads if t["world records"]), key=lambda t: t["questions reached, own"])
    empty = [q for q in questions if not q["passages"]]
    thin = sorted((q for q in questions if 0 < q["passages"] < 40), key=lambda q: q["passages"])
    lone = [t for t, k in sorted(held.kind.items()) if k == "canon_question" and not held.out[t, "asked within"]]
    bare = [q for q in questions if not q["founding cells"]]
    none = [t for t in trads if t["passages linked, own"] + t["passages linked, other roles"] == 0]
    out = ["# What the Library can answer by subject", "",
           "Made by `Sandbox/library-release/coverage.py` from links already held. It counts; it does not judge. A low count means few links, not that nothing is held: a record names about seven passages of a work, however long the work.", "",
           "## By era", "", table(eras, list(eras[0])), "", f"A question is thin in an era with fewer than {THIN} linked passages from that era's own works. Q:C14.S9 is reserved and not counted.", "",
           "## Built worlds, fewest questions first", "",
           table(worlds, ["name", "era", "described works, own", "passages linked, own", "questions reached, own", "questions reached, any role", "world records", "world records with a line", "questions with a world record"]), "",
           f"## Questions with no linked passage ({len(empty)})", "", "\n".join(f"- {q['question']} {q['asked']} ({q['world records']} world records)" for q in empty), "",
           "## The thinnest questions that have some", "", table(thin[:20], ["question", "asked", "passages", "works", "traditions, own works", "world records"]), "",
           f"## Founding questions no sub-question words the same way ({len(lone)} of 98)", "", "They reach world records by their cell, and no passage by themselves.", "",
           "\n".join(f"- {t[3:]} {held.label[t]}" for t in lone), "", f"{len(bare)} of {len(questions)} sub-questions name no founding cell.", "",
           "## Whose words", "", "Read by rule from the speaker each record names, set beside the document's catalogued author.", "",
           "\n".join(f"- {n:,} {k}" for k, n in whole["speaks"].most_common()), "",
           f"The speaker's own tradition is recorded nowhere: `voice_of`, the shelf field for it, is empty on every one of the {sum(whole['roles'].values()):,} shelf assignments. {whole['unlinked']:,} of {whole['passages']:,} passages are linked to no question.", "",
           f"## Traditions with no linked passage ({len(none)} of {len(trads)})", "", ", ".join(f"{t['name']} ({t['era']})" for t in none), ""]
    return "\n".join(out)


def main() -> int:
    release, page, traditions_to, questions_to = map(Path, sys.argv[1:])
    held = Subjects(release)
    traditions, questions, whole = gather(held)
    for path, rows in ((traditions_to, traditions), (questions_to, questions)):
        with path.open("w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, list(rows[0]), lineterminator="\n")
            w.writeheader()
            w.writerows(rows)
    page.write_text(report(held, traditions, questions, whole), encoding="utf-8")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
