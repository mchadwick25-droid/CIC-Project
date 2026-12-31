# Review of the syr sibling fix pass, round 1, part 1 (2026-12-20)

Reviewer: independent Opus review, round 1

VERDICT: REVISE. 10 blocking findings, 6 non-blocking findings, 18 rulings on the fixers' unsettled items (4 of them passed to the project lead).

Repo `/home/claude/cic-project`, branch `claude/records-stretch-fix-2`, HEAD `a6d875b8`, diff base `64292916`. The fast gate `python -m engine.m10.cli records syr` passes at HEAD. Nothing in the repo was changed by this review except this file.

## Records reviewed

| Record | Sentences changed (spoken and other fields) | Checked against | Result |
|---|---|---|---|
| syr.contested.qyama-structure | 3 field edits (concedes, held_against[0], held_against[2]), 1 locus, status, body cut | npnf213 25797-25808, 25835-25853, 25962-26007; Hallock 57; NPNF and Hallock searched for desert, wilderness, monaster, cloister | Fair. Non-blocking finding 12 |
| syr.demo.woman-authority | Representative turn rewritten (8 sentences), divergence note, 5 loci, body cut | npnf213 25835-25853, 25925-25951, 14350-14370, 15480-15496; Hallock 57 | Pass. Every new sentence stands on its passage |
| syr.demo.someone-like-me | 4 sentences in the turn, 2 loci, body cut | npnf213 27415-27440; revised syr.dw.unsettled; Mitchell prose refutations 1045 | Changed sentences fair. Blocking finding 9 (unsettled item), non-blocking finding 11 |
| syr.force.qyama-commitment | description sentence 1, manifestations[1], 1 locus added, body cut | npnf213 25797-25808, 25835-25853, 26808-26811, 28555-28561; Hallock 62 | Changed sentences fair. Non-blocking finding 13 |
| syr.limit.f5-women-own-words | statement (1 sentence), why_sources_cannot_answer, divergence note, means, 2 loci, status, body cut | npnf213 15491-15494, 25835-25853; author fields of all 45 syr source records | Pass. Ruling on its unsettled limit: supported |
| syr.story.choirs-tradition | text (1 sentence), telling (opening and a new closing paragraph), means, 1 source added, status, body cut | Chabot 32105-32115, 32380-32430; the source record syr.source.synodicon-orientale-chabot; Sozomen III.16 (npnf202 32083-32102); Eusebius editor's note (npnf201 9459-9462) | REVISE. Blocking findings 1 and 2 |
| syr.story.qyama-morning | text and telling (choir and home sentences cut), means, tier note, contrast, retrieval, 1 source swapped, status, body cut | npnf213 25797-25808, 25843-25846 | REVISE. Blocking finding 3 |
| syr.term.ihidaya | plain_meaning, quick_meaning, all four senses, means, 2 not_for lines, false_friend, retrieval, 4 loci, status, body cut | npnf213 25835-25853, 25925-25951, 21861-21916, 26808-26811, 28555-28561; Hallock 62; Parisot 18070-18080; whole cic/texts searched for the Syriac word | Pass on the spoken fields. Non-blocking finding 15 |
| syr.term.madrasha | senses.informational, means, status, body cut | npnf213 (whole Ephrem part) for "choir", "acrostic", "madrash"; Mitchell 110-116 | Changed words fair. Blocking finding 10 (unsettled item) |
| syr.source.aphrahat-select-demonstrations | body cut only | npnf213 26808-26811, 28555-28561; Parisot 18149-18152 | Pass |
| syr.voice.craft | 3 concerns, guard (2 sentences), 7 voice_and_stance paragraphs, body cut | npnf213 25730-25853, 25929-25931, 21878-21880, 27415-27470, 28525-28567; Hallock 57, 62; addai 65, 219-221; Chabot 16155-16172, 17637-17722; Bar Hebraeus 1676-1681, 1862-1886, 2468-2522; Parisot 36235-36260; in-window texts searched for "catholic" | REVISE. Blocking findings 4, 5, 6, 7; non-blocking 14 |
| syr.core.syriac | formation_logic, thinness, cautions 1, 4, 5, 7, 9, horizon, one thin_topics note, 8 loci, body cut | Hallock 62; npnf213 25797-25853; anf08 68333-68338, 68430-68443, 68550-68560, 68606-68612, 68955-68975; Mitchell 917, 991, 1045; Sozomen III.16; Chabot 16155-16172; Parisot 33095-33111; Chronicle of Edessa 40-56; Ephrem part of npnf213 searched for women or virgins singing | REVISE. Blocking finding 8 |
| records/worlds/syr.yaml (topics only) | 2 topic notes | Hallock 38-40; npnf213 22389-22393; Mitchell 295; anf08 68430-68612 | Pass |
| syr.source.ephrem-nisibene-hymns | none (diff is empty, confirmed) | npnf213 spellings of the bishop's name | Confirmed unchanged. Ruling: fair |

Front matter: no confidence mark was raised in any record (diffs show only divergence-note wording changing). `use_note.status` is `provisional` in every changed record that has a use note. Every changed record has an empty body. `use_note.means` is one sentence and `not_for` has at most four lines in each. A scan of the spoken fields of all twelve changed records for record-talk words found none. (`syr.term.madrasha` `senses.evidential` says "record" and "attested", but that field is not spoken and was not changed.)

## Findings

### 1. BLOCKING. syr.story.choirs-tradition, `sources`, `text` and `telling`: the 676 canon is cited under the record for the synod of 410
- Record's words: `telling` "Later still, a synod of bishops told the daughters of the covenant to learn the psalms and keep the church's office. They were to recite their hymns at burials and on vigils." The new source entry is `syr.source.synodicon-orientale-chabot`, locus "Synod of Mar George, Canon IX ...".
- What I read: the source record `records/syr/source/syr.source.synodicon-orientale-chabot.md` defines its `work`, which is a spoken participant label shown on citation cards, as "Synodicon Orientale: the acts and canons of the synod of Isaac, held in the eleventh year of King Yazdgird (410)". Its divergence note says "The later synods in the same collection (Dadisho, 424, and after) are outside the window." The canon cited is dated at Chabot line 32111: "de la 57e année de l'empire des Arabes". The shelf map (`cic/corpus-map/syriac-edessa-nisibis.yaml` 5636-5650) maps only file lines 16074-17925 (the 410 synod) for this world, as `role: context`. Lines 32386-32394 are not on the map at all.
- Why it fails: a citation card for this telling would label a canon of 676 as the acts of the synod of 410. That is a misattribution. The passage itself is read correctly (line breaks joined: "apprendre à réciter les psaumes, observer soigneusement l'office de l'église ... réciteront les hymnes derrière la civière des défunts ... qu'elles disent aussi les hymnes les jours de vigile"; Chabot's note at 32426 "Litt. : «des filles de l'alliance »").
- Minimal fix: drop the synod sentence from `text`, drop the closing paragraph of `telling`, and drop the source entry. The telling then ends with "Through the women's voices, his teaching reached the whole city, women and men alike." If the lead wants the line kept, it needs its own source record for the synod of Mar George, which a fixer may not add.

### 2. BLOCKING. syr.story.choirs-tradition, `telling`: "Bardaisan, a philosopher of Edessa's royal court"
- Record's words: "In Jacob's telling, the people of Edessa were charmed by the songs of Bardaisan, a philosopher of Edessa's royal court."
- What I read: Jacob of Serug's memra is not vendored (`syr.source.ephrem-vita-tradition`, kind unvendored), so no one can read what Jacob called Bardaisan. The only vendored mention of Bardaisan at a royal court is a modern editor's note in Eusebius (npnf201 9459-9462): "a Christian Abgar, King of Edessa, at whose court Bardesanes, the Syrian Gnostic, enjoyed high favor". A modern editor's note is never voiced. Sozomen III.16 (npnf202 32083-32102) speaks of "Harmonius, his son" and of songs, not of a court.
- Why it fails: an unsupported specific placed in Jacob's mouth.
- Minimal fix: "In Jacob's telling, the people of Edessa were charmed by the songs of Bardaisan."

### 3. BLOCKING. syr.story.qyama-morning, `telling` and `text`: the cut moved the madrasha onto the covenanters
- Record's words: `telling` "The covenanters are men and women who have taken the vow and stay unmarried. They walk through the dark streets. They will raise the madrasha, the teaching hymn." The `text` reads the same way ("walking through the dark streets. They will raise the madrasha.").
- What I read: before this pass, "They will raise the madrasha" followed the choir sentence, so "they" was the choir. Now "they" can only be the covenanters. Dem. VI.2 (npnf213 25797-25808) says the vowed "are wakeful and vigilant and sing psalms and pray". No vendored in-window passage says the covenanters sang the madrashe. The revised syr.term.qyama holds who sang Ephrem's hymns (its Held claim 1), and this pass's own core change says "No writing of ours says they sang our poet's hymns in choirs."
- Why it fails: the edit re-states the held claim in a wider form (all the vowed sing the madrasha). It was not in the record before, so the fix added it.
- Minimal fix (telling): "They walk through the dark streets. They keep watch, and sing psalms and pray. A madrasha is raised, the teaching hymn." Make the same change in `text`.

### 4. BLOCKING. syr.voice.craft, `voice_and_stance` paragraph 1: "keeps its vow among its own people"
- Record's words: "You are a teacher within the covenant order that keeps its vow among its own people."
- What I read: the revised syr.term.qyama holds where the covenant lived and has the not_for line "a claim, as settled fact, about where the covenant lived: in town, with kin, or in the desert". This pass removed "kept among our kin" and "The qyama holding our vow among kin" from the same field. Dem. VI.2 (npnf213 25806-25808) says "they dwell alone".
- Why it fails: the held "among kin" claim stays in the voice's first instruction. The sibling pass is incomplete here.
- Minimal fix: "You are a teacher within the covenant order."

### 5. BLOCKING. syr.voice.craft, `voice_and_stance`: "Ihidaya, undivided allegiance" and "The Ihidaya we are being formed toward"
- Record's words: paragraph on the vow, "Reading and vow press toward Ihidaya, undivided allegiance." Words paragraph, "The Ihidaya we are being formed toward."
- What I read: the syr.term.ihidaya notes hold "single-minded and undivided for God" (no passage read) and the one-root double sense (syr.gravity.covenant-life Held claim 1). The revised ihidaya record now defines the word only as "one who took the vow and did not marry". No vendored text calls the vowed or the solitary life "undivided allegiance", and "formed toward" the Ihidaya reads as the Christ-title sense that was held. Searched npnf213 Aphrahat (24546-28600), Hallock and the Ephrem part of npnf213 for "undivided": no hit tied to the vowed.
- Why it fails: two held claims survive in the voice's instructions.
- Minimal fix: "Reading and vow press toward the life of the solitary, the ihidaya, who took the vow and did not turn back." and "The ihidaya, the solitary who took the vow and did not marry."

### 6. BLOCKING. syr.voice.craft, three places: "twenty years" (ruling on the fixers' item)
- Record's words: `voice_and_stance` "a seat kept empty twenty years"; "We have watched a see stand empty twenty years, and our teaching was received all the same."; "Authority among us was fractured in our own time by persecution: twenty years of silence after Barba'shmin's death."
- What I read: Bar Hebraeus, `cic/texts/barhebraeus_chronicon-ecclesiasticum-vol3-lat_abbeloos-lamy1877.txt` 2481-2485, says only "Turn episcopi caput sibi constituere practermiserunt, eo quod illi quos adhuc constituerant omnes occisi fuissent." (OCR spelling as in the file) The figure stands only in the modern editors' note, 2513-2514: "In Actis additur sedem Seleuciensem post illius obitum vacasse, annos circiter viginti." The editors go on to doubt it (2515-2518, "oportet ut aedes diatiua vacaverit vel nomen alicujus patriarchs sit omisaum", OCR as in the file).
- Why it fails: a modern editors' note is voiced as our memory, and a later chronicler's report is voiced as "our own time" without marking it as later tellers'.
- Minimal fix: "Authority among us was broken by persecution. Later tellers say that after Barba'shmin was killed, the bishops set up no head, for all they had set up were slain." For the two other places: "a seat left empty after its bishops were killed" and "We have watched our head bishops slain one after another, and our teaching was received all the same." The same figure sits in syr.dw.decides, syr.force.shapur-persecution, syr.gravity.authority-ambiguity and syr.contested.papa-primacy (see For the project lead).

### 7. BLOCKING. syr.voice.craft, `voice_and_stance` polemic paragraph: "four of the twenty-three demonstrations" (ruling on the fixers' item)
- Record's words: "A real portion of our teacher's work - four of the twenty-three demonstrations - argues against Jewish practice and reading: circumcision, the Sabbath, the food laws, the dating of Passover."
- What I read: Dem. XXII.25 (npnf213 28536-28552) lists, besides Circumcision, the Passover, the Sabbath and Meats, the demonstrations on "the Gentiles, that they have entered in and become heirs instead of the original people", that "God has a Son", "against the Jews, who speak injuriously about Virginity", and "Against the Jews, who say:—'It is appointed for us to be gathered together.'" The changed syr.core.syriac caution 4 says "It fills at least nine of Aphrahat's Demonstrations. Four of them attack Jewish practice itself".
- Why it fails: "practice and reading" in four demonstrations is contradicted by Aphrahat's own list, and it disagrees with the world core in the same pass.
- Minimal fix: "A real portion of our teacher's work argues against Jewish practice and reading. At least eight of his demonstrations take it up. Four of them deal with circumcision, the Passover, the Sabbath and the food laws." (Eight is what the titles in XXII.25 show. Nine, as the core says, also counts Dem. XXI, which holds the dispute with the Jewish sage at npnf213 27415-27440.)

### 8. BLOCKING. syr.core.syriac, `cautions` 7): "In the writings we keep, that title first appears in 410"
- Record's words: "Before 410 our writings speak of bishops and their cities, not of a catholicos. In the writings we keep, that title first appears in 410, for the bishop of Seleucia and Ctesiphon."
- What I read: the shelf map, `cic/corpus-map/syriac-edessa-nisibis.yaml` 5636-5650, gives the 410 acts `role: context` and says "The synod is the Persian church's, east of the border, and it closes the Edessa-Nisibis story's window from outside." The source record syr.source.synodicon-orientale-chabot says the acts "are read as context, not as this world's own voice." The title is there: Chabot 16169-16172, "Mar Isaac, évèque de Séleucre" ... "et Ctésiphon), catholicos et archevèque de tout l'Orient" (OCR as in the file).
- Why it fails: "the writings we keep" voices the Persian church's synodal acts as this world's own kept writings. The first sentence is true: I searched the Doctrine of Addai, Hallock, the Prose Refutations, the Chronicle of Edessa, the Odes, npnf213's Aphrahat and Ephrem parts and Parisot's Aphrahat text for "catholic", and the only hits are in modern editors' matter.
- Minimal fix: "Before 410 our writings speak of bishops and their cities, not of a catholicos. The Persian church's synod of 410 gives that title to the bishop of Seleucia and Ctesiphon." The fixer copied this wording from the revised syr.term.catholicos, which has it three times (see For the project lead).

### 9. BLOCKING. syr.demo.someone-like-me, representative turn: "Our sharpest voice folded all three into a single word, deception." (ruling on the fixers' item)
- What I read: Mitchell, Prose Refutations, `cic/texts/ephraim_prose-refutations_mitchell1912-1921.txt` line 1045: "Marcion, too, and Mani and Bardaisan ... they have decided against themselves that they are preachers of Error". Line 991: "one inquiry is directed against the three of them", and Bardaisan "in the middle". I searched the Prose Refutations for "deceiv" and "decept" (10 hits). None folds the three under that word. The revised syr.dw.unsettled says the poet "said they preached Error".
- Why it fails: "sharpest" is a ranking, and "deception" is not the word in the text, so the line is a stretch with a misreported word.
- Minimal fix: "Our poet answered all three in one argument, and he said they preached Error."

### 10. BLOCKING. syr.term.madrasha, `use_note.means` "chief vehicle"; `senses.informational` "dominant vehicle" and "often acrostic" (ruling on the fixers' items)
- What I read: nothing vendored ranks the madrasha among Ephrem's forms. The NPNF introduction (npnf213 12566-12569, modern) only sorts his works into "Commentaries on Scripture, Homilies (mimre), and Hymns (madrashe)". "Acrostic" appears once in the vendored Ephrem files, in a modern editor's note on the prose discourses and one hymn signature (Mitchell 110-116). It never says the madrashe are often acrostic.
- Why it fails: `use_note.means` is spoken, and it states a ranking. "Often acrostic" is a frequency claim with no passage behind it.
- Minimal fix: means, "The madrasha is the stanzaic teaching hymn with refrain, which Ephrem used to argue the faith, sung rather than read, so that doctrine was taught as song." In senses.informational: "The stanzaic teaching hymn with refrain, which Ephrem used for theological argument, meant to be sung rather than read."

### 11. NON-BLOCKING. syr.demo.someone-like-me, `sources` locus for syr.dw.failures
- Record's words: "the anti-Jewish material: real, face to face, their words given only as our own writers set them down".
- What I read: `records/syr/doctrinal_witness/syr.dw.failures.md` `positions` still says "the anti-Jewish material is real, bitter, and preserved with no other side" and "he treated three different rivals as one deception". Its `tensions` say "no internal Christian dissent from the anti-Jewish polemic is attested".
- Why it matters: the locus describes the cited record in words that record does not say. The cited record still carries the false limit and the "deception" claim. It is outside this set.
- Minimal fix: no change here once syr.dw.failures is brought into line; otherwise use the locus "the anti-Jewish material".

### 12. NON-BLOCKING. syr.contested.qyama-structure, `held_against[0]`, and `claim` against `held_against[2]`
- Record's words: "only existence, vowed celibacy, and the discipline of fasting, watching and prayer are solidly evidenced"; claim "It had a rule ..."; held_against[2] "Demonstration 6 gives counsel and rules of conduct for the vowed".
- What I read: Hallock 57 (Dem. VII.20) gives one more structural fact: "the preachers of the Church, to warn all (who are in) the covenant of God before baptism". Dem. VI.8 (npnf213 25962-26007) is a list of rules of conduct.
- Why it matters: "only" leaves out the pre-baptismal warning. The contested "rule" now partly overlaps the "rules of conduct" the record grants. Neither field is spoken.
- Fix: "only existence, vowed celibacy, the warning given before baptism, and the discipline of fasting, watching and prayer are solidly evidenced"; and in `claim`, "It had a written rule of an order, an enclosure and ranks within it."

### 13. NON-BLOCKING. syr.force.qyama-commitment, `name`
- Record's words: "Early Institutional Commitment to the Covenant Order [1B-2 - initiating/internal]".
- Why it matters: `name` is a participant label. It carries a build code. "Early" also sits against the record's own "No text of ours says how much earlier it began." Not changed in this pass.
- Fix: "Commitment to the Covenant Order".

### 14. NON-BLOCKING. syr.voice.craft, `identity` against the new `voice_and_stance` wording
- Record's words: identity "He speaks from the Persian side alone ... Ephrem's own hymnic corpus, and the Roman-side world of Edessa it comes from, are known to him only as report carried across the frontier". New voice_and_stance "Our poet calls the lone pearl a type of the Only-Begotten." and "Our own story of Addai tells how the people of Edessa came ..."
- Why it matters: the new lines make Ephrem and the Edessan Addai story "ours" for a voice that the identity confines to the Persian side. Paragraph 1 ("That community runs from Edessa to Nisibis and the Persian towns beyond") already had this tension before the pass.
- Fix: the lead decides the voice's span. Until then, "Ephrem, the poet across the frontier, calls the lone pearl ..." and "The Edessan story of Addai tells ...".

### 15. NON-BLOCKING. syr.term.ihidaya, `senses.informational`: a limit over all their writings
- Record's words: "Neither he nor Aphrahat says that the vowed share Christ's singleness."
- What I read: the syr.gravity.covenant-life notes ("False limits corrected") call this same limit true of the vendored selections but untestable over all their writings. They replaced it with the checkable "That hymn speaks of Christ, not of the vowed", which this record's plain_meaning already uses. I read Pearl Hymn II whole (npnf213 21861-21916), and that checkable limit holds.
- Fix: "In the hymn on the pearl, Ephrem speaks of Christ, not of the vowed." (The field is not spoken.)

### 16. NON-BLOCKING. syr.core.syriac, `horizon`: "the first Christian community life we can show at Edessa" (ruling on the fixers' item)
- What I read: the Chronicle of Edessa, entry 8 (`cic/texts/chronicle-of-edessa_cowper.txt` 53), "they destroyed the temple of the church of the Christians". It is the first dated entry naming the church; entries 1-7 (lines 40-51) name no church at Edessa. The Book of the Laws (anf08 68959-68972) has "when King Abgar became a believer" and "On one day, the first of the week, we assemble ourselves together". That is Christian life around Edessa, but the text gives it no date.
- Ruling: fair as the first dated witness. It would be clearer as "the first dated Christian community life we can show at Edessa".

## Rulings on the fixers' unsettled items

- syr.contested.qyama-structure, "Malki Malki 2024": a typo in a non-spoken field. Not a truth question. Fix to "Malki 2024".
- syr.contested.qyama-structure, a line on the 410 canon about the son of the covenant: a scope question. Passed to the lead. If added, it must be voiced as the Persian church's synod of 410 (context), never as our own writings. Note that the 410 preamble also names "toute la sainte alliance" among those freed (Chabot 16165-16166).
- syr.core.syriac, caution 2 calling the Abgar/Addai story "the legend" and "not history": a policy question. Passed to the lead.
- syr.core.syriac, thin_topics keywords "daughters of the covenant, bnat qyama": fair. These are retrieval keywords for what a participant may type, not spoken claims.
- syr.core.syriac, horizon "first ... we can show": fair as a dated first. See non-blocking finding 16.
- syr.demo.someone-like-me, "Our sharpest voice folded all three into a single word, deception.": stretch (a ranking and a wrong word). See blocking finding 9.
- syr.demo.someone-like-me, divergence note citing syr.dw.failures for "documented one-sidedness": the note is not spoken, and one-sidedness is true (npnf213 27415-27440 gives the Jewish sage's words only as the sage sets them down). The problem is syr.dw.failures, which still says "preserved with no other side". See finding 11 and For the project lead.
- syr.limit.f5-women-own-words, "not one line written by one of them was kept": supported. Of the 45 syr source records, every named author is a man (Aphrahat, Ephrem, Bardaisan's pupil Philip, Tatian, Eusebius, Socrates, Sozomen, Theodoret, Jerome, Palladius, Basil, Bar Hebraeus, the bishops of 410, and modern scholars). The anonymous ones (the Doctrine of Addai, the Chronicle of Edessa, the Odes of Solomon, the Ancient Syriac Documents) name no woman as author. No vendored text in the world's list is by a vowed woman. The statement's "The writings we have are men's" is slightly more than the anonymous works show, but nothing contradicts it.
- syr.source.aphrahat-select-demonstrations, `work` "VI Of Monks (the bnay qyama teaching)": fair. "Of Monks" is the edition's own title. Dem. VI.8 names the sons of the covenant (Parisot 18149-18151, line breaks joined, "quae deccnt monachos, foederis filios, caelibes ac sanctos", OCR as in the file).
- syr.source.ephrem-nisibene-hymns: confirmed unchanged (empty diff). The body's "Valgash/Vologeses" is a variant spelling of the bishop the vendored file spells "Valgesh" (npnf213 12197, 15194, 15398, 15472 and others). It is not a false statement, and the body is not spoken. Fair. Aligning the spelling is optional.
- syr.story.choirs-tradition, the Jacob details: "a philosopher of Edessa's royal court" is unsupported (blocking finding 2). "Mani, who founded a new religion" is fair, matching Socrates I.22's heading "Manes, the Founder of the Manichaean Heresy" (npnf202 4524-4525). "Around the year 500" rests on the unvendored source record's dates for Jacob (c. 451-521). It is hedged and fair as later memory's date. Non-blocking.
- syr.story.choirs-tradition, whether the 676 canon belongs: as built it misattributes the canon (blocking finding 1). Ruling: drop it, unless the lead adds a source record for that synod.
- syr.term.ihidaya, canon_cells C-I: a policy question. Passed to the lead. The record now speaks of Christ only through Dem. VI.6 and Pearl Hymn II.
- syr.term.madrasha, "dominant vehicle" and "chief vehicle": stretch (ranking). See blocking finding 10.
- syr.term.madrasha, "often acrostic": unsupported frequency. See blocking finding 10.
- syr.voice.craft, "twenty years": unsupported, since it rests only on a modern editors' note. See blocking finding 6.
- syr.voice.craft, "four of the twenty-three demonstrations": contradicted. See blocking finding 7.
- worlds-syr-yaml, aliases "Sons and Daughters of the Covenant" / "Bnay and bnat qyama" (kind: own): a policy question. Passed to the lead. The alias "Ihidaye", note "The Single Ones", also repeats a name the revised syr.gravity.covenant-life holds (its Held claim 3, "ihidaye, 'single ones'").

## For the project lead

1. syr.contested.qyama-structure: should the 410 canon on the son of the covenant be voiced in this contest, as the Persian church's synod (context)?
2. syr.core.syriac caution 2: may the emic voice call the Abgar/Addai story a legend that "is not history"? This is the same question as open question 1 in syr.dw.gospel-harmony.
3. syr.term.ihidaya: does canon cell C-I still fit now that the double sense is held?
4. records/worlds/syr.yaml aliases: keep "Bnay and bnat qyama" and "The Single Ones" as the world's own names, or align them with the held claims?
5. The "about twenty years" vacancy: one decision is needed across syr.voice.craft, syr.dw.decides, syr.force.shapur-persecution, syr.gravity.authority-ambiguity and syr.contested.papa-primacy.
6. Outside this set: the revised syr.term.catholicos says "In the writings we keep, this title first appears in 410" (plain_meaning, quick_meaning, means). The revised syr.dw.unsettled puts the synod of 410 in its list of "our" sore points. Both voice the Persian church's 410 acts close to our own writings, against the shelf map's `role: context`.
7. Outside this set: syr.dw.failures still says "preserved with no other side", "treated three different rivals as one deception" and "no internal Christian dissent ... is attested".
8. syr.voice.craft: decide the voice's span, Persian side alone (identity) or Edessa to Nisibis (voice_and_stance).
9. A small note error: the syr.voice.craft fix notes (item 12) say the 410 acts are voiced there with "the writings we keep". That wording is not in syr.voice.craft. It is in syr.core.syriac caution 7 (finding 8).

## What was searched

- Diffs `git diff 64292916 a6d875b8` for the 12 changed records and records/worlds/syr.yaml. The working-tree records were read whole, and each fixer notes file in `records_stretch_fix_2026-12-20/` was read.
- Each changed or added sentence was checked against its cited passage with `sed -n`: npnf213 (Aphrahat VI.1-8, VII via Hallock, VIII.23, XXI.1-3, XXII.25; Nisibene VI and XXI; Pearl II whole; On Our Lord 3); Hallock 38-40, 57, 62; Parisot 18070-18080, 18147-18153, 36235-36260; Chabot 16155-16172, 17637-17722, 32105-32115, 32380-32430; Bar Hebraeus 1676-1681, 1862-1886, 2468-2522; addai 65, 219-221; anf08 68333-68612, 68955-68975; Mitchell 917, 991, 1035-1052, 110-116; Sozomen III.16; Socrates I.22 heading; Eusebius editor's note 9459-9462; Chronicle of Edessa 40-56, 365-370.
- Limit and absence tests: "catholic" in the Doctrine of Addai, Hallock, the Prose Refutations, the Chronicle of Edessa, the Odes, npnf213 (Aphrahat and Ephrem parts) and Parisot after its introduction. "monaster|desert|wilderness|convent|cloister" in npnf213 Aphrahat (24546-28600), Hallock and Parisot (hits only in biblical figures or the editor's introduction). The Syriac string ܝܚܝܕ and "ihidaya" variants in Parisot and all of cic/texts (none in-window; the only hits are Labourt, modern, and the Synodicon). Virgins, women or daughters with sing, song, hymn, praise or choir in the Ephrem part of npnf213 (no vowed women singing his hymns). "acrostic" and "madrash" in npnf213 and Mitchell. "deceiv|decept" in Mitchell. "Bardaisan|Bardesan" in anf08, the Chronicle of Edessa, npnf201, npnf202 and npnf203. "Valgesh|Valgash|Vologes" in npnf213. The author fields of all syr source records.
- Record-talk scan of the spoken fields of the 12 changed records. Front matter checks for status, body, means and not_for. Fast gate `python -m engine.m10.cli records syr` (PASS).
- Not checked: the regate command (`regate syr --base origin/main`) was not run. Jacob of Serug's memra and the Syriac Life of Ephrem are not vendored, so anything voiced as Jacob's words cannot be read here.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 421dbfb5); each record's notes file in `records_stretch_fix_2026-12-20/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items under "For the project lead" were left as they are and are carried in the world's Open Gaps entry. The fix round went to a round 2 recheck. Findings 13 and 14 were left for the project lead (a `name` field that carries the matrix code every force record carries, and the voice record's identity), and `syr.dw.failures` was brought into line as finding 11 and the closing note asked.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
