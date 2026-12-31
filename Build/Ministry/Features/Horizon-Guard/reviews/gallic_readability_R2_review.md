# gallic: readability pass (regate), review round 2

- World: gallic
- Round: 2 (targeted recheck of the round 1 finding only)
- Reviewer: Opus
- Date: 2026-12-15
- Subject: the blocking finding in `gallic_readability_R1_review.md`, checked against the record as it now stands and the "Round 1 revisions" list under "Readability pass (regate)" in `sweep/gallic.md`.
- Verdict: **PASS**

## Checks run

1. `python -m engine.m10.cli regate gallic --base origin/main` prints `regate gallic: PASS`. Its notes are fields unchanged from the base.
2. `scan.py gallic` prints total 0, as round 1 asked after the change.
3. The revised field was graded with `gates.grade_text` and compared with the figure the round 1 review predicted.
4. The restored quotation was checked verbatim against the vendored source, `cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml` line 14878: "let novelty cease to assail antiquity".

## Finding rechecked

| R1 finding | field | result |
|---|---|---|
| 1 | `gallic.contested.who-holds-antiquity` claim | Closed. The field is the reviewer's replacement word for word. It grades FK 6.9, FRE 60.0, as predicted (a thin margin, but it passes). Celestine's words are quoted verbatim again, so "novelty" and "antiquity" are back in the sentence both sides claimed, and "which side was antiquity's" again rests on a word the reader has just seen. Vincent's three-part rule and "profane novelties" stand as at HEAD. |

## Reading

The field reads clearly. No new term, date or later knowledge has come in.
