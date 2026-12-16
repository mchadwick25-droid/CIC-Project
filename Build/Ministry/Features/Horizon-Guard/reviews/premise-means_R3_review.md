# Analytic premise records, `use_note.means` rewrite: review, round 3

Targeted recheck of the round 2 finding. Round: 3. Reviewer: Opus. Date: 2026-12-16.

Verdict: **PASS**

I read `records/pahc/contested_claim/pahc.contested.rome-monepiscopacy-dating.md` in full. Its `use_note.means` is now the round 2 revision, word for word: "Peter Lampe, a scholar, holds that elders led the Christians of Rome until late in the 100s, and that one bishop took charge perhaps not before 189."

| Question | Answer |
|---|---|
| Round 2 finding fixed (second clause has its own verb)? | Yes. "And that one bishop took charge" is a full clause with its own verb. It follows "holds", like the first clause. |
| True to the record, nothing added? | Yes. "Elders led … until late in the 100s" matches `claim`: a "plural, interchangeable presbyteral college … for most or all of this world's own window". "One bishop took charge perhaps not before 189" matches "possibly not securely before Victor I (189-199 CE)". "Perhaps" carries the record's "possibly". The whole view belongs to Lampe, as the record has it ("per Peter Lampe's 'fractionated' reading"). Nothing is added. |
| States as settled anything `not_for` bars? | No. The sentence does not cite or suggest a primary text for Rome from 150 to 200. It gives the date as one scholar's view and hedges it with "perhaps", so it does not offer a settled date for Rome's first bishop. |
| Build-talk? | No. "These years" is gone, and the sentence does not mention the window, the build or the registry. |
| Plain for a non-native adult reader? | Yes. It is one sentence of 29 words, made of two parallel clauses after "holds", in active voice. "A scholar" glosses who Lampe is, and "elders" replaces "presbyters". Code checks the readability score. |
| Dates inside `use_note.years`, or stated by the record? | Yes, both. "Late in the 100s" and 189 fall inside 70 to 200. 189 is the record's own year, the start of Victor I's term (189-199). |

In the Facilitator's frame the sentence reads cleanly: "The view we start from here is this: Peter Lampe, a scholar, holds … perhaps not before 189. Some scholars see it another way." Naming Lampe as the source fits the record's `formation_confidence: Contested`.

## Diff check

`git diff origin/main -- records/` changes 10 files, by one line each. Every changed line is `use_note.means`.

Only the Rome line changed since round 2. Since round 1, the Rome line has changed only in its second clause: "and one bishop perhaps only from about 190" became "and that one bishop took charge perhaps not before 189". The other three lines revised in round 1 (de-unitate-recensions, egypt-exclusion, rabbula-peshitta) still match the round 1 revisions word for word. There is no saved copy of the round 2 state to compare the other six lines against. They have the same text that round 2 confirmed matched round 1, and nothing in the diff shows any change to them.

## Findings

None.
