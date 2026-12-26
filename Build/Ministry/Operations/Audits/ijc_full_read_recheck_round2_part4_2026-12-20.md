# ijc full-read fix pass: independent review, round 2 (targeted recheck), part 4

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-ijc`, HEAD `1c1f8d56`. Round 1 state `2b2fa4e6`, base `09aa8fc1`. Set: the 8 records in `ijc_J4.txt` (six gravities, two forces). The fix round changed three of them: `ijc.gravity.episcopal-independence`, `ijc.gravity.precision-seeking` and `ijc.gravity.sacramental-institutional-tension`. The other five are byte for byte as round 1 saw them.

VERDICT: PASS WITH NON-BLOCKING. 0 blocking findings, 1 non-blocking finding. Both round 1 blocking findings are fixed. No date was to be restored, and none is missing.

## Round 1 items

| Id | Record | Item | Fixed? | Checked against |
|---|---|---|---|---|
| F1 (blocking) | precision-seeking | 381 creed locus pointed at the editor's notes | yes | npnf214 line 13342 (heading "The Holy Creed Which the 150 Holy Fathers Set Forth"), lines 13393-13396 ("who with the Father and the Son together is worshipped and glorified") |
| F2 (blocking) | episcopal-independence | false limit "this ground belongs to one bishop's career" (description) and "we tell of it only in Ambrose's career" (use_note.means) | yes, in both fields, in other words | npnf203 lines 9663, 9678-9683, 9749 (Theodoret II.13, Liberius); npnf202 lines 43901-43925 (Sozomen VIII.20, John) |
| F3 (non-blocking) | chalcedon-failed-consensus | `divergence_note` contradicted by Session IV | not applied; `divergence_note` is left for the lead by rule | npnf214 lines 22504-22521 |
| F4 (non-blocking) | primacy-claiming | add "and his sermons" with a new entry | declined as an optional new claim; allowed by rule | notes file |
| F5 (non-blocking) | sacramental-institutional-tension | drop "Damasus holds both at once" | yes, as worded | npnf203 lines 16081-16092 (Theodoret V.10) |
| F6 (non-blocking) | chalcedon-failed-consensus | "reject" and "refusal" against "postponed" | put to the lead in round 1; not re-raised | npnf214 lines 22513-22516 |
| Ruling | episcopal-independence | the two "one career" sentences CONTRADICTED | yes (same as F2) | as F2 |
| Ruling | chalcedon-failed-consensus | `divergence_note` CONTRADICTED | left for the lead by rule | as F3 |
| Dates | all eight | none listed to restore | nothing missing; no year or span changed this round | `git diff 2b2fa4e6 1c1f8d56` on the eight files |

### F1 in detail

New locus: "the Creed of the 150 Fathers (the Spirit worshipped and glorified with the Father and the Son; cic/texts/npnf214_seven-ecumenical-councils.xml, lines 13393-13396)". Line 13393 opens the paragraph "And [we believe] in the Holy Ghost, the Lord and Giver-of-Life, who proceedeth from the Father, who with the Father and the Son together is worshipped and glorified, who spake by the prophets." That paragraph sits under the creed's own heading (line 13342), before "Note I." at line 13400. The gloss in the locus matches the lines. The entry stays within "the associated creed tradition" in the source record's `work` line. No second entry for this source was added.

### F2 in detail

New `description` words: "As we tell it, only one bishop keeps an emperor from the offering. Others stood against rulers too. Liberius refused the emperor Constantius, and John would not yield to the empress." New `use_note.means`: "...not his see's rank; we tell of an emperor kept from the offering only in Ambrose's career."

- "Liberius refused the emperor Constantius": Theodoret II.13, heading line 9663 "Conference between Liberius, Pope of Rome, and the Emperor Constantius"; lines 9678-9683 "it is not possible for us to condemn a man unheard and untried"; line 9749 "My standing alone does not make the truth a whit the weaker." True.
- "John would not yield to the empress": Sozomen VIII.20, npnf202 lines 43920-43921, "He did not yield, but added fuel to her indignation by still more openly declaiming against her in the church". True. The fixer's choice of "empress" over the reviewer's "ruler" is closer to the passage.
- "only one bishop keeps an emperor from the offering" and "No later bishop in our years brings an emperor to penance": both agree with the world shape ("What is his alone in our years is bringing an emperor to penance"). I searched Theodoret and Sozomen for an emperor kept from the table or the offering by another bishop (Valens included) and found none.
- New `sources`: one new entry for `ijc.source.theodoret-he`, locus "II.13 (Liberius before Constantius refuses to condemn a man unheard; ... lines 9663-9749)", license public-domain. II.13 is in the Historia, which is the record's scope. The existing Sozomen entry took "VIII.20 (John did not yield to the empress but spoke against her in the church; ... lines 43902-43925)" in its locus. Line 43901 is the chapter's div heading and 43902 its printed title, so the range holds the chapter. No duplicate entry. Neither entry is malformed.
- The record's relations to `ijc.story.eutropius-at-the-altar` and `ijc.quote.eutropius-right-of-refuge` no longer clash with a limit to Ambrose's career.

### F5 in detail

New words: "Damasus speaks of the honor of the church where the apostle sat. He also calls himself unworthy of that honor." Theodoret V.10, npnf203 lines 16089-16092: "For even though in the holy church in which the holy apostle sat ... we nevertheless confess ourselves to be unworthy of the honour". True. The `manifestations` line already says the same. Theodoret V.10 is inside "embedded Damasus documents" in the source record's `work` line.

## Findings

### 1. NON-BLOCKING. ijc.gravity.episcopal-independence, `description`, self-consistency after the fix

Words (unchanged sentence in a changed field): "Its short span limits how far it reaches." The same field now says "Others stood against rulers too. Liberius refused the emperor Constantius, and John would not yield to the empress."

Passages: Theodoret II.13 (npnf203 line 9663) puts Liberius before Constantius, years before 386. Sozomen VIII.20 (npnf202 lines 43916-43921) puts John against the empress after 390. The record now tells a ground that reaches past Ambrose's years, then calls its span short. What is short in span is its sharpest form, an emperor kept from the offering. Read whole, the field can leave a hearer unsure which is meant. Nothing in it is untrue on the narrower reading, so this is non-blocking. `use_note.years` (386 to 390) is the lead's field and is not part of this finding.

Fix: "Its sharpest form, an emperor kept from the offering, has a short span."

## Other checks

- Scope (the main fault of this pass): every `sources` locus in all eight records was tested against its source record's `work` line. Confessions is cited only at IX.7 (episcopal-independence), in scope. Ambrose epistles at Ep. XX-XXI, XL-XLI, LI, all listed. Leo letters at Ep. XXVIII and CIV-CVI, listed. Leo sermons at Sermon LXXXII, listed. Theodoret at II.13 and V.10, in the Historia. Sozomen at VII.4, VII.25, VIII.20, in the Historia. No entry cites Confessions Book 8, Eusebius, City of God, Ammianus, Chrysostom, Ep. LVII, Letter XVI or Percival's preface. No entry for `ijc.source.auxentius-letter-ulfila`. Nothing in scope was taken out.
- World shapes in all eight records: bishops against an emperor (now agrees); Julius (primacy-claiming and authority-contest give Julius's claim on the judgment, not the order reversed); the Tome (no "settled", no "the one Tome"; chalcedon-failed-consensus says the Egyptian bishops "put off signing Leo's letter"); Callinicum (episcopal-independence uses none of "small", "frontier", "worse", "usual remedy", "no recourse"); Damasus (no inscriptions, epigrams or secretary); our years (no "window", no word on what came after 452). "Confessional boundary" in orthodoxy-enforcement names belief, not our years.
- Archivist and gate words in spoken fields of all eight ("our record", "survive", "evidence", "we hold", "we kept", "modern", "scholar"): none. "Surviving", "Modern" and "Hanson" stand only in orthodoxy-enforcement's confidence block, and "scholarship" only in chalcedon-failed-consensus's `divergence_note`; both are unspoken and left for the lead.
- No telling is in this set. No quoted span of 8 or more words was added.

## Possible widening for the project lead

None. No new sentence or entry in this set rests on a passage outside its source record's scope.

## What was searched

- `git diff 2b2fa4e6 1c1f8d56` on the eight records (three changed), and each changed record read whole at HEAD; the other five read for sources, spoken fields and world shapes.
- The "Round 1 review fixes" section of all eight notes files in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/ijc/`.
- `grep -n "<id>"` over every round 1 review part for each of the eight ids. Only part 8 line 91 names one (`ijc.force.chalcedon-failed-consensus`, as a source id inside another record's entry); it asks no change to a record in this set.
- Passages opened: npnf214 lines 13340-13400 (the 381 creed); npnf203 lines 9660-9690 and 9740-9752 (Theodoret II.13), 16078-16092 (Theodoret V.10); npnf202 lines 43895-43928 (Sozomen VIII.20).
- Limit test: Theodoret for "offering", "holy table" and "communion" near "emperor", "Valens" or "Basil"; Sozomen and Socrates for "Valens" with "gift", "table" or "altar". No other bishop keeps an emperor from the offering.
- `work:` lines of the source records for theodoret-he, sozomen-he, canons-constantinople-381, ambrose-epistles, leo-letters, leo-sermons, augustine-confessions, athanasius-apologia-contra-arianos, socrates-he and hilary-de-synodis.
- A grep of the eight records for "epigra", "window", "boundary", "our record", "surviv", "evidence", "we hold", "we kept", "modern", "scholar", "usual remedy", "small town", "frontier", "silence", "only one", "one tome", "settled", "worse", "auxentius-letter", "IX.6", "Book 8" and "VIII.".

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 16 files it returned 16 pass, 6 of them with one non-blocking finding each (parts 1, 2, 4, 9, 11 and 12), and no blocking finding; every round 1 blocking finding was found fixed. The build thread opened each passage and applied four of the six as the reviewer worded them and one in part (commit c0e2556d): `ijc.dw.baptism-threshold` `tensions[0]` (the children pointing Ambrose out is cut); `ijc.dw.women-authority-cost` `tensions[0]` and its locus words ("women", not "a woman"); `ijc.gravity.episcopal-independence` `description` ("Its sharpest form, an emperor kept from the offering, has a short span."); `ijc.demo.ordinary-day` (the younger Theodosius in the East); and `ijc.core.imperial-juridical` `thinness` ("We wrote mostly"). Not applied: the optional change to `cautions` 1 of the same core record, a field this pass did not otherwise touch; and part 12's finding on the `guard` of `ijc.voice.craft`, because "office-holder" is this world's own term for its central limit and the reviewer left the choice to the project lead. Both are carried in this world's Open Gaps entry for this read. Each changed record's notes file has a section "Round 2 recheck". Notes that were not findings are carried there too. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
