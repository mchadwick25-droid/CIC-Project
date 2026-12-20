# ijc.figure.theodosius

Sentences read: 4 | supported+fair: 4 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 0 | held: 0

Read whole; no change made; body left as it is.

## Changes
None.

## Checked and left as it is
- `bridge_line` 1, "The emperor who made the Nicene faith the law of the empire." Fair: cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, Sozomen VII.4, lines 40606-40627: "Theodosius enacted a law at Thessalonica ... that the title of 'Catholic Church' should be exclusively confined to those who rendered equal homage to the Three Persons of the Trinity".
- `bridge_line` 2, "His soldiers killed a crowd at Thessalonica." Supported: Sozomen VII.25, lines 42162-42180 ("he commanded that a certain number of the citizens should be put to death. The city was filled with the blood of many unjustly shed"; the soldiers carry it out); Theodoret V.17 (cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, from line 16499).
- `bridge_line` 3, "Ambrose wrote that he dared not offer the sacrifice with him present." Supported: cic/texts/npnf210_ambrose-select-works-letters.xml, Ep. LI.13, line 44183: "I dare not offer the sacrifice if you intend to be present."
- `bridge_line` 4, "Two church historians, writing decades on, say the emperor did public penance." Supported: Sozomen VII.25, lines 42183-42186 ("Theodosius publicly confessed his sin in the church, and during the time set apart for penance, refrained from wearing his imperial ornaments"); Theodoret V.17 from line 16499.
- `dates.floruit` "baptized at Thessalonica during illness 380": Sozomen VII.4, lines 40584-40587 ("He fell ill while in this city, and after receiving instruction from Ascholius, the bishop, he was initiated").

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
No body text removed (record unchanged; body left in place).

## Not settled
- Dates: `bridge_line` 4 "writing decades on" rests on the standard dating of Sozomen and Theodoret, not on their own texts. `names`/`dates` years (347, 379-395, 380, 390) rest on the standard chronology and editors' notes. Left as they are.

## Round 1 review fixes
Review: ijc_full_read_review_round1_part7_2026-12-20.md.

- Finding 4 (non-blocking, concrete fix), applied in other words. Field `bridge_line`. Old: "Two church historians, writing decades on, say the emperor did public penance." New: "Later tellers say the emperor did public penance. Augustine tells it, and so does Ambrose's secretary Paulinus. So do two church historians." Why other words: the reviewer's single sentence scored FK 14.4 / FRE 24.1 (gate fails); the field now scores FK 7.0 / FRE 60.6. Applied, not held as an optional point, because the brief's binding consistency shape says the penance is told by Theodoret, Sozomen, Paulinus (24) and Augustine (City of God V.26); the old line left two of them out. Passages:
  - cic/texts/npnf102_augustine-city-of-god-christian-doctrine.xml, lines 11211-11217, City of God V.26: "being laid hold of by the discipline of the church, did penance"; the chapter speaks of Theodosius as having left "this world of time" (line 11220), so Augustine writes later. In scope (`work`: Book V.24-26).
  - cic/texts/paulinus-milan_vita-ambrosii_kaniecka1928.txt, lines 4358-4370, Life sec. 24: the bishop refused him the church "before he should do public penance", and "he did not scorn public penance" (Latin "publicam paenitentiam", lines 4303-4313). Paulinus writes after Ambrose's death (sec. 48-49 tell it, lines 5761-5783). "secretary": sec. 42, lines 5446-5447, "while he was dictating the 43rd Psalm and I was taking it down".
  - Two church historians: Sozomen VII.25 and Theodoret V.17, already cited.
- `sources` entries added (none existed for these sources in this record): `ijc.source.augustine-city-of-god`, locus "Book V.26 (...; npnf102 lines 11211-11217)", license public-domain (the value the three other ijc entries for that source carry); `ijc.source.paulinus-vita-ambrosii`, locus "Life of Ambrose, sec. 24 (...; lines 4358-4370, Latin at 4296-4315)", license referenced-only (the value every other ijc entry for that source carries). Both source records are `kind: vendored` and not on the world's forbidden list.
- The record was unchanged by the pass, so the body is now cut (below).

### Left for the lead
- `names`/`dates` (347-395, emperor 379-395, baptized 380, "Cunctos populos" 380, penance 390; "the empire's administration divided between his sons after him").
- Sozomen locus "the 380 law" (year in a locus; existing).

### Removed body (verbatim)
```
The establishment's Nicene consolidator and Strand C's imperial
counterpart. The penance episode is carried at two source layers,
never mixed: Ambrose's own contemporary letter (Ep. 51 - the demand,
with the affair's own words) versus Theodoret V.17 (the famous dramatic
scene, a generation later, told to edify) - the story record
(ijc.story.emperor-penance) holds the layers apart. The Thessalonica
law's text reaches this build through Sozomen's report, not the Code
itself (ijc.search.theodosian-code-english).
```
