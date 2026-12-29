# alx full-read fix pass: independent review, round 1, part 4 (term records)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-alx`, HEAD `ef6f6dd8cc878442feb81f84768b61a11bc6c0a7`, base `6a47f10fec1d786618199a196adf3dbeee11e809`. Set: 12 changed term records; no unchanged records were assigned.

VERDICT: REVISE (1 blocking, 8 non-blocking, 0 dates to restore)

## Table

| Record | Sentences changed (fixer's count) | Result |
|---|---|---|
| alx.term.baptism | 6 | Pass with non-blocking (findings 2, 3, 4) |
| alx.term.christological-reading | 5 | Pass |
| alx.term.elpis | 2 | Pass |
| alx.term.episkopos | 7 | Pass with non-blocking (finding 5) |
| alx.term.logikos | 1 | REVISE (finding 1 blocking; finding 6 non-blocking) |
| alx.term.martys | 2 | Pass with non-blocking (finding 7) |
| alx.term.mysterion | 3 | Pass with non-blocking (finding 8) |
| alx.term.nous | 5 | Pass with non-blocking (finding 9) |
| alx.term.oikos | 3 | Pass |
| alx.term.salvation | 5 | Pass |
| alx.term.thanatos | 3 | Pass |
| alx.term.word-of-god | 1 | Pass |

Every changed passage the notes give was opened. The lines exist and say what the notes quote, unless a finding says otherwise. All quoted spans of 3+ words in changed sentences match. Front matter: no confidence mark changed in any of the 12 diffs; `use_note.status` is `provisional` in all 12 (nous was already provisional at base); every body is empty after the closing `---`; each `use_note.means` is one sentence; no `not_for` list is over four lines. No record-talk word appears in an emic spoken field ("record" in salvation `senses.personal` means a legal record, not evidence). No reading-card trims fall in this set.

## Findings

### 1. BLOCKING. alx.term.logikos, `senses.evidential`: a limit a vendored text contradicts
Record words: "Clement calls us the rational creatures of the Word, with no wider scheme of the world."
The first half is supported: Protrepticus I, cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 15274-15276: "we the rational creatures of the Word of God, on whose account we date from the beginning". The second half is a limit. Clement does set out a wider order of rational beings under the Word. Stromateis VII.2, same file, lines 49753-49755: "So the best thing on earth is the most pious man; and the best thing in heaven, the nearer in place and purer, is an angel"; line 49768: "To Him is placed in subjection all the host of angels and gods"; lines 49793-49794: "by means of the inferior angels. For by an ancient and divine order the angels are distributed among the nations." Stromateis VII.10, line 51362: the gnostic's ascent "through the holy septenniad [of heavenly abodes] to the Lord's own mansion". This is not Origen's account of descent and restoration, but "no wider scheme of the world" is untrue as worded. The old words ("independent of any speculative cosmology") carried the same fault; the rewrite made it a flat limit.
Fix: "Clement calls us the rational creatures of the Word. Origen's De Principiis builds a wider view on this."

### 2. NON-BLOCKING (over-removal). alx.term.baptism, `senses.translational`
Removed words: "It was a real change in the body and the soul together." The fixer classed it a stretch because "a change 'in the body' is not in the passages", and searched anf02, anf09, anf04, the Lommatzsch Romans file and npnf204. The fixer did not search the Eclogae, which has a source record in this world (alx.source.excerpts-of-theodotus, vendored in cic/texts/anf08_twelve-patriarchs-clementina-apocrypha-edessa-syriac.xml). Eclogae VII-VIII, that file, lines 3927 and 3934-3935: "Now, regeneration is by water and spirit ... Thus it is not the body only, but the soul, that we cleanse"; lines 3945-3947: "And the earthly water cleanses the body; but the heavenly water ... is an emblem of the Holy Spirit, who is the purifier of what is invisible". So a cleansing of body and soul together is supported. The new sentence (Paedagogus I.6, anf02 lines 19390-19393, "that our characters are not the same as before our washing") is true and may stay. The source record says the work's author is uncertain, so it must not be voiced as Clement.
Fix (add after the new sentence): "A writing kept with Clement's works says that in baptism we cleanse not the body only, but the soul." Add the Eclogae VII-VIII locus to `sources`.

### 3. NON-BLOCKING. alx.term.baptism, `senses.informational`, first sentence
Record words: "The name given to baptism is illumination." Paedagogus I.6, anf02 lines 19296-19297: "This work is variously called grace, and illumination, and perfection, and washing". "The name" reads as the only name. The record's own evidential lists the others.
Fix: "One name given to baptism is illumination."

### 4. NON-BLOCKING. alx.term.baptism, `senses.informational`, second sentence
Record words: "Clement repeats the Shepherd's word that the seal was given by going down into the water and coming up again, alive." Stromateis II.9, anf02 lines 32904-32911: the passage is about apostles who after death "preached to those that had fallen asleep before", and "those, who had fallen asleep before, descended dead, but ascended alive". The words are accurate; told alone they read as a plain account of the rite.
Fix (optional): "Clement repeats the Shepherd's word that the seal was given in the water. Those who went down into it came up alive."

### 5. NON-BLOCKING (consistency). alx.term.episkopos, `senses.informational`
Record words: "He also saw to who served as presbyter, and to gifts for the poor, such as the corn given for widows." The passages are fourth-century: Apologia contra Arianos 11, npnf204 lines 22506-22510 ("when Alexander admitted the Presbyters that had been ordained by Meletius"); 18, lines 22753-22757 ("Athanasius getting nothing therefrom, but the trouble of assisting them"). Both are sound. But the sentence is told of "the bishop" in general, while the record's own `not_for` forbids "projecting Athanasius's fourth-century episcopal role back onto Clement's time".
Fix: "In Athanasius's day the bishop also saw to who served as presbyter, and to gifts for the poor, such as the corn given for widows."

### 6. NON-BLOCKING. alx.term.logikos, `senses.evidential`, last sentence
Record words: "Later tellers, such as Rufinus, who put his book into Latin, say others spoiled his books in many places." Supported: anf04 lines 22326-22327. But the same prologue says Rufinus himself changed the text, lines 22318-22324: "smoothed and corrected them in his translation ... taking care not to reproduce those expressions occurring in the works of Origen which are inconsistent with and opposed to each other". The record's question is whether the wider view was Origen's own; Rufinus's own changes bear on it as much as others' spoiling.
Fix (add): "Rufinus also says he left out words of Origen's that he judged out of line with the rest."

### 7. NON-BLOCKING (consistency). alx.term.martys, `senses.informational`, third sentence
Record words: "Later tellers speak of a day when the church kept the memory of Peter, its bishop who died a martyr." Supported: Socrates I.15, npnf202 lines 4006-4007, "on the day in which the memory of the martyr and bishop Peter was celebrated". But the record's `use_note.years` is 180-215, and Peter's memory is kept in the time of Alexander and Athanasius's boyhood. The sentence is true, but it sits outside the record's own span.
Fix: keep the sentence and widen `use_note.years`, or drop it and keep Leonides alone. A call for the project lead or the build thread.

### 8. NON-BLOCKING (unchanged sentence in a changed record). alx.term.mysterion, `senses.personal`
Record words: "The most formed person was not the one who had explained everything. It was the one most aware of how much of God still lay beyond what they had received." This ranks ("most formed", "most aware"). De Principiis IV.1.26, anf04 lines 34253-34259, says only that however far one advances, one "sees again others which have still to be sought out". The fixer checked it and left it.
Fix: "A person further along had not explained everything. They saw more clearly how much of God still lay beyond what they had received."

### 9. NON-BLOCKING (internal consistency). alx.term.nous, `use_note.means`
Record words: "the mind's eye that sees God directly". The fixer removed "directly ... rather than reasoning" from `plain_meaning` and `quick_meaning` as a stretch, but left "directly" in `means`. Contra Gentes 2.3, npnf204 lines 12840-12841, has the mind "seeing the Word, it sees in Him also the Father": seeing through the Word, not a bare "directly".
Fix: "Nous meant the soul's highest power, the mind's eye that can see God; Clement put God's image in the mind, not the body."
Also in `senses.evidential`, "That wider view is bolder and more disputed" is a comparison no passage in the notes makes. A milder form: "That wider view is bolder, and he offers it as inquiry." (De Principiis I.6.1, anf04 lines 24234-24236.)

## Dates to restore

None. No diff in this set removes or changes an AD year or span. `use_note.years` is unchanged in all 12. "fourth-century" in episkopos `not_for` was kept.

## Rulings on the fixers' unsettled items

- baptism: `use_note.years` stays 180-215 though Origen is now cited. Not a spoken sentence. Sent to the project lead (below).
- elpis: `senses.evidential` ("Clement treats hope alongside faith as one of the sustaining orientations of the whole formation journey; Athanasius grounds hope not in a feeling but in an already-accomplished resurrection"): fair (Stromateis II.6, anf02 lines 32508-32511, "Hope, too, is based on faith"; De Incarnatione 10.5, npnf204 lines 16535-16537, "by the hope of resurrection which He has given us"). `use_note.means`: fair on the same passages. Readability only.
- episkopos: `senses.evidential`: fair (Festal Letter 2.8, npnf204 lines 65106-65113; Stromateis VI.13 "grades here in the Church"). Readability only. "fourth-century" in `not_for`: stays under the dates rule.
- logikos: `divergence_note` "later systematization": not a spoken field; sent to the project lead. `senses.informational`: fair (De Principiis I.3.6 and I.5-6 as the notes give). Readability only.
- mysterion: `senses.informational` and `senses.evidential`: fair (De Principiis IV.1.11 and IV.1.26; Stromateis I.1, VI.15). Readability only.
- oikos: `senses.evidential`: fair (Paedagogus III.8 summary, anf02 lines 25474-25476). Readability only.
- word-of-god: `senses.evidential`: fair (Comm. John I.24-25 as the notes give; Protrepticus VI). Readability only.
- christological-reading, martys, nous, salvation, thanatos: no unsettled items.

## Second read of unchanged records

No unchanged records were assigned to this part (the list file is empty), so no second read was done.

## For the project lead

- baptism and martys: the record now voices Origen (baptism) and Peter's memory (martys) beyond `use_note.years` 180-215. Widen the span or not?
- logikos `divergence_note` still says "later systematization" in an etic field.
- Several records rest on Origen in Rufinus's Latin (baptism: Comm. Romans V; nous: De Principiis II.8.3) and voice it as "Origen says". The Romans source record's own note says these are "Origen as Rufinus gave him". Is "Origen says" acceptable, or should the voice say "Origen, in the Latin we have"?
- The Eclogae (alx.source.excerpts-of-theodotus) are of uncertain authorship. How should the voice name them, if at all (see finding 2)?

## For the build thread: same fault elsewhere

- The "no wider scheme" limit on Clement (finding 1) may recur in other Origen-cluster records (alx.term.nous, alx.term.apokatastasis, alx.term.fall-descent, alx.contested.origen-positions). A search of records/alx for "with no wider" and "speculative cosmology" found only alx.term.logikos.
- The fixers' notes in this set name no other record outside the set with the same fault.

## What was searched

- For each record: the diff base to HEAD, the record whole in the working tree, and its notes file in Build/Ministry/Operations/Audits/records_full_read_2026-12-20/alx/.
- Every passage the notes cite for a changed sentence, opened by line: anf02 (Paedagogus I.1, I.6, III.11, III.12; Protrepticus I; Stromateis II.7, II.9, IV.4, IV.10, VI.15, VII.10; Quis Dives 7); anf04 (De Principiis Prologue of Rufinus, Preface 1, I.6.1, II.8.3, IV.1.19; Contra Celsum II.74); anf09 (Comm. John V preface fragment, VI.17); the Lommatzsch Romans file (book V on Rom. 6:3); npnf204 (Contra Gentes 2-3; De Incarnatione 3-4, 7-9, 10.5, 20; Apologia contra Arianos 11, 18; Festal Letter 2.8); npnf201 (Eusebius VI.1); npnf202 (Socrates I.15).
- For finding 1: anf02 Stromateis VII.2 and VII.10.
- For finding 2: the Eclogae div of anf08 (lines 3788 onward) for "bapti" and "water"; anf02 for "breath" near water or baptism (no hit bearing on the held breath detail).
- For the oikos held claim: anf02 for "freedm"; the one hit (line 11044) is not about a household. Held claim stands.
- records/alx for "honored yearly", "annual festival", "bishop Peter", "budgets", "not a manager", "inner circle", "not a verdict", "non-forensic", "with no wider", "speculative cosmology", "head of the house", "enslaved", to check consistency. world_core/alx.core.alexandria.md says the writings are thin on non-readers and the enslaved; this does not conflict with the oikos rewrite.
- Spoken fields of all 12 records for record-talk words, "modern" and "scholar".

Could not check: nothing in the set was out of reach. Readability scores the fixers quote were not recomputed.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 310dbeba), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Round 1 listed no dates to restore in any part; whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-63. Each record's notes file in `records_full_read_2026-12-20/alx/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in OG-63. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
