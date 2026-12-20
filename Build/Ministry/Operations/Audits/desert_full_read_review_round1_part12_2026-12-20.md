# Desert full-read fix pass: independent review, round 1, part 12

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-desert`, HEAD `e9c840b9db7b0e82f2606178d34493146cde403d`, base `d958f510fb016d07c64d430021f55b8be1db1347`. Read-only review. Set: eight changed records, two unchanged records (both read).

VERDICT: REVISE. 4 blocking, 8 non-blocking. Dates to restore: 0.

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| desert.limit.doubt-and-doctrine | statement (12 new sentences), means, not_for (1 changed, 1 added), why_sources_cannot_answer, divergence_note, sources | Passes. Non-blocking findings 5 and 6. Build-thread edit ("redeems") checked: no change of meaning. |
| desert.limit.f2-scripture-detail | statement (10 new sentences), means, not_for (3), why_sources_cannot_answer, divergence_note, sources | Passes. Every new sentence checked against its passage. |
| desert.limit.original-sin-eucharist-faith | statement (9 new sentences), means, not_for (2), why_sources_cannot_answer, divergence_note, sources | REVISE. Blocking finding 1. |
| desert.limit.origins-no-single-founder | statement (1 sentence), means, sources | Passes. Non-blocking findings 8, 9 and 10. |
| desert.limit.tithe | statement (7 new sentences), means, not_for (1 changed, 1 added), why_sources_cannot_answer, sources | REVISE. Blocking finding 3; non-blocking finding 7. |
| desert.contested.alexandria-continuity | held_against (all 4), concedes (1 sentence replaced), means, sources | REVISE. Blocking finding 2. |
| desert.contested.antony-literacy | held_against[0], sources | Passes. |
| desert.contested.strand-porousness | held_against[0] removed (held), held_against[1] changed, sources | Passes. Non-blocking finding 11. |

Front matter, all eight: no confidence mark raised; `use_note.status` is provisional in all eight; body is empty in all eight; `means` is one sentence in all eight; `not_for` has three or four lines in all eight. The four emic records' changed spoken fields hold no record-talk words ("source", "record", "survives", "evidence", "attested", "documented", "preserved", "modern"), and no archivist limit wording. Every source record newly cited is `kind: vendored` (macarian-homilies, cassian-conferences, apophthegmata-patrum, athanasius-vita-antonii, palladius-lausiac-history, socrates-historia-ecclesiastica, jerome-life-of-paulus, jerome-de-viris). No unvendored-kind citation was added or removed.

## Findings

### Blocking

1. **desert.limit.original-sin-eucharist-faith, `statement` and `use_note.means`. BLOCKING (stretch: a universal from one story, with a different telling left out).**
   - Words: "Was the bread and cup at communion the very body and blood of Christ? Our fathers said that it was." And in `means`: "we held the bread to be truly Christ's Body".
   - The support is one saying: `cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt`, line 1414, ch. XIV, saying 22, where two fathers tell one old man "this bread is the Body of Christ in very truth, and is not a mere similitude". The fixer also points to saying 691, line 2918: "He gave us the Body of our Lord for happiness, and His holy Blood as a drink unto our redemption".
   - Against the universal: the homilies that this world voices as "under our Macarius's name" (see desert.limit.doubt-and-doctrine in this same set) say otherwise. `cic/texts/macarius_fifty-spiritual-homilies_mason1921.txt`, Homily XXVII.17, lines 8230-8234: "that in the church bread and wine should be offered, the symbol of His flesh and blood, and that those who partake of the visible bread eat spiritually the flesh of the Lord". The old man of Scete held that the bread was "a similitude"; the homilies call it "the symbol". So "Our fathers said that it was" makes one story into the community's settled view.
   - Fix (statement): "Two of our fathers said that it was. They told an old man of Scete that, as the Church had handed down, the bread is truly the Body of Christ. The homilies under our Macarius's name call the bread and wine a symbol of his flesh and blood. They say that those who eat the bread eat the flesh of the Lord in the spirit." Keep the rest of the story. Fix (`means`): "We said Adam's fall reached all his race, two of our fathers held the bread to be truly Christ's Body, and one of us gave grace the main share in salvation."

2. **desert.contested.alexandria-continuity, `held_against[0]`. BLOCKING (a limit that a vendored text contradicts).**
   - Words: "This world's own tellings of its beginning point away from Alexandria's institutions: Jerome names Antony and Paul of Thebes, Cassian's Abbot Piamun traces the shared life to the believers at Jerusalem, and Palladius has an angel give Pachomius his rule in the Thebaid."
   - Against it: Cassian, Institutes II.5 (source record desert.source.cassian-institutes, kind vendored), `cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml`, lines 17140-17145: "in the early days of the faith when only a few, and those the best of men, were known by the name of monks, who, as they received that mode of life from the Evangelist Mark of blessed memory, the first to preside over the Church of Alexandria as Bishop". So one of this world's own tellings roots the life in the church of Alexandria under its first bishop. Sozomen I.12 (desert.source.sozomen-historia-ecclesiastica, kind vendored), `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml`, lines 27266-27300, also gives Philo's ascetics "on a hill near Lake Mareotis" as one telling, and concludes "this philosophy flourished in Egypt from this period". The closing sentence "None of these tellings roots the life in Alexandria's school" is narrowly true (Mark's church is not the catechetical school), but the opening claim is false, and the bullet leaves out the telling that most helps the other side.
   - Fix: "This world's own tellings of its beginning differ. Jerome names Antony and Paul of Thebes. Cassian's Abbot Piamun traces the shared life to the believers at Jerusalem. Palladius has an angel give Pachomius his rule in the Thebaid. Cassian's Institutes say the first monks took their way of life from Mark, the first bishop of the Church of Alexandria. None of these tellings roots the life in Alexandria's school of teachers." Then add Institutes II.5 (lines 17134-17150) to `sources`. Consider moving the Mark telling into `concedes`, since it is a real point of contact with Alexandria's church.

3. **desert.limit.tithe, `confidence.divergence_note` (left unchanged). BLOCKING (the record now contradicts its own note).**
   - Words: "Documented that this content gap exists, checked by full-text search of both vendored files rather than asserted."
   - The new statement, `means`, `not_for` and `why_sources_cannot_answer` all say the opposite: Conference XXI treats the tithe at length (`npnf211`, lines 44521-44615, 44757-44788, 45841-45903). The note was not spoken, but it is now false about this record, and a later reader would take it as the record's standing.
   - Fix: "The Vita and Palladius do not use the word tithe. Cassian's Conference XXI treats it at length, through Abbot John's word to lay givers and Abbot Theonas's teaching; the tithe is the old law's measure and the monk's way is to give everything."

4. **desert.limit.communal-wrong-unrepaired (UNCHANGED record, second read), `statement`, `use_note.means`, `not_for[0]`. BLOCKING (a limit that a vendored text contradicts).**
   - Words: "We do not tell the other story - the one where the wrong was ours." `means`: "none of a community that harmed someone and then made it right." `not_for[0]`: "Narrating a story of the community making amends, which no account supplies".
   - Against it: `cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt`, line 1298, saying 606: a fallen brother is sent back to his monastery; "when the sons of the monastery saw him, they cast him out"; Antony sends them a message, "Do ye wish to drown him that hath been saved?"; "when those monks [heard the words of] Abbâ Anthony, they sent to the brother, and welcomed him with gladness." Here a community does the wrong, is corrected, sends to the one it harmed, and takes him back. The fixer's search terms (restitution, amends, gave back, repaid and the like) would not find it. The sentence "We tell no account, in full, of a community of ours that harmed someone and then made it right. It would name the harm, go to the one harmed, and restore what was taken" can stand only with the story told beside it, since saying 606 does all of that except name the harm aloud.
   - Fix (statement): replace "We do not tell the other story - the one where the wrong was ours." with "We do tell of one time the wrong was ours. A monastery cast out a brother who had fallen and come back. Antony sent them word: do you wish to drown the one who has been saved? They sent for the brother and welcomed him with gladness." Then keep "We tell no account, in full, ..." with "It would name the harm aloud, ...". Fix (`means`): "We have stories of individual repentance and judgment refused, and one of a monastery that took back a brother it had cast out, but none where a community named its own harm and paid back what it took." Fix (`not_for[0]`): "Narrating a community's full amends beyond the one monastery that took its brother back". Add saying 606 to `sources`. Status to provisional.

### Non-blocking

5. **desert.limit.doubt-and-doctrine, `statement`. NON-BLOCKING (could be stronger).** The statement opens with "Do you want to know how to speak of him as your own Lord?" and never answers it or limits it. The sayings speak to the hearer directly: Budge vol. II, line 2250, saying 431: "He was beaten for thy sake, He was crucified for thy sake, and He died for thy sake ... He wrought all things for us, fittingly and in order, that He might redeem us" (the same text in longer form at line 1270, saying 594); line 1790, saying 208, Antony: "remember death and Christ our Redeemer". Suggested addition after the Theonas sentences: "An old man of ours said it to each one: he was beaten for your sake, he was crucified for your sake, and he died for your sake, that he might redeem us. Antony told the brethren to remember Christ our Redeemer." The `why_sources_cannot_answer` line "Nothing here answers how to speak of him as one's own Lord" should then go.

6. **desert.limit.doubt-and-doctrine, `statement`. NON-BLOCKING (small slip).** Words: "He said so to two fathers". In saying 22 (line 1414) the two fathers heard of it and came to him, and he said, "It is I who have said this thing". Fix: "When two fathers came to him about it, he owned that he had said it."
   - Limit tested, holds as worded: "We did not speak of him bearing a penalty in our place." Desert voices (Cassian, the Syriac sayings, both Palladius files, the Macarian homilies, Evagrius, the Pachomian rules) have redemption, ransom and "for thy sake", but no penalty borne in our place. Athanasius's Festal Letters, a source record in this world, do say "Who suffered for us, and was nailed on the cross, Who bore our sins, as the prophet" (`npnf204`, lines 68438-68439), and Letter 44's heading reads "did instead of us and for us" (line 68916). The record's `not_for` already keeps Athanasius's own theology out of the desert voice, so this is no fault; it is noted so no one widens the limit to "no one in our world".

7. **desert.limit.tithe, `statement`. NON-BLOCKING (could be stronger).** The record misses Theonas's direct answer to "how did we decide what to give as a tithe". Conference XXI.25, `npnf211`, lines 45521-45545, Theonas: "while we are commanded to offer tithes of our substance and all our fruits, it is much more needful for us to offer tithes of our life and ordinary employments and actions, which certainly is clearly arranged for in the calculation of Lent. For the tithe of the number of all the days ... is thirty-six days and a half." XXI.29 has the perfect going beyond that measure. Suggested addition: "Abbot Theonas also taught that we owe God a tithe of our days. He counted the fast of Lent as that tithe of the year." `not_for` "A rule that our monks paid a fixed tithe" should then read "A rule that our monks paid a fixed tithe of goods".

8. **desert.limit.origins-no-single-founder, `use_note.means` and `statement`. NON-BLOCKING (incomplete).** `means` says "Cassian points to Jerusalem". Cassian's Institutes II.5 (lines 17140-17145, see finding 2) points to Mark at Alexandria, whose first monks kept the Jerusalem church's common life. Sozomen I.12 (lines 27266-27303) gives three more tellings: Elijah and John "as some say", Philo's ascetics by Lake Mareotis, and flight from persecution. The record does not claim to be complete ("the tellings we have do not agree"), so nothing it says is false. Suggested addition to the statement: "Cassian also wrote that the first monks took their way of life from Mark, the first bishop of Alexandria." Any use of Sozomen's persecution telling must keep OG-51 (no settled martyrdom-to-monk succession).

9. **desert.limit.origins-no-single-founder, `statement` (unchanged sentence, consistency). NON-BLOCKING.** "No single man did" asserts a fact, while the record ends "We cannot say which telling is right", and Jerome accepts Paul of Thebes as "the leader in the movement" (npnf206, lines 29752-29754). Fix: "You ask who started us. The tellings we have do not agree on one man."

10. **desert.limit.origins-no-single-founder, `sources` (fixer's unsettled item). NON-BLOCKING.** The Pachomius sentence rests on Palladius XXXII (`palladius_lausiac-history_clarke1918.txt`, lines 397-401: the angel says "so legislate for them") but `sources` does not list desert.source.palladius-lausiac-history, though `citation_specificity` is A. Add it.

11. **desert.contested.strand-porousness, `held_against`, `not_for[2]`, first `sources` locus. NON-BLOCKING.** Removing the Kellia-founded-on-Antony's-advice bullet was right: I found no vendored passage for it (searched "Kellia", "Cellia", "the Cells", "Amoun", "Ammoun" with Antony in all fifteen files; Sozomen VI.31 describes Cellia without its founding). But the bullet's point, that monks moved between patterns, has vendored support the record could use instead: Sozomen VI.31, `npnf202`, lines 39699-39702: Nitria "contains about fifty monasteries ... some of which are inhabited by monks who live together in society, and others by monks who have adopted a solitary mode of existence"; Palladius XVIII, `palladius_lausiac-history_clarke1918.txt`, line 305: Macarius of Alexandria "had several cells in the desert: one in Scete ... one at the so-called Cellia, and one on Mount Nitria". Suggested bullet: "Sozomen says Nitria held both houses where monks lived together and monks who lived alone, and Palladius says Macarius of Alexandria kept cells at Scete, Cellia and Nitria at once. Monks could live in more than one pattern." Also: `not_for[2]` ("Citing Kellia's founding on Antony's advice ...") now guards a claim the record no longer makes; and the first apophthegmata locus still says "(no vendored edition ...)", which is false (Budge vol. II is vendored) and inconsistent with the fixer's own correction of the same words in desert.limit.f2-scripture-detail. Reword the locus to drop "no vendored edition".

12. **desert.limit.communal-wrong-unrepaired (unchanged), `why_sources_cannot_answer`. NON-BLOCKING.** It narrates build process ("A stories-and-quotes admission run for F3-P reached exactly this silence ... assembled the id 'desert.limit.f1-i-lived-failure'") and says "attested SUBSTANCE". The Moses sentence rests better on Palladius XIX (`palladius_lausiac-history_clarke1918.txt`, lines 331-337, "leader of a robber-band"), which `sources` does not list. Both are the fixer's own flags.

## Dates to restore

None. No diff in this set removes or changes an AD year or a span. The `years` fields and "at the turn of the fifth century" (alexandria-continuity `held_against[3]`) are unchanged.

## Rulings on the fixers' unsettled items

- doubt-and-doctrine, "how to speak of him as your own Lord" left unanswered: no sentence is false, but the gap can be filled from the sayings. Ruling: **fair to add**, see finding 5 (sayings 431, 594, 208).
- doubt-and-doctrine, other records may repeat "no account of how his death saves": see "For the build thread".
- f2-scripture-detail, other records may repeat "no desert text treats hard passages": see "For the build thread".
- original-sin-eucharist-faith, "Our fathers said that it was" on one saying: **stretch**. Homily XXVII.17 (lines 8230-8234) calls the bread and wine "the symbol of His flesh and blood". Rewording in finding 1.
- original-sin-eucharist-faith, `retrieval.retrieve_when` on infant baptism: a policy matter; under "For the project lead".
- origins-no-single-founder, Palladius missing from `sources`: **supported** (Palladius XXXII, lines 397-401); add the entry (finding 10).
- tithe, Conference XXI.30 "legal tithes": **supported** (`npnf211`, lines 45743-45776) but optional. The stronger omission is XXI.25 (finding 7).
- alexandria-continuity, `concedes` resting on Rubenson (unvendored): policy; under "For the project lead". Jerome, De Viris LXXXVIII (`npnf203`, lines 41177-41180) supports only "seven letters in Coptic ... letters truly apostolic in idea and language".
- alexandria-continuity, Evagrius locus "Greek philosophical training under the Cappadocian Fathers": not spoken; **partly supported**. Socrates IV.23, npnf202 lines 13527-13529 (main text): "He was ordained deacon at Constantinople by Gregory of Nazianzus, and afterwards went with him into Egypt". Palladius XXXVIII, `palladius_lausiac-history_clarke1918.txt` line 457: "ordained reader by the holy Basil". "Greek philosophical training" has no vendored passage. Suggested locus: "ordained reader by Basil and deacon by Gregory of Nazianzus (Palladius XXXVIII; Socrates IV.23); a channel distinct from an Alexandrian one".
- alexandria-continuity, "substantially non-elite": **fair** in direction (Socrates VI.7, npnf202 line 17583, "the more simple ascetics"; Budge vol. II, saying 154, line 1680, a monk "neither keen in intellect nor learned"). The Vita SS1 says Antony's parents "possessed considerable wealth", so "substantially" must stay.
- antony-literacy, all four unvendored-based elements: policy; under "For the project lead".
- strand-porousness, Nepheros and `concedes` resting on unvendored books: policy; under "For the project lead".
- strand-porousness, first locus still names "the Amoun/Antony founding link's most likely home": **unsupported**; reword (finding 11).
- strand-porousness, two entries with the same source_id: no fault.
- communal-wrong-unrepaired, process talk in `why_sources_cannot_answer`: **fault, non-blocking** (finding 12). Moses on Palladius XIX: **supported**, add.

## Second read of unchanged records

Only two unchanged records were assigned, so I read both, sentence by sentence.

- **desert.limit.communal-wrong-unrepaired.** Moses received as a robber: supported (Palladius XIX, lines 331-337). Leaking basket: supported (Budge vol. II, saying 542, line 1160). "We do not tell the other story - the one where the wrong was ours": **contradicted** by saying 606 (finding 4). "We tell no account, in full, ...": holds only with the "in full" and "name the harm" wording, and only once saying 606 is told. "Perhaps it happened ... we will not invent it": fair.
- **desert.limit.outsiders-condemned.** "No saying and no story of ours says so in those words": holds. Searched the Syriac sayings, both Palladius files, the Macarian homilies, Evagrius, the Pachomian rules and the Cassian part of npnf211 (lines 14912-56000, notes stripped) for heathen, pagan, unbeliever, infidel, idolater, Gentiles within 250 characters of hell, Gehenna, eternal or everlasting fire, punish, condemn, torment, perdition. The only hit with condemnation words is Cassian quoting 1 Corinthians 6 on Christians' sins (eternal fire for "idolaters" among others), not on those outside the faith; the other is the heathen made warm sooner than the lukewarm monk. Budge vol. II, ch. XIV, saying 16 (line 1396), the heathen priest at Scete, carries no judgment on him. The Vita locus ("hell" absent; "condemn" four times, none on outsiders) agrees with the fixer's recheck. "We said plainly that ours was the one true way": fair (Vita SS79-80). No finding.

## For the project lead

- Whether `concedes` and `held_against` in the contested records may keep claims that rest only on unvendored books (Rubenson, Brakke, Gould, the Nepheros edition, the world's analysis documents). The fixers left them; holding them would empty three records.
- Whether `retrieval.retrieve_when` lines about infant baptism in desert.limit.original-sin-eucharist-faith should stay, since no field answers them.
- Whether the Mark-at-Alexandria telling (Institutes II.5) belongs in `concedes` of desert.contested.alexandria-continuity as a point of contact with Alexandria's church (finding 2).

## For the build thread: same fault elsewhere

- desert.dw.jesus, desert.dw.god, desert.quote.the-word-took-a-human-body: the doubt-and-doctrine fixer says they may repeat "no account of how his death saves" (Conference XXIII.12 bears on them). I read the desert.dw.jesus `text`: it does not repeat that limit. The other two were not read in depth.
- desert.demo.honest-limit-scripture-difficulty, desert.dw.writings, desert.gravity.scriptural-engagement: the f2 fixer says they may repeat "no desert text treats hard passages" (Conference V.16, VIII.20-21, XIV.8 bear on them). desert.gravity.scriptural-engagement now scopes its `means` to "In the sayings", which is true as worded. The other two were not read in depth.
- The Mark-at-Alexandria telling (Institutes II.5) is missing from every origin telling in this set; other records that list the origin tellings (desert.dw.apostolic, desert.story.pachomius-founding, desert.core.desert) may have the same gap.
- desert.contested.strand-porousness keeps a "no vendored edition" locus for the apophthegmata; any other record that still says the sayings have no vendored edition is wrong in the same way.

## What was searched

The fifteen vendored files named by this world's source records: `anan-isho_paradise-v2-sayings_budge1907.txt`, `palladius_paradise-v1-syriac_budge1907.txt`, `palladius_lausiac-history_clarke1918.txt`, `macarius_fifty-spiritual-homilies_mason1921.txt`, `evagrius_praktikos_dysinger.txt`, `pachomius_rules-ethiopic_schodde1885.txt`, `bell_jews-christians-egypt-meletian-papyri_1924.txt`, `npnf202` (Socrates, Sozomen), `npnf203` (Jerome, Gennadius), `npnf204` (Athanasius), `npnf206` (Jerome), `npnf211` (Cassian), `anf04` and `anf09` (Origen), `origen_philocalia_lewis1911.txt`.

- Penalty and substitution (doubt-and-doctrine): all fifteen for "in our stead", "in our place", "instead of us", "bare/bore/bear our sins", "wounded for our", "chastisement of our", "made sin for us", "made a curse", "curse for us", "paid the penalty", "suffered for us", "died for us/all", "death for us"; then the desert-voice files for punishment, penalty, ransom, substitut, redeem, "price of" near Christ, Lord, cross or blood. Hits outside the desert voice (Athanasius's other works, Origen, Jerome, Theodoret) set aside; Festal Letters noted (finding 6).
- Doubt confessed: the sayings and both Palladius files for "I do not believe", "did not believe", "could not believe", "unbelie", "I doubt", "doubted", "doubt". Only saying 22 is a confessed doubt of faith.
- Eucharist: the desert-voice files for "antitype", "figure of the body", "bread and wine", "body and blood", "flesh and blood of". Found Homily XXVII.17 (finding 1) and Homily XI.9 ("a figure of the body of the Lord", of the brazen serpent, not the bread).
- Hard passages (f2): read Conference V.16, VIII.20-21, XIV.8, XVII (Rahab and Jacob), Vita SS16, saying 39.
- Origin tellings: Cassian (Institutes and Conferences) for "Mark", "Philo"; Sozomen, Socrates, Jerome and Palladius for "Philo", "Therapeut"; read Sozomen I.12-13 and Institutes II.5.
- Tithe: read Conference XXI.1-3, 7, 25-26, 33 and mapped the speakers of chapters IV to XXXII.
- Alexandria: read Palladius XI (line 251), Socrates VI.7 and VI.10, Vita SS69 and SS93, Jerome De Viris LXXXVIII.
- Kellia and movement between patterns: the five desert files and Sozomen for "Cellia", "Kellia", "the Cells", "Amoun", "Ammoun"; read Sozomen VI.31.
- Communal wrong: the sayings for "received him", "took him back", "they repented", "forgiveness" and the like; read saying 606.
- Outsiders condemned: see the second read above.
- Antony's writings: the sayings, both Palladius files, npnf204, npnf202 and Cassian for letters of or by Antony.

Could not check: the Coptic, Greek and Latin originals behind these English translations; any book not vendored (Rubenson, Brakke, Gould, the Nepheros edition, the Pachomian Lives, the Historia Monachorum).
