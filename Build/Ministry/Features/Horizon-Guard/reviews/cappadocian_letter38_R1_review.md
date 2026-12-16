# cappadocian.contested.letter-38-authorship: round 1 review

Reviewer: Opus. Date: 2026-12-16.

Verdict: REVISE (4 findings, 2 advisories)

Scope: the new analytic contested-claim record made under Mark's ruling of 2026-12-16 ("Move the doubt to the scholars' side"). It is judged against the #2014 rule for `use_note.means` (System Hub Decision Log, "Change order to B: the Facilitator corrects an analytic premise"). The rule asks for one sentence at the reading bar, true to its sources, clear of its `not_for` bars, grounded in what is vendored, with nothing invented.

Sources opened: `cic/texts/npnf208_basil-letters-select-works.xml` lines 25396-25410 (editor's endnote 2022 to Letter XXXVIII); `records/cappadocian/source/cappadocian.source.basil-letters-general-corpus.md`; `records/cappadocian/source/cappadocian.source.basil-epistle-38-ousia-hypostasis.md`; the four sibling contested claims in `records/cappadocian/contested_claim/`; the analytic contested claims in `records/pahc/contested_claim/`.

The note says, in full: the letter "is included as among the works of Gregory of Nyssa, as addressed to Peter, bp. of Sebaste, brother of Basil and Gregory. The Ben. note says: 'Stylus Basilii fetum esse clamitat.' It was moreover, referred to at Chalcedon as Basil's. [Mansi, T. vii. col. 464.]" The note sits at lines 25400-25406, so the record's locus is correct.

## What passes

- **Premise check.** `premise.correction_problems(..., 394)` returns `[]`. The current `means` scores FK 9.1 and FRE 60.2, with no horizon breach.
- **`not_for` bars.** The `means` does not call Basil's authorship settled. It does not say Gregory certainly wrote the letter, and it does not touch the letter's teaching.
- **`concedes`.** It matches the note. "Plainly Basil's" is a fair English rendering of "Stylus Basilii fetum esse clamitat" (the style proclaims it Basil's offspring). "Cited it as Basil's" matches "referred to at Chalcedon as Basil's", and the Mansi reference is carried. The last sentence sets scope and makes no claim about the source; the pahc analytic siblings do the same.
- **The Facilitator frame reads truly.** Spoken in full, it reads: "...scholars still argue about it. The view we start from here is this: Letter 38 is taken as Basil's, but ... Some scholars see it another way." That is coherent and honest about the ruling: the starting view is named as a starting view, not as consensus.
  - **Is "scholars still argue" fair?** On the vendored note alone, the evidence shows a disputed attribution. The letter stands in Gregory of Nyssa's works, and the Benedictine editors had to argue for Basil on grounds of style and Chalcedon. "Still", a present-day claim, is not in the vendored note. It rests on the project's own Epistle 38 source record, which names the modern reassignment (Cavallin, Hübner, Zachhuber, Drecoll). That record is `verified-via-authority` and is not vendored. The frame is fair and true. Finding 4 ties the record to the source that carries the "still".
  - **Weighting.** "Some scholars see it another way" may understate the modern weight toward Gregory. But it is not false, and the vendored evidence cannot rank the two sides.
- **"Letter 38" in `means`.** This is fine for a visitor, and better than "XXXVIII". Arabic numerals cost nothing at B2, and visitors who know the letter call it "Letter 38" or "Epistle 38". "Taken as Basil's" supplies whose collection it is, and "his brother Gregory" tells Nyssa apart from Gregory of Nazianzus. The Roman form elsewhere in the record follows the vendored edition's heading, which suits the analytic and citation fields. Keep both.
- **Schema.** It matches the fleet's analytic contested claims (pahc): it has `voice: analytic`, no `canon_cells`, no `retrieval`, `held_against`, `concedes`, `divergence_partners`, and `use_note` with `means`/`not_for`/`years`/`status`. The four cappadocian siblings are voiced records, so their `retrieval` blocks do not apply here. The record has no trailing body, which is acceptable because no gate requires one and the live-surface rule favours none.

## Findings

**1. Reciprocity gate fails (blocking).** `gates.run_all` on cappadocian reports: "cappadocian.contested.letter-38-authorship: declares associated-with -> cappadocian.limit.whose-voice-we-lack but cappadocian.limit.whose-voice-we-lack does not declare associated-with -> cappadocian.contested.letter-38-authorship back". There is no `m1:reciprocity/cappadocian` waiver in `engine/m9/enforce.py`, so this is new drift and fails the run.

Fix: in `records/cappadocian/honest_limit/cappadocian.limit.whose-voice-we-lack.md`, which has no `relations` key, add this after `sources`:

```yaml
relations:
- type: associated-with
  target: cappadocian.contested.letter-38-authorship
```

**2. `claim` breaks the readability count (blocking).** `claim` is a graded field for contested_claim (`spoken_fields.py`, "evidence-head"). It scores FK 12.6 and FRE 35.3. The cappadocian readability findings go from 113 to 115. The `m1:readability/cappadocian` waiver is an exact count of 113, so `hygiene_problems` reports "new drift beyond the waiver". Raising the waiver would register a new defect instead of fixing it.

Fix: replace `claim` with:

> Basil wrote Letter XXXVIII to his brother Gregory. In it he sets out how ousia and hypostasis differ.

This scores FK 6.3 and FRE 66.1 with `grade_text`. It matches the edition's heading ("To his Brother Gregory, concerning the difference between οὐσία and ὑπόστασις").

**3. `means` and `held_against` say more than the note (blocking, fidelity).** The note says only that the letter "is included as among the works of Gregory of Nyssa". `means` says it "was also copied as one of his brother Gregory's letters", and `held_against` says it is "handed down among the works". "Copied" and "handed down" assert a scribal history the note does not state. The note may describe printed editions as easily as manuscripts. The #2014 rule asks for a sentence true to its sources.

Fix `means` to:

> Letter 38 is taken as Basil's, but it is also found among his brother Gregory's works.

This scores FK 8.4 and FRE 61.9 with `score_turn`. It has no horizon breach and stays clear of every `not_for` line. Inside the frame it scores FK 6.1 and FRE 75.3. An alternative, "...but it is also found in the works of his brother Gregory.", scores FK 7.7 and FRE 70.1, but it falls under the grade-8 floor that CLAUDE.md asks writers to stay above. Prefer the first.

Fix the `held_against` line to:

> The letter is also included among the works of Gregory of Nyssa, as a letter addressed to Peter, bishop of Sebaste, the brother of Basil and Gregory (editor's note to Letter XXXVIII, npnf208)

**4. The record cites the general corpus, not the letter's own source record (required).** `cappadocian.source.basil-letters-general-corpus` is `named-not-rechecked`. Its own body says it "has not been individually re-verified against specific loci" and defers to "the more targeted citations". The targeted record for this letter exists: `cappadocian.source.basil-epistle-38-ousia-hypostasis`, which is Contested, with `attribution_status` contested. Both siblings that touch this letter cite it: `cappadocian.contested.settlement-historiography` and `cappadocian.quote.ousia-and-hypostasis`. It is also the record behind the frame's "scholars still argue".

Fix: change the source entry to:

```yaml
- source_id: cappadocian.source.basil-epistle-38-ousia-hypostasis
  locus: "editor's note to Letter XXXVIII, npnf208 lines 25400-25406"
  license: public-domain
```

## Advisories (not blocking)

- **`use_note.years` {357, 379} is defensible.** It spans Basil's letter-writing life on the traditional death date, and it passes the window gate (ends at or before 394). It encodes only the Basil side of the dispute, though. The Gregory ascription is addressed to Peter "bp. of Sebaste", which would point later than 379. The general-corpus record also gives Basil's death as 377, not 379. If the author wants the years to cover both candidates, use `{from: 357, to: 394}`. Either choice is acceptable.
- **The edited honest limit.** The working-tree edit to `cappadocian.limit.whose-voice-we-lack` (`why_sources_cannot_answer`: "modern scholars are divided") is outside this review's scope. It is noted only because Finding 1 touches the same file.

## Re-check for round 2

Make sure all of these hold:
- the `correction_problems(..., 394)` check still returns `[]`;
- `gates.run_all` for cappadocian shows no letter-38 finding in `reciprocity` or `readability`;
- the readability count is back to 113.
