# alx full-read fix pass: independent review, round 1, part 6 (term records)

Reviewer: independent Opus review, round 1

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 9 non-blocking; 0 dates to restore)

Repo `/home/claude/cic-project`, base `6a47f10fec1d786618199a196adf3dbeee11e809`, head `ef6f6dd8cc878442feb81f84768b61a11bc6c0a7`. Twelve changed records and one unchanged record. Every changed sentence was read against the lines the notes give. Every quoted span of three or more words was checked word for word.

## Changed records

| Record | Sentences changed (spoken and guard lines) | Result |
|---|---|---|
| alx.term.agape | 4 (informational, evidential, personal, not_for 2) | Sound; one non-blocking (finding 1) |
| alx.term.autexousia | 2 (evidential second clause, translational) | Clean |
| alx.term.didaskalos | 3 (informational, means, not_for 1) | Sound; one non-blocking (finding 6) |
| alx.term.gnosis | 5 (informational, evidential, translational, false_friend 2, not_for 1) | Sound; one non-blocking (finding 7) |
| alx.term.hamartia | 1 (personal) | Clean |
| alx.term.incarnation | 3 (plain_meaning, evidential, not_for 1) | Sound; one non-blocking (finding 2) |
| alx.term.kanon-pisteos | 1 (translational) | Clean |
| alx.term.katechesis | 2 (informational, evidential) | Sound; one non-blocking (finding 5) |
| alx.term.oikonomia | 1 (evidential) | Clean |
| alx.term.pistis | 3 (plain_meaning, quick_meaning, not_for 1) | Clean |
| alx.term.prayer | 3 (informational, evidential, not_for line removed) | Sound; one non-blocking (finding 3) |
| alx.term.son-of-god | 2 (evidential, translational) | Sound; two non-blocking (findings 4, 8) |

Front matter, all twelve: no confidence field changed; `use_note.status` is provisional; body is empty; `use_note.means` is one sentence; `not_for` has at most three lines. No record-talk word appears in a spoken field ("evidence" in alx.term.pistis translational is the participant's own question, "against the evidence", and was not changed). No quote record is in this set. No reading card is in this set.

## Findings

1. alx.term.agape, senses.informational. NON-BLOCKING.
   Record: "The one who loves is joined to God by free choice and by the habit that training builds."
   Source: Stromateis VI.9, cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 47058-47061: "now that he associates through love with the Beloved One, to whom he is allied by free choice, and by the habit which results from training, approaches closer to Him". In Clement the gnostic is allied by free choice; the habit from training is what brings him closer. The record joins both to "joined". The passage also speaks of the gnostic, not of anyone who loves.
   Fix: "The one who loves God is joined to him by free choice. By the habit that training builds, he draws closer still."

2. alx.term.incarnation, senses.evidential, Origen sentence. NON-BLOCKING.
   Record: "Origen says that those who bear fruit in the Spirit must be made to share in the Word."
   Source: Commentary on John I.9, cic/texts/anf09_gospel-of-peter-diatessaron-origen-commentaries.xml, lines 20745-20751: "But should we find those who are perfected in the spirit, and bear fruit in it, and are enamoured of the heavenly wisdom, these must be made to partake of that Word". The text has "spirit" in lower case, set against being Christians "somatically" (line 20747); the record's capital "Spirit" turns it into the Holy Spirit. The record also drops the setting: Origen is saying what teaching to give the carnal and what to give the mature (lines 20747-20750, "he knows nothing but Jesus Christ and Him crucified, so we must do"). Nothing here is false in substance, but the sentence reads as more than Origen says.
   Fix: "Origen says that those who are perfected in the spirit, and bear fruit in it, must be given a share in that Word. This is the Word who was made flesh and then rose again to what he was in the beginning, with God."

3. alx.term.prayer, senses.evidential, Origen sentence. NON-BLOCKING.
   Record: "Origen says the same of the common believer in Against Celsus VII.44."
   Source: cic/texts/anf04_tertullian4-minucius-felix-commodian-origen1-2.xml, lines 59455-59464: "a Christian, even of the common people, is assured that every place forms part of the universe, and that the whole universe is God's temple. In whatever part of the world he is, he prays". "The same" points back to Clement's "praying always ... His whole life is prayer". Origen speaks of place (any place is God's temple), not of a whole life of prayer. He matches Clement's "not in a specified place" (VII.7, anf02 lines 50703-50710), not "his whole life is prayer".
   Fix: "Origen says something close of the common believer in Against Celsus VII.44. Every place is God's temple. Wherever he is, the believer prays, and rises in thought above the visible world to God."

4. alx.term.son-of-god, senses.evidential. NON-BLOCKING.
   Record: "He also quotes Origen in support of the Council. Origen says the Son is the Image of the Father, and that there never was a time when he was not."
   Source: Defence of the Nicene Definition 27, cic/texts/npnf204_athanasius-select-works-letters.xml, lines 28647-28660: "For what he has written as if inquiring and by way of exercise, that let no one take as expressive of his own sentiments ... but what he definitely declares, that is the sentiment of the labour-loving man." The quoted span is accurate. But Athanasius quotes Origen with this caveat, and the record keeps the guard "projecting Nicaea's settlement onto Origen's earlier language about the Son". Without the caveat the voice may treat all of Origen's language on the Son as Nicene.
   Fix: add one sentence. "Athanasius adds that some of what Origen wrote was inquiry, not his own settled view."

5. alx.term.katechesis, plain_meaning, quick_meaning, use_note.means. NON-BLOCKING (consistency).
   Record: plain_meaning "step by step, over a long time"; quick_meaning "The long, staged teaching"; means "given over a long time".
   The fixer held "often years long" because no vendored text with a source record here gives a length (notes, Held claims). Against Celsus III.51 (anf04, lines 44838-44855) gives stages, testing and "then, and not before", but no length. My own search of the Clement, Origen, Athanasius and Eusebius files for "catechumen" found no length in an ancient text (the only hit, npnf201 line 39741, "to three years", is an editor's note). So "long" rests where "years long" rested, though it is vaguer. The record now tells two stories about time.
   Fix: either say "step by step, through stages and testing" in all three places, or put this to the project lead with the held claim.

6. alx.term.didaskalos, false_friend line 2. NON-BLOCKING.
   Record: "an appointed office, like a modern faculty position".
   The fixer softened means and not_for so the voice no longer denies appointment: Eusebius VI.3, npnf201 lines 32796-32798, "the catechetical school had been entrusted to him alone by Demetrius, who presided over the church". The false_friend line still names "an appointed office" as a misreading, and carries the word "modern". It no longer matches the record's own means ("not on appointment or title alone").
   Fix: "a teaching post held by appointment alone, like a faculty position today".

7. alx.term.gnosis, senses.translational. NON-BLOCKING.
   Record: "Not 'gnostic' in the textbook sense - this world used the word against the movement that now owns it in later ears."
   The fixer changed "modern" to "later" but left "now" and "textbook", so the emic voice still speaks from the present, and "now owns it in later ears" reads oddly. Nothing in it is false to the sources.
   Fix: "Not the gnostic of the rival schools. This world used the word against the movement that later hearers came to name by it."

8. alx.term.son-of-god, senses.informational (not changed in this pass). NON-BLOCKING.
   Record: "One early view - now called Arian - held the Son as God's first and greatest creation".
   "Now called" speaks from the present in an emic field. Athanasius himself uses the name in this world (Against the Arians II.19, npnf204 lines 46728-46733, "their heresy"; the Discourses' title). The claim is sound.
   Fix: "One early view, held by Arius and his party, made the Son God's first and greatest creation".

9. alx.term.paideia, senses.translational (unchanged record, second read). NON-BLOCKING.
   Record: "this world's first answer is a teacher's answer: to heal and to train, never to destroy."
   "Never to destroy" is supported: Philocalia XXVII.7, cic/texts/origen_philocalia_lewis1911.txt, line 436, "every threat and pain and punishment, things that come from God, are never inflicted to injure the sufferers, but always to do them good". "First answer" is a ranking no passage gives.
   Fix: "this world gave a teacher's answer: to heal and to train, never to destroy."

## Checked and found sound (changed sentences)

- agape evidential quote "to faith, knowledge; and to knowledge, love" matches anf02 line 51315. Personal matches IV.18, lines 39568-39569, "according as it is done by fear, or accomplished by love". "Love is not desire" matches VI.9, line 47087.
- autexousia: III.1 (Rufinus) lines 27846-27848 and 28990-28994 say what the new evidential says. The translational "the soul really can refuse" stands on the same lines.
- didaskalos informational and means: Eusebius VI.3, lines 32779-32786 and 32796-32798, as the notes say. Voiced as the community's practice, not in Eusebius's name.
- gnosis: I.1 line 27294, V.10 lines 42476 and 42483, V.1 lines 40948-40955, II.11 lines 33085-33092, IV.26 lines 40512-40513, VII.10 lines 51308-51315 all say what the new words say. The new false_friend fits I.1 lines 27526-27531 ("to the few to whom He knew that they belonged").
- hamartia: Against the Heathen 3-4, npnf204 lines 12866-12870 and 12902, "bodily pleasures", "pleasure was the very essence of good".
- incarnation: "For He was made man that we might be made God" matches npnf204 line 18743. Section 54, lines 18740-18742 ("by the Word becoming man, the universal Providence has been known") supports softening not_for 1 and dropping "above all".
- kanon-pisteos: preface 8, anf04 lines 22553-22555, "that the Scriptures were written by the Spirit of God", sits in the list that preface 4 (line 22457) opens as "points clearly delivered in the teaching of the apostles". The translational is accurate.
- katechesis evidential: "receiving admission" and "not yet obtained the mark of complete purification" match anf04 line 44846. "Being baptized, we are illuminated; illuminated, we become sons" matches anf02 line 19292. The removed claim that Paed. I.1 "disclaims a teaching office for the book" was rightly removed: lines 18691-18693 speak of the Instructor, the Word.
- oikonomia: Instructor I.1, anf02 lines 18726-18729; Against the Arians II.75, npnf204 lines 49984-50000; On First Principles II.6, anf04 lines 26103-26111. Each new sentence matches.
- pistis: Stromateis II.2, anf02 lines 32062-32064, "the assent of piety", supports adding "bare".
- prayer informational: VII.7, anf02 lines 50721-50722 and 50929-50934. The removed not_for line ("attributing this account to Origen, whom no text of ours cites for it") was a false limit; VII.44 contradicts it. Removal was right.
- son-of-god translational: Against the Arians II.70, npnf204 lines 49729-49731, "man had not been deified if joined to a creature, or unless the Son were very God".
- Held claims: katechesis "often years long", "prayer" and the "literary structure" judgment. I searched as noted in finding 5 and found no support with a source record in this world. No over-removal. oikonomia held only build talk. son-of-god removed "one of the questions Nicaea later settled"; De Decretis 27 cites Origen for the Council, and the creed names no Origen, so removal was right (finding 4 asks only for the caveat).

## Consistency

- agape and gnosis now tell the same sequence from VII.10 ("to faith, knowledge; and to knowledge, love"). pistis evidential ("faith as the foundation gnosis builds on") agrees. No two records in this set tell one matter two ways, apart from finding 5 inside katechesis and finding 6 inside didaskalos.
- oikonomia now voices the Word's "first exhorts, then trains, and finally teaches". katechesis dropped the claim that this threefold scheme is only literary. These do not conflict.

## Dates to restore

None. No `years` field, AD year or span changed in any of the twelve diffs.

## Rulings on the fixers' unsettled items

- All twelve, "dates, use_note.years rests on the standard chronology": policy; listed under "For the project lead".
- didaskalos, evidential above the readability ceiling: fair. Gregory, anf06 lines 3290-3300, "Nor was it only by words, but also by deeds"; Clement, Stromateis VII.12, anf02 lines 51961-51963. Only its reading grade needs work. A shorter form: "Gregory says his teacher gave him not opinions to memorize but a way of seeing. Clement says the mature believer teaches by the rightness of his life."
- didaskalos, false_friend "modern": see finding 6. The line is a label list; whether "modern" is barred there is for the project lead.
- gnosis, not_for "using the word without stating its distinction": a guard, not a spoken claim; no ruling needed.
- katechesis, Nicaea's canon 2 has no source record: policy; for the project lead.
- oikonomia, "the Stromateis locus IV, VI names books where I found no passage on the economy": not correct. Book VI has "a universal movement and translation through the economy of the Saviour" (anf02 line 46522) and "respecting the economy of Providence" (line 48283); Book IV has "the economy of expiations" (line 39072). The locus can stand. Adding II.6 (lines 32555-32560) would be fair.
- prayer, years range now that Origen is cited, and a source record for De Oratione: policy; for the project lead.
- son-of-god, On First Principles I.2 locus not rechecked: it does hold the Son as "image of the invisible God" (anf04 lines 22920-22926 and 23152-23216). The locus is sound.
- kanon-pisteos, Rufinus mediation: already marked in the locus; no ruling needed.

## Second read of unchanged records

Only one unchanged record was assigned, so I read it: alx.term.paideia, sentence by sentence.
- plain_meaning and means: fair. Philocalia I.16 line 81 (stumbling-blocks "embedded in the Law" so that we do not "learn nothing more Divine"); Instructor I.1, anf02 lines 18722-18729; Philocalia XXVII.9 line 439.
- informational: fair. Instructor I.7, anf02 line 20029, "the Instructor of humanity"; Stromateis IV.22, line 40056, "instructs the whole creation"; Gregory, anf06 line 3138, "made propositions to us, and listened to us in our replies". Gregory is not in this record's sources (the fixer said so).
- evidential and personal: supported. Philocalia XXVII.5 and 9, lines 434 and 439.
- translational: see finding 9.
- The body ("Modern hearing ...") is still in place because the record did not change; that is allowed.

## For the project lead

- Dates: every record in this set keeps its `use_note.years` from the standard chronology. The prayer record (180 to 215) now cites Origen's Against Celsus; the fixer asks whether to widen it.
- Possible new source records: Nicaea's canon 2 (npnf214 lines 2988-2993) for catechumens; Origen, On Prayer (cic/texts/origen_de-oratione-grc_koetschau1899.txt, Greek).
- Whether "modern" in a false_friend label line is a gate failure (didaskalos).
- Whether "long" in katechesis stands without a text that gives a length (finding 5).

## For the build thread: same fault elsewhere

No fixer note in this set names another record outside the set with the same fault.

## What was searched

- `git diff` base to head for all twelve changed records and for alx.term.paideia (no change).
- Every passage line range the notes and new loci give, in anf02 (Clement), anf04 (Origen, De Principiis and Contra Celsum), anf06 (Gregory), anf09 (Origen, Commentary on John), npnf201 (Eusebius), npnf204 (Athanasius), origen_philocalia_lewis1911.txt.
- "catechumen" across anf02, anf04, anf06, anf09, npnf201, npnf204 for any length or prayer before baptism.
- "economy" across the Stromateis range of anf02 (lines 31894-55160).
- "image of the invisible" in anf04 for De Principiis I.2.
- The bodies and spoken fields of all thirteen records for "source", "record", "surviv", "reach us", "evidence", "attest", "document", "preserv", "modern", "now called", and three-digit years.
- records/alx/source/ for which works have source records in this world.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 310dbeba), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Round 1 listed no dates to restore in any part; whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-63. Each record's notes file in `records_full_read_2026-12-20/alx/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in OG-63. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
