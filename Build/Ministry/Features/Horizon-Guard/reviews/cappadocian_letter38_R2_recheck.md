# cappadocian.contested.letter-38-authorship: round 2 targeted recheck

Reviewer: Opus. Date: 2026-12-16.

Verdict: PASS

Scope: a targeted recheck of the four round 1 findings (`cappadocian_letter38_R1_review.md`) against the current working tree. It covers only what changed. It is not a fresh full review. No records were edited in this recheck.

Files checked: `records/cappadocian/contested_claim/cappadocian.contested.letter-38-authorship.md`; `records/cappadocian/honest_limit/cappadocian.limit.whose-voice-we-lack.md`; `cic/texts/npnf208_basil-letters-select-works.xml` lines 25398-25408 (re-opened to confirm the note text and locus).

## Findings from round 1

**1. Reciprocity (blocking): resolved.** `cappadocian.limit.whose-voice-we-lack` now has `relations: [{type: associated-with, target: cappadocian.contested.letter-38-authorship}]`, placed after `retrieval`. `gate_reciprocity` over `load_world_records('cappadocian')` returns 0 findings. `gates.run_all` shows no finding in any gate that names either record.

**2. `claim` readability (blocking): resolved.** `claim` now reads "Basil wrote Letter XXXVIII to his brother Gregory. In it he sets out how ousia and hypostasis differ." `grade_text` gives FK 6.3, FRE 66.1. `gate_readability` for cappadocian returns 113 findings. That equals the `m1:readability/cappadocian` waiver count (113) in `engine/m9/enforce.py`. None of the 113 names the letter-38 record, so the record adds no readability finding.

**3. Fidelity of `means` and `held_against` (blocking): resolved.** `means` is now "Letter 38 is taken as Basil's, but it is also found among his brother Gregory's works." It scores FK 8.4, FRE 61.9. "Found among ... works" matches the note's "included as among the works of Gregory of Nyssa", and it asserts no scribal history. `held_against` now reads "is also included among the works of Gregory of Nyssa, as a letter addressed to Peter, bishop of Sebaste, the brother of Basil and Gregory", which follows the note closely. "Copied" and "handed down" are gone. Every `not_for` bar still holds.

**4. Source citation (required): resolved.** The record now cites `cappadocian.source.basil-epistle-38-ousia-hypostasis` with locus "editor's note to Letter XXXVIII, npnf208 lines 25400-25406". The vendored file confirms that the note runs from line 25400 ("Letter XXXVIII.<note ...") to line 25406 ("vii. col. 464.]"). The referential gate passes.

## Checks run

- `premise.correction_problems(load_world_records('cappadocian')['cappadocian.contested.letter-38-authorship'], 394)` returned `[]`.
- `python3 -m engine.m10.cli records cappadocian` returned `records cappadocian: PASS` (exit 0).
- `gates.gate_readability` returned 113 findings against a waiver of 113, with no letter-38 entry.
- `gates.gate_reciprocity` returned 0 findings.

## Advisories carried from round 1 (not blocking, unchanged)

- `use_note.years` is still `{from: 357, to: 379}`. Round 1 called this acceptable either way, so it needs no action.
- The `why_sources_cannot_answer` edit in the honest limit ("modern scholars are divided") remains outside this review's scope.
