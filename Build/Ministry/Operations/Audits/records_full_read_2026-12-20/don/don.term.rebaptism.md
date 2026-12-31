# don.term.rebaptism

Sentences read: 33 | supported+fair: 26 | stretch: 4 | unsupported: 0 | contradicted: 1 | false limit: 1 | rests on unvendored/editor: 1 | changed: 4 fields (7 sentences) | held: 1

## Changes

1. Field `plain_meaning`. OLD: "Nothing happened the first time." NEW: "Nothing was given the first time." Class: contradicted by the record's own `false_friend` ("a denial that the first rite happened at all, rather than a denial that it conferred anything") and by the passage. Passage: cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 15366-15368 (Answer to Petilian, Book I, ch. 1, section 2): Petilian sought to prove "that therefore they do not require the repetition of what was already present, but confer what hitherto was wanting." Locus added to the existing `augustine-answer-to-petilian` entry.

2. Field `senses.informational`. OLD: "Baptism given by a minister descended from a traditor-tainted line was held to confer nothing, so someone received from the rival communion was baptized -- not re-baptized, on this reckoning, but baptized. Successive imperial edicts name the practice specifically, because rebaptizing a Catholic was the plainest public refusal of the settlement the state was trying to impose. Its one recorded internal exception is the Maximianist clergy, received back without repeating either rite." NEW: "Baptism from a minister of a tainted line was held to give nothing. So someone who came from the rival church was baptized. On this reckoning it was not a second baptism but the first. Imperial laws, one after another, named the practice. One exception within our own body was some Maximianist clergy. They were taken back without repeating either rite." Classes: (a) added causal link "because rebaptizing a Catholic was the plainest public refusal of the settlement", HELD (no passage); (b) "Its one recorded internal exception", false limit and record talk: Answer to Petilian III.34.40 (npnf104 lines 18777-18779) tells of those baptized by a bishop of Thubursicubur, later condemned by Primianus, who "are certainly not washed again", a second case where the rule was not applied; (c) "the Maximianist clergy", universal: some of them, per npnf104 lines 15520-15522 (Answer to Petilian I.11.12, Felicianus and Praetextatus) and On Baptism I.1.2 (lines 10835-10838). Sentences were shortened for readability (grade 6.6, ease 66.1). "Imperial laws ... named the practice": cic/texts/theodosianus-16_mommsen-meyer1905.txt, line 88761, Book XVI title 6 heading "NE SANCTVM BAPTISMA ITERETVR", with its first law dated at line 88764; the heading structure is inside the source record's read scope. Locus added to the existing `codex-theodosianus-book-16` entry.

3. Field `senses.evidential`. OLD: "Documented. Augustine devotes seven books of On Baptism and three of the Answer to Petilian to it, and quotes Petilian arguing for it clause by clause -- a Donatist voice reasoning in its own favor, not merely a hostile summary. Doc_04 SS3.2 rates the bare practice Documented; the qualification is that the voice reaches this record from inside the hostile corpus that preserved it, and that what a rebaptism actually felt like to undergo is nowhere recorded (Doc_05 SS2)." NEW: "Petilian, bishop of Constantina, argues for it in his own words, and Augustine quotes him clause by clause in order to answer him. Augustine also wrote seven books On Baptism against us on this question. We do not tell you what it felt like to be washed into our church." Class: record talk barred in `senses.evidential`; "nowhere recorded" restated as the voice's own horizon. Passages: npnf104 line 15751 (Book II title, Augustine replies to all the statements of Petilian's letter); lines 10811-10822 (On Baptism I.1.1, written to refute what the Donatists urge on baptism); the seven books are the source record's own `work` line.

4. Field `senses.personal`. OLD: "This was the most lived thing in the communion." NEW: "This was lived in the communion, not only taught." Also "on one datable day" to "on one day" for readability (ease 61.2). Class: stretch (ranking).

## Checked and left as it is

- `prior_sense`: Cyprian's side used the word to deny it: cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 38183-38184 (Epistle 70/71): "those who come thence are not re-baptized among us, but are baptized"; lines 57260-57263 (Seventh Council of Carthage, Adelphius of Thasvalte): "in saying that we rebaptize, when the Church does not rebaptize heretics, but baptizes them." Rome's contrary practice: line 39174 and 39265 (Epistle to Pompeius, "our brother Stephen"). Fair.
- `senses.translational`: fair synthesis of the Petilian passages and On Baptism I.1.2.
- `false_friend`, `use_note`: fair.

## Held claims

- "because rebaptizing a Catholic was the plainest public refusal of the settlement the state was trying to impose". Searched npnf104 (Answer to Petilian, On Baptism I, Letter 185), npnf101 (Letters 43, 87), optatus_against-the-donatists.txt, theodosianus-16_mommsen-meyer1905.txt (16.5.52 at lines 87871-87895, which does not name rebaptism), boyd_ecclesiastical-edicts-theodosian-code_1905.txt (lines 7000-7030 give a different reason). None states this reason. It would need a law or a writer of the time who says it.

## Confidence

None.

## Removed body (verbatim)

```
Built from Doc_06 SS1 entry 002 (Tier 1, confirmed) and `Lexicon-Chunks/donlex002_rebaptism.md`. The one-directional Related-Terms link Doc_06 SS4 flagged (Rebaptism -> Church/Ecclesia, not yet reciprocated) is completed here as a mutual `associated-with` pair, since both records are now built; Doc_06 SS5 names that completion as the open deployment-layer item.
```

## Not settled

- Possible widening for the project lead: the texts of the laws under Codex Theodosianus XVI.6 (cic/texts/codex-theodosianus_latinlibrary.txt, lines 7283-7297: "rebaptizantium non patimur devios errores", "nullus rebaptizandi scelus adripiat"; Mommsen-Meyer from line 88761) and Boyd's account (boyd file, lines 7000-7027: "the edicts which forbid repetition of sacred baptism", "three edicts against the rebaptizers") lie outside the read scope of `don.source.codex-theodosianus-book-16` (16.5.52 and the heading structure only) and of `don.source.boyd-ecclesiastical-edicts-theodosian-code` (Title 5). I built no new sentence on them. The latinlibrary file has no source record in this world.
- Dates: `prior_sense` "after 312"; `use_note.years` 311-439. Left.
- The existing `cyprian-de-unitate` locus ("the third-century North African rebaptism position") was not re-read for this pass; the claims it backs also stand on the Cyprian Epistles and the Seventh Council lines above.

## Round 1 review fixes

Review: don_full_read_review_round1_part6_2026-12-20.md. Result: Pass; no finding names this record. No change.
- Matter 18 checked: `senses.evidential` says "Augustine quotes him clause by clause in order to answer him"; it
  claims no lack ("only" or "mostly") and agrees in substance with the set wording; left.
- Matter 8 checked: "some Maximianist clergy ... taken back without repeating either rite"; agrees.
