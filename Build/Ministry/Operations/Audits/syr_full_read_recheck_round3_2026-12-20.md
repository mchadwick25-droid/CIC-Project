# Syriac world (syr): full-read recheck, round 3 (final targeted recheck)

Reviewer: independent Opus review, round 3 (final targeted recheck)

Branch `claude/records-full-read-syr`, HEAD `65028ceb`. Fix range `e6f81dc3..65028ceb` (one commit, 18 record files). Working tree for `records/syr` is identical to HEAD.

VERDICT: REVISE. 1 blocking, 0 non-blocking. All 18 round 2 items (2 blocking, 14 non-blocking findings, 2 build-thread notes) were applied in the field named. One of them, the syr.dw.death-judgment limit, was applied as round 2 asked but is still a false limit: a vendored passage in a source the record itself cites says that those who accused and crucified Jesus, whom the same passage calls the people of the Jews, "shall be burned in flames at the end."

## Table of round 2 items

| Part | Id | Record | Fixed? | Checked against |
|---|---|---|---|---|
| 1 | F1 (blocking) | syr.dw.death-judgment `text` | Partly. Applied word for word; the "no nation" half is still false (finding 1) | npnf213 16120-16122 (Iscariot, Gehenna); npnf213 27876-27884 and Parisot 55933-55951 (Dem. XXI.19); full search below |
| 1 | F2 | syr.dw.penitence-prayer `sources` locus | Yes. "XXI.1 and XXI.7-9" | npnf213 27635-27637 ("they have received a great reward"), 27638 ("9. Jacob was persecuted"), 27640 ("Joseph was persecuted") |
| 2 | F1 | syr.dw.cost-distance `positions[1]` | Yes. "shared practice and one name held our people together across borders" | Agrees with `text` ("a shared name and shared practice") and `use_note.means` ("one name and one practice held us together") |
| 2 | F2 | syr.dw.remains `text` | Yes. "That same chronicle does date some others"; "That short city chronicle" | Chronicle of Edessa (Cowper) line 53 (flood, year 513), line 67 ("Conon the bishop laid the foundations of the Church of Edessa"), line 101 ("the great Beth-ma'amuditho (House of Baptizing) of Edessa"); `tensions` and `positions` agree |
| 2 | build note | syr.demo.suffering `exchange[1].text` | Yes (same fix as part 11 F1) | See part 11 row |
| 2 | build note | syr.demo.room-for-doubt Pearl locus | Yes. Now "thou art like the faith which with the heretics perishes, seeing they have broken it in pieces" | npnf213 22011-22013, verbatim match |
| 3 | F1 | syr.force.institutional-consolidation `description` | Yes. "Later tellers also say the persecution killed our heads." | Bar Hebraeus vol. III lines 2485-2489 as round 2 quoted; the claim is now plainly the later tellers' |
| 3 | F2 | syr.force.authority-ambiguity-condition `sources` | Yes. One merged entry keeps both loci (XIV.1, lines 33095-33111; XIV.25, lines 36235-36290) with every gloss word | Parsed: entry has exactly `source_id`, `locus`, `license`; no duplicate `source_id` left |
| 3 | F3 | syr.force.qyama-commitment `sources` | Yes. "Dem. VI (the order already established); VI.2 and VI.4 (...; lines 25797-25808 and 25835-25853)" keeps both old loci | Parsed as above |
| 4 | F1 | syr.force.transmission-ending Jerome locus | Yes. "lines 41540-41543"; dating now "(chapter 135, lines 41788-41789)"; line 38785 dropped | npnf203 41540 ("deacon of the church at Edessa,"), 41543 ("reading of the Scriptures."), 41788-41789 ("up to the present year, that is, the / fourteenth of the Emperor Theodosius") |
| 4 | F2 | syr.force.shapur-persecution `sources` | Yes. "II.9-14; II.10-11, II.13 (...same words and lines...)" keeps both old loci | Parsed as above |
| 5 | F1 | syr.term.anti-jewish-polemic Epiphany locus | Yes. "20450-20455" | npnf213 20450 ("25. Come, ye lambs"), 20452-20454 ("The steel circumcised alike ... signed."), 20456 opens stanza 26, outside the range |
| 6 | none | | n/a | |
| 7 | F1 | syr.story.choirs-tradition `absent_detail`, `modern_contrast`, `use_note.means` | Yes, all three, in round 2's words | syr.source.ephrem-vita-tradition `author` ("Jacob of Serug (c. 451-521) and the anonymous Syriac Vita Ephraemi tradition") and `work` ("The later Ephrem-memory dossier"); spoken `text` and `telling` unchanged in words (reflow only) and still say "Jacob of Serug does say it" without "only" |
| 8 | none | | n/a | |
| 9 | none | | n/a | |
| 10 | F1 | syr.demo.physician `exchange[1].text` | Yes. "Our sage taught that of all who ever put on a body, only one carried no wound." | Hallock line 38 ("Of all those who are begotten, who have put on a body, there is only One innocent") |
| 11 | F1 | syr.demo.suffering `exchange[1].text` and Aphrahat locus | Yes. "It was presence, and a great reward. Our teacher also taught that the dead will rise, and the righteous will go to life." Locus adds XXI.8 (27634-27637) and XXII.15 (28333-28341) | npnf213 27635-27637 ("they have received a great reward"); 28332 ("the dead shall arise"), 28335 ("The risen of the righteous shall go unto life"); agrees with syr.dw.suffering `positions[2]` ("a great reward, not exemption ...; our sage also taught that the dead will rise") |
| 12 | F1 (blocking) | syr.core.syriac `formation_logic` | Yes. Round 2's words exactly | addai_doctrine-of-addai.txt line 65 ("a large multitude of people assembled day by day and came to the prayer of the service, and to the reading of the Old and New Testament, of the Diatessaron"); source record lines 25-27 and 35-37; core caution 2 |
| 12 | F2 | syr.voice.craft `characteristic_concerns[2]` | Yes. "the Gospel as one woven story, as our story of Addai tells it read at Edessa" | Same Addai line; agrees with `voice_and_stance` line 110 |
| 13-14 | F1 | syr.quote.tatian-barbaric-writings body | Yes. "lines 6962-6978" | anf02 6962 ("Wherefore, having seen these things, and moreover"), 6970 ("evil,—retiring by myself") |
| 13-14 | F2 | syr.quote.symeon-and-usthazanes `sources[1].locus` | Yes. "lines 28883-28891" | npnf202 28891 ("believed these accusations, and at first, ground the Christians with") |

The two blocking items in detail:

- (b) syr.core.syriac. Fixed. "Our own story of Addai tells that the people of Edessa came day by day to hear the Scriptures read" matches Addai line 65 ("assembled day by day and came ... to the reading of the Old and New Testament"); the scene is Edessa ("the church which Addai had built by the word and command of Abgar the king", same line). The sentence now carries the legend framing that syr.source.doctrine-of-addai requires ("Every citing record carries the legend framing in the telling itself (world_core caution 2)") by putting the claim in "our own story", which is caution 2's "how the community saw itself". "With them they heard the Diatessaron, the Gospel as one woven story" stays inside that story and inside Edessa; "them" refers to the Scriptures, and "they" to the people of Edessa. The widening to "our gatherings" is gone. The `sources` locus (line 59) quotes the same line. Nothing new is added.
- (a) syr.dw.death-judgment. The Judas exception is now in place, but the sentence's other limit is still false. See finding 1.

Changed sentences read in place (task step 3):

- syr.dw.remains `text`: reads as one chronicle throughout ("a chronicler's line", "That same chronicle", "That short city chronicle"). No contradiction with `positions` or `tensions`.
- syr.demo.suffering `exchange[1].text` against syr.dw.suffering: both now give "a great reward" as the answer to the persecuted, and both give the rising of the dead as a separate teaching. No added cause. Two sentences in a row now open "Our teacher also"; that is style only, so it is not listed as a finding.
- syr.force.institutional-consolidation `description`: "Later tellers also say" removes the dangling "They". The next sentence ("After that, for a while, the bishops set no head over themselves") still sits under the later tellers' account and agrees with Bar Hebraeus lines 2485-2489.
- syr.demo.physician `exchange[1].text`: "our sage" now names the same man in both sentences; "he" in the next sentence refers back to the Physician. No new claim.
- syr.story.choirs-tradition: the three unspoken fields now match the source record's two-work dossier and no longer narrow the claim to Jacob alone. They agree with `text` and `telling`, which name Jacob as one later teller and mark him as later memory.
- syr.voice.craft `characteristic_concerns`: now framed as Addai's story at Edessa, which agrees with line 110 ("that story is the one text of ours that names the harmony").

Whitespace: the `text` fields of syr.dw.cost-distance, syr.dw.penitence-prayer and syr.quote.symeon-and-usthazanes, and the `text` of syr.story.choirs-tradition, changed in the diff only by line wrapping. A parsed field-by-field comparison of both revisions shows the words unchanged. syr.dw.death-judgment `text` and syr.dw.remains `text` changed only in the sentences named above.

## Findings

### 1. BLOCKING. syr.dw.death-judgment, `text`: "no nation" is a false limit

Record words (HEAD): "Our teachers warned that some sins lead to Gehenna. Beyond Judas the betrayer, they named no man and no nation who must burn."

Source: Aphrahat, Demonstration XXI.19 (Of Persecution), in the file that this record's own `syr.source.aphrahat-select-demonstrations` entry names.

- `cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml` lines 27876-27877: "Hananiah and his brethren were persecuted by Nebuchadnezzar; and Jesus, the people of the Jews persecuted."
- Lines 27881-27884: "Hananiah and his brethren came up from the furnace of fire, and the flame burned their accusers; and Jesus revived and came up from the midst of darkness, and His accusers and they that crucified Him shall be burned in flames at the end."
- Lines 27885-27887: "and when Jesus arose from the abode of the dead, the people that crucified Him were terrified and trembled."
- Dem. XXI.18, lines 27835-27837, just before: "Jesus also the Jews, the congregation of wicked men, persecuted. ... Jesus the Jews accused before the governor."
- The Latin agrees: `cic/texts/aphrahat_demonstrationes-1-22-syr-lat_parisot1894.txt` line 55936 "populus Iudaeorum insecutus est"; lines 55944-55947 "illi autem qui eum accusaverunt et cruci fixerunt, in flamma usque ad finem ardebunt"; line 55951 "populus qui eum cruci fixit". The editors' index in the Patrologia Syriaca file (line 42642) sums up the passage as "igne cremabuntur inimici Christi I, 978"; column 978 is this Dem. XXI.19.

Why: Our sage names a people (the accusers and crucifiers, whom the same section calls "the Jews" and "the people that crucified Him") and says they "shall be burned in flames at the end." That is a group named as bound to burn. "They named no man and no nation who must burn" tells the listener the opposite. The world core's caution 4 makes this worse, not better: it says the anti-Jewish material "fills at least nine of Aphrahat's Demonstrations" and must be said plainly. A voice that denies it here would hide it. Round 2's search for "gehenna", "outer darkness" and fire phrases missed this passage because it says "burned in flames", not Gehenna.

Minimal fix: delete the sentence "Beyond Judas the betrayer, they named no man and no nation who must burn." The text then reads "Our teachers warned that some sins lead to Gehenna. Our certainties were these: ...". `positions[2]` ("the fate of each outsider is not mapped - our confidence is in the Judge, not in a roster") and `use_note.means` still carry the point without the false limit. If the project lead wants the voice to say plainly who our sage named, that is a content choice under caution 4, not a minimal fix.

## What was searched

For the death-judgment limit, in the files that this world's source records name for Ephrem and Aphrahat:

- `cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml`, from line 13600 (the Ephrem and Aphrahat parts begin at line 13699), case-insensitive: "gehenna", "hell", "outer darkness", "torment", "unquenchable", "everlasting fire", "eternal fire", "fire that", "furnace", "flame" (111 hits, each read in context); then "shall be burn", "be burned", "burn in/with", "shall burn", "must burn", "to the fire", "into the fire", "cast into"; then every fire, hell, Gehenna or torment line with "Jew", "Hebrew", "Israel", "Pharisee", "crucif", "Magi", "Persian", "heathen", "pagan", "Marcion", "Mani" or "Bardais" within three lines. Read and not counted: 16846 (the "troublers" gathered into Gehenna are Death, Satan, Sin and Sheol, lines 16822-16846); 16866-16920 and 16980-17000 (curses on Satan, not a man; 16988 is Judas again); 14555-14557 (Nisibis smitten "with the torment of Sodom", a siege); 24850-24858 (Dem. I: Sodomites, Nadab and Abihu and others "were burned" in the past, given as a figure for the fire that tests every building); 25478 (Antiochus "died in his torment", an earthly death); 28436-28443 (Dem. XXII.22, degrees of punishment, no one named). Counted: 16120-16122 (Iscariot, already excepted) and 27876-27887 (finding 1).
- `cic/texts/aphrahat_demonstrationes-1-22-syr-lat_parisot1894.txt` (Latin): "gehenn", "tenebr... exterior", "ignis inexting", "ignem/ignis aetern", "in ignem", "comburentur", "cremabuntur", "ardebunt", "cruciatu", "tormento", "infern", "flamm". Read: 36646 ("filium gehennae", Matthew 23:15 said to an unnamed teacher); 37106 ("filii gehennae", no name); 58379-58382 (Psalm 9:17, "omnes gentes quae obliviscuntur Deum", a scriptural class, not a named people); 13753 (Isaiah on the king of Babylon, a scripture quotation); 55933-55951 (Dem. XXI.19, finding 1).
- `cic/texts/patrologia-syriaca_pars1-t2-aphrahat-dem23-bardesanes-liber-legum-regionum-syr-lat_parisot-nau-kmosko1907.txt` (Dem. XXIII and the Book of the Laws, Latin): the same Latin terms. Hits at 42642 (editors' index pointing to Dem. XXI.19 and Dem. XXII.22), 68828 (Simeon's words before the king, not judgment), 89314, 92544 (a later text in the volume, no named people).
- `cic/texts/ephraim_prose-refutations_mitchell1912-1921.txt`: "gehenna", "outer darkness", "unquench", "hell", "everlasting fire", "torment", "burn". Hits describe the Manichaean scheme (lines 713-733) or editors' matter; no one named as bound to burn.
- `cic/texts/aphrahat_demonstrations-2-7_hallock1932.txt`: same terms; one hit (line 105), not on judgment.
- Not named by any syr source record but checked briefly: `cic/texts/ephraim_opera-syriace-latine-t2-sermones-adversus-haereses-syr-lat_benedictus1740.txt`, "gehenn" (12 hits). Lines 85455-85460 and 95180-95187 read; no named man or people sent there.

Other checks:

- `git diff e6f81dc3 65028ceb -- records/syr` read in full; `git log e6f81dc3..65028ceb` shows one commit.
- A parsed comparison (PyYAML, run with `python3 -I`) of every changed record at both revisions, field by field, with whitespace normalized, to separate word changes from re-wrapping; and a check that every `sources` entry in the 18 files has exactly `source_id`, `locus`, `license`. All do.
- The three merged records have no duplicate `source_id` left. Outside this round's scope, the same parse shows other records in the diff that still list one `source_id` more than once with different loci (syr.dw.cost-distance, syr.quote.symeon-and-usthazanes, syr.term.anti-jewish-polemic, syr.core.syriac). Round 2 did not list them, and the brief does not count them, so they are not findings here.
- Every cited line in the table was opened in the vendored file named.
- No emic spoken field changed this round gained the word "modern", a modern scholar's name or a year after the window.


## Disposition

Written by the build thread after the recheck, 2026-12-20. Verdict: revise, one blocking finding, in `syr.dw.death-judgment`. Every other round 2 item is confirmed fixed. This was the third and last round the cap allows, so no fourth round was run. The build thread applied the reviewer's own minimal fix, which is a deletion: the sentence "Beyond Judas the betrayer, they named no man and no nation who must burn." is gone from `text`, and nothing was written in its place. The sentence before it was checked true in rounds 1 and 2. That deletion has had no review. So `syr.dw.death-judgment` does not stand at Cleared review; it is named in this world's Open Gaps entry 70 and in the PR for the project lead's eye. Every other record of the syr full read stands at Cleared review. Nothing here is Frozen; that is the project lead's to assign. The reviewer's note on four records that list one `source_id` twice with different loci is outside the round and was left as it is.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
