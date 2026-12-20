Sentences read: 27 | supported+fair: 20 | stretch: 3 | unsupported: 0 | contradicted: 0 | false limit: 3 | rests on unvendored/editor: 0 | changed: 6 | held: 0

# ijc.dw.baptism-threshold

## Changes
1. `text`. OLD: "Eusebius, his own court panegyrist, is the only one who tells why he waited. He has Constantine say he had thought to be baptized in the river Jordan. We carry that as his claim, not as established fact, since it rests on one interested voice alone." NEW: "Eusebius, his own court panegyrist, tells why he waited. He has Constantine say he had thought to be baptized in the river Jordan. Theodoret gives the same reason later. We carry it as Constantine's own claim, not as established fact." Class: FALSE LIMIT. Theodoret, HE I.30 (NPNF numbering, chapter "Will of the blessed Emperor Constantine"; cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 8285-8290): "he received the holy rite of baptism, which he had intended to have deferred until he could be baptized in the river Jordan." Eusebius: Life of Constantine IV.62 (cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, line 67796, "I had thought to do this in the waters of the river Jordan").
2. `text`. OLD: "He rose from that washing an emperor now formally inside the Church's discipline, which is exactly where a bishop could later reach him." NEW: "He rose from that washing an emperor inside the Church's discipline. After Thessalonica, a bishop barred him from the church until he repented." Class: stretch (added causal link "exactly where"). Sozomen, HE VII.25 (cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 42160-42197): Ambrose says he "is not worthy, without repentance, to enter within these sacred precincts, or partake of the holy mysteries", and "forbade him to enter the church, and excommunicated him. Theodosius publicly confessed his sin in the church".
3. `text`. OLD: "Ambrose went from baptism to a bishop's chair in about a week, the exception that shows how much weight the rule carried." NEW: "Ambrose went from baptism to a bishop's chair in about a week. Even then, Paulinus says, he was said to pass through each church office first." Class: stretch (interpretive claim with no passage). Paulinus, Vita Ambrosii 9 (cic/texts/paulinus-milan_vita-ambrosii_kaniecka1928.txt, lines 3323-3328): "on being baptized he is said to have fulfilled all the ecclesiastical offices and on the eighth day was consecrated bishop".
4. `text`. OLD: "If you mean a felt inward rebirth, that is not what we pointed to. We marked the threshold. We did not write how it felt." NEW: "If you mean a felt inward rebirth, we pointed first to the washing itself. Yet Augustine tells how his own felt. Worry over his past life left him, and he wept at the hymns of the church." Class: FALSE LIMIT. Augustine, Confessions IX.6.14 (cic/texts/npnf101_augustine-confessions-letters.xml, lines 13717-13735): "and we were baptized, and solicitude about our past life left us ... How greatly did I weep in Thy hymns and canticles, deeply moved by the voices of Thy sweet-speaking Church!"
5. `tensions[0]`. OLD: "deferred baptism sat oddly beside infant practice growing elsewhere in the same church - the window shows the custom in motion, not settled". NEW: "Deferred baptism sat beside infant baptism in the same church. Augustine speaks of infants presented for baptism. So the custom was not one settled practice." Class: stretch (development story "growing elsewhere", "in motion"). Augustine, City of God XIII.4 (cic/texts/npnf102_augustine-city-of-god-christian-doctrine.xml, lines 23899-23901): "in company with the infants presented for baptism".
6. `tensions[1]`. OLD: "the record marks who crossed the threshold and when; what crossing felt like is mostly unrecorded". NEW: "We mostly tell who crossed the threshold and when. Augustine also tells how his own crossing felt." Class: FALSE LIMIT (in part) and record-talk. Confessions IX.6.14 as in 4.
7. `use_note.status` reviewed to provisional.
8. `sources`: extended the Sozomen locus with VII.25; added `ijc.source.theodoret-he` (I.30), `ijc.source.paulinus-vita-ambrosii` (Vita 9; license `referenced-only` copied from ijc.figure.ambrose), `ijc.source.augustine-confessions` (I.11.18, IX.6.14) and `ijc.source.augustine-city-of-god` (XIII.4); licenses `public-domain` copied from existing entries. All four source records are `kind: vendored`.

## Checked and left as it is
- Washing that forgave sins: Life of Constantine IV.61 (npnf201 lines 67751-67762, "purification from sins"). Admitted to the altar: Ambrose, De Mysteriis VIII.43 (cic/texts/npnf210_ambrose-select-works-letters.xml, line 33092, "hastens to the altar of Christ").
- Constantine baptized on his deathbed: Life of Constantine IV.61-64; Theodoret I.30.
- Theodosius baptized during an illness at Thessalonica: Sozomen VII.4 (npnf202 lines 40585-40587, "He fell ill while in this city, and after receiving instruction from Ascholius, the bishop, he was initiated").
- "Many of our men put it off": Confessions I.11.18 (npnf101 lines 4471-4479), "it is still dinned into our ears on all sides, 'Let him alone ... for he is not yet baptized'". "we did not always write why they waited" is true (some, like Augustine, do say why).
- `positions[0]` ("cannot be repeated ... often put off") and `[1]`: fair; I.11.18 supports "often".
- `use_note.means` and `not_for`: fair.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Leo's own Sermons IX-X preach a real proportional-giving discipline (see
ijc.dw.collections-discipline). The end-times question remains genuinely
thin: speculation about the end is not this record's genre, and no
comparable material was found for it.
```

## Not settled
- Dates: `text` "in 380, within two years of taking power and fifteen years before his death" (year and spans from the standard chronology; Sozomen VII.4 gives no year). `use_note.years` 337-380. Left as they are.
- Paulinus 48 (lines 5762-5768) tells of "baptized infants" at Easter; the Latin `infantes` may mean the newly baptized, so I did not use it.

## Round 1 review fixes

Review: `Build/Ministry/Operations/Audits/ijc_full_read_review_round1_part1_2026-12-20.md`.

- Finding 2 (blocking), applied as worded.
  - `text`, old: "If you mean a felt inward rebirth, we pointed first to the washing itself. Yet Augustine tells how his own felt. Worry over his past life left him, and he wept at the hymns of the church." New: "If you mean a felt inward rebirth, we pointed first to the washing itself. We tell less of how it felt."
  - `tensions[1]`, old: "We mostly tell who crossed the threshold and when. Augustine also tells how his own crossing felt." New: "We mostly tell who crossed the threshold and when. We tell less of how the crossing felt."
  - Removed `sources` entry: `ijc.source.augustine-confessions`, locus "Confessions I.11.18 (his own baptism deferred, and the cry on all sides that one not yet baptized may be let alone; npnf101 lines 4471-4479); IX.6.14 (baptized, worry over his past life left him and he wept at the church's hymns; npnf101 lines 13717-13735)", license public-domain.
  - Why: `records/ijc/source/ijc.source.augustine-confessions.md` line 17, "Confessions, Book 9 ch. 7 and Book 8 ONLY". The softened limit ("We tell less of how it felt") stays, since Confessions IX.6.14 contradicts the old "We did not write how it felt" (rule a).
- Finding 3 (blocking), applied in other words.
  - `tensions[0]`, old: "Deferred baptism sat beside infant baptism in the same church. Augustine speaks of infants presented for baptism. So the custom was not one settled practice." New: "Deferred baptism sat beside the baptism of children in the same church. Paulinus tells of baptized children coming from the font at Easter, who pointed Ambrose out to their parents. So the custom was not one settled practice."
  - Why other words: the reviewer's "pointing to their parents" reads as if the children pointed at their parents; the passage has them point Ambrose out to them. Passage: `cic/texts/paulinus-milan_vita-ambrosii_kaniecka1928.txt` lines 5759-5765 (Vita 48): "the same night in which we kept the vigil of Haster; and many baptized infants as they were coming from the font saw him, so that some said he was sitting on the throne in the sanctuary, while others pointed him out with their fingers to their parents". "Children", not "infants", per ruling R3.
  - Paulinus locus: added "Vita Ambrosii 48 (... lines 5759-5765)" to the existing entry (no new entry; license line untouched).
  - Removed `sources` entry: `ijc.source.augustine-city-of-god`, locus "City of God XIII.4 (the infants presented for baptism; npnf102 lines 23899-23901)", license public-domain. Why: `ijc.source.augustine-city-of-god.md` line 17 limits it to Book V.24-26 and XIX.17; its body: "NOT DRAWN ON HERE. The other twenty books".
- R3: applied (children, not infants).
- R2 (dates "in 380 ... fifteen years before his death", years 337-380): for the lead; left.
- `use_note.not_for[0]` now agrees with the text; unchanged.
- "Ambrose went from baptism to a bishop's chair in about a week" checked against the world shape: it counts from baptism, which matches Paulinus 9 (lines 3326-3327, "on being baptized ... on the eighth day was consecrated bishop"). Left.
- Dates restored: none listed.

### Possible widening for the project lead
- `cic/texts/npnf101_augustine-confessions-letters.xml` lines 4471-4479 (Confessions I.11.18): Augustine's own baptism deferred in boyhood.
- Same file, lines 13717-13735 (Confessions IX.6.14): Augustine baptized; "solicitude about our past life left us"; he wept at the hymns.
- `cic/texts/npnf102_augustine-city-of-god-christian-doctrine.xml` lines 23899-23901 (City of God XIII.4): infants presented for baptism.

## Round 2 recheck

- Round 2 recheck, part 1 finding 1 (non-blocking), applied by the build thread. Field `tensions[0]`: "Paulinus tells of baptized children coming from the font at Easter, who pointed Ambrose out to their parents." became "Paulinus tells of baptized children coming from the font at the Easter vigil." Paulinus 48 (lines 5759-5766) has Ambrose just dead, only some of the children pointing, and the parents unable to see him; the clause is cut and the locus narrowed.

## Round 3 recheck

- Round 3 finding 1 (blocking, a citation and not a spoken sentence), applied by the build thread. The Vita 48 locus read "lines 5759-5762"; chapter 48 opens at line 5761 and the cited words stand at lines 5763-5764. It now reads "lines 5761-5764". Checked against the file by the build thread. There is no fourth review round.
