# ijc full-read fix pass: independent review, round 1, part 5

Reviewer: independent Opus review, round 1

Date: 2026-12-20. Repo `/home/claude/cic-project`, branch `claude/records-full-read-ijc`, HEAD `2b2fa4e6`, base `09aa8fc1`.

VERDICT: REVISE. 3 blocking findings (1 in a changed record, 2 in the unchanged record read second). 5 non-blocking findings. 0 dates to restore.

## Table of changed records

| Record | Sentences changed | Result |
|---|---|---|
| ijc.force.constantine-alliance | description recast (2 claim changes), 1 locus | Pass with non-blocking (findings 2, 3) |
| ijc.force.imperial-policy-oscillation | 1 description sentence cut, 1 manifestation, 1 locus | Pass |
| ijc.force.inherited-episcopal-church | description recast (2 claim changes), 2 loci | Pass with non-blocking (finding 4) |
| ijc.force.leo-rejects-canon-28 | 1 manifestation, 1 locus | Pass |
| ijc.force.transmission-archival | 6 description sentences, 3 manifestations, 2 loci, 3 new entries | Revise (finding 1) |
| ijc.force.transmission-schism-selection | description recast (3 claim changes), 2 manifestations, 1 new entry | Pass with non-blocking (finding 5) |
| ijc.force.western-fragmentation | 1 description sentence, 1 manifestation, 1 locus | Pass (finding 8 is on an unchanged field) |

All seven: body now empty; no confidence mark changed; no `use_note` on force records; no `license:` line moved; every new entry has `source_id`, `locus` and a license value other ijc entries for that source carry (public-domain for chalcedon-acts, symmachus-memorial, socrates-he); no duplicate entry; the `ijc.source.auxentius-letter-ulfila` entry in transmission-schism-selection is kept; no new quoted span of 8 or more words; no AD year removed or changed.

## Findings

1. **ijc.force.transmission-archival, `manifestations[0]`. BLOCKING (unsupported specific added by the rewrite).** New words: "Leo's letters kept as one body under his own name - writing as the claim's instrument". The fixer's notes class the old line as unsupported because "how the corpus was passed on; no ancient passage says". The new line makes the same kind of claim: that the letters were kept as one body. The only collection of Leo's letters in the Library is the modern edition itself (npnf212). The one passage in that file on a pope's letters gathered in books "in the archives (in scrinio)" is John the Deacon on Gregory (npnf212, lines 22970-22971), long after the window. Leo's letter that speaks of "the copies of the letter which we sent" (npnf212, line 10258) is "Dated the 11th of June, in the consulship of the illustrious Opilio", which is 453 (the fixer's own note says so). Minimal fix: "Leo's letters to emperor, empress and see - writing as the claim's instrument" (Letters CIV-CVI, npnf212, before line 9162, from 9162, from 9285).

2. **ijc.force.constantine-alliance, `description`. NON-BLOCKING.** New words: "In the world's own experience, the throne that had hunted the church now stands with it." This is true of the imperial office: Lactantius ch. 34, Galerius's edict, anf07 line 10486: "many of them were subdued through the fear of danger"; Eusebius HE VIII.2, npnf201 lines 43578-43579: "decrees were issued, commanding that all the rulers of the churches in every place be first thrown into prison". It no longer says Constantine hunted the church, so entry 52 is met. But "the throne" can still be heard as Constantine's own throne, against Lactantius ch. 24, line 10339: "Constantine Augustus, having assumed the government, made it his first care to restore the Christians to the exercise of their worship". Stronger: "The throne of Diocletian and Galerius had hunted the church. Now the emperor stands with it."

3. **ijc.force.constantine-alliance, `manifestations[1]` and `[2]` (unchanged lines). NON-BLOCKING.** (a) "imperial letters and funds flowing to churches within Eusebius's own record" uses "record" as evidence in a spoken field. Fix: "imperial letters and funds flowing to churches, as Eusebius tells it". (b) "the emperor as convener - Nicaea summoned at imperial initiative and expense" is supported by Life of Constantine III.6, npnf201 lines 64281-64288: "he convoked a general council ... he allowed some the use of the public means of conveyance". That passage is not in the record's `sources`. Fix: add an entry `ijc.source.eusebius-vita-constantini`, locus "III.6 (Constantine convokes the council at Nicaea and lends the public means of conveyance; cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 64274-64288)", license public-domain (the value all 13 other entries for that source carry).

4. **ijc.force.inherited-episcopal-church, `sources` canons-nicaea locus. NON-BLOCKING.** New locus: "Canon 6 (the ancient customs already assumed; cic/texts/npnf214_seven-ecumenical-councils.xml, line 3405)". The canon's words begin on line 3404: "Let the ancient customs in", and run on at line 3405: "Egypt, Libya and Pentapolis prevail". Fix: "lines 3404-3405".

5. **ijc.force.transmission-schism-selection, `manifestations[0]`. NON-BLOCKING.** Changed line: "the losing sides of the window's contests heard mainly in their opponents' accounts". The fixer took out "surviving" but kept "the window's", which is build talk in a spoken field. The claim is fair (Socrates II.37, npnf202 lines 8516-8560; Symmachus's Memorial printed among Ambrose's letters, npnf210 lines 40354, 40413, 40656, 40913). Fix: "the losing sides of our contests heard mainly in their opponents' accounts".

6. **ijc.force.western-collapse (unchanged), `description`, first sentence. BLOCKING (voiced past the world's close; contradicts the record's own next claim).** Words: "The process already visible at the sack of 410 continues through the world's closing decades and reaches its conventional terminus - the last Western emperor deposed - a generation AFTER the window closes." The voice speaks as the world that closes at 452, yet tells an event after that close. "Conventional terminus" is the later historians' convention, not the voice's own word, and "window" is build talk. The same description then says "the world's own closing self-understanding cannot include confident knowledge of how the alliance would ultimately resolve", so the record tells what it says the world cannot know. Searched every ijc vendored file named by a source record: none tells the deposition of a last Western emperor; the record's own `divergence_note` says "no Native source witnesses it". Minimal fix: "The process already plain at the sack of 410 goes on through the world's closing decades. When our years close, it has not run its course." This is not a dates matter: no year is voiced, and the fault is telling a later event in the voice. The project lead may still wish to rule (see "For the project lead").

7. **ijc.force.western-collapse (unchanged), `description`, second sentence. BLOCKING (build talk in a spoken field, with a close the world ruling contradicts).** Words: "Named as a force because it is why the 312-451 boundary is defensible as ending inside, rather than before, the unraveling: the world's own closing self-understanding cannot include confident knowledge of how the alliance would ultimately resolve." "Named as a force" and "the boundary is defensible" are the builder's words, not the community's. "312-451" is against the ruling that the world's years close at 452 (WORLD_ijc.md, "The world's years close at 452 (ruled 2026-12-15)"). Minimal fix: "So our years close inside the unraveling, not before it. As they close, we cannot know how the alliance will end."

8. **ijc.force.western-collapse and ijc.force.western-fragmentation, `confidence.divergence_note` (not spoken; unchanged). NON-BLOCKING.** western-fragmentation: "this build's vendored base carries the 410 sack only obliquely"; western-collapse: "no Native source witnesses it". Socrates VII.10, npnf202 lines 19232-19262, is titled "Rome taken and sacked by Alaric" and says the barbarians "at last took Rome itself, which they pillaged". The western-fragmentation note is untrue of the sack; the western-collapse note is true only of 476. Also, western-collapse cites only `ijc.source.leo-letters`, though its 410 sentence rests on Socrates. Fix: in western-fragmentation, "Socrates tells the 410 sack directly (HE VII.10); the wider decline is verified via authority." In western-collapse, add an entry `ijc.source.socrates-he`, locus "VII.10 (Rome taken and sacked by Alaric; cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 19232-19262)", license public-domain.

## Checks that passed, by record

- **constantine-alliance.** Lactantius ch. 24 (line 10339) and ch. 34 (lines 10480-10498) exist and say what the locus says. Lactantius's source record reads "esp. ch. 44 ... and ch. 48", which names a focus, not a limit, so ch. 24 and 34 are in scope. "Without this event, this world would not have begun" is a true softening of the old universal. Eusebius HE X.5 (from npnf201 line 50202) has Constantine's letter "to Miltiades, bishop of Rome" and bishops commanded "to assemble in the city of Arles", so "The emperor asks its bishops to gather, judge, and settle its disputes" stands. HE VIII-X is inside the Eusebius record's licensed books.
- **imperial-policy-oscillation.** Socrates IV.30, npnf202 lines 14237-14239: "On the death of Auxentius, who had been ordained bishop of that church by the Arians". "Homoian bishop" stands; "appointee" was rightly cut. I searched for a vendored, licensed passage that has the emperor install Auxentius: Sozomen (npnf202 lines 31611, 31920) says only that he "had become bishop of Milan"; Athanasius's Historia Arianorum lies outside `ijc.source.athanasius-apologia-contra-arianos`, which licenses "the Julius letter alone". The cut "grows sharper with each reversal" has no passage; removal was right.
- **inherited-episcopal-church.** HE VIII.2, npnf201 lines 43578-43579, and HE X.5 say what the loci say. "It had its own convictions" for "settled convictions" is right: Life of Constantine III.6 has the council called against one "disturbing the peace of the Church". "the great council the emperor called" for "the new mechanism's first instrument" is right, since HE X.5 has councils at Rome and Arles before Nicaea.
- **leo-rejects-canon-28.** npnf214 line 20000: "Peter has spoken thus through Leo." "the very council that acclaimed Leo's Tome" keeps the Tome and Canon 28 at one council, not one session (entry 43-45 kept).
- **transmission-archival.** Jerome De Viris 103, npnf203 lines 41380-41385: "Damasus, bishop of Rome, had a fine talent for making verses and published many brief works in heroic metre." The jerome-de-viris record licenses "ch. 103 on Damasus". Chalcedon Session XVI, npnf214 lines 22809-22810: "But if not, let our opposition be placed in the minutes". "These were Rome's own see and the keepers of council acts" also stands on npnf214 lines 22663-22666 and 22684-22686, where Paschasinus reads Rome's own copy of Canon Six and the secretary reads "from a book handed him by Aëtius, the archdeacon". "Ordinary believers seldom speak in their own words" and "The losing side is heard mostly inside the books of those who opposed it" are true limits: the Optatus appendices keep the questioning of Ingentius and Caecilianus (optatus file, Appendix I from line 5467, licensed by `ijc.source.optatus-imperial-dossier`); Symmachus's Memorial stands among Ambrose's letters; Socrates II.37 gives the Sirmium creed in full. The held claims (Damasus's commissioned inscriptions; Rome's "growing chancery") I searched again: no ijc vendored file has Damasus with inscription, epigram, epitaph or Filocalus, and no in-window passage has a Roman chancery. Removal was right.
- **transmission-schism-selection.** "We read their creeds mostly in the books of those who opposed them" stands on Socrates II.37 (lines 8516-8560, including "like to the Father who begat him, according to the Scriptures"). The old "one piece of Homoian self-testimony ... marginal notes" rested only on the unvendored Auxentius letter and was rightly cut. "We cannot give their own account of what happened to them" is a true limit: the Egyptian bishops speak only as reported in the acts (npnf214 lines 22505-22520). It agrees with transmission-archival's "The losing side is heard mostly inside the books of those who opposed it."
- **western-fragmentation.** Leo, Ep. LVI, npnf212 lines 7186-7215: the series "all graphically describing how Leo had appealed to them in public to press his suit with Theodosius", and "at the martyr's very altar, the most reverend Bishop Leo ... uttered laments over the catholic Faith". The leo-letters record licenses "the surrounding Chalcedon-era correspondence", and the world file already treats Ep. LVI as in use. "Rome still seeks the emperors' help" and the new manifestation stand; the old "make up by its own legal means" and "rests ever less on the state" were contradicted.

## Source record scope (the brief's main test)

No changed record in this part cites Augustine's Confessions, Chrysostom's Homilies on Romans, Theodoret's letters, or the Athanasian corpus beyond the Julius letter. Every new entry or locus clause falls inside its source record's stated `work`: Lactantius ch. 24 and 34 ("esp.", not "only"); Eusebius HE VIII.2 and X.5 (Books VIII-X); Socrates II.37 and IV.30; Jerome De Viris 103 (licensed by name); Chalcedon Session XVI (the record names "Percival's extracts from the Acts"); Symmachus's Memorial (the whole Memorial); Leo Ep. LVI (Chalcedon-era correspondence). No scope finding.

## Dates to restore

None. Every AD year and span in the seven changed records stands as it was before the pass ("312", "313", "311", "353-361", "364-378", "359", "360", "from 380", "roughly two decades", "By 312", "before 312", "From 451 forward", "410", "later 4th and early 5th centuries").

## Rulings on the fixers' unsettled items

- constantine-alliance, dates 312, 313, 311: kept; dates question for the project lead.
- constantine-alliance, the Nicaea manifestation without its source entry: SUPPORTED by Life of Constantine III.6, npnf201 lines 64281-64288; add the entry (finding 3).
- imperial-policy-oscillation, dates and "roughly two decades": kept; dates question for the project lead.
- inherited-episcopal-church, "By 312" and "before 312": kept; dates question for the project lead.
- transmission-schism-selection, the Auxentius entry with no sentence resting on it: policy, for the project lead.
- transmission-schism-selection, "From 451 forward": kept; dates question for the project lead.
- transmission-schism-selection, "the break that began at Chalcedon decides whose writings and self-understanding are passed on as the norm": FAIR. The council's definition is acclaimed as "the faith of the fathers" (npnf214 line 19997) and the Egyptian bishops hold back from it (lines 22505-22520). How far the voice may speak of later ages (the manifestation "labels that decide what later ages can read") is for the project lead.
- western-fragmentation, "within living memory of that claim's consolidation": FAIR. Damasus's letter in Theodoret V.10 speaks of "the reverence which is its due" to "the apostolic see" (npnf203 line 16082), and Jerome has Damasus die "in the reign of the Emperor Theodosius" (npnf203 lines 41382-41383), within a generation of 410.
- western-fragmentation, `divergence_note`: not spoken; untrue of the 410 sack (finding 8).
- western-collapse, "conventional terminus ... a generation AFTER the window closes": UNSUPPORTED in the voice and against the record's own next sentence (finding 6).
- western-collapse, "312-451 boundary is defensible": build talk, and against the ruled close of 452 (finding 7).
- western-collapse, `divergence_note`: not spoken; see finding 8.

## Second read of unchanged records

Only one record was left unchanged in this part: ijc.force.western-collapse. I read it sentence by sentence. Sentences 1 and 2 of `description` are faulty (findings 6 and 7). Sentence 3, "The alliance both Rome and Constantinople depend on is, by the closing years, an alliance with a partner whose Western half is visibly failing - not yet the alliance's end, but the ground it was built on shifting under it", is fair: Socrates VII.10 (lines 19232-19262) and Sozomen IX (npnf202 lines 44757-44972, read in the fixer's cited span). The manifestations are fair, though "the window's final decades" carries the same build talk as finding 5 (non-blocking; fix: "our final decades"). The `sources` gap is in finding 8.

## For the project lead

- Dates: whether AD years and spans that rest only on the standard chronology may be voiced (all kept in this part).
- Whether a force may speak of what happens after 452 at all, with no year (western-collapse finding 6; transmission-schism-selection "what later ages can read").
- Whether the `ijc.source.auxentius-letter-ulfila` entry in transmission-schism-selection stays now that no spoken sentence rests on it.
- "modern" was not found in any spoken field of this part.

## For the build thread: same fault elsewhere

- The fixer of western-fragmentation and western-collapse names the same untrue `divergence_note` claim in both (finding 8). No other record named.

## What was searched

- `git diff 09aa8fc1 2b2fa4e6` for each of the seven changed records; each record read whole in the working tree; each notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/ijc/`.
- Every cited line range opened: anf07 lines 10335-10341, 10478-10500; npnf201 lines 43577-43580, 50202-50760 (Miltiades, Arles), 64274-64295; npnf202 lines 8510-8562, 14230-14240, 19232-19262, 31605-31618, 31916-31925; npnf203 lines 41378-41386, 16082; npnf210 lines 40354, 40413, 40656, 40913; npnf212 lines 7180-7216, 10150-10300, 22965-22975; npnf214 lines 3403-3406, 19995-20002, 22505-22520, 22560-22814.
- Grep: "hunt" across `records/ijc`; "Auxentius" in npnf202 and npnf204; "archives|scrinium|registers|copies of" in npnf212; "ancient custom" in npnf214; "Galla Placidia" and "martyr's very altar" in npnf212; "apostolic see" in npnf203.
- The `work:` line of every source record cited by a new entry or locus, plus Augustine's Confessions, Chrysostom's Homilies on Romans, Theodoret, Athanasius, Optatus and Ammianus.
- License values of every other ijc entry for symmachus-memorial and eusebius-vita-constantini.
- Spoken fields of all eight records for: source, record, surviv, reach us, evidence, attested, documented, preserved, modern, scholar, come down, window.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 14 revise and 2 pass across the 16 files, with 44 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 1c1f8d56), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `verification_state`, `retrieve_when` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; findings on the unvoiced bodies of unchanged records are left for the project lead; optional points that would add a claim were not added; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/ijc/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Source-record scope. Most of the blocking findings were of one kind: the first pass had grounded a sentence in a passage of a vendored file that the world's own source record does not take in (Confessions outside Book 9 ch. 7 and Book 8; City of God XIII and XVI; Eusebius HE V.24; Leo Letter XVI; Ambrose Ep. LVII; Ammianus XIV and XXI; the editors' prefaces). In the fix round each such `sources` entry and each sentence that stood only on it was taken out; a limit the first pass had rightly softened stays softened; and the passage is listed in the record's notes under "Possible widening for the project lead". Whether any source record should be widened is the project lead's, and is carried in this world's Open Gaps entry for this read.

One thing the build thread did itself after the fix round and before the commit: the spelling gate flagged "metre" in an unquoted sentence of `ijc.contested.damasine-decretals`, and it now reads "meter"; the quoted Jerome text elsewhere keeps its own spelling. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
