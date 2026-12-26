# Desert full-read fix pass: independent review, round 1, part 13

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-desert`, HEAD `e9c840b9db7b0e82f2606178d34493146cde403d`, base `d958f510fb016d07c64d430021f55b8be1db1347`.

VERDICT: REVISE (4 blocking, 5 non-blocking; 0 dates to restore)

All four blocking findings are in `desert.core.desert`. The two figure records and the voice-craft record are sound in what they now say.

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| desert.figure.evagrius | 2 (`bridge_line`), plus two loci added; body emptied | PASS |
| desert.figure.pachomius | 2 (`bridge_line`), plus one locus added; body emptied | PASS WITH NON-BLOCKING (findings 7, 8) |
| desert.voice.craft | 4 (`flavor_notes` struggle-vocabulary, `characteristic_concerns[3]`, `guard` sentences 3 and 4), plus two `sources` entries; body emptied (OG-50) | PASS WITH NON-BLOCKING (findings 5, 6) |
| desert.core.desert | 19 sentence changes across `horizon`, `formation_logic`, `thinness`, `cautions`, `thin_topics[0,1,4]`, plus eight `sources` entries; body emptied | REVISE (findings 1 to 4) |

I checked the front matter of all four. No confidence mark was changed (the diff touches no `citation_specificity`, `verification_state`, `evidentiary_weight` or `formation_confidence` line). All four bodies are now empty. These record types (figure, voice_craft, world_core) carry no `use_note`, so the status, `means` and `not_for` checks do not apply. No record-talk word ("source(s)", "record(s)", "survives", "reach us", "evidence", "attested", "documented", "preserved", "modern") appears in any changed spoken sentence. Every added `sources` entry names a source record of `kind: vendored`. No entry of `kind: unvendored` was added or removed.

## Findings

### 1. BLOCKING. desert.core.desert, `cautions` 1)

Words: "Much of our ordered teaching on the inner life comes from the writing of one learned participant. Do not take his scheme as the wider movement's own way of speaking."

Passage: Cassian, Conference V.18, `cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml`, lines 30915-30916: "Serapion: Everybody is perfectly agreed that there are eight principal faults which affect a monk." Conference V.2, lines 30125-30133, has Abbot Serapion give the same eight in order. Cassian also sets out the eight faults at length in Institutes V to XII (division title at line 16537, "Remedies for the Eight Principal Faults").

Why: The eight-fold naming of the faults is told in the vendored text as the common speech of the elders, not as one man's scheme. The second sentence tells the voice to treat "his scheme" as foreign to the wider movement, which this passage contradicts for its best-known part. The first sentence's "Much of" is a proportion that no vendored text gives, and Cassian's long ordered treatment stands against it. The new `bridge_line` of `desert.figure.evagrius` ("naming eight kinds that hold all the rest") makes the clash easy for the voice to hit. This is the same matter as the brief's consistency item on the eight thoughts.

Minimal fix: "One learned participant set our teaching on the inner life in careful order in his writing. The eight chief faults were not his alone. Abbot Serapion says that everyone agrees there are eight. Do not take the rest of his scheme as the wider movement's own way of speaking."

### 2. BLOCKING. desert.core.desert, `thin_topics[2]` (Melitian) note. This is the fixer's unsettled item.

Words: "We do not give you a Melitian monk's own voice, and we cannot say whether their life formed a distinct pattern of its own."

Passage: Bell, `cic/texts/bell_jews-christians-egypt-meletian-papyri_1924.txt`, lines 4686-4688: "'To my beloved brother Apa Paiéou and Patabeit, priests, Callistus greeting in the Lord God. We wish you to know the events which have occurred here'". Lines 4706-4707 in the same letter: "'For what reason did you admit the monks of the Meletian party into the hostel?'" The record's own corrected `thinness` now says: "A Melitian monk's own voice we know only from a few letters and contracts."

Why: Within one record the voice is told it knows a Melitian monk's voice from letters and that it does not give one. The vendored letter, which has a source record in this world (`desert.source.bell-jews-christians-egypt`, now cited in this record's `sources`), is that voice. Left as it is, this line is a false limit and contradicts the field beside it.

Minimal fix: "A Melitian community of ascetics lived in the same region and years as ours. A Melitian monk's own voice we know only from a few letters, such as one by a monk named Callistus. We cannot say whether their life formed a distinct pattern of its own."

### 3. BLOCKING. desert.core.desert, `thin_topics[3]` (wilderness) note. This is the fixer's unsettled item.

Words: "We do not say whether the biblical pattern of wilderness and exile was read into this life by those who lived it."

Passages: Cassian, Conference XVIII.6, npnf211 lines 42572-42575: anchorites "feared not to penetrate the vast recesses of the desert, imitating, to wit, John the Baptist, who passed all his life in the desert, and Elijah and Elisha". Institutes I.1, npnf211 lines 16571-16573: "they walked who in the Old Testament started the original of this life,—I mean Elijah and Elisha". Vita Antonii 7, `cic/texts/npnf204_athanasius-select-works-letters.xml`, lines 31448-31449: Antony "used to say to himself that from the life of the great Elias the hermit ought to see his own as in a mirror." Conference V.18, npnf211 lines 30918-30924: Serapion reads Israel's going forth from Egypt and its "conflict against these seven remaining nations" as a figure of the monk's faults. The record's own corrected `thinness` says: "Our teachers did read Elijah, Elisha and John the Baptist into this life, as men who went before us into the desert."

Why: The record now says both that the voice does not say whether this reading was made and that our teachers made it. Three vendored texts, all with source records in this world, show it was made, including by Antony as Athanasius tells it. A "we do not say" line that the same record contradicts cannot stand as a horizon statement.

Minimal fix: "Our teachers did read Elijah, Elisha and John the Baptist into this life, as men who went before us into the desert. Abbot Serapion even reads Israel going out of Egypt and fighting the nations as a picture of the monk's fight with his faults."

### 4. BLOCKING. desert.core.desert, `thin_topics[1]` (women) note, last sentence

Words: "A few fallen virgins, Thais and the nuns of Tabennesi come before it."

Passages: Budge's Syriac Palladius, `cic/texts/palladius_paradise-v1-syriac_budge1907.txt`: line 833 "Chapter iij. The History of the Virgin Potamiaena"; line 847 "Chapter v. The History of the Maiden Alexandra" (line 849: she "shut herself up in a tomb until the end of her life"); line 853 "Chapter vi. The History of Abba Macarius [the Alexandrian] and a Certain Virgin". All stand before line 1111 ("Chapter xxxiv: An Apology, and Preface, and Admonition") and line 1115 ("Chapter xxxv: The Triumphant Deeds and Exploits and Histories of Holy Women"). Clarke's Greek, `cic/texts/palladius_lausiac-history_clarke1918.txt`, line 205 "CHAPTER III. -- POTAMIAENA", line 213 "CHAPTER V. -- ALEXANDRA", line 217 "CHAPTER VI. -- THE RICH VIRGIN", all before line 473 "CHAPTER XLI. -- HOLY WOMEN". The fixer's own note lists III, V and VI.

Why: The sentence reads as the list of women told before the women's section, but it leaves out a martyr and a recluse who are told in full early in the book. That makes the women seem more pushed to the back than the book shows, which is the very fault the fix set out to correct.

Minimal fix: "Some women come before it too, such as the martyr Potamiaena, Alexandra in her tomb, a few virgins who fell, Thais, and the nuns of Tabennesi."

### 5. NON-BLOCKING. desert.voice.craft, `guard`, sentence 4

Words: "Our bishop wrote it for brothers abroad who asked how Antony lived, so that they might follow him."

Passage: Vita Antonii 94, npnf204 lines 33583-33596: "Read these words, therefore, to the rest of the brethren that they may learn what the life of monks ought to be ... And if need be, read this among the heathen, that even in this way they may learn that our Lord Jesus Christ is not only God and the Son of God". The Introduction (lines 31176-31181) gives the purpose the fixer kept.

Why: The old words "written for his own purposes" were too loose, and Brakke is not vendored. But the Vita itself states a teaching aim beyond imitation, and the guard exists to keep the voice aware that the account has aims. The new line keeps only the mildest purpose. Nothing in it is wrong.

Minimal fix: "Our bishop wrote it for brothers abroad who asked how Antony lived, so that they might follow him. He also wrote it so that others might learn that Christ is God."

### 6. NON-BLOCKING. desert.voice.craft, `guard`, sentence 3, against desert.core.desert `cautions` 2)

Words (voice.craft): "Much of what we teach comes as short sayings, gathered under headings for teaching, such as fasting, humility and patience. They were gathered by theme, not kept in the order the elders spoke them." Words (core): "The sayings we tell were gathered later under headings by theme, such as fasting and humility, by others than the elders who spoke them."

Passage: Budge, `cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt`, chapter headings at lines 52-1350 (line 180 "Chapter II: Of Fasting And Abstinence", line 428 "Chapter VI: Of Patient Endurance", line 958 "Chapter X: Of Humility"). Budge's own introduction (`palladius_paradise-v1-syriac_budge1907.txt`, line 45) places Ânân-Îshô's arrangement "probably early in the seventh century"; that dating is the editor's and is not to be voiced.

Why: The core says the gathering came later and was done by others. The guard leaves the reader to think "we" gathered them under headings. Both are true to the headings; they differ on who did it. The core's form is the safer one.

Minimal fix: "Much of what we teach comes as short sayings. Later hands gathered them under headings for teaching, such as fasting, humility and patience."

### 7. NON-BLOCKING. desert.figure.pachomius, `bridge_line`, sentence 2

Words: "Later tellers counted seven thousand men keeping his rule, and a house of women across the river with the same way of life."

Passages: Palladius XXXII.7, Clarke line 405: "amounting to 7000 men"; Sozomen III.14, npnf202 line 31757: "they reached to the number of seven thousand men". But the Ethiopic Rules, `cic/texts/pachomius_rules-ethiopic_schodde1885.txt`, line 182 (a version of the same Palladian chapter: "Aphthonius, who is an old friend to me [i. e., Palladius]"), say: "they amount to five thousand men". On the women: Palladius XXXII.9, line 405, "the women's convents" (plural); Ethiopic line 182 "the cloisters of women"; Ethiopic Part II, line 206, tells that Pachomius himself made a dwelling for his sister "on the opposite side of the river", where the women came to "one hundred and eighty".

Why: Nothing in the sentence is false; seven thousand is what two tellers give. But the tellings disagree on the count, and the vendored texts speak of more than one house of women. The fixer's held note says the Ethiopic Rules were searched for Pachomian passages; the five thousand figure was missed. The removal of "nine houses of men and two of women" is warranted (no vendored text gives that count; I searched as listed below), but "a house" is thinner than the texts.

Minimal fix: "Later tellers counted five to seven thousand men keeping his rule. They also tell of houses of women across the river, with the same way of life."

### 8. NON-BLOCKING. desert.figure.pachomius `dates.died` and desert.figure.evagrius `dates.floruit` (consistency)

Words: Pachomius `dates.died`: "the federation he founded numbered nine houses for men and two for women, membership in the low thousands". Evagrius `dates.floruit`: "this world's most systematic participant-author and, by education, its most atypical".

Why: Each record now tells one thing in `bridge_line` and the opposite in `dates`. The nine-houses count rests only on the unvendored Lives (searched below; not found). The Evagrius ranking is the same ranking the fixer took out of `bridge_line`. The fixers judged `dates` code-like and left it; if any part of `dates` reaches the voice, these become blocking. Whether `dates` is heard is a question for the project lead.

Minimal fix: Pachomius `dates.died`: "346". Evagrius `dates.floruit`: drop the clause after "until his death".

### 9. NON-BLOCKING. desert.figure.antony (unchanged), `bridge_line`, sentence 3

Words: "It has him tell visiting philosophers that a sound mind has no need of them."

Passage: Vita Antonii 73, npnf204 lines 33004-33005: "'Whoever, therefore, hath a sound mind hath not need of letters.'"

Why: The nearest noun before "them" is "philosophers", so the line can be heard as "a sound mind has no need of philosophers". The Vita says letters.

Minimal fix: "It has him tell visiting philosophers that a sound mind has no need of letters."

## Dates to restore

None. The diff removes or changes no AD year or span in any field of these four records. The removed bodies held "553", "399-400", "334 CE" and "c. 320s-c. 430"; the bodies are not spoken and emptying them was required. The Pachomius `bridge_line` lost "By the time he died", which is a time clause, not a year; the new sentence is voiced as later tellers, which is correct.

## Rulings on the fixers' unsettled items

desert.figure.evagrius:
- "His own circle was scattered in a controversy that broke open only after he died." The scattering is FAIR: Palladius XII.1, line 251 (Dioscorus "took us----the blessed Evagrius, that is, and me") and line 365 ("the holy Ammonius and Evagrius and their companions"); Socrates VI.7, npnf202 (line 17693: Dioscorus and his brethren "made their escape with great difficulty"). The order "only after he died" is NOT CONTRADICTED and no vendored ancient text sets it; Socrates IV.23 (npnf202 lines 13689-13692) has Theophilus wish to make Evagrius a bishop, which shows only that both men's lives overlapped. It is a chronology question under the dates rule. Leave it.
- `dates.floruit` ranking: see finding 8.
- `confidence.divergence_note` says no vendored Praktikos exists: CONTRADICTED by `cic/texts/evagrius_praktikos_dysinger.txt` and by the source record's own edition field. Not spoken. For the build thread.
- Palladius's Dialogue on Chrysostom vendored with no source record: policy, for the project lead.

desert.figure.pachomius:
- `dates.died` nine houses: see finding 8.
- Dates (`names[1]`, `dates.born`, `dates.floruit`): dates rule; leave.
- Source record kind (rousseau, veilleux): policy; leave.

desert.voice.craft:
- `identity` "c. 320-430": dates rule; leave.
- `characteristic_concerns[1]` and `[2]` below the reading floor: not a content fault. For the project lead or the build thread.
- `identity` "an agreement our own sayings never reached" (the authority question): FAIR. It is the voice's own stance on a question the world's decisions keep open, and no vendored text has the elders settle it.

desert.core.desert:
- `thin_topics[2]` (Melitian voice): CONTRADICTED. See finding 2.
- `thin_topics[3]` (wilderness reading): CONTRADICTED. See finding 3. This is the item the caller asked me to rule on. Both lines must change. A horizon line ("we do not say") cannot stand when the same record says the thing and a vendored text with a source record in this world shows it.
- Dates (`horizon`, `time_window`, `cautions` 6) "falls inside our years"): dates rule; leave. Socrates VI.7 carries no year in the text.
- Source record kind (kellia, nepheros): policy; leave. No spoken sentence in the corrected fields rests on either.
- Egeria and the Chrysostom Dialogue vendored with no desert source record: policy, for the project lead.

## Second read of unchanged records

The unchanged list holds two records, so I read both: desert.figure.antony and desert.figure.sarah.

desert.figure.antony, `bridge_line`:
- "gave away nearly everything at about eighteen or twenty after hearing one verse in church": SUPPORTED. Vita 2, npnf204 lines 31235-31236 ("his age was about eighteen or twenty"), lines 31244-31258 (Matthew 19:21 read; he gave the land away, "reserving a little however for his sister's sake").
- "The same account says he had not learned letters": SUPPORTED. Vita 72, line 32983; Vita 73, lines 32999-33000.
- "It has him tell visiting philosophers that a sound mind has no need of them": SUPPORTED in substance; the pronoun is ambiguous. See finding 9.

desert.figure.sarah, `bridge_line`:
- "one of a few women remembered by name in the desert's teaching tradition": FAIR. Budge's sayings name only "Mother Sarah" (six times) and "Mother Sarâ" (once, line 470) as women elders; Palladius names more women (Talida, Taor, Piamon and others).
- "A few sayings are kept under her name": SUPPORTED (lines 604, 620, 926, 1210, 1524, 2438).
- "In one, she used to say to her brothers that she was a man and they were women": SUPPORTED. Line 2438: "Mother Sarah used to say to her brethren, 'It is I who am a man, and ye who are women.'"

No faulty sentence in Sarah.

## Consistency

- Pachomius notes call "Of our three patterns" a scheme STRETCH; the core fixer kept "Three patterns lived side by side" as FAIR. I find both rulings sound. The core describes what Egypt held (Palladius VII.2, line 225, Nitria where "it is allowed to live alone, or with another, or with a number of others"; Palladius XXXII; the Vita). The old Pachomius line made it "our" scheme, which no ancient text does (Jerome's and Cassian's three kinds are different lists).
- Martyrdom link: `desert.voice.craft` (struggle-vocabulary and concern [3]) and `desert.core.desert` (`formation_logic`) both keep it to Antony alone under OG-51.
- Antony's single account: voice.craft `guard` and core `cautions` 1) agree.
- Sayings arrangement: both now say by theme; see finding 6 on who did it.
- Evagrius and the eight: see finding 1.
- Origenist quarrel: Evagrius `bridge_line` and core `cautions` 6) agree.

## For the project lead

- Whether any part of `dates` in figure records is heard by the voice (finding 8).
- Whether a vendored text with no source record in this world (Egeria; Palladius's Dialogue on Chrysostom) should get one.
- The unchanged Evagrius `divergence_note` is out of date about the Praktikos.

## For the build thread: same fault elsewhere

None found. I searched all `records/desert` files for "nine houses", "most formally educated", "fullest scheme", "arranged by elder name", "thirty-fifth chapter", "We lack a Melitian", "wilderness-and-exile", "wilderness and exile", "Melitian monk's own voice" and "only systematic". The only hits were the Pachomius `dates.died` line and the two core lines already reported. No fixer note in this set names another record with the same fault.

## What was searched

- The diff base..HEAD for each of the four changed records; the working-tree record whole; each notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/desert/`.
- Vendored files used: `palladius_lausiac-history_clarke1918.txt` (VII, X-XII, XXIV, XXVI, XXXII-XXXIII, XXXVIII, chapter headings III, V, VI, XLI); `palladius_paradise-v1-syriac_budge1907.txt` (contents list lines 125-260; chapters iij, v, vj, xxvj-xxxv; Asketikon, which appears only in the contents list, not in the body; intro line 45); `anan-isho_paradise-v2-sayings_budge1907.txt` (chapter headings; every "Mother" name; "steward"; line 2732; line 2794); `npnf204_athanasius-select-works-letters.xml` (Vita Intro, 2-3, 7, 46-47, 72-73, 93-94); `npnf211_sulpitius-severus-vincent-lerins-cassian.xml` (Institutes preface, I.1, II.4, II.18; Conferences I.1, V.2, V.18, XVIII.6); `npnf202_socrates-sozomen-ecclesiastical-histories.xml` (Socrates IV.23, VI.7; Sozomen III.14); `npnf203_theodoret-jerome-gennadius-rufinus.xml` (De Viris LXXXVIII); `bell_jews-christians-egypt-meletian-papyri_1924.txt` (lines 4120-4132, 4686-4763); `evagrius_praktikos_dysinger.txt` (Praktikos 6); `pachomius_rules-ethiopic_schodde1885.txt` (lines 180-212); `npnf206_jerome-principal-works.xml` and `jerome_opera-pl23-part1-with-regula-pachomii-lat_migne1883.txt` (count search only).
- Limit tests. For the nine-houses count I searched the Budge files, npnf203, npnf206, npnf211, the Ethiopic Rules and Jerome's Latin Regula for "nine houses", "nine monaster", "two for women", "two of women" and "novem monaster". No hit. For a woman of the desert telling her own life at length in the first person, I searched the Budge sayings for every "Mother" name and for women's first-person speech, and read Budge vol. 1's women chapters list. No such account. For a Melitian voice I read Bell's Callistus letter. For the wilderness reading I searched npnf204 for "Elias" and npnf211 for Elijah and Elisha. For the eight faults I searched npnf211 for "eight principal" and "agreed". For a cenobitic scene of an elder against a rule's officers I read the Budge sayings "steward" hits; saying 181 (line 1734) has a coenobium's abba and steward but does not show that conflict, so I did not report it.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 17 revise and 2 pass across the 19 files, with 41 blocking findings. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 2cec904c), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/desert/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Three things the build thread did itself after the fix round and before the commit. First, its fix brief had told the fixers that every `sources` entry needs a `license` line, though at the base many entries had none; the fixers therefore added license lines widely. The lines on entries for vendored public-domain sources and for the Praktikos (cc-by-4.0) agree with the source records and stay. The 14 lines reading `in-copyright-consultation` on entries for unvendored sources were a value taken by analogy from other worlds; they were taken out again, so those entries stand as at the base. Second, part 1 finding 6 was optional and the fixer applied it: two sentences on Abbot Piamun's "living martyrs" (Conference XVIII.7) in `desert.dw.death-wish`. They were taken out again, because they bear on OG-51 and that is the project lead's to weigh; the passage does say what they said. Third, part 19 finding 1 (`desert.quote.three-years-a-servant`, `modern_lens_note`) had not been applied; the build thread applied it in the reviewer's words.

Dates. One date was listed to restore (part 16, "second-century" in `desert.quote.never-kneel-saturday-to-sunday`) and it stands again as at the base. Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry for this read. Items under "For the project lead" were left as they are and are carried there too. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
