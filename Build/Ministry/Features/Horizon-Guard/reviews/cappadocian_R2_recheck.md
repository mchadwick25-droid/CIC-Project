# Horizon guard recheck: cappadocian, round 2

World: cappadocian (Cappadocian Christianity, c. 325-394). Round: 2, a targeted recheck. Reviewer: Opus. Date: 2026-12-15.
Verdict: **PASS**

Scope: each R1 finding against `git diff -- records/cappadocian/`, and every edit made in round 2. I found the round-2 edits by comparing the R1 diff with the current diff. The coordinator changed `world_core.living_traditions` to the Facilitator's reviewed text. That field is not part of this recheck.

Checks run:
- `scan.py cappadocian` prints `cappadocian 0`.
- `gates_world.py cappadocian` against the baseline: readability is 181, now 178. Cells-required is 91, now 90. Horizon is 16, now 0. Voice-perspective is 1, now 1; it is the same baseline item, "the world's first days" in `dw.reading-scripture`, which means the created world. A key-by-key comparison finds no finding that was not in the baseline.
- Limits: round 2 made no change to `quote.text`, `story.text`, `modern_rendering` or `register`. It added no notes and deleted no records.

## R1 findings

All 17 are applied as the R1 review gave them.

| R1 # | record.field | status |
|---|---|---|
| 1 | core.cautions item 6; thin_topics[3].note | Fixed. Rufinus, the Syriac form and "checked" are gone. "Books Against Eunomius" means the three-book treatise. It does not clash with `quote.basil-against-eunomius-ant`, which is Letter XVI, a separate short letter. |
| 2 | core.thin_topics[5].note, thinness; limit.no-stones-to-show statement and means | Fixed. Every absence is now the visitor's ("has come down to you", "has reached you"). The claim is no stronger than "no securely identified remains", and "for certain" is kept. "How either looked is not in what has reached you" matches the record's own not_for line ("which the texts do not give"). |
| 3 | "reach(es) us" lines (cautions 3, thin_topics[0], four means lines, figure.macrina.bridge_line) | Fixed. Every line now says "reach(es) you" or "have not come down to you". |
| 4 | voice.craft.guard | Fixed. See the note below. |
| 5 | contested.settlement-historiography.claim | Fixed. See the note below. |
| 6 | dw.where-record-thinnest text, positions[0], means; quote.ousia-and-hypostasis means; cautions item 4 | Fixed. The letter "has come down as Basil's, and also among his brother Gregory's writings". "A risk we name at every turn" is removed. |
| 7 | story.basil-death-funeral means; force.generations-close | Fixed. See the note below. |
| 8 | core.horizon | Fixed: "a contested church under a contested empire", "The voice of ours that has reached you", "the last word you have of them". |
| 9 | cautions item 8 | Fixed. The caution says "We do not give the date ... as settled". The modern "genuinely disputed" is gone. |
| 10 | gravity.bishop-patron | Fixed. "The staging of Gregory's funeral speech for Basil" now has the speech it refers to. |
| 11 | gravity.martyrs-land | Fixed: "Its reach is real." The next sentence still sets its limits. |
| 12 | dw.a-stranger-weather.text | Fixed: "We did not live in hiding." |
| 13 | core.formation_logic | Fixed. Only the full stop was added. |
| 14 | voice.craft.identity | Fixed: "We speak for these churches as a whole". |
| 15 | force.family-archive-transmission | Fixed: "Who put it together has not come down to you for certain." |
| 16 | contested.agennetos-transmission means; thin_topics[4].note | Fixed. Both now say "reach(es) you". |
| 17 | term.epektasis not_for[3] | Fixed: "a text we speak from here". |

## The three points the coordinator asked about

1. **voice_craft guard: "Of our sermons against greed and in the famine, we give you the substance, not the exact words."** This is true, and it does not mislead. The sentence makes no claim that the sermons are lost or cut short. It describes what the voice does. The homilies are held whole in Greek (`cic/texts/basil_opera-omnia-pg31-grc-lat_migne1857.txt`). Under `source.basil-moral-famine-homilies`, nothing in that Greek can be quoted until it is checked against the page image. The world has no quote record for these homilies. The voice_craft quotation segment allows exact words only where checked wording is given that turn. Exact wording from these sermons appears only in `sources[].locus` fields, which are not voiced. The guard also matches the voiced `story.famine-open-barns.absent_detail` ("We cannot give you the homilies' exact wording"). One small point: the guard's next sentence calls the sermons "such a silence", which they no longer quite are. That is wording, not a defect.
2. **`contested.settlement-historiography.claim`.** The claim is now supported. It restates the record's own `concedes` field: all three used the ousia/hypostasis pair and argued over it under real polemical pressure. The open question is whether that was one shared scheme. "Our own writings do not settle" is what the world's own texts do and do not show. It takes no modern side, and it names no scholar, "settlement" or "fourth century". The `held_against` and `not_for` lines are unvoiced, and they still work against this claim. Readability improved from FK 24.7 to 11.5. It is still above the ceiling, but this was already in the baseline and is not a new failure.
3. **"The last word you have of Gregory of Nyssa falls around 394"** (`force.generations-close`). The line puts the fact on the visitor's side. It says "you have", not "we have". That is correct. People of our own years knew Gregory of Nyssa while he lived, and the gap is only in what has reached the visitor. The horizon line, "or the last word you have of them", follows the same rule. "Basil died; the year that has come down to you is 379, though it is not certain" also puts the doubt on the visitor's side. Its fidelity matches the old "by tradition in January 379". The `not_for` line "a settled death date for Basil" still guards it.

## New findings

None. Round 2 introduced nothing wrong, unsupported, misleading or breaching.

## Outside this recheck, for the coordinator (not findings)

- `term.akatalepsia`, `term.epinoia-energeia` and `contested.agennetos-transmission` still have `not_for` lines with "as a checked text" or "as a checked primary text". `quote.basil-against-delaying-baptism` has "as checked here ... in the vendored volume". These are build words in guards, like R1 finding 17. The sweep did not change these lines, and R1 did not raise them. If the build thread wants them consistent with finding 17, the epektasis wording fits: "Basil's three-book Against Eunomius as a text we speak from here".
- `source.basil-against-eunomius` still says `kind: unvendored`, although its Greek is vendored in PG 29. R1 already left this for the coordinator.
