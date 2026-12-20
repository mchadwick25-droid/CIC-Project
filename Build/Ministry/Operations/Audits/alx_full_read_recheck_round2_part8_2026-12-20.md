# alx full-read fix pass: independent review, round 2 (targeted recheck), part 8 (gravity records)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-alx`, HEAD `310dbeba`. Round 1 state `ef6f6dd8`. Base `6a47f10f`.
Set: the nine gravity records in `alx_A8.txt`. The fix round changed five of them (learning-community-tension, learning-formation, martyrdom-contemplative-tension, scripture-formative, speculative-doctrinal-tension). The other four (divine-pedagogy, logos-unity, soul-transformation, teacher-bishop-tension) have no diff between `ef6f6dd8` and `310dbeba`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 1 non-blocking)

## Round 1 items

| Id | Record | Item | Fixed? | Checked against |
|---|---|---|---|---|
| F1 (blocking) | learning-community-tension | manifestations[0] kept only the "few" half | yes (other words) | anf02 Paedagogus I.6 lines 19292-19293, 19417-19420, 19907-19909; Stromateis IV.15 lines 39236-39237; Stromateis I.1 lines 27294-27295 |
| F2 (blocking) | martyrdom-contemplative-tension | Dioscorus counted a martyr; Dionysius's letter given to "later tellers" | yes (other words) | npnf201 HE VI.41.1 line 37765; VI.41.7 lines 37877-37882; VI.41.15 lines 37976-37983; VI.41.19-20 lines 38034-38047; VI.5.1 lines 32954-32961; anf06 Epistle III lines 9956-10248 |
| F3 (non-blocking) | learning-formation | not_for[1] presupposed a decline | yes (as worded) | record line for not_for[1]; name left for the lead by rule |
| F4 (non-blocking) | learning-formation | "and" suggested a cause | yes (other words) | npnf201 HE VI.8.4 lines 33215-33217; HE VI.26 lines 36328-36331 |
| F5 (non-blocking) | speculative-doctrinal-tension | Rufinus's Latin voiced as "Origen himself" | yes (other words) | anf04 Prologue of Rufinus lines 22273-22330; De Principiis praef. 2 lines 22436-22438 |
| Ruling (faulty, non-blocking) | scripture-formative | line pointer "npnf204 ~line 68714" in manifestations[3] | yes | npnf204 lines 68714 (Letter XXXIX opens) to 68831 (next division at 68832) |
| Added in fix round | scripture-formative | false limit "for those who could read" in description and means | yes; one non-blocking locus gap (finding 1) | anf02 Paedagogus III.11 lines 26367-26371; npnf204 Life of Antony 1-3 lines 31214-31266, 72 line 32983 |
| Dates to restore | (none) | round 1 listed none | n/a | `git diff 6a47f10f 310dbeba` over the nine records: no year or span lost from a spoken field. "311 and 313" stands. "c. 399-400" left only with the build-note body, which the pass emptied. |

## Findings

### 1. NON-BLOCKING. alx.gravity.scripture-formative, sources (Life of Antony locus) under the new description sentence

Record, description: "Antony never learned letters, yet he heard the Gospel read in church and gave up all he had."
New locus: "1-2 (Antony could not endure to learn letters, was attentive to what was read, and hearing the Gospel read in church gave away his possessions; ... lines 31214-31248)".

The sentence is true, but the cited lines do not carry all of it.
- npnf204 line 31257 (section 2, just past the cited span): "money he gave it to the poor, reserving a little however for his sister's sake." So at section 2 he did not yet give up all.
- Line 31266 (section 3): on hearing the Gospel again in church, he "went out and gave those things also to the poor." Only here is it "all he had".
- "Never learned letters" rests best on section 72, line 32983: "although he had not learned letters". Section 1 (lines 31220-31222) says only that as a boy "he could not endure to learn letters".

Nothing in the text is against the sentence. The locus is just short. Minimal fix to the locus: "1-3, 72 (Antony could not endure to learn letters and was attentive to what was read; hearing the Gospel read in church he gave away his land and goods, and on a second hearing gave the rest to the poor; he had not learned letters; cic/texts/npnf204_athanasius-select-works-letters.xml, lines 31214-31266, 32983)".

## Checks that pass

### Finding 1 of round 1 (learning-community-tension)
New manifestations[0]: "Clement holds both sides. All the baptized are lit up and made perfect, equal before the Lord, and he faults those who boast that they are perfect and gnostics. Yet knowledge is not in all but given to few, and his writings are for the many."
- "lit up and made perfect": anf02 lines 19292-19293, "Being baptized, we are illuminated; illuminated, we become sons; being made sons, we are made perfect".
- "equal before the Lord": lines 19418-19420, "all who have abandoned the desires of the flesh are equal and spiritual before the Lord".
- "faults those who boast": lines 19907-19909, "how some dare call themselves perfect and gnostics, with ideas of themselves above the apostle, inflated and boastful".
- "knowledge is not in all but given to few": lines 39236-39237, "“But knowledge (*gnosis*) is not in all,” being communicated to few". The span "knowledge is not in all" matches.
- "his writings are for the many": lines 27294-27295, "yet written compositions are for the many".
This keeps the fixed shape for Clement on knowledge: no flat "knowledge for all" or "not an elite", and the equality is not denied. The fixer's wording is closer to that shape than my round 1 wording. The Paedagogus I.6 locus is one entry with three line spans, not a duplicate. Description and means still fit.

### Finding 2 of round 1 (martyrdom-contemplative-tension)
- "Our bishop Dionysius wrote of an old virgin who leaped into the fire rather than join the crowd's godless cries.": npnf201 lines 37877-37882, "threatened to burn her alive if she would not join with them in their impious cries ... she leaped eagerly into the fire and was consumed". The letter is Dionysius's own (line 37765, "The same writer, in an epistle to Fabius"). The fixer's choice to name no emperor is right: Apollonia falls in the mob stage before the decree.
- "a man so lame with gout that he could not stand, who was burned for the Lord": lines 37976-37983, "unable to stand or walk ... having confessed the Lord ... finally burned in a fierce fire".
- "a boy of fifteen who stood firm under torture and was let go": lines 38037-38047, "neither persuaded nor constrained ... he dismissed him ... is among us now". He is no longer counted among martyrs.
- "Later tellers remember a young woman, Potamiaena": lines 32954-32961 are Eusebius's own telling ("blooming in the perfection of her mind and her physical graces").
- Both changed loci check out: anf06 Epistle III opens at line 9956; Apollonia lines 10015-10024; Julianus lines 10176-10184; Dioscorus lines 10232-10245. The Eusebius locus now splits Eusebius's own words from the quoted letter, with spans that match.

### Findings 3 and 4 of round 1 (learning-formation)
- not_for[1] is now "describing how it stood in our last years beyond what our writings tell". It no longer assumes a decline. The name "c. 150-254" stays with the lead.
- Description: "Later tellers say that Demetrius, our bishop, turned against Origen. In time, Origen went to Caesarea and left the school to Heraclas." Two sentences, no "and" between cause and move. "left the school to Heraclas" matches HE VI.26, lines 36328-36331 ("leaving the charge of the catechetical school in that city to Heraclas"). The next sentence's "who then had charge of it" now repeats the point but does not conflict.

### Finding 5 of round 1 (speculative-doctrinal-tension)
"In his On First Principles, as a later teller put it into Latin, Origen took as truth only what differs in nothing from the teaching handed down from the apostles."
- De Principiis praef. 2, anf04 lines 22436-22438: "that alone is to be accepted as truth which differs in no respect from ecclesiastical and apostolical tradition".
- Rufinus's own Prologue, anf04 lines 22273-22330, says he follows one who "so smoothed and corrected them in his translation, that a Latin reader would meet with nothing which could appear discordant with our belief", "taking care not to reproduce those expressions ... inconsistent with and opposed to each other". The new locus states this fairly.
- "a later teller" names no modern editor and no year. The hedge fits the emic voice better than "as we have it in Latin".

### Line-pointer ruling (scripture-formative)
manifestations[3] is now "Festal Letter 39's canon list - which books the church receives". The pointer moved to the athanasius-festal-letters locus, lines 68714-68831. Line 68714 opens Letter XXXIX ("Of the particular books and their number, which are accepted by the Church"); the next letter starts at 68832.

### The new "who could read" rewrite (scripture-formative)
- "We can show this for those who could read" was a false limit. Two vendored passages from this world show Scripture or faith reaching a hearer who could not read:
  - anf02 lines 26365-26369 (Paedagogus III.11; the division id vi.iii.iii.xi is Book III, chapter XI): "It is said, I have not learned letters; but if thou hast not learned to read, thou canst not excuse thyself in the case of hearing ... and it is taught without letters". "faith is taught without letters" is exact in sense; the subject of "it is taught" is faith.
  - npnf204 Life of Antony 1-3 and 72 (see finding 1).
- "This reached more than those who could read" and "How far it shaped all of Egypt, we leave open" stay within the passages: one case and one teaching, with the wider claim held open. not_for[0], "asserting that it shaped the non-literate rural majority", still guards a majority claim and does not clash with the new words.
- New means: "Our teachers read Scripture deeply to build up each hearer, even one who could not read, and how far it went in Egypt we leave open." Antony heard the Gospel read in church, not a teacher's deep reading, so "even one who could not read" leans on Clement's teaching more than on Antony. That is fair synthesis; nothing in the texts is against it.
- The name "[PRIMARY - literate-attested ecology]" still carries the old limit. It is a name field and is left for the lead by rule.
- Both new sources entries have exactly `source_id`, `locus`, `license`, and both source records exist (`alx.source.clement-paidagogos.md`, `alx.source.athanasius-vita-antonii.md`).

### Front matter and form (all nine)
All `sources` entries in the nine records have exactly `source_id`, `locus`, `license`, with no duplicate pair (checked by script). use_note.status is provisional in all nine. No new "modern", modern scholar's name, or year after the window appears in a spoken field. No quote records or reading cards are in this set. The four records with no fix-round diff were not re-reviewed.

## What was searched

- `git diff ef6f6dd8 310dbeba` and `git diff 6a47f10f 310dbeba` for the nine records; the "Round 1 review fixes" section of each notes file in `records_full_read_2026-12-20/alx/`; the five changed records read whole.
- anf02: lines 19290-19294, 19415-19421, 19905-19912, 26360-26375, 27292-27296, 39232-39239.
- anf04: lines 22268-22332 (Prologue of Rufinus), 22434-22439.
- anf06: lines 9954-9960, 10013-10026, 10174-10186, 10230-10248.
- npnf201: lines 32952-32961, 37763-37768, 37876-37883, 37975-37984, 38033-38047.
- npnf204: lines 31210-31275, 32980-32985, 68710-68716, 68828-68834; grep for "learned letters".
- records/alx/source/ for the new source ids.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix (commit 59a98735), with one choice noted: in `alx.term.theosis` the reviewer offered two fixes and the second was taken (the `not_for` guard now reads "by nature or in their own right"). Parts 6 and 16 held one blocking finding each, so the round 2 fixes across all parts went to one round 3 recheck, the last the three-round cap allows: `alx_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
