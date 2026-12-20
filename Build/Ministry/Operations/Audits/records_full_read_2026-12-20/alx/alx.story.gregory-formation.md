# alx.story.gregory-formation

Sentences read: 40 | supported+fair: 33 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 4 | changed: 6 | held: 2

## Changes
1. `text`. OLD: "Gregory came from Neo-Caesarea, in Pontus, to study law, and met Origen at Caesarea. He stayed five years." NEW: "Gregory set out to study law, and was brought instead to Origen. Later tellers say this was at Caesarea, that he stayed five years, and that he later became a bishop in Pontus." Class: rests on editor (the homeland and the five years came from the ANF06 editor's introduction, as the old body said). Search found milder support in ancient texts with source records: Gregory's own Address V, cic/texts/anf06_gregory-thaumaturgus-dionysius-julius-africanus-methodius-arnobius.xml, lines 2799-2909 (Argument V): "I was becoming well instructed in these laws ... cause and occasion for my journeying to these parts arose from the city Berytus ... a certain divine companion ... carried us past other places, and Berytus in especial ... and brought us hither"; Eusebius HE VI.30, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 36568-36571: "While Origen was carrying on his customary duties in Caesarea, many pupils came to him"; lines 36681-36684: "Remaining with him five years, they made such progress ... both of them were honored with a bishopric in the churches of Pontus"; Jerome De viris 65, cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 40775-40787: "bishop of Neocaesarea in Pontus ... instructed by him for five years". Eusebius VI.30 and De viris 65 added to `sources`; Address V and XVIII added to the Address locus.
2. `telling`. OLD: "Gregory had come from Neo-Caesarea, in Pontus, to study law. At Caesarea he met Origen, and he stayed some five years." NEW: "Gregory had set out to study law, and was brought instead to Origen. Later tellers say this was at Caesarea, and that he stayed five years." Class and passages as change 1.
3. `telling`. OLD: "He tells how he was taught in a farewell speech of praise, though we cannot say who gave it, or when." NEW: "He tells how he was taught in a farewell speech of praise, given as he left, with Origen there to hear." Class: FALSE LIMIT. Gregory's own Address says it was spoken on leaving and in his teacher's presence: Argument XVIII, anf06 lines 4201-4204: "let me now have done with this address, which I have had the boldness to deliver in a presence wherein boldness least became me ... as those are wont to do who go abroad in separation from friends"; and Jerome De viris 65, npnf203 lines 40784-40787: "Theodorus, on his departure, wrote a panegyric of thanks to Origen, and delivered it before a large assembly, Origen himself being present."
4. `reading_card.setting`. OLD: "Gregory, from Pontus, recalls ..." NEW: "Gregory, later a bishop in Pontus, recalls ...". Class: rests on editor; passages as change 1 (Eusebius VI.30; De viris 65). Note that De viris 65 says he "went from Cappadocia to Berytus", so "from Pontus" was not safe.
5. `reading_card.open`. OLD: "Nautin disputed its authorship and date. Fees, rooms and fellow students go unmentioned." NEW: "Fees, rooms and the names of fellow students go unmentioned." Class: rests on no vendored text (a modern scholar named only on the source record; "Nautin" appears in no file under cic/texts). Held; see below. "the names of" added because the Address speaks of fellow students ("us", "the students") without naming them.
6. `reading_card.sources.setting` (locus line) rewritten to cite Eusebius VI.30 and De viris 65 in place of the editor's introduction and the record body. `use_note.status` reviewed to provisional. Body emptied (below).

## Checked and left as it is
- Soil-testing, questioning, probing (Argument VII, anf06 lines 3085-3228: "surveying us, as it were, with a husbandman's skill ... he put us to the question, and made propositions to us, and listened to us in our replies"); "under pressure": fair for "assailing us in the genuine Socratic fashion, and again upsetting us by his argumentation".
- Logic first; then physics, geometry, astronomy and trained wonder (VIII, lines 3229-3272: "a rational instead of an irrational wonder"); then ethics by word and deed (IX, lines 3273-3367: "Nor was it only by words, but also by deeds"); then theology with all philosophers and poets save atheists (XIII, lines 3660-3700); God and the prophets heard above all human teachers (XV, lines 3908-3960). "with Scripture at the center" is fair synthesis of XV.
- The spark, love to the Holy Word and to this man his friend, giving up law (VI, lines 3010-3030). Paradise lament (XVI, lines 3996-4010).
- `absent_detail`: no fees, rooms or other students' names in the Address body (searched lines 2288-4260; Athenodorus is named only in the editor's Argument headings). "after the Alexandrian rupture": Origen came "from Egypt, from the city of Alexandria, where previously he happened to have his home" (V).
- `modern_contrast` quotation matches VI. `reading_card.historians_conclude` quotes match anf06 lines 766-772 and 4208-4210, and are given as the editors' and Gregory's.
- `use_note.not_for` line on the five-year stay and Pontus homeland: still true and consistent with the new later-tellers framing.

## Held claims
- "Neo-Caesarea" as Gregory's place of origin (text, telling): only the ANF06 editor's introduction (anf06 lines 631-632, 796-797) and an NPNF endnote give it as his homeland. Searched anf06 (Address), npnf201 (Eusebius VI.30, VII.14, VII.28), npnf203 (De viris 65), npnf202. De viris 65 gives him as bishop of Neocaesarea and says he went "from Cappadocia"; kept only as "later a bishop in Pontus".
- "Nautin disputed its authorship and date" (reading_card.open): no vendored text carries it. Would need a vendored text with a source record that states Nautin's view; it may stay on the source record's unvoiced fields.

## Confidence
None.

## Not settled: dates
- `use_note.years` 233-238 and the c. 238 in `narrative_tier_justification` rest on the source record and the standard chronology; left as they are.

## Removed body (verbatim)
```
Most elements are in the Address itself, within the stated VI-XVI locus
(the soil-testing and curriculum sequence in Arguments VII-IX, the spark
passage in Argument VI, the paradise lament in Argument XVI). Two facts
in the opening sentence come instead from the vendored ANF06 volume's
editorial introduction to Gregory (preceding the Address's own division
at file line 2288), not from Arguments VI-XVI or the Address's own body
text: (1) homeland - the introduction states Gregory "was a native of
Neo-Cæsarea, the chief city of Pontus" (anf06 line 631-632; restated line
796-797, "a native of Neo-Cæsareia... one of the most important towns of
Pontus"), matching this world's own alx.figure.gregory-thaumaturgus
("Gregory Thaumaturgus of Neocaesarea"). Cappadocia appears elsewhere in
the vendored file - "Alexander of Cappadocia" as a distinct historical
figure (lines 14688, 15623-15636) and Cappadocia in provincial lists
(17325, 28982) - but none of these occurrences names Gregory's own
homeland. (2) time under Origen - the introduction's own figure for the
residence with Origen is "some five years" (anf06 line 812: "After a
residence of some five years with the great Alexandrian, he returned to
his native city"), matching alx.figure.gregory-thaumaturgus's "student
under Origen at Caesarea c. 233-238." The Address's only "eight years" is
Argument I's separate claim about giving up oratory ("it is now eight
years since I chanced myself to utter or compose any speech," anf06 line
2319), not the span of study with Origen.

This record's only cited source locus is "VI-XVI" (Arguments VI through
XVI of the Address proper), which is genuinely what the Address's own
narrated content (soil-testing, curriculum, spark, paradise lament) rests
on. The two introduction-sourced facts above (homeland, years with
Origen) come from the ANF06 volume's editorial front matter (anf06 lines
631-632, 796-797, 812), which nothing in sources: currently covers; they
are disclosed here, in the body, consistent with how this record already
discloses the distinction between the Address's own narration and its
surrounding apparatus.
Companion quote: alx.quote.gregory-spark.
```

## Not settled
- `narrative_tier_justification` (unvoiced) still names Nautin; left.
- `reading_card.setting` scores above grade 10 (it did before the change too); reading_card fields are not gated.

## Round 1 review fixes

Review file: alx_full_read_review_round1_part10_2026-12-20.md.

- Finding 2 (applied as worded). Fields `text` and `telling`. Old (`text`): "Later tellers say this was at Caesarea, that he stayed five years, and that he later became a bishop in Pontus." New: "He tells of a journey to Palestine. Later tellers say it was Caesarea, that he stayed five years, and that he later became a bishop in Pontus." Old (`telling`): "Later tellers say this was at Caesarea, and that he stayed five years." New: "He tells of a journey to Palestine. Later tellers say it was Caesarea, and that he stayed five years." Passage: Address V, cic/texts/anf06_gregory-thaumaturgus-dionysius-julius-africanus-methodius-arnobius.xml, lines 2815-2817: "cause and occasion for my journeying to these parts arose from the city Berytus, which is a city not far distant ... from this territory"; lines 2845-2847: "The then governor of Palestine suddenly took possession of a friend of mine, namely my sister's husband ... and carried him off here".
- Finding 3: left for the lead (Nautin caveat), as the task message says. No change.
- Finding 7 (applied as worded). Field `reading_card.sources.open`. Old: "alx.source.gregory-address-to-origen, confidence.divergence_note; alx.story.gregory-formation, absent_detail". New: "alx.story.gregory-formation, absent_detail". The card's `open` no longer uses the divergence note. If the lead restores the Nautin caveat, this citation returns with it.
- Rulings 5 (lead) and 6 (sound): no change.
- `telling` now runs 200 words; `python -m engine.m10.cli records alx` passes.
