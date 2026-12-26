# hal full read, review round 1, part 7 (force records)

Reviewer: independent Opus review, round 1

Repo branch `claude/records-full-read-hal`, HEAD `bbdb13a8`, base `3a71d46a`. Brief: `REVIEW_FULL_HAL.md` and `WORLD_hal.md`. Line numbers are in `cic/texts/npnf206_jerome-principal-works.xml` unless a file is named.

VERDICT: REVISE (2 blocking, 3 non-blocking; 0 dates to restore; 8 changed records; 0 unchanged records in this part)

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| hal.force.marcella-household | description S1-S4, manifestations[1], manifestations[2], locus | Pass |
| hal.force.monastic-template | description S3-S4, manifestations[0], manifestations[1], one manifestation held, locus | Pass |
| hal.force.origenist-controversy | description S3-S4 (one added), manifestations[0], [1], [3], two loci, one new entry | Pass with non-blocking (finding 3) |
| hal.force.pagan-backlash | description S1 (one added), S4, manifestations[0], [2], two loci, one new entry | Revise (finding 1) |
| hal.force.pelagian-attack | description S2-S3, manifestations[0]-[2], locus | Pass with non-blocking (finding 4) |
| hal.force.roman-ascetic-movement | manifestations[1], locus | Revise (finding 2) |
| hal.force.sack-of-rome | description S1, S2, S5, S6-S7, manifestations[0], locus | Pass with non-blocking (finding 5, an unchanged line) |
| hal.force.transmission-ending | description whole, manifestations[0], locus | Pass |

Every new or changed locus range was printed. All ranges are right and none begins in the letter or chapter before. All new `sources` entries (origenist-controversy to `hal.source.jerome-ep127`; pagan-backlash to `hal.source.jerome-ep108`) fall in registered divisions (v.CXXVII and Ep. 108). Licenses are `public-domain`, the value every other hal entry for those sources carries. No duplicate entries; no entry lacks `source_id` or `locus`. No confidence mark changed. All eight bodies are empty. Force records carry no `use_note`. No record-talk word, "modern", scholar hedge or year after 420 stands in a changed spoken sentence.

## Findings

1. BLOCKING. `hal.force.pagan-backlash`, `manifestations[2]`. Record: "the ladies of Rome who would have hailed Paula and Melanium as women of rank, had they enjoyed their wealth; their renunciation was the scandal". Ep. 45 sec. 4, lines 8658-8664: "Of all the ladies in Rome, the only ones that caused scandal were Paula and Melanium ... Had they frequented the baths ... they would have been saluted as ladies of high rank and saintliness." The "ladies of Rome" are the group the two women are set against, not the ones who would hail them. The passage names no one who would salute them. The manifestation adds an unsupported specific about who hails. Fix: "Paula and Melanium, who would have been hailed as ladies of high rank had they enjoyed their wealth; their giving it up was the scandal".

2. BLOCKING. `hal.force.roman-ascetic-movement`, `manifestations[1]`. Record: "the wider pattern at Rome, where houses for virgins grew many and the monastic life, once a term of reproach, became one of honor". The words are true to Ep. 127 sec. 8, lines 26190-26203, but that passage places the growth after Jerome left Rome and credits it to Marcella and Principia: "I am told that my place with her was immediately taken by you ... as many ladies shaped their conduct by your examples, I had the joy of seeing Rome transformed into another Jerusalem. Monastic establishments for virgins became numerous ... monasticism which had before been a term of reproach became subsequently one of honour." This force is the movement that existed before our years ("already living an ascetic life before our years began", "It set the pattern for our life"). Set here, the line tells a hearer the honor came before us and shaped us, when Jerome says it came after 385 and through our own circle. Fix: "the wider pattern at Rome after Jerome left, when houses for virgins grew many and the monastic life, once a term of reproach, became one of honor".

3. NON-BLOCKING. `hal.force.origenist-controversy`, `manifestations[3]`. Record: "Pammachius and his friends, whose letters pressed Jerome to answer". The cited passage, Jerome's Apology I.6 (npnf203, lines 51282-51286), says the letters compelled him to translate: "Your letters, my brother Pammachius, and those of your friends, have compelled me. You declared that these books had been falsely translated by another". The object is the translation of On First Principles. The plain "urged Jerome to reply" stands only in the editor's note (npnf203, lines 50895-50900). The new translation was itself an answer, so the line is not false, but it can be tighter. Fix: "Pammachius and his friends, whose letters pressed Jerome to translate Origen's book himself".

4. NON-BLOCKING. `hal.force.pelagian-attack`, `manifestations[1]`. Record: "Jerome's brief notices (Epp. 138-139): our house, as to its fleshly wealth, 'completely destroyed by the onslaughts of the heretics'". The quoted words are only in Ep. 139 (lines 28596-28600). Ep. 138 says something different: "I myself have thought it better to change my abode than to surrender the true faith" (lines 28529-28530). The quoted span (7 words) matches the text. Fix: write "(Ep. 139)" in place of "(Epp. 138-139)", or add "and in Ep. 138 that he left his home rather than give up the faith".

5. NON-BLOCKING (an unchanged line in a changed record). `hal.force.sack-of-rome`, `manifestations[2]`. Record: "the wider shock reaching Bethlehem - the world's own scholar mourning the city across the sea". "the world's own" is build talk (a CiC "world"), and the dash is build punctuation. The substance stands: Ep. 127 sec. 12, lines 26314-26321, "a dreadful rumour came from the West ... My voice sticks in my throat". Fix: "the shock reaching Bethlehem, where Jerome mourned the city across the sea".

Checked and found sound, by record:
- marcella-household: "She had learned of this life from priests of Alexandria and from Athanasius, who had fled to Rome" stands on Ep. 127 sec. 5, lines 26087-26096 ("had all fled for refuge to Rome ... it was from these that Marcella heard of the life of the blessed Antony ... and of the discipline laid down for virgins and for widows"). "fasted in moderation" (26067), "delighted in the scriptures" (26047), train of "virgins and widows" (26041), Sophronia "many years after" (26096-26097), "constant correspondence" (26209) all match. The limit "we give no year for it" is true of Ep. 127 secs. 2-8. Removing "on her own" and "No outside teacher had yet named it" was right: sec. 5 contradicts both.
- monastic-template: description S3-S4 match Ep. 108 sec. 14, lines 21401-21410 ("desired to make her abode ... among these thousands of monks ... drawn away by a still greater passion for the holy places ... till she could build the requisite cells and monastic buildings, to say nothing of a guest house for passing travellers"). manifestations[1] matches sec. 20, lines 21697-21702 ("a monastery for men, the charge of which she left to men ... three companies ... met together for psalm-singing and prayer"). "named only in passing, as pillars of Christ" is a fair account of "Need I speak of the Macarii, Arsenius, Serapion ... or other pillars of Christ!" (21393-21394). No passage ties the Bethlehem order to Egypt: the removal of "adapted there", "borrowed the Egyptian way" and "on a broadly Egyptian communal pattern" was warranted.
- origenist-controversy: "old friendship" stands on Apology III.33 (55901-55903, "the restoration of our friendship") and III.9 (54887-54893). "Rufinus says our side had brought a charge against him" stands on Rufinus's Apology I.16 (npnf203, 47091-47097), voiced as Rufinus's word. "an enemy's snares under a friend's name" matches 51049-51054. Marcella "withstood its teachers" matches Ep. 127 sec. 9 (26246-26247) and sec. 10 (26273-26286).
- pagan-backlash: "Jerome said with shame that the mockers were Christians, not Gentiles or Jews" matches Ep. 45 sec. 4 (8668-8671, "If it were Gentiles or Jews who thus assailed ... But, shameful to say, it is Christians"). manifestations[0] matches Ep. 108 sec. 6 (20969-20975). The description's open hostility "to the monks" matches Ep. 39 sec. 6 (8110-8116) and does not voice death by fasting as fact.
- pelagian-attack: told in shape (a). The women "told" Innocent (28468-28474); "fires", "murders", "our house ... completely destroyed by the onslaughts of the heretics ... still filled with spiritual riches" (28596-28601). No "burned", no "monasteries", no year in the spoken fields. The limit in manifestations[2] is true: Epp. 135-139 (28385-28606) and npnf101 Ep. 202 (54145-54200) give no number of attackers or count of the dead.
- sack-of-rome: no "Alaric", "Goths" or "Aventine" in spoken fields; "She died soon after" fits sec. 14 "After a few days" (26376); "priests among them" fits "including sometimes priests" (26187); "as Jerome heard it from holy men who were there" matches 26351-26355.
- transmission-ending: the two preface passages say what the record says (46943, "the mad dogs who bark and rage against me"; 47060, "let my barking critics listen"). The limit "No one else among us wrote those prefaces" is true of the registered prefaces, divs vii.ii-vii.iv (46194-47415 onward), all of them Jerome's.

## Dates to restore

None. The diffs show every AD year and span kept ("385-386", "about 393 to 403", "397", "401-403", "410"), except "c. 404" in `hal.force.monastic-template`. That year went out with its whole claim, not because of its dating (see the ruling below).

## Rulings on the fixers' unsettled items

- monastic-template, the held Pachomian manifestation ("Jerome's later translation of the Pachomian Rule (c. 404)"): removal SUPPORTED. I searched every vendored file for "Pachom". The only hits in a registered hal division are Ep. 127 sec. 5 (26093-26094, Pachomius's monasteries in the Thebaid, no translation). The rest are the editor's prolegomena and chronology (npnf206 1862, 3222), Gennadius (npnf203 div v.iv, not registered) and other worlds' volumes. The year "c. 404" fell with an unsupported claim, so it is not a date to restore.
- monastic-template, "385-386" kept: correct under the dates rule.
- monastic-template, "two-household": waits on the lead (OG-20 "two linked houses"). Ep. 108 sec. 20 has one men's monastery and three companies of virgins.
- origenist-controversy, "about 393 to 403", "397", "401-403" kept: correct under the dates rule; no ancient text contradicts them.
- sack-of-rome, "410" kept: correct under the dates rule. Ep. 127 sec. 12 gives no year; the years 408 and 410 are the editor's notes (26316-26317, 26322).
- marcella-household and sack-of-rome, Ep. 47 sec. 3 (lines 9223-9224, "who has her abode upon the Aventine"): a possible widening for the lead; correctly not used.
- transmission-ending, locus keeps "no successor's preface exists": an unspoken field; fine.
- Name fields (marcella-household "reading practice, pre-Jerome"; monastic-template "Egyptian/Palestinian ... template"; pagan-backlash "Pagan-aristocratic"; pelagian-attack "416 ... monasteries"; sack-of-rome "410 Gothic"; transmission-ending "defense mechanism ... practitioner"): left for the lead by rule. Listed below.

## Second read of unchanged records

None. `hal_R7_unchanged.txt` is empty, so this part has no unchanged records to read.

## Matters several records tell (passages opened)

- Matter 3 (the attack). Registered passages bear out "heretics" (Ep. 139, 28600) and "our house" (28596). "monasteries" and the Pelagian link stand in the editor's headnotes (28391-28394, 28459-28460, 28508-28509) and an endnote (28476). Jerome's last letter, npnf101 Ep. 202 sec. 1 (lines 54160-54166), names "the heresy of Celestius", whose followers "hated us". It does not mention an attack. So "the party of Celestius hated us" is told by Jerome. That they made the attack is not told. `hal.force.pelagian-attack` tells it rightly.
- Matter 4 (Marcella). Ep. 127 sec. 7 names no house as the place of study. Those who questioned her were "including sometimes priests" (26187). She learned the life from priests of Alexandria and Athanasius (sec. 5). marcella-household and sack-of-rome both agree with this.
- Matter 5 (the sack). Ep. 127 secs. 12-13 say "taken" and "barbarians" (26322, 26364). "Alaric" and "Goth" stand only in the editor's notes (26316-26317, 26322) and prolegomena. Marcella died "After a few days" (26376). On judgment: Jerome himself reads Rome's taking as God's sentence. Ep. 127 sec. 10, lines 26262-26272: "it was not fitting that the head of the world should be struck off during the episcopate of one so great. He was removed, no doubt, that he might not seek to turn away by his prayers the sentence of God passed once for all. For the words of the Lord to Jeremiah concerning Israel applied equally to Rome". So "the fall of Rome read as God's judgment" IS supported in a registered division. A record that removed that reading as unsupported (the notes for `hal.dw.practices` show "judgment" removed from `text`, `positions[2]`, `tensions[0]` and `use_note.means`) made an over-removal. `hal.demo.suffering` keeps "judgment on a proud city". "judgment" stands there, but "proud" has no passage I found; the true wording is "God's sentence on the city". No record in my set tells this matter.
- Matter 9 (Rufinus, John). "old friendship" is supported (Apology III.33). A registered passage names a charge against Bishop John: Rufinus's Apology I.16 (npnf203 47095-47097). Jerome's Apology names Anastasius's and Epiphanius's letters to John (npnf203 53461, 53884). The word "quarrel" stands only in the editor's note (npnf203 55175). origenist-controversy voices the charge as Rufinus's word and is sound.
- Matters 1, 2, 6, 7, 8, 10 to 16: no record in my set tells them in a changed sentence. The pagan-backlash funeral line does not voice death by fasting. The monastic-template line leaves the men's monastery "to men" and says nothing of Jerome leading it.

No record in my set tells a matter one way while another record in my set tells it another way.

## For the project lead

- Name fields that now disagree with corrected fields: `hal.force.pagan-backlash` "Pagan-aristocratic" (Ep. 45 sec. 4 names Christians); `hal.force.monastic-template` "Egyptian/Palestinian ... as institutional template" (no passage ties the Bethlehem order to Egypt); `hal.force.pelagian-attack` "416" and "monasteries" (editor's); `hal.force.sack-of-rome` "410 Gothic" ("Gothic" is the editor's); `hal.force.marcella-household` "pre-Jerome" (fair); `hal.force.transmission-ending` build vocabulary.
- `hal.force.transmission-ending` carries `voice: analytic`, but its new description speaks as the community ("among us", "We name no one"). The old text was in the archivist's third person. Is first-person voice wanted in an analytic record?
- Possible widening: Ep. 47 sec. 3 (npnf206 9223-9224), Marcella's abode "upon the Aventine".
- `hal.source.jerome-apology-rufinus` `work` says "addressed to Pammachius and Marcella". In the text, that address stands only in the editor's heading (npnf203 50877-50878). The source record's summary echoes the editor.

## For the build thread: same fault elsewhere

- "Aventine" still in `hal.figure.marcella` floruit, `hal.figure.jerome` floruit, `hal.contested.chronology` (lines 31, 47). These fields are left to the lead or are etic.
- Editor's Goths/Alaric still in `hal.figure.marcella` dates.died, `hal.figure.rufinus` dates.died, `hal.quote.the-city-which-had-taken-the-whole-world` locus (per the sack-of-rome notes; not reopened by me).
- `hal.dw.practices`: an over-removal of the judgment reading of Rome's fall (Ep. 127 sec. 10, 26262-26272). `hal.demo.suffering` line 44: "proud" is unsupported.
- "partly burned": the pelagian-attack notes say `hal.dw.suffering` still carried it. A search of the working tree found no "partly burned" in any hal record now.

## What was searched

- Diffs `3a71d46a..bbdb13a8` for all eight records; each record read whole; each notes file read.
- Source records' `work`/`edition` lines for ep127, ep108, ep45, ep39, attack-letters-416, rufinus-apology (div vi.xi), jerome-apology-rufinus (div vi.xii), vulgate-prefaces (vii.ii-vii.iv), jerome-augustine-letters, augustine-letters.
- Printed: npnf206 8600-8676, 8104-8120, 20962-20980, 21378-21415, 21690-21725, 25965-25990, 26030-26100, 26150-26212, 26232-26290, 26300-26390, 28385-28610, 46936-46948, 47055-47066; npnf203 47080-47100, 50868-50900, 51018-51063, 51276-51300, 54880-54896, 55170-55182, 55896-55905, 53455-53466, 53878-53890; npnf101 54145-54175. Div headings checked for chapter numbers in both Apologies.
- grep: "Pachom" in all vendored texts; "Alaric|Goth" in npnf206; "Marcella|John" in Jerome's Apology (50868-56448); "Aventine", "burned", "proud city" across `records/hal`; licenses of every hal entry for the eight sources; record-talk words in the eight records' spoken fields.

Could not check: the sections not printed of Jerome's Against the Pelagians, which bear on matter 13 ("Pelagius"). No record in my set voices that name.

## Disposition

Written by the build thread after the review, 2026-12-24. Round 1 returned 10 revise and 7 pass with non-blocking findings across the 17 files, with 18 blocking findings and three dates to restore. The fix round was run twice: the first set of editors was cut off partway on 2026-12-20, and a second set on 2026-12-24 checked every edit already in the tree against its passage and completed the rest. Every blocking finding, every non-blocking finding that named a concrete fix and every ruling that found a spoken sentence faulty was applied, applied in other words that are true to the passage, left for the project lead by rule (`name`, `names`, `dates`, `floruit`, `use_note.years`, `divergence_note`, `speaker_or_author`, `retrieval.retrieve_when`, `status`, `relations`, `formation_confidence`, and every "For the project lead" item), or declined with the lines that show why. The declines: part 8 findings 1 and 4 and part 14 findings 1 and 3 (the reviewer's line ranges were one line off, and the ranges in the records are exact), and part 12's item on the scholars named in an etic field of `hal.contested.ep46-authorship`. The three dates were put back as they stood ("for decades" in `hal.term.epistula`, "in 385" in `hal.gravity.marcella-authority`, "We were born after the great council" in `hal.dw.was-jesus-god`). Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/hal/` has a section "Round 1 review fixes".

Matters several records tell. Many findings were one fault in several records: the same matter told two ways. The fix round gave fifteen such matters one shape each, checked at the passage; the list is in this world's Open Gaps entry OG-42. One shape in the first reading notes was wrong and was the build thread's error: Jerome's own account of leaving Rome (Apology III.22) does name the month and the port, and the records now say so. Where reviewers disagreed on whether Jerome reads Rome's fall as God's sentence, the build thread opened Ep. 127 sec. 10 and found that he does; the reading was put back as his.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
