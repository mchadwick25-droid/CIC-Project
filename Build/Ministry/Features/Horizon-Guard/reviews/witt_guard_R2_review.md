# witt: guard-text cleanup (C+), review round 2

- World: witt
- Round: 2 of 3 (targeted recheck against `witt_guard_R1_review.md`)
- Reviewer: Opus
- Date: 2026-12-15
- Subject: the "### Round 1 revisions" in `Build/Ministry/Features/Horizon-Guard/sweep/witt.md`; `git diff HEAD -- records/witt/`; the working-tree change to `engine/m2/builders.py` (`_guard_section`, new `_record_limits`, `RECORD_LIMITS_HEAD`) and its test.
- Verdict: **REVISE** (one finding: five not_for lines are now false about their own record)

## Checks run

1. **Scan.** `scan.py witt`: `witt 0 {}`, `total 0`.
2. **Guard check.** `guard_check.py HEAD witt`: "checked 159 changed guard lines; 0 need a look".
3. **Self-demotion.** `rv/sim.py`: "own retrieve_when queries checked 98 newly demoted 1". The one is `witt.story.letter-to-albrecht-and-theses-circulation` on "whether the Theses were really nailed to a door", the case R1 accepted as intended.
4. **Record diff.** There are 122 files in the diff. 159 `not_for` lines changed. There are 52 new `prefer_instead` entries, and every id in them resolves to a witt record. No HEAD entry was removed. Outside `use_note.not_for` and `retrieval.prefer_instead`, nothing changed except the accepted `witt.force.popular-insurrectionary-force` description.
5. **Tests.** `pytest engine/m2 engine/m4/tests/test_evidence.py engine/m1` passed 748 tests and failed 1. The failure, `test_fleet_survey_world_counts_match_the_og10_baseline`, fails the same way on a clean HEAD export. `test_restore.py` (2 failures) also fails on a clean HEAD export, because the `fix` package is already stale there. Neither failure comes from this change. Both new rendering tests pass.

## Findings 2–4 of round 1

- **Finding 2: closed.** None of the 64 duplicates listed in R1 remains. A check of every new entry against the record's HEAD entries found no repeated redirect. Two entries looked like possible repeats on a word-overlap test (`quote.article-ix-of-baptism`, `story.brussels-martyrs`), but each has a different condition from the HEAD entry.
- **Finding 3: closed.** All seven replacement conditions are in place, word for word. The `quote.christs-return-to-judgment` entry is deleted. sim.py confirms that no record is newly demoted on its own trigger, apart from the intended case.
- **Finding 4: closed.** The log now states 159 lines, 64 pre-existing redirects and 52 new entries, and it no longer makes the reach claim. 117 − 64 − 1 = 52, which matches the diff.

## Finding 1 of round 1: the compiler change

**What changed.** `_guard_section` now holds only `world_core.cautions`. The new `_record_limits` writes one row for each record emitted into the prompt, after all the ground, in the form `- [[<id>]] is never a ground for: a; b; c`. Records that are not emitted (13 gravity, 4 contested_claim and 13 quote records in witt) get no row in the standing prompt. Their lines reach the voice only when the evidence block offers the record. Then `engine/m4/evidence.py` `_with_riders`/`limit_lines` attach them to that record's id ("MUST NOT ASSERT"). That path was already per-record at HEAD.

**Question 1: does each bare-topic line now bind only its own record? Yes.** I built the prompt and read the whole limits section (95 rows). Every not_for line appears only in its own record's row. None appears above "## Below this line" (the new test checks this as well). None appears in the pooled "Our record is never a ground for:" list, which no longer exists. So the world-wide ban that R1 found is gone. "purgatory", for example, now reads "[[witt.term.death]] is never a ground for: …; purgatory". That is a true limit on the death record, and the purgatory record grounds the topic.

The change also narrows the 24 real limits: they no longer read as limits on the whole world. I checked the ones that matter most. Each is still carried on at least one emitted record or in the cautions:
- door-posting as fact: `story.letter-to-albrecht…`, `dw.what-we-have-never-settled`
- program failure as established: `limit.record-thinnest`, `story.household-catechism-lesson…`
- Walter's letter as eyewitness: `story.first-german-mass-sung`
- 1525 beyond the six passages: `demo.what-he-wrote-in-1525`, cautions

Making these limits per-record is how the schema defines `not_for`. It is how the evidence path has always rendered them. I accept it.

**Question 2: is any line wider than at HEAD, or no longer a true limit for its record?** No line is wider. Five lines are no longer true. At HEAD, each of these five was a routing note: "X, which sits in Y". That told the reader where the topic was treated more fully. With the pointer cut, the line now states flatly that this record is never a ground for X. Yet the record's own text, emitted just above, says X. Per-record scoping does not fix this, because the falsehood is about the record itself.

| Record | Line now | What the record's own prompt section says |
|---|---|---|
| `witt.term.baptism` | the claim that every Christian is a priest | "It also makes us all priests." |
| `witt.term.saints` | Christ's unique role | "Christ alone is our mediator." (twice) |
| `witt.term.conscience` | the comfort given to a conscience | "Under God's promise, it finds comfort." / "comforted by the promise" |
| `witt.term.patience` | bearing with the weak inside liberty | "Patience means bearing with a weaker believer" / "Bearing with the weak" |
| `witt.dw.one-holy-church-forever` | the claim that our teaching departs from neither Scripture nor the ancient Church | "We thought we were part of the one universal Church, and had taught nothing against it." |

In the evidence block this is worse than in the prompt. When `term.saints` is offered without `term.christ-alone`, the voice reads "[[witt.term.saints]] MUST NOT ASSERT: …; Christ's unique role". That tells the Representative to go quiet on a central conviction its own offered record states. This is the hollowing that R1 finding 1 guarded against, now in a narrower form. It is a defect in the records, not in the compiler.

I read the other 130 bare-topic lines against their records' text (the prompt section for emitted records; description, rendering or body for the rest). Each of them still reads true as a limit on its own record. Examples are `term.death` / purgatory, `term.the-devil` / the pope as one of his instruments, and `contested.theses-door-posting` / the letter to Albrecht. Two lines are close calls, and I accept them:
- `dw.how-the-promise-reached-us` / "the teaching on who Christ is and what he did". The record confesses the resurrection but does not teach the Christology.
- `term.temptation` / "the devil as an agent". The record names the devil as one of three kinds of temptation but does not treat him as an agent.

### Finding: five not_for lines are false about their own record (blocking)

**Fix: delete these five `use_note.not_for` lines.** Each is a pure redirect. Its redirect already sits in the record's `retrieval.prefer_instead`, so retrieval routing is unchanged:
- `witt.term.baptism`: `the claim that every Christian is a priest`. The redirect is the new entry "…every Christian is a priest (retrieve witt.term.we-are-all-priests)".
- `witt.term.saints`: `Christ's unique role`. The redirect is the HEAD entry "the participant means Christ's own unique role specifically (retrieve Christ alone)".
- `witt.term.conscience`: `the comfort given to a conscience`. The redirect is the new entry "the participant asks how the troubled are comforted (retrieve witt.term.comfort)".
- `witt.term.patience`: `bearing with the weak inside liberty`. The redirect is the HEAD entry "…bearing with the weak specifically inside liberty (retrieve 'must' and 'free')".
- `witt.dw.one-holy-church-forever`: `the claim that our teaching departs from neither Scripture nor the ancient Church`. The redirect is the new entry "…our teaching's agreement with Scripture and the Fathers (retrieve witt.dw.nothing-against-scripture-or-the-church-catholic)".

Then add a line to the log's "Round 2 revisions". Rerun `scan.py`, `guard_check.py HEAD witt` and `rv/sim.py` (no `prefer_instead` changes, so sim should be unchanged). Rebuild the witt package. This is a deletion only. A round-3 recheck needs to confirm only that the five lines are gone and nothing else moved.

## For the coordinator (not findings of this review)

- **The compiler change affects every world, not only witt.** `_record_limits` changes every world's `compiled/prompt.txt`, and every pinned package's manifest goes stale until it is rebuilt. It also reaches gallic and cappadocian, which R1 flagged for the same pattern. Their bare-topic lines are now per-record too, so R1's "reopen under rule 2" question becomes: does any of their lines contradict its own record, as the five above do? This is a fleet-level engine change made inside one world's review round. The coordinator should confirm it as such, not let it pass as a witt revision.
- **Analytic records.** The old code left out `voice: analytic` records. `_record_limits` does not, and covers any emitted record that has a not_for line. No witt record is analytic, so this does not affect witt. Check whether any world emits an analytic record with not_for lines.
- **A HEAD defect, outside the cleanup.** `witt.dw.cold-and-careless-among-us` has one `retrieve_when` line: "participant asks whether the people who taught us the faith turned out to be hypocrites". Its HEAD `prefer_instead` "participant means whether a woman could carry real authority…" contains "whether". `content_words` keeps "whether", so this record has been demoted on its own only trigger since before the cleanup. The new entry "the open question of whether the catechism program was received" also contains "whether", which repeats the pattern R1 warned against. sim.py does not report it because the record was already demoted at HEAD.
