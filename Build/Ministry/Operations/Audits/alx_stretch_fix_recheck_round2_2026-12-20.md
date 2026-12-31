# Review, round 2 (targeted recheck): alx records after the round 1 fixes, 2026-12-20

Reviewer: independent Opus review, round 2 (targeted recheck)

VERDICT: REVISE. 1 blocking finding, 3 non-blocking findings. Of 10 round 1 findings and 10 faulty rulings rechecked, 18 are fixed and 2 are partly fixed (Finding 5, Finding 9).

Scope: branch `claude/records-stretch-fix-2`, diff `70f8654a..421dbfb5` on `records/alx/` (13 records changed), with the "Round 1 review fixes" section of each alx notes file in `records_stretch_fix_2026-12-20/`, and the fix-round note for alx.force.post-nicene-authority-shift. Repo read only. Every line number below is a line of the vendored file named, read in this review.

## Round 1 items rechecked

| Item | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking) | alx.quote.no-festal-letter-was-written; alx.force.post-nicene-authority-shift | yes | Festal Index VIII, IX, XII, XIII, XIV, XXIX-XXXIV, npnf204 64140-64162, 64189-64223, 64362-64420; every `<div4 type="Letter"` heading from 66117 to 68936; the three undated "Another Fragment" divisions at 68598, 68639, 68650 |
| Finding 2 (blocking) | alx.quote.no-festal-letter-was-written | yes | Index XXIX, npnf204 64362-64371; Letter XXIX heading and note, 68613-68618 |
| Finding 3 (blocking) | alx.dw.doubt | yes | Eusebius VII.24, npnf201 41343-41358 |
| Finding 4 (blocking) | alx.core.alexandria | yes | Festal Index heading, npnf204 64063-64066 |
| Finding 5 (blocking) | alx.term.eikon | partly | De Inc. 6 and 14, npnf204 16294-16330, 16708-16731; editor's introduction 15300-15316. False limit gone in all three fields; new wording misattributes the editor's summary (Finding 1 below) |
| Finding 6 | alx.gravity.soul-transformation | yes | Paed. I.2, anf02 18795-18798 |
| Finding 7 | alx.gravity.divine-pedagogy | yes | Strom. IV.11, anf02 38902-38906 |
| Finding 8 | alx.term.hamartia | yes | Contra Gentes 3-5, npnf204 12856-12968 |
| Finding 9 | alx.dw.doubt (and alx.dw.god) | partly | De Princ. Pref. 3, anf04 22446-22452. Fixed in alx.dw.doubt; alx.dw.god line 67 still reads "the how and the why" (Finding 3 below) |
| Finding 10 | alx.dw.doubt, alx.dw.church-failure, alx.gravity.soul-transformation, alx.quote.no-festal-letter-was-written, alx.term.anastasis | yes | spoken fields read whole |
| R2 (contradicted) | alx.core.alexandria | yes | Philocalia, origen_philocalia_lewis1911.txt 93, 97, 128, 138, 145 |
| R4 (contradicted, unsupported) | alx.dw.doubt | yes | Strom. I.29, anf02 31409 (division), 31437-31446; De Princ. Pref. 2 |
| R6 (stretch) | alx.dw.jesus | yes | De Inc. 44.1-2, npnf204 18248-18261 |
| R9 (stretch) | alx.gravity.soul-transformation | yes | Paed. I.6, anf02 19262 (division), 19288-19294, 19372-19381; Strom. VII.10, 51284 (division), 51348-51358 |
| R10 (stretch) | alx.gravity.soul-transformation | yes | Strom. V.11, anf02 42597 (division), 42700-42707 |
| R11 (stretch) | alx.gravity.teacher-bishop-tension | yes | Eusebius VI.26, VI.29.4, VI.35, npnf201 36324, 36328-36340, 36550-36560, 37065, 37074-37081 |
| R12 (stretch) | alx.quote.no-festal-letter-was-written | yes | Index XXIX, XXXIII; Socrates II.47, npnf202 9973-9988; Eusebius X.2, npnf201 49170-49186 |
| R15 (unsupported, stretch) | alx.term.anastasis | yes | De Inc. 4.5, 8.4, 20.2, 21.2, npnf204 16230-16238, 16436-16442, 17015-17021, 17064-17074 |
| R16 (unsupported, misattributed) | alx.term.hamartia | yes | Contra Gentes 5, npnf204 12948-12968; Paed. I.13, anf02 21133-21150 |
| R17 (stretch) | alx.term.nous | yes | Strom. II.19, anf02 33981 (division), 34089-34095; Strom. V.14, 43132 (division), 43254-43260 |
| R3 (fair) | alx.dw.church-failure | not changed, rightly | ruling found the sentences fair; optional fix only |

Front matter: no `confidence` key changed in the diff. alx.dw.jesus, alx.term.eikon and alx.term.nous moved from `status: reviewed` to `provisional`, and their bodies were cut with the cut text kept verbatim in the notes. alx.core.alexandria's body was cut the same way.

## Findings

### 1. BLOCKING. alx.term.eikon, `senses.personal` and the new `sources` locus (misattribution)
Record's words: personal: "When men turned away, Athanasius said, God's image was being effaced." New locus: "6.1 and 14.1-2 (God's image was being effaced; ... lines 16294-16297, 16718-16730)".
What the file says: lines 16294-16297 are the section's division title and the italic summary that opens it: "§6. *The human race then was wasting, God's image was being effaced, and His work ruined.*" These italic section summaries are the editor's, not Athanasius's; this project already rules so for the very next section ("The §7 summary at npnf204:16349-16356 is the EDITOR'S summary", CiC_alx_Term_Gloss_Audit_2026-10-03.md line 616). Athanasius's own text of 6.1, lines 16305-16308: "death having gained upon men, and corruption abiding upon them, the race of man was perishing; the rational man made in God's image was disappearing, and the handiwork of God was in process of dissolution." Athanasius's own word "effaced" is at 14.1, lines 16718-16719: "when the likeness painted on a panel has been effaced by stains from without".
Why it fails: the sentence puts the editor's summary in Athanasius's mouth ("Athanasius said"). The round 1 review cited line 16297 as Athanasius, and the fix followed it. The false limit of round 1 is gone, and the plain_meaning and use_note.means stand on 14.1. Only the 6.1 attribution and its locus are wrong.
Minimal fix: personal, first sentence: "When men turned away, Athanasius said, the man made in God's image was disappearing." Locus: "6.1 and 14.1-2 (the rational man made in God's image was disappearing; as a portrait effaced by stains is renewed on the same wood, the Son came to renew man made in his likeness; ... lines 16305-16308, 16718-16730)".
Note: the editor's introduction, lines 15310-15311, reads 14.1 the other way: "even in the worst of men the image of God is defaced, but not effaced (14. 1, &c.)". That is a modern editor's reading and is not voiced. The new wording, which keeps the wood and says the likeness is renewed on it, does not go past Athanasius's own words at 14.1.

### 2. NON-BLOCKING. alx.quote.no-festal-letter-was-written, self-consistency of the held claim
Record's words: `use_note.not_for`: "pagan persecution, when this happened under a Christian emperor"; `reading_card.reads_differently_today`: "This year the bishop hid in his own city, under a Christian emperor." The notes hold "The emperor doing this was a Christian" on the ground that "the only passage on Constantius's baptism (Socrates II.47) places it at his death, after 357."
What the files say: Socrates II.47, npnf202 lines 9983-9984: "he was therefore baptized by Euzoïus"; Index XXXIII, npnf204 lines 64406-64409: "the Orthodox ecclesiastics who had been persecuted in the time of Constantius".
Why it falls short: the record's two kept phrases and the notes' held claim pull opposite ways. The kept phrases are fair: a man who seeks baptism from a bishop is a Christian, whatever the date of the rite, and the Index ties the persecution to his reign. The round 1 fault was naming the emperor as the actor and the count "forty years", both now gone. Nothing in the record is wrong.
Minimal fix: no record change. In the notes, narrow the held claim to "The emperor doing this" (the actor) and "forty years", and drop the baptism-date reason.

### 3. NON-BLOCKING. alx.dw.god, `text` (round 1 Finding 9, not yet applied; outside this fix set)
Record's words, line 67: "left the how and the why for lovers of wisdom to search out."
What the file says: De Principiis Preface 3, anf04 lines 22448-22451: "keeping silence as to the manner or origin of their existence; clearly in order that the more zealous of their successors, who should be lovers of wisdom, might have a subject of exercise".
Why it falls short: alx.dw.doubt now says "the how and the where from"; alx.dw.god still says "the why". The fixer could not edit alx.dw.god and says so in the notes. The two records now differ on the same passage.
Minimal fix: alx.dw.god: "left the how and the where from for lovers of wisdom to search out."

### 4. NON-BLOCKING. alx.dw.doubt, `text` (new sentence)
Record's words: "Clement knew of people who doubt in their hearts whether these things are so."
What the file says: Strom. I.29, anf02 lines 31437-31440: "the power which spoke to Hermas by revelation said, 'The visions and revelations are for those who are of double mind, who doubt in their hearts if these things are or are not.'"
Why it falls short: the sentence is true to the passage. In the record, though, it follows sentences about Origen's searching, so "these things" has nothing to point to. A hearer may take it as Origen's open questions rather than the things of faith.
Minimal fix: "Clement knew of people who doubt in their hearts whether what they were taught is so."

## Changed sentences confirmed (no finding)

- alx.quote.no-festal-letter-was-written and alx.force.post-nicene-authority-shift, Festal Index loci "VIII-IX, XXX-XXXIII". Index: VIII line 64155, "On this account he wrote no Festal Letter."; IX line 64162, "was unable to write a Festal Letter"; XXX lines 64375-64379, "lay concealed in the city ... neither this year was the Pope able to send a Festal Letter"; XXXI lines 64386-64387, "Neither this year did the Pope write [any Letter]"; XXXII lines 64395-64396, "no [Letter] was written this year"; XXXIII line 64403, "He was unable to send [a Letter]". Edition: Letter VII "For 335" at 66117 is followed by Letter X "For 338" at 66484; the Letter XXIX fragment "(For 357.)" at 68613 is followed only by three undated "Another Fragment" divisions (68598 precedes it; 68639, 68650 follow), which the editor ties to 356 (68650-68660), and then Letter XXXIX "(For 367.)" at 68714. So the edition holds no letter for 336, 337 or 358-361. Dropping XII is sound: the edition's "(Probably for 340 A.D.)" letter to Serapion at 67470 is cited in the force record's own sources[2]. Dropping XIII and XIV is sound: Letters "(For 341.)" at 67566 and "(For 342.)" at 67800, and the editor's note at 64212-64213, "This and the similar notice at the end of xiv are incorrect." "In exile or in hiding": VIII exile (64151-64155), IX Treviri (64161-64162), XXX concealed (64375-64376), XXXII search (64392-64395); XXXI and XXXIII give no reason, but XXXIV (64416-64418) says he "returned to the Church, after his flight", so they fall inside the same flight. Line ranges 64140-64162 and 64372-64409 match the entries (VIII starts 64140, XXX starts 64372, XXXIII ends 64409). The force record's description ("often did not go out") and manifestations[2] still agree with this.
- alx.quote.no-festal-letter-was-written, modern_lens_note new sentences: "Yet words are also handed on from a twenty-ninth letter of our bishop, for this same year" (68613-68618, heading "From the twenty-ninth Letter"; the Index numbers 356-7 as XXIX); "This was in the time of the emperor Constantius" (64364, "Coss. Constantius Aug. IX"; 64406-64409); "Later tellers say he was baptized before he died" (Socrates II.47, 9983-9988, baptized, then apoplexy "terminated his life"); "The old persecutions by the tyrants had ended before this" (Eusebius X.2, npnf201 49176-49186, "All men, then, were freed from the oppression of the tyrants"). Socrates is a later witness kept for facts about people (its source record), and the sentence voices it as "later tellers".
- alx.dw.doubt: new Strom. I.29 locus and the sentence "He said teaching and proofs steady a wavering mind" (31444-31446, "demonstrations from the resources of erudition, strengthen, confirm, and establish ... in so far as men's minds are in a wavering state"); "once met a dispute with three days of open talk" and positions[2] (Eusebius VII.24, 41343-41358).
- alx.dw.jesus: "He came as Physician and Saviour into what had come to be, to cure it" (De Inc. 44.2, 18256-18259, body text, not the summary); new locus lines 18254-18261 correct.
- alx.gravity.soul-transformation: description order and the two Clement sentences; manifestation "purification by confession and contemplation by analysis (Stromateis V.11)"; three new loci. All lines and divisions match.
- alx.gravity.teacher-bishop-tension: "Twice a head of the school later became bishop: Heraclas, then Dionysius" and the new means; new locus lines match (36333-36339, 36553-36559, 37078-37080).
- alx.gravity.divine-pedagogy: new means and description referent.
- alx.term.anastasis: plain_meaning, quick_meaning, means, evidential, new locus. All cited lines are Athanasius's body text (16232-16237, 16438-16441, 17017-17020, 17066-17073), not the italic summaries.
- alx.term.hamartia: informational and evidential; Contra Gentes locus 12858-12969 starts after the italic summary ending at 12856; Paed. I.13 locus.
- alx.term.nous: plain_meaning, means, personal; new locus.
- alx.core.alexandria: formation_logic, thin_topics[1].note, cautions, new Philocalia locus. "the yearly Easter feast" stands on the Index heading (64063-64066). The fixer was right to leave out "which all shared".
- alx.dw.church-failure: tensions[0] and tensions[1].

## What was searched

- `git diff 70f8654a 421dbfb5 -- records/alx`; all 13 changed records read whole afterward. The alx notes' "Round 1 review fixes" sections, the note for alx.force.post-nicene-authority-shift, and `_not_settled_by_fixers.txt`.
- Festal Index entries VIII to XXXIV and every `<div4` heading in npnf204 lines 66000-68970, typed and untyped.
- Every new locus opened at its lines, and its division found by the nearest preceding `<div` line.
- "effac" in npnf204 lines 15100-18900 (hits at 15180 and 15311 in the editor's introduction, 16294/16297 in the §6 title and italic summary, 16708/16711 in the §14 title and summary, 16719 in Athanasius's text). Project precedent on the italic summaries: grep of `Build` and `records` for "editor's summar" and like words.
- "homil" in the Philocalia file.
- Grep of all alx records (source records left out) for the round 1 phrases that were to go: non-literate majority, without literacy, never erased, never destroy, doctor entering, most fully present, purification-illumination, never made one, stood apart through, soul reunited, soul rejoined, arrow, falling short of the mark, crisis of faith, praying community, forty years, not among the texts, the how and the why, at its deepest, effaced. None remains in a changed record. Outside this set and not counted as findings: alx.force.apostolic-tradition manifestations[1], "the whole-community channel that reaches the non-literate majority", repeats the claim held in round 1 Finding 4; alx.term.homoiosis `senses.evidential` quotes "being effaced" and "restored to the Grace of God's Image" from the §6 and §7 italic summaries as Athanasius (same kind as Finding 1 here). Both are for the next pass.

Not checked: readability scores; Greek or Syriac behind the English; the Rufinus Homilies on Numbers file (no alx source record).

## Disposition

Written by the build thread after the recheck, 2026-12-20. One blocking finding: `alx.term.eikon` quoted the editor's summary of De Incarnatione 6 as Athanasius. It now gives Athanasius's own words at 6.1 with the corrected lines. Finding 2 needs no record change, as the reviewer says. Finding 3 was applied to the already revised `alx.dw.god` ("the how and the where from"). Finding 4 was applied in other words: the reviewer's "whether what they were taught is so" says more than the passage, so the sentence was cut back to the words quoted. Because finding 1 changed an attribution, the change went to a round 3 recheck. The two faults the reviewer saw outside this set (`alx.force.apostolic-tradition`, `alx.term.homoiosis`) are listed in the world's Open Gaps entry.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
