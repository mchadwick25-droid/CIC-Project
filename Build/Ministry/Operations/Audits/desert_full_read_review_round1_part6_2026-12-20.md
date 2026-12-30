# Desert full-read fix pass: independent review, round 1, part 6

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-desert`, HEAD `e9c840b9db7b0e82f2606178d34493146cde403d`, base `d958f510fb016d07c64d430021f55b8be1db1347`.

VERDICT: REVISE (3 blocking, 5 non-blocking; 0 dates to restore)

## Records reviewed

| Record | Sentences changed (per notes) | Result |
|---|---|---|
| desert.force.martyrdom-unavailable | 3 | 1 blocking (finding 1), 1 non-blocking (finding 2) |
| desert.force.melitian-rivalry | 7 (1 held) | 1 blocking (finding 3), 1 non-blocking (finding 4) |
| desert.force.oral-to-written-shift | 4 (2 held) | 2 non-blocking (findings 5, 6) |
| desert.force.origenist-controversy | 6 (1 held) | 1 blocking over-removal (finding 7), 1 non-blocking (finding 8) |
| desert.force.scriptural-address | 1 (plus a split) | Pass |
| desert.force.village-ascetic-culture | 1 | Pass |

All six are `register: etic`. None carries a `use_note` field, before or after, so the `use_note` checks do not apply. No confidence field changed in any of the six (the diff touches no `citation_specificity`, `verification_state`, `evidentiary_weight`, `formation_confidence` or `divergence_note` line). Every body is now empty. No source entry of unvendored kind was added or removed.

## Findings

### 1. BLOCKING. desert.force.martyrdom-unavailable, manifestations[1]

Record words: "Antony's demonic combat at the tombs and in the fort. Athanasius tells it in words of contest, the same words he uses for the martyrs."

Source: Life of Antony, cic/texts/npnf204_athanasius-select-works-letters.xml.
- Martyrs, section 46, line 32370: "we may contend or behold them that are contending"; line 32374: "when in their contest".
- Fort, sections 12-13, line 31584: "nor was he wearied with the contest". This matches.
- Tombs, sections 8-10, line 31510: "Antony's wrestling"; line 31518: "I waited to see thy fight". I searched lines 31440-31600 for struggl, fight, combat, wrestl, contest, contend, conflict, battle and war. The tomb sections use "wrestling" and "fight", never "contest" or "contend".

Why: the sentence says both scenes are told in the same words used for the martyrs. That holds for the fort only. For the tombs it is an unsupported specific, a softer form of the old "exactly the vocabulary".

Minimal fix: "Antony's demonic combat at the tombs and in the fort. At the fort he is not 'wearied with the contest'. Athanasius uses the same word, contest, for the martyrs."

### 2. NON-BLOCKING. desert.force.martyrdom-unavailable, description

Record words: "For Antony at least, this was not a neutral relief. He grieved that he had not borne his witness."

Source: Life 46, line 32385-32386: "he prayed himself to be a martyr, wherefore he seemed as one grieved that he had not borne his witness." Life 47, lines 32396-32400: "when at last the persecution ceased ... was there daily a martyr to his conscience".

Why: Athanasius hedges ("seemed as one grieved"), and the grief falls during the persecution, not at its end. The second sentence is fair, but it can match the text more closely. The first sentence stands on Life 47.

Minimal fix: "He seemed grieved that he had not borne his witness. When the persecution ended, he became daily a martyr to his conscience."

### 3. BLOCKING. desert.force.melitian-rivalry, description (paragraph two)

Record words: "Our Life of Antony and our sayings say almost nothing of Melitian monks as a live, named rival. We read that silence as maybe meaningful, not neutral. The reason is Athanasius."

Why: the fixer widened the silent writings to include "our sayings" and held the old bridge sentence ("Much of our written picture of ourselves was produced under his influence"). So "The reason is Athanasius" now gives Athanasius as the reason for the sayings' silence too. No vendored text ties the sayings to Athanasius. The fixer's own held-claim note says so ("Cassian, Palladius, the Budge sayings and Evagrius are not his"). This is a causal link that the edit made unsupported. The paragraph's closing conclusion ("This writing had reason not to dwell ...") speaks only of the Life, so only the Life's silence can rest on Athanasius.

The two limit facts are true. I searched "melit|meleti" in every vendored file this world's source records name. Budge sayings (anan-isho_paradise-v2-sayings_budge1907.txt) 0; Palladius, Lausiac History 0; Budge Paradise vol. 1 0; Praktikos 0; Pachomian rules 0; Philocalia 0. The Life names the Meletians only at line 32909 (section 68) and line 33452 (section 89).

Minimal fix: "Our Life of Antony says almost nothing of Melitian monks as a live, named rival. The sayings we tell do not name them at all. We read the Life's silence as maybe meaningful, not neutral. The reason is Athanasius."

### 4. NON-BLOCKING. desert.force.melitian-rivalry, sources (new Socrates entry)

Record words (locus): "Book I, ch. XXVII - certain of the Melitian heresy suborned to fabricate charges against Athanasius ..."

Source: Socrates I.27, cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 4946-4948: "These persons suborn by bribes certain of the Melitian heresy to fabricate various charges against Athanasius; and first they accuse him through the Melitians Ision, Eudaemon and Callinicus". The passage is correct. The new description sentence "He fought the Melitians hard, and they brought charges against him" stands on it and on Festal Letter IV, lines 65555-65557 ("the Meletians, who were present there, being envious, sought our ruin before the Emperor").

Why: the source record `desert.source.socrates-historia-ecclesiastica` says in its `work` field that Socrates is "used here ONLY for its Egyptian-monasticism material: IV.23-24 ... and the Book VI Theophilus sequence". I.27 falls outside that stated scope. Nothing is wrong in the record. The source record's scope line is now out of step.

Minimal fix: widen the source record's scope line to name I.27, or cite Festal Letter IV through `desert.source.athanasius-festal-letters` instead.

### 5. NON-BLOCKING. desert.force.oral-to-written-shift, description

Record words: "A saying was given to those who asked for a word, at one moment of their own need."

Source: Budge sayings show many sayings that answer a request (line 170, saying 58: "Speak some word whereby I may be able to save myself"; line 468, saying 202). Others are not answers to anyone: line 604, saying 268, "Mother Sarah used to say"; line 926, saying 428, "Mother Sarah used to say".

Why: the new sentence still reads as true of every saying. Many fit it. Not all do. This is a mild universal.

Minimal fix: "Many sayings were given to those who asked for a word, at one moment of their own need."

### 6. NON-BLOCKING. desert.force.oral-to-written-shift, manifestations[1]

Record words: "the ammas' own material surviving thin relative to the male-authored bulk"

Why: the fixer shortened this line, and the kept part still describes evidence the way an archivist would ("surviving thin"). The record is etic, so the emic record-talk gate does not strictly apply. The world's 2026-12-16 ruling asks that limits say "what we tell, not what we hold or what survives". "Male-authored" also fits the sayings poorly, because they are told about elders, not written by them. The thinness itself is true: Mother Sarah appears at Budge sayings lines 604, 620, 926, 1210, 1524 and 2438. Syncletica and Theodora appear 0 times.

Minimal fix: "the ammas' sayings, few beside the many sayings of the abbas we tell"

### 7. BLOCKING (over-removal). desert.force.origenist-controversy, description

Old words: "So he never saw the fight that later scattered his circle of thinkers."
New words: "So he never saw the fight that later scattered the Tall Brothers and the monks with them."
Fixer's reason (notes, change 6): "no vendored text makes the Tall Brothers and the expelled monks Evagrius's circle."

Sources with source records in this world that support the old claim:
- Sozomen VI.30, cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, line 39609 (chapter title: "Ammon, Eusebius, and Dioscorus, the Brethren who are called Long, and Evagrius the Philosopher"); lines 39634-39636 (Ammon "was very studious, and had read the works of Origen"); line 39652: "the wise Evagrius formed an intimacy with him".
- Palladius, Lausiac History, cic/texts/palladius_lausiac-history_clarke1918.txt. Line 241, chapter X: Pambo, "teacher of Dioscorus the bishop and Ammonius and Eusebius and Euthymius, 'the (Tall) Brethren'". Line 251, chapter XI: Ammonius learned "the writings of the famous authors Origen, Didymus, Pierius and Stephen", and "the blessed Evagrius ... gave testimony" of him. Line 257: "Dioscorus the Bishop, at that time a priest of Mount Nitria, took us----the blessed Evagrius, that is, and me". Line 365: "the holy Ammonius and Evagrius and their companions".
- Socrates VI.7, lines 17617-17618: the Tall Monks were "distinguished both for the sanctity of their lives, and the extent of their erudition".

Why: Sozomen and Palladius tie Evagrius to Ammonius and Dioscorus, two of the Tall Brothers, as close companions. The old "his circle of thinkers" was fair synthesis. The new sentence drops the link. That leaves the Evagrius sentences with no reason to stand in a record about this force. The held sentence "He was the one who had set in order the words this force struck at" was rightly held. No vendored text says the 399-400 measures struck at Evagrius's own words.

Minimal fix: "So he never saw the fight that later scattered the Tall Brothers. Two of them, Ammonius and Dioscorus, had been his close companions in the desert."

### 8. NON-BLOCKING. desert.force.origenist-controversy, description

Record words: "We have no first-hand account from anyone in the semi-anchoritic strand of how they lived through the expulsion. Cassian, who was at Scete, tells first-hand only how the bishop's letter was received there."

Source: Cassian, Conference X.2, cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, lines 35995-36001 ("this letter was rejected also by those who were living in the desert of Scete ... except Abbot Paphnutius the presbyter of our congregation"). The limit is true. I searched the Lausiac History (Dioscorus, Ammonius, Theophilus: lines 241, 251, 257, 365, none on the expulsion), the Budge sayings and Cassian, and found no first-hand telling of the expulsion. Socrates VI.7-9 and Sozomen VIII.11-14 are later tellers.

Why: "We have no ... account" frames the limit as what we hold, which the world's 2026-12-16 ruling asks the voice to avoid. The record is etic, so this is not a gate failure.

Minimal fix: "No monk of the semi-anchoritic strand tells first-hand how they lived through the expulsion. Cassian, who was at Scete, tells first-hand only how the bishop's letter was received there."

### Checked and found sound

- martyrdom-unavailable: "Athanasius links this to martyrdom once, for Antony alone" (I searched every "martyr" in lines 30986-33600: sections 46, 47 and the speech at line 33146; OG-51 kept). "On that reading, the total confrontation moved ..." correctly marks the wider succession as inference (OG-51). The new locus lines are correct.
- melitian-rivalry: "a rival church body in Egypt" (Sozomen II.21, lines 29606-29627, "they only dissent on questions of the presidency of the churches"); "They had monks of their own" and manifestations[0] (Bell, cic/texts/bell_jews-christians-egypt-meletian-papyri_1924.txt, lines 3897-3917, "to the Priors of the monastery of monks called Hathor"; lines 3520-3530, "the life of the Meletian monks"); "In this world's years" (Bell, lines 3389-3404, traces Meletian monks to 512 and later); "for his own purposes" and "deliberate" were rightly removed (they rest only on Brakke, consult-only). Naming Bell in an etic manifestation is allowed. The held "Much of our written picture ..." was rightly held: no vendored text ties the wider writings to Athanasius.
- oral-to-written-shift: "Evagrius set down in a hundred chapters what the elders had taught him to say to others" (Praktikos prologue 9, cic/texts/evagrius_praktikos_dysinger.txt, lines 163-164). The words "[the elders]" there are the translator's bracket, but the same paragraph opens "concerning the holy habit and the teaching of the elders" (line 163), so the reading is fair. The held manifestations[2] (Syriac and Armenian transmission, Nilus, 553) was rightly held: the only vendored words on it are an editor's endnote (Lausiac History note 255, line 1149, "suppressed for their Origenistic tendency"; "material in Syriac and Armenian"), which is an editor's word, not an ancient text.
- origenist-controversy: "he called many bishops together. They condemned the books of Origen." (Socrates VI.10, lines 17893-17899). "at Alexandria" rests only on the NPNF heading to Jerome's Letter XCII (cic/texts/npnf206_jerome-principal-works.xml, lines 19801-19802); Sozomen VIII.14 (line 43496-43497) says only that Theophilus "wrote to the bishops of every city, condemning the books of Origen". Removing the place was right. "Monks who held it were called anthropomorphites" (Cassian X.2, line 35971; Socrates VI.7, "Anthropomorphitae"; Sozomen VIII.11, "Anthropomorphists", line 43437). "monks who followed Origen" (Socrates VI.7, "being followers of Origen", line 17675).
- scriptural-address: Life 2, lines 31243-31249 ("as though God had put him in mind of the Saints, and the passage had been read on his account, went out immediately"); Budge sayings 22 (line 98), 202 (line 468), 124 (line 1622), 143 (line 1658) each have an elder answer with "It is written" or a Gospel verse. "often" is fair. The narrowing from "how this world engages scripture generally" is right (Budge saying 624, line 2782, reads by allegory).
- village-ascetic-culture: Life 3-4, lines 31276-31297 ("there was then in the next village an old man who had lived the life of a hermit from his youth up"; "the good men whom he visited", none named). Removing "this corpus's own thinness on named forerunners" was right: Jerome's Life of Paulus prologue (npnf206, lines 29750-29753) names Paul of Thebes as a forerunner on the word of Amathas and Macarius.

### Consistency

- Within the set: the Origen condemnation is told in origenist-controversy as bishops Theophilus called together, matching Socrates VI.10. The martyrdom link is told for Antony alone, matching OG-51. Socrates is cited in two records, in two scopes (Book I and Book VI); see finding 4.
- melitian-rivalry and origenist-controversy both say that Theophilus or Athanasius drew charges from Melitians or monks. Each rests on its own passage, and the two do not clash.
- No record in the set tells the eight thoughts, discretion, Pachomian numbers, Kellia, the women in Palladius, or the Messalian charge.

## Dates to restore

None. No AD year or span was removed or changed solely because it rests on an editor's dating. Two things come close but do not qualify:
- In oral-to-written-shift, manifestations[2] held "the separate 553 condemnation". It was held as a whole claim that rests on no vendored text, not for its date.
- In melitian-rivalry, "Throughout their active life" became "In this world's years". This was a universal that Bell contradicts (lines 3389-3404), not a date.

Every year the fixers kept (303-311/313; c. 311-313; 399; 400; January 399; "up to a century or more") still stands as it did.

## Rulings on the fixers' unsettled items

- martyrdom-unavailable, dates "303-311/313" and "c. 311-313": these are editor dates (endnote at line 32367, "a.d. 303-311"). Left by rule. Awaiting the lead.
- martyrdom-unavailable, divergence_note says no vendored source carries the end of persecution: this is a policy item (confidence field). See "For the project lead".
- melitian-rivalry, name field "doctrinally distinct rival ascetic movement": stretch. Sozomen II.21, lines 29624-29627: "they only dissent on questions of the presidency of the churches, while the Arians hold the same opinions concerning God as Arius." Bell (lines 3380-3388) traces doctrinal drift only in later centuries ("the heretical tendency of the later Meletians"). Minimal true rewording: "The Melitian schism as a lasting rival church body with monks of its own [2A - ongoing/external]".
- melitian-rivalry, source record kind (nepheros-archive, brakke-athanasius, unvendored kind): policy. Left as they are, none removed.
- melitian-rivalry, divergence_note still names Nepheros as the Layer 1 basis: policy (confidence field).
- oral-to-written-shift, manifestations[0] "up to a century or more": editor dating (source record "5th-6th c."). Left by rule.
- oral-to-written-shift, sources[1] locus (Lausiac History "c. 419-420 ..."): unvoiced locus; policy.
- origenist-controversy, dates 399, 400, "That same year", "January 399": editor dates (Cassian X.2 endnote at lines 35967-35968; Jerome Letter XCII heading at line 19801). "January 399" rests on no vendored text: Lausiac History XXXVIII gives only his age, fifty-four (line 455). Left by rule.
- origenist-controversy, name field "scattering the semi-anchoritic strand's intellectual leadership": fair. Socrates VI.7, lines 17614-17618, makes the Tall Monks superintendents "over the monasteries in Egypt" and "distinguished ... for the extent of their erudition". Sozomen VI.30, line 39636, says Ammon "had read the works of Origen". Lausiac History XI, line 243-251, says Ammonius was "exceedingly learned". The dates in it fall under the dates rule.
- origenist-controversy, divergence_note "Documented as to the 400 synod": policy (confidence field).
- village-ascetic-culture, description fails the readability gate: the content is supported (Life 3-4, as above). Readability is a matter for the build thread and the lead.

## Second read of unchanged records

The unchanged list (desert_R6_unchanged.txt) is empty. No second read was possible.

## For the project lead

- Whether an AD year may be voiced when only an editor or the standard chronology gives it remains open. In this set it touches martyrdom-unavailable (303-311/313; c. 311-313), oral-to-written-shift ("up to a century or more") and origenist-controversy (399; 400; January 399).
- martyrdom-unavailable, divergence_note says the build "carries no dedicated vendored ... source specifically on the persecution/toleration". Socrates I.2 (npnf202, lines 1966-1972, "relieving the Christians from persecution, recalling those who were in exile") is vendored and registered. The note is untrue, but confidence fields were outside this pass.
- Whether the record-talk rule (finding 6, finding 8) reaches etic force records is not stated in the brief. I marked both NON-BLOCKING.
- The Socrates source record's scope line (finding 4) no longer matches how the world cites it.

## For the build thread: same fault elsewhere

The fixers' notes in this set name no other record outside the set with the same fault.

## What was searched

- Every diff between base and HEAD for the six records, each record whole, and each notes file in Build/Ministry/Operations/Audits/records_full_read_2026-12-20/desert/.
- Life of Antony (npnf204): sections 2-4 (lines 31234-31312), 8-13 (31440-31600), 46-47 (32360-32400), 68 and 89; every "martyr" from line 30986 to 33600; combat words in 31440-31600.
- Socrates I.27 (4940-4952), VI.7 (17610-17695), VI.9 (17788-17800), VI.10 (17876-17900); every "Evagrius" in npnf202.
- Sozomen II.21 (29604-29628), VI.30 (39609-39665), VIII.11 and VIII.14 (43425-43500).
- Athanasius, Apology against the Arians 67 (25078-25092) and Festal Letter IV (65552-65559).
- Bell (lines 3380-3405, 3515-3532, 3893-3920).
- Cassian, Conference X.2 (npnf211, 35960-36003).
- Jerome, Letter XCII heading (npnf206, 19790-19815) and Life of Paulus prologue (29744-29754).
- Praktikos prologue (evagrius_praktikos_dysinger.txt, 150-170).
- Budge sayings lines 98, 158, 170, 178, 344, 372, 468, 604, 620, 926, 1210, 1524, 1622, 1658, 2438, and counts for Syncletica and Theodora.
- Lausiac History: every "Evagrius", and chapters X-XI (239-257).
- "melit|meleti" counts in every vendored file the world's source records name.
- Source records for Bell, Socrates and Sozomen (kind and scope).

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 17 revise and 2 pass across the 19 files, with 41 blocking findings. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 2cec904c), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/desert/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Three things the build thread did itself after the fix round and before the commit. First, its fix brief had told the fixers that every `sources` entry needs a `license` line, though at the base many entries had none; the fixers therefore added license lines widely. The lines on entries for vendored public-domain sources and for the Praktikos (cc-by-4.0) agree with the source records and stay. The 14 lines reading `in-copyright-consultation` on entries for unvendored sources were a value taken by analogy from other worlds; they were taken out again, so those entries stand as at the base. Second, part 1 finding 6 was optional and the fixer applied it: two sentences on Abbot Piamun's "living martyrs" (Conference XVIII.7) in `desert.dw.death-wish`. They were taken out again, because they bear on OG-51 and that is the project lead's to weigh; the passage does say what they said. Third, part 19 finding 1 (`desert.quote.three-years-a-servant`, `modern_lens_note`) had not been applied; the build thread applied it in the reviewer's words.

Dates. One date was listed to restore (part 16, "second-century" in `desert.quote.never-kneel-saturday-to-sunday`) and it stands again as at the base. Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry for this read. Items under "For the project lead" were left as they are and are carried there too. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
