# Review, round 1: alx sibling records in the stretch fix pass of 2026-12-20

Reviewer: independent Opus review, round 1

VERDICT: REVISE. 5 blocking findings, 5 non-blocking findings. Of 11 rulings on the fixers' unsettled spoken-sentence items, 10 find at least one sentence faulty (2 contradicted, R2 and R4; the rest stretch or unsupported) and 1 finds the sentence fair (R3). 6 items are policy questions for the project lead.

Scope: branch `claude/records-stretch-fix-2`, HEAD `a6d875b8`, diff base `64292916`. Repo read only. Every line number below is a line of the vendored file named, read in this review.

## Record table

| Record | Sentences changed | Checked against | Result |
|---|---|---|---|
| alx.dw.church-failure | 2 (text) | Socrates I.8, npnf202 2960-2964; Apologia c. Ar. 87, npnf204 26114-26128; revised alx.dw.councils, alx.dw.empire | PASS (ruling R3: fair) |
| alx.dw.doubt | 9 (text 7, positions 1, means 1) | Strom. V.1, anf02 40930-40933, 40996-41010, 41138-41141; Strom. I.29, anf02 31438-31446; De Princ. Pref. 2-3 and I.6.1, anf04 22437-22453, 24234-24236; Eusebius VII.24; revised alx.dw.god, alx.dw.councils | REVISE (Finding 3, Finding 9; ruling R4) |
| alx.dw.was-jesus-god | 3 (positions 2, means 1) | De Decretis 19, 25, 27, npnf204 27874-27900, 28363-28367, 28701-28717; revised alx.dw.councils | PASS |
| alx.figure.athanasius | 1 (floruit) | Festal Index VIII, XI, XXVIII-XXIX, XXXV, XXXVII, npnf204 64140-64187, 64351-64370, 64421-64452; revised alx.dw.empire | PASS |
| alx.force.arian-controversy | 2 (manifestations[2]) | Ad Afros 2, npnf204 60551-60569; Socrates I.8; Apologia c. Ar. 87; revised alx.force.post-nicene-authority-shift | PASS |
| alx.gravity.divine-pedagogy | 7 (description 5, manifestation 1, means 1) | Paed. I.1, anf02 18726-18729; Philocalia I.16, line 81; Strom. IV.11, anf02 38895-38909; revised alx.dw.god | PASS WITH NON-BLOCKING (Finding 7) |
| alx.gravity.soul-transformation | 3 (description 2, means 1) | Paed. I.2, anf02 18795-18798; Paed. I.6, anf02 19288-19299, 19372-19380; Strom. V.11, anf02 42705-42706; Strom. VII.10, anf02 51355-51357; revised alx.term.psyche | REVISE (Finding 6; rulings R9, R10) |
| alx.gravity.teacher-bishop-tension | 6 (description 4, means 1, not_for 1) | Eusebius V.10.1, npnf201 28536-28539; VI.3.8, 32796-32798; VI.26, 36333-36339; VI.29.4, 36553-36559; VI.35, 37068-37080; revised alx.dw.councils | REVISE (ruling R11) |
| alx.quote.no-festal-letter-was-written | 3 (modern_lens_note) | Festal Index heading, VIII-XIV, XXIX-XXXVII, npnf204 64063-64223, 64355-64452; Letters XIII, XIV, XXIX, npnf204 67566-67580, 67800-67809, 68613-68640; Socrates II.47, npnf202 9983 | REVISE (Findings 1, 2; ruling R12) |
| alx.source.athanasius-festal-letters | 0 spoken (body cut) | front matter unchanged; body empty | PASS |
| alx.term.anastasis | 5 (senses.translational) | De Incarnatione 4-6, 13-14, 20-21, npnf204 16200-16300, 16725-16734, 17008-17070; revised alx.term.psyche | REVISE (ruling R15) |
| alx.term.hamartia | 13 (plain_meaning 3, quick_meaning 2, translational 5, means 1, false_friend 1, not_for 1) | De Inc. 5, 7, 9, 20, npnf204 16250-16259, 16370-16382, 16462-16470, 17008-17020; Paed. I.2, anf02 18738-18748, 18784-18790; Paed. I.13, anf02 21135-21150; Contra Gentes 3-5, npnf204 12858-12969; revised alx.dw.original-sin | REVISE (Finding 8; ruling R16) |
| alx.term.homoousios | 5 (informational 2, translational 3) | De Decretis 25, npnf204 28363-28367; Socrates IV.20, npnf202 13320-13321; revised alx.dw.councils | PASS |
| alx.core.alexandria (unchanged) | 0 | formation_logic, thin_topics, cautions; Philocalia, lines 93, 97, 128, 138, 145; Paed. I.2 | REVISE (Finding 4; ruling R2) |
| alx.dw.jesus (unchanged) | 0 | De Inc. 44, npnf204 18250-18262; revised alx.dw.god, alx.dw.original-sin | REVISE (ruling R6) |
| alx.figure.dionysius (unchanged) | 0 | Eusebius VI.29.4, VI.35, VII.24, npnf201 36553-36559, 37068-37080, 41287-41381 | PASS |
| alx.term.eikon (unchanged) | 0 | De Inc. 6.1, npnf204 16294-16297; 14.1, 16715-16722 | REVISE (Finding 5) |
| alx.term.nous (unchanged) | 0 | Strom. II.19, V.14 (per fixer's lines, re-read: anf02 43256-43259, 34091-34094) | REVISE (ruling R17) |

Front matter, all 13 changed records: no confidence mark was raised (the diff touches no `confidence` key). Every changed record with a `use_note` now reads `status: provisional`. Every changed record's body is empty. Every `use_note.means` is one sentence. No `not_for` has more than four lines. The three changed records without a `use_note` (alx.figure.athanasius, alx.force.arian-controversy, alx.source.athanasius-festal-letters) have no status to set.

## Findings

### 1. BLOCKING. alx.quote.no-festal-letter-was-written, `sources` (new locus)
Record's words: "Festal Index, heading and VIII-IX, XII-XIV, XXIX-XXXIII (... years with no letter while the bishop was exiled, in flight or hiding ...)".
What the file says: the vendored corpus holds the letters for two of those years and a fragment for a third.
- npnf204 line 67567-67569: "Letter XIII.—(For 341.) Coss. Marcellinus, Probinus" (Index XIII is 340-341). Line 67580: "behold, I write to you even from Rome."
- npnf204 lines 67800-67804: "Letter XIV.—(For 342.)" (Index XIV is 341-2).
- npnf204 lines 68613-68615: "(For 357.) From the twenty-ninth Letter, of which the beginning is, 'Sufficient for this present time is that which we have already written.'" (Index XXIX is 356-7.)
Why it fails: the locus cites XIII, XIV and XXIX as years with no letter. Vendored letters exist for XIII and XIV, and a fragment headed as the twenty-ninth letter exists for XXIX. The citation is wrong for those years. The same locus, "Festal Index VIII-IX, XII-XIV, XXIX-XXXIII", stands in the revised alx.force.post-nicene-authority-shift (line 48); that record is outside this set but carries the same error.
Minimal fix: cite "Festal Index VIII-IX, XII, XXX-XXXIII" for years with no letter. Keep XXIX as the entry the quote itself gives.

### 2. BLOCKING. alx.quote.no-festal-letter-was-written, `modern_lens_note` (changed field)
Record's words: "Read the last sentence as an administrative fact, because that is what it is. ... This year it did not, because the bishop had fled ..."
What the file says: npnf204 lines 68613-68615 give a fragment "From the twenty-ninth Letter" for 357. The Index entry itself, line 64370, carries a pointer "But see Letter 29, note 1."
Why it fails: the field tells the voice to treat the Index's "no Festal Letter was written" as settled fact for 356-7, while a vendored witness quotes a twenty-ninth letter for that year. The voice may say what the Index says. It may not vouch for it as fact.
Minimal fix: "Read the last sentence as the Index gives it. The Index says that this year no letter went out, because the bishop had fled and the search for him put many in danger. Another old writer quotes a letter for this year, so the Index may be wrong here."

### 3. BLOCKING. alx.dw.doubt, `use_note.means` (changed) and `positions[2]`
Record's words: means: "This witness says our teachers tied faith to search, kept to what the apostles plainly taught, and met disputes with open talk." positions[2]: "doubt was met communally - teachers, argument, patience - not policed".
What the files say: Eusebius VII.24 (npnf201 41287-41381) tells one case: Dionysius at Arsinoe, "sitting with them from morning till evening for three successive days." The revised alx.dw.councils tells another case in the same years: Demetrius "wrote against him to the bishops throughout the world," and it guards against this exact move with not_for "a claim that Dionysius's patient way was the only or usual way we decided".
Why it fails: the new means and the kept position turn one case into the usual way ("met disputes with open talk"; "not policed"). That is a universality the revised councils record forbids. The record is also inconsistent with itself: the fixer changed "room for doubt" to "room for questions" on the ground that Clement does not allow doubt, yet "Our doubters stood inside a praying community" (text) and "doubt was met communally" (positions[2]) remain.
Minimal fix: means: "This witness says our teachers tied faith to search, kept to what the apostles plainly taught, and once, at Arsinoe, settled a dispute by three days of open talk." positions[2]: "At Arsinoe a dispute was met with teachers, argument and patience." For the "doubt" wording, see ruling R4.

### 4. BLOCKING. alx.core.alexandria, `formation_logic` and `thin_topics[1].note`
Record's words: formation_logic: "the whole-community channel (baptism, Eucharist, the Paschal calendar - reaching the non-literate majority without literacy)". thin_topics[1].note: "the non-literate majority is reached by the whole-community channel (baptism, Eucharist, the Paschal calendar) but never heard from directly."
What the fixers did elsewhere: in alx.source.athanasius-festal-letters they cut "Annual whole-community formation documents - the channel that reached the non-literate majority without literacy" and held it: "would need a passage showing the letters read aloud to, or reaching, those who could not read. Not searched for in this pass." The Paschal calendar is the Festal Letters' own work (Index heading, npnf204 64063-64069).
Why it fails: the claim cut and held from the source record still stands, nearly word for word, in an unchanged sibling in this set, and in a voiced note. No passage was shown for a "non-literate majority" or for how that channel reached it. Step 6 of the brief asks that no held claim remain in a sibling.
Minimal fix: formation_logic: replace the parenthesis with "(baptism, the Eucharist and the yearly feast, which all shared)". thin_topics[1].note: "All the texts we have are by educated people who could read Greek. Those who could not read are never heard from directly."

### 5. BLOCKING. alx.term.eikon, `plain_meaning`, `senses.personal`, `use_note.means` (unchanged record; false limit)
Record's words: plain_meaning: "Sin can damage it, but never destroy it." personal: "The image was wounded and darkened when a soul turned away, but it was never erased." means: "damaged by sin but never destroyed."
What the file says: Athanasius, De Incarnatione 6.1, npnf204 line 16297: "God's image was being effaced, and His work ruined." De Incarnatione 14.1, lines 16718-16722: "For as, when the likeness painted on a panel has been effaced by stains from without, he whose likeness it is must needs come once more to enable the portrait to be renewed on the same wood ... the outline is renewed upon it". (The record cites De Incarnatione 3-5.)
Why it fails: "never erased" is a limit the record's own Athanasian source denies in so many words: the likeness was effaced, and what remained was the wood on which it was painted anew. This was outside the fixers' named scope, but it is a false limit in a record in this set, the worst class.
Minimal fix: plain_meaning: "The mark in every person that makes it possible to know God. Given at creation. Athanasius said sin effaced it like a stained portrait, and the Word came to paint it anew on the same wood." personal: "The image was darkened when a soul turned away. But the person was not thrown away. The Word came to renew the image in the same person." means: "Eikon meant the image of God given to every person at creation to know the Logos, effaced by sin and renewed by the Word."

### 6. NON-BLOCKING. alx.gravity.soul-transformation, `description` (changed)
Record's words: "Formation is a real turning toward a share in the divine life. Clement said the Word who made us cares for the whole nature of his creature, and heals both body and soul. It is active work, done step by step."
What the file says: Paed. I.2, anf02 lines 18795-18798: "the Word of the Father, who made man, cares for the whole nature of His creature; the all-sufficient Physician of humanity, the Saviour, heals both body and soul." The Clement sentence is supported.
Why it falls short: the inserted sentence sits between "Formation is a real turning" and "It is active work", so "It" now reads as the Word's healing. Nothing is false, but the order blurs the subject.
Minimal fix: move the Clement sentence after "It is active work, done step by step."

### 7. NON-BLOCKING. alx.gravity.divine-pedagogy, `use_note.means` and `description` (changed)
Record's words: means: "Our teachers said God teaches by his Word, by hard places in Scripture and by trials he told of, which ties our practices into one act." description: "... He foretold it, and so trained us to endure. This makes our practices one act of God, not two."
What the file says: Strom. IV.11, anf02 lines 38902-38906: "it was not that He wished us to be persecuted, but He intimated beforehand what we shall suffer by the prediction of what would take place, training us to endurance".
Why it falls short: in Clement the training is by the foretelling, not by the trials. "teaches ... by trials he told of" leans back toward the reading the fixer removed from manifestations[2]. In the description, "This" now points to the persecution sentence.
Minimal fix: means: "Our teachers said God teaches by his Word, by hard places in Scripture, and by foretelling trials so we could endure them." description: "This way of speaking of God makes our practices one act of God, not two."

### 8. NON-BLOCKING. alx.term.hamartia, `plain_meaning`, `quick_meaning`, `use_note.means` (changed)
Record's words: "The soul turned away from God, toward lesser goods."
What the files say: the passages the fixer cites (De Inc. 5.1, npnf204 16252-16255) speak of "men, having rejected things eternal, ... turned to the things of corruption". The soul and the lesser goods are in Contra Gentes 4-5, npnf204 lines 12859-12861: "men, making light of better things, ... began to seek in preference things nearer to themselves"; line 12953: "the rejection of better things"; lines 12961-12966: "so the soul too, turning from the way toward God ... has swerved from the goal of truth". alx.source.athanasius-contra-gentes now exists.
Why it falls short: the kept words are supported, but not by any locus the record cites.
Minimal fix: add a source entry for alx.source.athanasius-contra-gentes, Contra Gentes 3-5, npnf204 lines 12858-12969.

### 9. NON-BLOCKING. alx.dw.doubt, `text` and `positions[1]` (changed)
Record's words: "They left the how and the why for lovers of wisdom to search out."
What the file says: De Princ. Preface 3, anf04 lines 22449-22452: "keeping silence as to the manner or origin of their existence; clearly in order that the more zealous of their successors, who should be lovers of wisdom, might have a subject of exercise".
Why it falls short: "origin" is "where from", not "why". The same words stand in the revised alx.dw.god, so the two agree; both are slightly off.
Minimal fix (both records): "They left the how and the where from for lovers of wisdom to search out."

### 10. NON-BLOCKING. Record-talk words left in spoken fields of changed records (all pre-existing)
- alx.dw.doubt `tensions[1]`: "the sources are the teachers'". Fix: "the writings are the teachers'".
- alx.dw.church-failure `tensions[0]`: "the record does both"; `tensions[1]`: "meets a record of a church". Fix: "our writings do both"; "meets the story of a church".
- alx.gravity.soul-transformation `manifestations[1]`: "not English evidence". Fix: drop the parenthesis's last clause from the spoken item and keep it in a source locus.
- alx.quote.no-festal-letter-was-written `modern_lens_note` (changed field): "answered from inside the record" (see R12); `reading_card.reads_differently_today`: "as plain record"; `use_note.means`: "The Festal Index for 356-7 records that". Fix: "from inside our own writings"; "as a plain note"; "says that".
- alx.term.anastasis `senses.evidential`: see R15.

## Rulings on the fixers' unsettled items

R1. alx.core.alexandria, formation_logic readability (FK 19.8). Not a truth question. Listed for the lead.

R2. alx.core.alexandria, `cautions`: "His sermons to the congregation are not among the texts we can draw on." CONTRADICTED (false limit). The Philocalia has an alx source record (alx.source.origen-philocalia), and its vendored text (cic/texts/origen_philocalia_lewis1911.txt) gives passages from Origen's sermons: line 93, "From the 39th Homily on Jeremiah."; line 97, "From the 5th Homily on Leviticus, near the beginning."; line 128, "from the 4th Homily ... on the Acts"; line 145, "From the 20th Homily on Joshua, the son of Nun." Searched: "homil" in the Philocalia file; the Rufinus Numbers file the fixer named has no source record. Minimal fix: "Of his sermons to the congregation we have only a few passages, gathered later in the Philocalia."

R3. alx.dw.church-failure, "Later tellers say the emperor sent him into exile. Later he sent our own bishop Athanasius into exile, after rival bishops accused him." FAIR. Both sentences stand: Socrates I.8, npnf202 lines 2962-2964, "an edict of the emperor sent Arius himself into exile"; Apologia c. Ar. 87, npnf204 lines 26124-26126, "instead of granting me a hearing, he sent me away into Gaul." The second "he" can be heard as still inside "later tellers say", which undersells Athanasius's own witness. Optional fix: "Later the emperor sent our own bishop Athanasius away to Gaul, after rival bishops accused him. Athanasius tells this himself."

R4. alx.dw.doubt, three sentences and one not_for line.
- "What we did not have is a language for a private crisis of faith." and not_for "a private crisis of faith as a category, which this world lacked". CONTRADICTED (false limit). Clement, Strom. I.29, anf02 lines 31438-31446: "The visions and revelations are for those who are of double mind, who doubt in their hearts if these things are or are not" (Clement quoting with approval), and "demonstrations from the resources of erudition, strengthen, confirm, and establish demonstrative reasonings, in so far as men's minds are in a wavering state like young people's." Also Paed. II.7, anf02 line 22613: "while faith within them is still wavering". The teachers had words for the one who doubts in his heart, and an answer. Searched: "doubt", "waver", "double-minded", "unbelie" in anf02 lines 15090-54500 (Protrepticus, Paedagogus, Stromata). Minimal fix: text "Clement knew of people who doubt in their hearts whether these things are so. He said teaching and proofs steady a wavering mind." not_for: "reading a modern private crisis of faith into our teachers' words".
- "They questioned inside the rule of faith": FAIR. De Princ. Preface 2, anf04 lines 22437-22438: "that alone is to be accepted as truth which differs in no respect from ecclesiastical and apostolical tradition."
- "and they were expected to bring the question to a teacher rather than carry it alone": UNSUPPORTED. No passage found that sets this expectation; the nearest is Strom. I.29 above (teaching steadies the wavering). Minimal fix: drop the clause, or use the Strom. I.29 sentence above.
- "Our doubters stood inside a praying community.": UNSUPPORTED as stated; no passage read speaks of doubters at prayer. Minimal fix: drop it.

R5. alx.dw.doubt, F1-P tag. Policy. Listed for the lead.

R6. alx.dw.jesus, "His death is the doctor entering the sickness." STRETCH. The one physician passage in De Incarnatione (44.2, npnf204 lines 18256-18260) ties the image to the Word's coming in a body: "it was naturally consequent that the Physician and Saviour should appear in what had come to be, in order also to cure the things that were. For this cause, then, He has become man". Searched: "Physician" in npnf204 lines 15145-18899 (one hit, line 18258). Minimal fix: "He came as Physician and Saviour into what he had made, to cure it." Add De Incarnatione 44 to sources.

R7. alx.figure.athanasius, Festal Index under alx.source.athanasius-festal-letters. Policy. Listed for the lead.

R8. alx.force.arian-controversy, manifestations[1] and the analytic frame. Policy. Listed for the lead.

R9. alx.gravity.soul-transformation, `description`: "The steps are catechesis, purification, illumination, knowledge, and wisdom." STRETCH (staged scheme), in part contradicted. No vendored passage sets out these five steps. Clement puts illumination at baptism, not after purification: Paed. I.6, anf02 line 19292: "Being baptized, we are illuminated; illuminated, we become sons; being made sons, we are made perfect"; lines 19375-19380: "in illumination what we receive is knowledge ... Knowledge, then, is the illumination we receive". His own list of steps is different: Strom. VII.10 ("Steps to Perfection"), lines 51355-51357: "the first saving change is that from heathenism to faith ... and the second, that from faith to knowledge. And the latter terminating in love". Searched: "illuminat", "purification" in anf02 lines 18645-54500. Minimal fix: "Clement named steps: from unbelief to faith, from faith to knowledge, and knowledge ending in love. In baptism, he said, we are lit up, and that light is knowledge."

R10. alx.gravity.soul-transformation, manifestation "the purification-illumination-union progression in the school tradition (Stromateis)". STRETCH. Strom. V.11, anf02 lines 42705-42706, gives two modes, not a three-stage path: "We shall understand the mode of purification by confession, and that of contemplation by analysis". No "union" stage was found in the same search. Minimal fix: "purification by confession, then contemplation (Stromateis V.11)".

R11. alx.gravity.teacher-bishop-tension, "The two stood apart through all our years" (description) and "never made one" (description, means). STRETCH. The offices were distinct, but the passages show the bishop giving the school its head and two heads of the school becoming bishop: Eusebius VI.3.8, npnf201 lines 32796-32797, "the catechetical school had been entrusted to him alone by Demetrius"; VI.26, lines 36333-36339, Origen left "the charge of the catechetical school in that city to Heraclas", and when Demetrius died "Heraclas succeeded him"; VI.29.4, lines 36553-36559, "Heraclas, ... having received the episcopal office after Demetrius, was succeeded in the charge of the catechetical school by Dionysius"; VI.35, lines 37078-37080, Dionysius "received the episcopate". Minimal fix: description: "Two real kinds of authority. The school and the bishop's chair were distinct offices. Yet the bishop gave the school its head, and twice the head of the school later became bishop: Heraclas, then Dionysius." means: "The teacher known for learning and the bishop who holds the office handed down are two real kinds of authority, distinct, though one man could hold each in turn."

R12. alx.quote.no-festal-letter-was-written, `modern_lens_note`: "The emperor doing this was a Christian, forty years after the persecutions ended. That is the empire question answered from inside the record". STRETCH plus record-talk. The Index entry names Georgius, not the emperor, as the actor (npnf204 lines 64366-64367). The Index ties these years to Constantius: XXXIII, lines 64406-64409, "the Orthodox ecclesiastics who had been persecuted in the time of Constantius". That he was a Christian rests on a later teller: Socrates II.47, npnf202 line 9983, "he was therefore baptized by Euzoïus". "Forty years" was not found in any alx passage; 356 is some forty-three years after 313. "the record" is record-talk. Minimal fix: "This was in the time of the emperor Constantius, whom later tellers say was baptized. It was some forty years after the old persecutions ended. So the empire question is answered from inside our own writings: what changed was not that the church stopped being persecuted, but who was doing it and over what."

R13. alx.quote.no-festal-letter-was-written, Festal Index under the source record. Policy. Listed for the lead.

R14. alx.source.athanasius-festal-letters, relocation of the cut build facts. Policy. Listed for the lead.

R15. alx.term.anastasis, four kept phrases.
- plain_meaning "The soul reunited with God." and quick_meaning "the soul rejoined to God": UNSUPPORTED. No passage in the cited loci (De Inc. 8-10, 20-32) says this. Searched "soul" in npnf204 lines 16100-18899: the nearest is De Inc. 14.2, line 16730, "speaking of the soul born and created anew in the likeness of God's image", which is about the Word's renewal, not the resurrection. Minimal fix: plain_meaning "Death undone. Christ rose with a body that could not decay, and we shall rise again. The body is changed, not left behind." quick_meaning "Death undone: we shall rise, and what decays will put on what cannot decay."
- use_note.means "the reversal of death in both soul and body": STRETCH for the soul half, same reason. Minimal fix: "Anastasis meant death undone, begun when the Word took a body and rose, in Athanasius's account."
- senses.evidential "the Logos's reversal of the soul's drift toward non-being": STRETCH in one word. De Inc. 4 speaks of men, not the soul: npnf204 lines 16235-16236, "since they derive their being from God who IS, be everlastingly bereft even of being". The field is also build commentary in a spoken field (file names, line numbers, "sourced", "this very record's own false_friend"); it fails the voice rule. Minimal fix: "Athanasius reads the resurrection as the Word turning us back from corruption and from falling away into nothing, with the body sharing fully. This account is his."

R16. alx.term.hamartia, `senses.informational` and `senses.evidential`.
- informational "The soul is like an arrow made to fly toward God; sin is the arrow turned toward lesser goods.": UNSUPPORTED image. Searched "arrow", "mark", "aim" in anf02 lines 18645-54500: the only arrows are God's in quoted Scripture (line 20290). The nearby image is Athanasius's charioteer: Contra Gentes 5, npnf204 lines 12953-12966, a driver who "has passed wide of the goal;—so the soul too, turning from the way toward God ... has swerved from the goal of truth". Minimal fix: "Athanasius likened the soul to a charioteer who drives past the goal. Sin is the soul turning from the way to God, choosing things nearer to itself over better things."
- evidential "Genesis 3 and Romans 3:23 read sin as falling short of the mark; Clement's Paedagogus treats it as the soul's turning from wisdom toward lesser goods": STRETCH and misattributed. Romans 3:23 speaks of falling short of the glory of God, not of a mark. Clement's Paedagogus defines sin by reason: Paed. I.13, anf02 lines 21135-21148, "Everything that is contrary to right reason is sin ... whatever is done through error of reason is transgression, and is rightly called (ἁμάρτημα) sin. Since, then, the first man sinned and disobeyed God". Minimal fix: "Clement said whatever goes against right reason, the Word, is sin. Athanasius said the soul sins by rejecting better things and turning from the way to God."
- "Lesser goods" in the changed fields: FAIR on Contra Gentes 4-5 (Finding 8).

R17. alx.term.nous, "most fully present" (plain_meaning, use_note.means) and "Formation, at its deepest" (senses.personal). STRETCH (grading words). Clement places the image in the mind and not the body; he does not grade degrees: Strom. V.14, anf02 lines 43256-43259, "the image of the image is the human mind"; Strom. II.19, lines 34091-34094, "not meant of the body ... but in mind and reason". Minimal fix: plain_meaning and means: "where the image of God is, in the mind and not in the body, as Clement said." personal: "Formation turned the nous back toward the God it was made to see."

Items the fixers marked "None": alx.dw.was-jesus-god, alx.figure.dionysius, alx.gravity.divine-pedagogy, alx.term.eikon, alx.term.homoousios. For eikon, see Finding 5.

Unchanged siblings, completeness check (step 6): alx.dw.jesus, alx.figure.dionysius and alx.term.nous state no claim the fifteen revised records removed, corrected or held (grep below). alx.core.alexandria's "whole person" line is fair on Paed. I.2 (anf02 18795-18798), as the fixers say; its "non-literate majority" line is Finding 4. alx.term.eikon repeats no revised claim; its false limit is Finding 5.

## For the project lead

1. alx.core.alexandria: formation_logic fails the readability gate at the base (FK 19.8, FRE 11.8). Not a truth question.
2. alx.dw.doubt (and alx.dw.god): should the F1-P tag stay on alx.dw.god or live only on alx.dw.doubt?
3. alx.figure.athanasius, alx.quote.no-festal-letter-was-written, alx.dw.empire: is the Festal Index (a later compiler's yearly headnotes, kept in Syriac) acceptable under alx.source.athanasius-festal-letters, or should it get its own source record? Note for that decision: the Index and the letters disagree for at least Index XIII, XIV and possibly XXIX (Finding 1). That argues for a source record of its own, voiced as the Index.
4. alx.force.arian-controversy (and alx.force.post-nicene-authority-shift): where should a force record's analytic frame live, such as manifestations[1] "the Incarnation-grounded configuration of transformation forced into dominance" and the matrix notes?
5. alx.source.athanasius-festal-letters: the cut body's build facts (rights check, front matter at line 908, Letter 39 at line 68714, the F2/F3/F4 serving map, the Syriac-mediation note) need a home. The Syriac-mediation note matters for any fine wording claim and is now nowhere in the record.
6. alx.force.post-nicene-authority-shift (outside this set): its sources locus "Festal Index VIII-IX, XII-XIV, XXIX-XXXIII" carries the error in Finding 1.

## What was searched

- Diffs: `git diff 64292916 a6d875b8 -- records/alx/...` for all 13 changed records; all 18 records read whole in the working tree.
- Notes read: all 18 fixer notes in `records_stretch_fix_2026-12-20/`, `_not_settled_by_fixers.txt` (alx lines), and the notes for the six alx records revised on 2026-12-19 (alx.dw.councils, alx.dw.empire, alx.dw.god, alx.dw.original-sin, alx.force.post-nicene-authority-shift, alx.term.psyche); their current spoken fields read.
- Every passage cited for a changed sentence was opened at its lines and its division heading checked: Paed. I.1 (div vi.iii.i.i at 18661), I.2 (vi.iii.i.ii at 18733), Strom. V.1 (vi.iv.v.i at 40885), Strom. IV.11 (heading "Chapter XI" at about 38895), De Princ. I.6.1 (vi.v.ii.vi at 24221), De Decretis 25 (xiv.ii.vi at 28355), Contra Gentes 5 (vi.ii.i.v at 12937).
- Limit and absence tests: "doubt|waver|double-minded|despair of|unbelie" in anf02 15090-54500; "illuminat" and "purification" in anf02 18645-54500; "arrow|mark|aim" in anf02 18645-54500; "contrary to right reason" in anf02; "soul" and "Physician" in npnf204 De Incarnatione (15145-18899); "effaced|obliterated" in npnf204; "homil" in the Philocalia file; "Euzo" and "baptized by" in npnf202; Festal Letter division headings in npnf204 (`<div4 type="Letter"`) against the Index's no-letter years.
- Sibling completeness: grep of all 18 records for whole person, demonstrated or proven wisdom, tilt, every year, annual, five times, exiled, persuasion, doubt, devotion, always, guilt, wound, outweigh, fence, worship, enforcer, instrument, gratitude, three centuries, migrat, non-literate, everything else, open ground, hunger, inherited, courtroom, stage, resolv.
- Record-talk: grep of spoken fields of the 13 changed records for source(s) not followed by "of", record(s), surviv, reach us, evidence, attested, documented, preserved.
- Front matter: diff of `confidence` keys (none changed); status, body length, not_for counts per changed record.

Not checked: readability scores of the rewritten sentences (no gate was run); the Rufinus Homilies on Numbers file (no source record, so not usable by the voice); Greek or Syriac originals behind the English translations.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 421dbfb5); each record's notes file in `records_stretch_fix_2026-12-20/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items under "For the project lead" were left as they are and are carried in the world's Open Gaps entry. The fix round went to a round 2 recheck. The review's finding 1 also reached a record outside its set, the already revised `alx.force.post-nicene-authority-shift`, whose Festal Index loci named years for which the edition holds a letter; its loci were corrected in the same fix round.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
