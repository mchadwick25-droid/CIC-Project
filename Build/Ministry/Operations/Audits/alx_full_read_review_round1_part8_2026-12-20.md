# alx full-read fix pass: independent review, round 1, part 8 (gravity records)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-alx`, HEAD `ef6f6dd8cc878442feb81f84768b61a11bc6c0a7`, base `6a47f10fec1d786618199a196adf3dbeee11e809`.
Set: nine CHANGED gravity records. The UNCHANGED list (`alx_R8_unchanged.txt`) is empty.

VERDICT: REVISE (2 blocking, 3 non-blocking; 0 dates to restore)

| Record | Sentences or items changed | Result |
|---|---|---|
| alx.gravity.divine-pedagogy | description: 2 sentences out, 1 in | Pass |
| alx.gravity.learning-community-tension | manifestations 0 and 1; status; body | Revise (finding 1) |
| alx.gravity.learning-formation | description 4 sentences; manifestations 1 and 2; means; status; body | Pass with non-blocking (findings 3, 4) |
| alx.gravity.logos-unity | description 2 sentences; manifestations 0 and 1; means; status; body | Pass |
| alx.gravity.martyrdom-contemplative-tension | description 3 places (6 new sentences); status; body | Revise (finding 2) |
| alx.gravity.scripture-formative | description 1 sentence; manifestations 0, 1, 2; means; status; body | Pass |
| alx.gravity.soul-transformation | description 1 sentence; manifestations 0 | Pass |
| alx.gravity.speculative-doctrinal-tension | description 2 sentences; means; status; body | Pass with non-blocking (finding 5) |
| alx.gravity.teacher-bishop-tension | manifestations 1 | Pass |

## Findings

### 1. BLOCKING. alx.gravity.learning-community-tension, manifestations[0]: over-removal; the fixer's "contradicted" ruling is only half right

Record now (lines 44-45): "Clement's true gnostic set against those who boast they are perfect and gnostics; he says knowledge is not in all but given to few, yet his writings are for the many".
Old words (diff): "Clement's true-gnostic ideal against the Gnostic elite-knowing it refuses (knowledge for all, not a secret few)".

The notes class the old words as contradicted, on Stromateis IV.15 (anf02 lines 39236-39237, "“But knowledge (*gnosis*) is not in all,” being communicated to few") and I.1 (lines 27294-27295). Those lines exist and say that. But the very chapter the fixer added as a source, Paedagogus I.6, says the other half, and it is the half that belongs to this record's community pole:
- `cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml`, lines 19417-19420: "There are not, then, in the same Word some “illuminated (gnostics); and some animal (or natural) men;” but all who have abandoned the desires of the flesh are equal and spiritual before the Lord."
- Same file, lines 19292-19293: "Being baptized, we are illuminated; illuminated, we become sons; being made sons, we are made perfect"; lines 19375-19376: "in illumination what we receive is knowledge".
- Lines 19907-19909, the locus the fixer added, read in its place: Clement wonders "how some dare call themselves perfect and gnostics" right after saying the baptized are made perfect. The target there is an elite among the baptized, not the "true gnostic" of the Stromateis.

So "not a secret few" had a vendored passage with a source record in this world (alx.source.clement-paidagogos) behind it. The new item keeps only the "few" half. Voiced, it makes Clement sound as if he gave knowledge to a few only. That is misleading in a record whose whole point is the pull between the few and the whole community. It also now tells the matter differently from alx.gravity.soul-transformation in this set ("In baptism, he said, we are lit up, and that light is knowledge.") and from alx.voice.craft line 29 ("knowledge for all, not an elite - all who are baptized are made perfect, not just a few who boast that they know more"), which rests on the same Paedagogus I.6 locus.

Minimal fix (manifestations[0]): "Clement holds both sides. All the baptized are lit up and equal before the Lord, and no one is a gnostic above the rest. Yet deeper knowledge is given to few, and his writings are for the many." Add the Paedagogus I.6 locus for lines 19417-19420 (and 19292-19293) to sources.

### 2. BLOCKING. alx.gravity.martyrdom-contemplative-tension, description paragraph 2: a confessor counted as a martyr, and our own bishop's letter given to "later tellers"

Record (line 52): "Later tellers name among our martyrs a young woman, an old virgin, a man lame with gout, and a boy of fifteen."

(a) The boy of fifteen, Dioscorus, did not die. `cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml`, lines 38043-38047: the judge, "admiring the manner in which Dioscorus had distinguished himself publicly ... dismissed him, saying that on account of his youth he would give him time for repentance. And this most godly Dioscorus is among us now". The record's first paragraph defines the martyr pole as "the martyr's witness unto death". Naming him "among our martyrs" there is wrong. (Apollonia, lines 37877-37882, "leaped eagerly into the fire and was consumed", and Julian, lines 37976-37983, "finally burned in a fierce fire", did die.)

(b) Apollonia, Julian and Dioscorus come from HE VI.41, which is Dionysius's own letter, quoted by Eusebius. Line 37765 and following: "The same writer, in an epistle to Fabius, bishop of Antioch, relates as follows the sufferings of the martyrs in Alexandria under Decius". Dionysius was our bishop and wrote at the time; he is not a later teller. Only Potamiaena (HE VI.5.1, lines 32954-32958) is Eusebius's own telling. The record already lists alx.source.dionysius-extant-fragments.

Minimal fix: "Our bishop Dionysius wrote of an old virgin and a man lame with gout who were burned for Christ under Decius. He also told of a boy of fifteen who stood firm under torture. Later tellers remember a young woman, Potamiaena, too."

The other new sentences in this record check out: Stromateis IV.4 (anf02 lines 37788-37791, "each soul which has lived purely in the knowledge of God, which has obeyed the commandments, is a witness both by life and word"); HE VI.39.5 (lines 37489-37490, "bonds and bodily tortures and torments under the iron collar and in the dungeon"); Life of Antony 46-47 (npnf204 lines 32371, "he longed to suffer martyrdom", and 32395-32398, "when at last the persecution ceased ... withdrew to his cell, and was there daily a martyr to his conscience"). "Afterward" fits section 47's order. "Yet the two could meet" does not breach not_for[1], since it names one man, Origen, in whom both met.

### 3. NON-BLOCKING. alx.gravity.learning-formation: the name and a not_for line still carry the staging the fixer held as unsupported

The fixer removed "strongest in the early and middle years ... weakened late" and the shift toward the bishop after Nicaea, and held them (notes, "Held claims"). I agree with the hold. I searched npnf202 (Socrates IV.25) and palladius_lausiac-history_clarke1918.txt line 211, and both show Didymus teaching in Athanasius's day. No passage says formation moved to the bishop. But the record still says the same thing in two other places:
- name (line 61): "temporally qualified: the school period, c. 150-254".
- use_note.not_for[1] (line 78): "describing it as undiminished in our last years".
Both presuppose the decline that the description no longer states. The name is outside the fixer's remit and the "254" end is a date question. Flag for the project lead with the dates. The not_for line is a guard, not a spoken claim, but it now steers the voice toward an unsupported claim. Fix: not_for[1] "describing how it stood in our last years beyond what our writings tell".

### 4. NON-BLOCKING. alx.gravity.learning-formation, description: "and" suggests a cause that Eusebius does not give

Record (lines 64-65): "Later tellers say that Demetrius, our bishop, turned against Origen, and Origen left for Caesarea."
HE VI.8.4-5 (npnf201 lines 33215-33217, "the same Demetrius, overcome by human weakness, wrote of his deed as most foolish to the bishops") supports the first clause. HE VI.26 (lines 36328-36331, "Origen removed from Alexandria to Cæsarea, leaving the charge of the catechetical school in that city to Heraclas") supports the second clause but gives no reason for the move. Joining the two with "and" invites the reader to take the first as the cause. That reading is fair as synthesis but sits close to an added causal link. Fix: "Later tellers say that Demetrius, our bishop, turned against Origen. Origen later moved to Caesarea and left the school to Heraclas." The Heraclas and Dionysius sentences check out (lines 36333-36335; 36553-36557; 37078-37080). They agree with alx.gravity.teacher-bishop-tension, lines 50-51.

### 5. NON-BLOCKING. alx.gravity.speculative-doctrinal-tension, description: Rufinus's Latin voiced as "Origen himself"

Record (line 51): "Origen himself took as truth only what differs in nothing from the teaching handed down from the apostles."
De Principiis praef. 2 (anf04 lines 22434-22438) says "that alone is to be accepted as truth which differs in no respect from ecclesiastical and apostolical tradition". The sense matches. But the vendored file says this text comes through Rufinus, who changed things: anf04 line 21999, "Rufinus was justly chargeable with altering many of" [the passages]. The record's own first locus marks it "Rufinus-mediated". Nothing contradicts the sentence, and the preface is not one of the places flagged as altered. A small hedge keeps it honest. Fix: "In his On First Principles, as we have it in Latin, Origen took as truth only what differs in nothing from the teaching handed down from the apostles."

### Checked and passing (changed sentences)
- divine-pedagogy, "In each of these, God is the one who teaches and trains us.": fair summary of Paedagogus I.1 (anf02 lines 18728-18729, "the all-benignant Word, who first exhorts, then trains, and finally teaches"), Philocalia I.16 (line 81, "The Word of God therefore arranged for certain stumbling-blocks"), and Stromateis IV.11 (anf02 lines 38904-38908, "training us to endurance"). The removed "one act of God, not two" was an added scheme; removing it was warranted.
- logos-unity: "Through him we read Scripture, learn and worship, and through him a person is remade." Fair: Protrepticus I (anf02 lines 15214, "It has made men out of stones"; 15233-15236, "a temple by reason of the word"), Paedagogus I.1, Philocalia V.5 (line 120, "all the Scriptures that tell of Him"). Manifestations[1] now matches Comm. John I (anf09 lines 20460-20486, "the Gospel is the first fruits of all Scripture"). Removing "He creates no practices of his own" was warranted, since no passage says it.
- scripture-formative: "each at the level they could receive" matches Philocalia I.11, line 76 ("that the simple may be edified by ... the flesh of Scripture ..., the more advanced by its soul, and the perfect by the spiritual law"). The quoted span "As man consists of body, soul, and spirit, so too does Scripture" matches line 76 exactly. Manifestations[0] fits Socrates V.22 (npnf202 lines 16428-16432, "the scriptures are read, and the doctors expound them ... Origen most commonly taught in the church on those days"). Removing "main" and "central" (rankings) was warranted.
- soul-transformation: manifestations[0] matches Contra Celsum III.51 (anf04 lines 44842-44849, "having previously instructed them in private ... one class of those who are beginners ... who have not yet obtained the mark of complete purification"). "The harder ways of the desert" fits Life of Antony 47 ("his discipline was much severer").
- speculative-doctrinal-tension: removing "The two worked at different times" was warranted, since the same preface holds rule and inquiry together (anf04 lines 22437-22453). The new means keeps the tension without a verdict.
- teacher-bishop-tension: the new manifestations[1] is fair and removes build talk.

### Front matter (all nine)
No confidence field changed (diff shows only removed body lines that mentioned confidence). use_note.status is provisional in all nine. All bodies are empty. Each means is one sentence. Each not_for has four lines or fewer. In description, manifestations and means, I found no "source(s)", "record(s)", "survives", "reach us", "evidence", "attested", "documented", "preserved", "verified" or "modern". "Eusebius" in teacher-bishop-tension is an ancient author and is unchanged. Every newly added source_id has a source record in records/alx/source/. There are no quote records or reading cards in this set, so the build thread's trims do not touch it.

## Dates to restore

None. The diff removed or changed no AD year and no span. "After Nicaea" was removed from learning-formation along with the held decline claim. That is an event, not a year, and the removal is covered by the hold. "311 and 313" in martyrdom-contemplative-tension is unchanged.

## Rulings on the fixers' unsettled items

- All nine records: use_note.years ranges rest on standard chronology. This is a policy question and goes to the project lead unchanged.
- learning-formation, name "c. 150-254". This is a policy question for the project lead. It is tied to finding 3.
- martyrdom-contemplative-tension, "311 and 313" in the description. This is a policy question for the project lead.
- scripture-formative, "npnf204 ~line 68714" in manifestations[3]. Ruling: supported. Line 68714 starts the Festal Letter 39 excerpt ("Of the particular books and their number, which are accepted by the Church"). It is a pointer, not a spoken claim. A line pointer in a manifestation is still build talk in a spoken field, and it could move to sources (non-blocking).

## Second read of unchanged records

None. The UNCHANGED list for this set is empty.

## For the project lead

- AD years and spans that rest on standard chronology: use_note.years in all nine; "c. 150-254" in the learning-formation name; "311 and 313" in martyrdom-contemplative-tension.
- How far a "Not for" guard may keep a claim that the description has dropped as unsupported (finding 3).

## For the build thread: same fault elsewhere

- Clement on knowledge is told three ways. alx.gravity.learning-community-tension says few. alx.voice.craft line 29 says "knowledge for all, not an elite - all who are baptized are made perfect". alx.force.gnostic-challenge line 36 has a "knowledge is not in all" locus (Stromateis V.3). Make them agree on the two-sided reading in finding 1.
- Check any story or martyr record outside this set that names Dioscorus or tells HE VI.41 as Eusebius's own words (my grep of records/alx found Dioscorus only in this record).

## What was searched

- `git diff` base..HEAD for each of the nine records. I read each record whole in the working tree, and each fixer's notes file.
- anf02 (Clement): lines 15208-15238, 18724-18730, 19288-19300, 19370-19420, 19905-19912, 27290-27297, 27894, 37785-37793, 38900-38910, 39228-39240, 48518-48523, 49800-49812, 51310-51316, 51350-51358. I also grepped for "gnostics", "psychics", "are perfect", "all equal" and "wise in their own".
- origen_philocalia_lewis1911.txt: lines 76, 81, 120, 152.
- anf04: De Principiis praef. lines 22433-22453; Rufinus mentions (grep "Rufinus"); Contra Celsum III.51 lines 44839-44855.
- anf06: Gregory Address IX lines 3280-3300.
- anf09: Comm. John I lines 20460-20486.
- npnf201 (Eusebius): lines 32952-32962, 33009-33080, 33215-33232, 36328-36341, 36551-36561, 37063-37082, 37484-37492, 37762-37812, 37875-37890, 37974-37990, 38028-38060. I also grepped "Dioscorus" and "Fabius".
- npnf202 (Socrates V.22): lines 16421-16433.
- npnf204: De Decretis 27 lines 28645-28677; Life of Antony 46-47 lines 32366-32401; Festal Letter 39 near line 68714.
- records/alx: grep for "Dioscorus", "boy of fifteen", "lame with gout", "knowledge for all", "not in all", "equal and spiritual" and "lit up"; the source-record list in records/alx/source/.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 310dbeba), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Round 1 listed no dates to restore in any part; whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-63. Each record's notes file in `records_full_read_2026-12-20/alx/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in OG-63. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
