# V7 record-fault fixes, syr: round 3 recheck

Reviewer: Opus. Date: 2026-12-16. Scope: R2 recheck findings and round-3 changes.
Verdict: PASS

Method: targeted recheck. This is the last round under the cap, so a finding must be wrong, unsupported or misleading. I read the R2 recheck, the "## Round 3" section of `Build/Ministry/Features/V7-Controlled-Test/Fixes/syr.md`, and the current text of the six touched records (`git diff -- records/syr/`). I opened Parisot XIV.22 and XIV.25 in `cic/texts/aphrahat_demonstrationes-1-22-syr-lat_parisot1894.txt`. I opened Gwynn's preface in `cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml`. I also opened `Build/worlds/syr/Doc_02_Source_Ecology.md` line 50 and caution 4 in `syr.core.syriac`. Gates rerun: `python -m engine.m10.cli records syr` PASS; `python -m engine.m10.cli regate syr --base origin/main` PASS (the remaining notes are base failures, "not a regression"). No record was edited.

## R2 findings

1. `syr.limit.ritual-sequence` `statement`, "has come down". RESOLVED. The text now reads "We have no order of worship of our own - no manual, no teacher's letter laying out what came first and what came next." It says what the people held, with no transmission frame. "Of our own" also keeps the claim true whichever way the Didascalia scope question is settled. The `use_note.means` word "survives" is in a line the V7 rounds did not touch, so it belongs to the record-talk sweep.
2. `syr.dw.failures` clash. RESOLVED. "Mostly, we did not see the scorn or the anti-Jewish writing as failures" now covers those two only. The new closing lines set pride apart as the fault the world did name: "Pride among our leaders was a fault we did name. Our sage's letter of 344 ... calls it out, with envy and quarreling, and counts its own writers among the proud." `positions[2]`, `positions[3]` and `use_note.means` match. Checked against the source:
   - XIV.22 (line 35808): "Etenim mentes nostras superbia obtenebravit, cupiditas profligavit nos". The writers name themselves among the proud.
   - XIV.25 (lines 36235-36240): those "qui legem obtinent et potestatem [gerunt] in populo nostro" are taken "invidia atque odio, propter avaritiam". It goes on: "Doctrina nostra moribus nostris concordat: manifeste ambulavimus, et manifeste castigati sumus."
   - XIV.13 (contention and envy) was verified in R2.
   - The 344 date falls inside the record's years (315-373).
3. `syr.dw.decides` `tensions[1]`. RESOLVED. It now reads "thinly: we have teaching and letters, not minutes". The content is in-window (Aphrahat's Demonstrations, the 344 letter), and the we-voice no longer claims the later chronicles.
4. `syr.dw.suffering` `tensions[0]` and `use_note.not_for[1]`. RESOLVED. Both now say "none of us wrote down", and "the record" and "no source" are gone. The trailing "and it is not supplied" was already in the base line and is not new record-talk.
5. `syr.term.anti-jewish-polemic` `use_note.not_for[2]`. RESOLVED. It now reads "a claim that nine is the full count of the sage's letters that argue against the Jews; there may be more". The Latin-witness facts stay in `divergence_note` and `senses.evidential`.
6. Parisot source record, "WHAT THIS DOES NOT DO". RESOLVED. The record now says the Demonstration names no dispute over the primacy of Seleucia, but rebukes clergy who ask who is senior and who should take the first seat (section 25). All four quoted Latin phrases are in the file:
   - "Quis est in ordinatione antiquior?" (line 36247)
   - "Primario loco [te] oportet adsidere" (lines 36249-36250)
   - "Vae vobis qui diligitis primas cathedras" (lines 36254-36255; the OCR reads "\ae", and the words match)
   - "Fratres nostri superbiunt titulis quos susceperunt" (lines 36283-36284)

   The body's paraphrase of section 25 ("those who hold law and power among the people are taken by envy and hatred through greed") matches lines 36235-36238. The paraphrase of section 22 ("the pride and greed that darkened the minds of the writers themselves") matches line 35808.
7. Parisot `discovery_channel`. RESOLVED. It now reads "named in the approved legacy Doc_02 Source Ecology (SS2) as the critical edition; its Syriac text underlies the NPNF selection". Doc_02 line 50 calls Parisot the "critical edition". Gwynn's preface (lines 10499-10502) says the Aphrahat selections "follow the text of Dom Parisot's edition".
8. Term-record body misquote (record part only). RESOLVED. The body now quotes only "at least nine of Aphrahat's Demonstrations", which is exact in caution 4 ("It fills at least nine of Aphrahat's Demonstrations"). It says in plain words that caution 4 "adds that strands of Ephrem carry it too", which matches "Strands of Ephrem carry it too." The tracker items in this finding belong to the orchestrator and are not judged here.

## Round-3 changes: findings

None. Each round-3 change is limited to the R2 finding it answers, and I found nothing wrong, unsupported or misleading in them. Further checks:
- Confidence: no rating or vocabulary changed, and only the five-level vocabulary is used.
- No `modern_rendering` and no quote `text` changed.
- No process notes were added to canonical records.
- Voiced lines stay inside the world's years, with no new archivist record-talk.

Not findings (outside this round's scope or below the bar):
- Record-talk in lines the V7 rounds did not touch belongs to the separate sweep. Examples: `syr.limit.ritual-sequence` `use_note.means` "survives" and `why_sources_cannot_answer`; `syr.term.anti-jewish-polemic` `senses.personal` "the record left behind". The drafter's log lists these for the owner.
- One new `syr.dw.failures` sentence runs about 27 words ("Our sage's letter of 344 ... among the proud"). That is a little past the ~25-word guide. The regate readability check passes, and the sentence is clear, so this is not a finding.

## Quotes re-verified

All checks collapse whitespace and line-break hyphenation:
- Parisot XIV.22, "mentes nostras superbia obtenebravit, cupiditas profligavit nos" (lines 35808-35809). PASS.
- Parisot XIV.25:
  - "Doctrina nostra moribus nostris concordat ... manifeste castigati sumus" (lines 36238-36241). PASS.
  - "Quis est in ordinatione antiquior?" PASS.
  - "Primario loco [te] oportet adsidere" PASS.
  - "Vae vobis qui diligitis primas cathedras" (OCR "\ae") PASS.
  - "Fratres nostri superbiunt titulis quos susceperunt" PASS.
- NPNF 13, Gwynn's preface, "follow the text of Dom Parisot's edition" (lines 10500-10501). PASS.
- `syr.core.syriac` caution 4, "at least nine of Aphrahat's Demonstrations". PASS.
- `syr.quote.aphrahat-anti-jewish-frame` `text` is unchanged since R2 (verified there).
