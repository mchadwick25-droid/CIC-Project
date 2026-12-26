# Desert full-read fix pass: independent recheck, round 2, part 12

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-desert`, HEAD `2cec904c`. Round 1 saw `e9c840b9`; base `d958f510`. Round 1 file: `desert_full_read_review_round1_part12_2026-12-20.md`. Read-only recheck.

Set (ten records): desert.limit.communal-wrong-unrepaired, desert.limit.doubt-and-doctrine, desert.limit.f2-scripture-detail, desert.limit.original-sin-eucharist-faith, desert.limit.origins-no-single-founder, desert.limit.outsiders-condemned, desert.limit.tithe, desert.contested.alexandria-continuity, desert.contested.antony-literacy, desert.contested.strand-porousness. The fix round changed eight of them. desert.limit.outsiders-condemned and desert.contested.antony-literacy have no diff from `e9c840b9` to `2cec904c`.

VERDICT: PASS WITH NON-BLOCKING. 0 blocking, 1 non-blocking. All 4 round 1 blocking findings are fixed or left for the lead by rule (1). All 8 round 1 non-blocking findings and every faulty ruling are fixed. Dates to restore: none were listed; no date was lost.

## Round 1 findings, rulings and dates

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| F1 (blocking) | original-sin-eucharist-faith | yes (statement, means, why_sources, not_for, sources) | Budge vol. II line 1414 (saying 22); Mason, Homily XXVII.17, lines 8230-8234 |
| F2 (blocking) | alexandria-continuity | yes (held_against[0], sources) | npnf211 lines 17140-17150 (Institutes II.5) |
| F3 (blocking) | tithe | not changed: it asks to change `divergence_note`, left for the lead by rule; not a finding | brief, rule 8 |
| F4 (blocking) | communal-wrong-unrepaired | yes, in other words (statement, means, not_for[0], why_sources, sources, status) | Budge vol. II line 1298 (saying 606), lines 1886-1896 (saying 256) |
| F5 | doubt-and-doctrine | yes (statement, why_sources, sources) | Budge vol. II lines 1268-1270 (saying 594), 2250 (saying 431), 1790 (saying 208) |
| F6 | doubt-and-doctrine | yes, as worded | Budge vol. II line 1414 |
| F7 | tithe | yes (statement, why_sources, not_for[0], sources) | npnf211 lines 45521-45548 (Conference XXI.25) |
| F8 | origins-no-single-founder | yes (statement, means, why_sources, sources) | npnf211 lines 17140-17150 |
| F9 | origins-no-single-founder | yes, as worded | npnf206 lines 29752-29754 (round 1 reading) |
| F10 | origins-no-single-founder | yes (sources) | Palladius, clarke lines 397-401 |
| F11 | strand-porousness | yes (held_against new bullet, not_for[2], first locus, sources) | npnf202 lines 39697-39703; clarke line 305 |
| F12 | communal-wrong-unrepaired | yes (why_sources rewritten; Palladius XIX added) | clarke lines 331-335 |
| Ruling: Evagrius locus "partly supported" | alexandria-continuity | yes, wording applied; see finding 1 on where it sits | clarke line 457; npnf202 lines 13527-13529 |
| Ruling: strand-porousness "Amoun/Antony founding link" locus "unsupported" | strand-porousness | yes | locus now names Budge vol. II as vendored |
| Ruling: communal-wrong process talk "fault" | communal-wrong-unrepaired | yes | no process talk, no "attested SUBSTANCE" left |
| Ruling: original-sin "Our fathers said that it was" "stretch" | original-sin-eucharist-faith | yes (= F1) | as F1 |
| Ruling: doubt-and-doctrine "fair to add" | doubt-and-doctrine | yes (= F5) | as F5 |
| Dates to restore | none listed | n/a | `git diff d958f510 2cec904c` on all ten: no `years` field changed; "at the turn of the fifth century" stands in alexandria-continuity |

## Checks of each fix

**F1, original-sin-eucharist-faith.** Statement now: "Two of our fathers said that it was. ... The two fathers told him that, as the Church has handed down, the bread is truly the Body of Christ." Budge vol. II, line 1414: "two of the fathers heard this word"; "according to what the Holy Catholic Church hath handed down to us ... this bread is the Body of Christ in very truth". New homily sentences: "They call the bread and wine offered in the church the symbol of his flesh and blood. They say that those who eat the bread eat the flesh of the Lord in the spirit." Mason, lines 8231-8234: "that in the church bread and wine should be offered, the symbol of His flesh and blood, and that those who partake of the visible bread eat spiritually the flesh of the Lord". True. `means` now "two of our fathers held"; the new `not_for` line guards the universal. The source record `desert.source.macarian-homilies` is kind vendored. The `divergence_note` still names only saying 22; left for the lead by rule.

**F2, alexandria-continuity.** `held_against[0]` now opens "This world's own tellings of its beginning differ" and adds "Cassian's Institutes say the first monks took their way of life from Mark, the first bishop of the Church of Alexandria." npnf211, lines 17141-17144: "as they received that mode of life from the Evangelist Mark of blessed memory, the first to preside over the Church of Alexandria as Bishop". "None of these tellings roots the life in Alexandria's school of teachers" is true: Mark is told as bishop of the church, not as head of a school. The false limit is gone. Moving the Mark telling to `concedes` was put to the lead.

**F4, communal-wrong-unrepaired.** The fixer added a second story, saying 256, so that the new limit is not itself false. Checked sentence by sentence:
- "A monastery cast out a brother who had fallen and come back. Antony sent them word: do you wish to drown the one who has been saved? They sent for the brother and welcomed him with gladness." Line 1298: "Abbâ Anthony sent him back to the monastery ... they cast him out"; "Do ye wish to drown him that hath been saved?"; "they sent to the brother, and welcomed him with gladness." True.
- "Once Abba Joseph grieved because his brethren had grown careless in their talk, and two fathers had left them over it." Lines 1886-1888: Sylvanus and Lot say "Let us not abide here any longer" over "the useless things which are spoken among us" and "empty talk"; Joseph asks "Why do ye depart from us?"; line 1890: "that they had not departed from us!" Fair, though the fault in the text is wider than talk (the commandments "held lightly").
- "The whole brotherhood wept and said they had caused him grief." Line 1890: "the whole brotherhood gathered itself together ... they cast themselves down upon their faces weeping ... we have caused thy holiness grief." True.
- "They made peace with each other, set rules for themselves, and the two fathers were brought back." Line 1896: "they became reconciled to each other"; "they laid down ordinances among themselves"; "Abbâ Joseph sent a brother to bring back Abbâ Sylvanus and Abbâ Lôt". True.
- Limit "We tell no account of a community of ours that wronged someone and then paid back what it had taken": not contradicted by any passage I opened; the fixer's notes list a wider search than round 1's.
- `means` "a brotherhood that ... brought two fathers back": Joseph sent the brother, and he is of the brotherhood. Fair.
- Loci: saying 542 is at line 1160 under Chapter X (line 958); saying 606 at line 1298 under Chapter XII (line 1280); saying 256 at line 1886 within the Questions and Answers division under Chapter XIV (heading line 1350, division line 1362, numbering restarts at 1366). Palladius XIX, clarke line 331 (heading), 333 ("leader of a robber-band"), 335 ("gave himself up to a monastery"). All right.

**F5 and F6, doubt-and-doctrine.** "He was beaten for your sake, he was crucified for your sake, and he died for your sake, that he might redeem us." Line 2250 (saying 431): "He was beaten for thy sake, He was crucified for thy sake, and He died for thy sake ... that He might redeem us." Line 1270 (saying 594) has the same in longer form, under the heading at line 1268, "by one of the holy old Men". So "One of our old men" is right. "Antony told us to remember Christ our Redeemer." Line 1790: "Abbâ Anthony used to say, ... remember death and Christ our Redeemer". True. The opening question ("how to speak of him as your own Lord") is now answered, and the old "Nothing here answers ..." line is gone. F6: "When two fathers came to him about it, he owned that he had said it." Line 1414: "they came to him ... And he said unto them, 'It is I who have said this thing'". True. Saying 594 lies under Chapter XI (heading line 1194), as the locus says.

**F7, tithe.** "Abbot Theonas also taught that we owe God a tithe of our days, not only of our goods. He counted the fast of Lent as that tithe of the year." npnf211, lines 45538-45542: "while we are commanded to offer tithes of our substance and all our fruits, it is much more needful for us to offer tithes of our life ... which certainly is clearly arranged for in the calculation of Lent. For the tithe of the number of all the days ... is thirty-six days and a half." Chapter heading, line 45521: "the fast of Lent has reference to the tithe of the year". True. `not_for[0]` now reads "of goods", so it does not clash with the new sentence.

**F8, F9, F10, origins-no-single-founder.** "In another of his books, Cassian says the first monks took their way of life from Mark, the first bishop of the church of Alexandria." Same passage as F2. True. "The tellings we have do not agree on one man." Applied as worded. Palladius XXXII entry: clarke line 399, "an angel appeared ... collect all the young monks and dwell with them ... so legislate for them; and he gave him a brass tablet". True.

**F11, strand-porousness.** New bullet: "Sozomen says Nitria held both houses where monks lived together and monks who lived alone, and Palladius says Macarius of Alexandria kept cells at Scete, Cellia and Nitria at once." npnf202 lines 39700-39702: "some of which are inhabited by monks who live together in society, and others by monks who have adopted a solitary mode of existence"; clarke line 305: "one in Scete ... one at the so-called Cellia, and one on Mount Nitria". True. Sozomen locus "Cellia lies further into the desert": lines 39702-39703, "More in the interior of the desert ... another place called Cellia". True. `not_for[2]` now guards "Telling Kellia as founded on Antony's advice, which no passage in this world's texts gives", which matches round 1's search. The first locus no longer says "no vendored edition".

**F12, communal-wrong-unrepaired.** `why_sources_cannot_answer` has no process talk; Palladius XIX is in `sources`.

**f2-scripture-detail.** Only a `license: public-domain` line on the apophthegmata entry. Right.

**Sources and licenses, all eight changed records.** Every new entry cites a kind-vendored source record (cassian-institutes, cassian-conferences, macarian-homilies, palladius-lausiac-history, sozomen-historia-ecclesiastica, apophthegmata-patrum). No new unvendored-kind citation. Unvendored-kind entries (rubenson-letters, nepheros-archive, and in antony-literacy antony-letters, gould, brakke) carry no license line, as the brief requires. Praktikos entry carries `cc-by-4.0`. Two apophthegmata entries in strand-porousness and two cassian-conferences entries in tithe have different loci; not duplicates.

**Emic spoken fields.** No "modern", no scholar's name, no archivist wording in any new sentence of the five changed emic records. Book names (Budge, Mason) appear only in `why_sources_cannot_answer` and loci.

**Whole-record reads.** All eight changed records read whole after the fixes. Each is consistent with itself, apart from `divergence_note` lines left for the lead (tithe, original-sin-eucharist-faith).

**World file shapes.** Origins: both origins records now carry Cassian's Mark telling, as the world file asks. No record in this set voices the eight thoughts, Pachomian numbers, Kellia, the martyrdom link, Melitians, Theophilus or women.

## Findings

1. **desert.contested.alexandria-continuity, `sources`, the `desert.source.evagrius-praktikos` entry. NON-BLOCKING.**
   - Words: locus "the systematized register's own attributed formation: ordained reader by Basil and deacon by Gregory of Nazianzus (Palladius XXXVIII, cic/texts/palladius_lausiac-history_clarke1918.txt, line 457; Socrates IV.23, npnf202 lines 13527-13529) - a channel distinct from, and not evidence for, an Alexandrian one", with `license: cc-by-4.0`.
   - Passages: clarke line 457, "He was ordained reader by the holy Basil"; npnf202 line 13529, "He was ordained deacon at Constantinople by Gregory of Nazianzus". Both are true, but neither is in the Praktikos. The entry now names no Praktikos passage at all, and its CC BY license sits over two public-domain texts. Round 1 offered this wording, so the fixer followed it; nothing is spoken or false.
   - Minimal fix: Move the Basil and Gregory loci to the record's Palladius and Socrates entries. Give the Praktikos entry a locus in the Praktikos itself, or drop it.

## Notes for the build thread (not findings)

- The notes files for alexandria-continuity, antony-literacy and strand-porousness say the fixer added `license: in-copyright-consultation` to the unvendored-kind entries. The records at `2cec904c` carry no such lines, which is what the brief asks. The notes are out of date on this point.
- desert.limit.tithe `divergence_note` ("Documented that this content gap exists ...") still disagrees with the record (round 1 F3). desert.limit.original-sin-eucharist-faith `divergence_note` still names only saying 22. Both are left for the lead by rule.

## What was searched

- `git diff e9c840b9 2cec904c` and `git diff d958f510 2cec904c` for all ten records; working tree equals HEAD for these files.
- Notes files, section "Round 1 review fixes", for all ten records in `records_full_read_2026-12-20/desert/`.
- Round 1 files parts 1, 3 and 11, for items on records in this set: part 11 (doubt-and-doctrine, f2-scripture-detail: no open fault), part 1 (tithe named in another record's note), part 3 (antony-literacy: holds stand). None needs a change here.
- `cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt`: lines 1158-1162, 1194, 1266-1271, 1280, 1296-1300, 1350, 1362, 1412-1416, 1452, 1788-1791, 1884-1900, 2238, 2248-2251; grepped saying numbers and chapter headings.
- `cic/texts/palladius_lausiac-history_clarke1918.txt`: lines 305, 331-335, 397-401, 457.
- `cic/texts/macarius_fifty-spiritual-homilies_mason1921.txt`: lines 8228-8235.
- `cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml`: lines 17136-17152 (Institutes II.5), 45519-45550 (Conference XXI.25).
- `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml`: lines 13524-13530 (Socrates IV.23), 39697-39705 (Sozomen VI.31).
- Source records' `kind` for cassian-institutes, sozomen, palladius, macarian-homilies, evagrius-praktikos (all vendored).
- New lines in all ten diffs scanned for "modern", archivist wording and scholars' names.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 19 files it returned 18 pass (10 with non-blocking findings) and 1 revise, with 1 blocking finding: `desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus` (part 14), where a rewritten lens note dated the sayings to the fourth century though the Syriac sayings carry Arsenius past it. The build thread applied that correction and every non-blocking finding that gave a concrete fix, in parts 1, 3, 4, 7, 10, 11, 12, 13, 14, 15 and 16 (commit 214f4d66); each changed record's notes file has a section "Round 2 review fixes (applied by the lead)". Notes that were not findings (out-of-date notes files, uneven license lines, `divergence_note` and `name` fields that now disagree with a corrected field) were either set right in the notes files or are carried in this world's Open Gaps entry for this read. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
