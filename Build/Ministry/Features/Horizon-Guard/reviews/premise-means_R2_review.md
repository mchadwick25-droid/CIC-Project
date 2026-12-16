# Analytic premise records, `use_note.means` rewrite: review, round 2

Scope: a targeted recheck of the four records revised after round 1 (three findings and one advisory), plus a diff check on all ten. Round: 2. Reviewer: Opus. Date: 2026-12-16.
Verdict: **DOES NOT CLEAR** (1 finding: pahc.contested.rome-monepiscopacy-dating. The other three pass.)

| Record | R1 finding fixed | True to the record | not_for | Build-talk | Plain | Dates |
|---|---|---|---|---|---|---|
| lpc.contested.de-unitate-recensions | Yes. The advisory was taken. | Yes. It matches `held_against` and `concedes`: the recension question is open. | Yes. Neither the insertion thesis nor Cyprian writing both is stated as settled. | No. | Yes. | Yes. The sentence has no dates. |
| pahc.contested.egypt-exclusion | Yes. "Here" is gone, "papyri" is now "old writings", and "mostly because" reads as a cause. | Yes. The cause is one scholar's survey, and "almost no trace" matches "essentially silent". | Yes. It says "one scholar", and it reports a finding, not an absence. | No. | Yes. | Yes. 189 is the record's own date, inside 70 to 200. |
| pahc.contested.rome-monepiscopacy-dating | Partly. "These years" is gone. The clause with no verb, "and one bishop perhaps only from about 190", remains. | Yes. | Yes. | No. | No. The clause still has no verb. | Yes. |
| syr.contested.rabbula-peshitta | Yes. | Yes. "Is said to have" matches the traditional attribution, and "early in the 400s" matches `concedes`. | Yes. It does not place the change inside the window. | No. | Yes. | Yes. "Early in the 400s" is the record's own "early fifth century". |

Diff check: `git diff origin/main -- records/` changes 10 files by one line each, and every changed line is `use_note.means`. The six records not rechecked match their round 1 sentences word for word.

## Finding: pahc.contested.rome-monepiscopacy-dating

The verbless clause that round 1 flagged is still there. The record names a change of leadership ("only shifting to single-bishop governance late, possibly not securely before Victor I (189-199 CE)"), and the sentence should give it a verb of its own.

## Round 2 revision

- pahc.contested.rome-monepiscopacy-dating: "Peter Lampe, a scholar, holds that elders led the Christians of Rome until late in the 100s, and that one bishop took charge perhaps not before 189." The reviewer's wording ("one bishop took over perhaps not until about 190") failed the reading bar on its own (FK 11.0). This wording gives the clause its own verb and uses the record's own year, 189.
