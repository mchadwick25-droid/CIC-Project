# Desert full-read fix pass: review round 1, part 11 (demonstration records)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-desert`, HEAD `e9c840b9db7b0e82f2606178d34493146cde403d`, base `d958f510fb016d07c64d430021f55b8be1db1347`. Read-only review. Nothing in the repo was changed except this file.

VERDICT: REVISE (2 blocking, 6 non-blocking; 0 dates to restore)

## Changed records

| Record | Spoken sentences changed | Result |
|---|---|---|
| desert.demo.center-coming-to-belief | 5 old sentences (1, 2, 4, 9, 10) rewritten; sentence 1 became 6 sentences; divergence_note and both loci rewritten; body emptied | Pass with non-blocking (finding 7) |
| desert.demo.center-how-we-know | 7 old sentences (1, 2, 3, 4, 7, 9, 10); one sources entry removed, one added; body emptied | Pass with non-blocking (findings 4, 5) |
| desert.demo.center-who-was-jesus | 5 old sentences (1, 2, 8, 11, 12); locus extended; body emptied | Pass with non-blocking (finding 6) |
| desert.demo.honest-limit-scripture-difficulty | All 7 old sentences (2 removed, 5 rewritten into 15); divergence_note and loci rewritten; one sources entry added; body emptied | Pass with non-blocking (finding 8) |
| desert.demo.identity-collision-divorce | 3 old sentences; locus extended; body emptied | Pass |
| desert.demo.identity-collision-someone-like-me | 1 old sentence (clause cut); body emptied | Pass |
| desert.demo.identity-collision-womens-authority | 4 old sentences; body emptied | REVISE (finding 1) |
| desert.demo.lament-suffering | 4 old sentences (two became three); locus extended; body emptied | Pass with non-blocking (finding 3) |
| desert.demo.quiet-head | 1 old sentence (became 2); one sources entry added; body emptied | Pass |

Front matter, all nine: no confidence mark was raised (only `divergence_note` text and `sources` changed in the confidence and sources blocks). Every body is now empty. These are `record_type: demonstration` records. None has a `use_note` block, so the `use_note.status`, `means` and `not_for` checks do not apply. All nine still say `status: ready` (see "For the project lead"). I found no record-talk word in the changed spoken sentences ("source", "record", "survives", "reach us", "evidence", "attested", "documented", "preserved", "what we kept", "come down", "modern"). The only hit for "what we have" is "That is what we have to give you" in center-how-we-know, which is not archivist talk.

## Findings

### 1. BLOCKING. desert.demo.identity-collision-womens-authority, exchange[1].text, false limit
Changed words: "This is one short saying carrying a large question, and we have told you what we tell, not more." The unchanged sentence before them sets this up: "But we do have one clear case."

The record now says that the one Sarah saying is all we tell on whether a woman could carry authority among us. The vendored texts that this world's source records name tell more:
- `cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt` (desert.source.apophthegmata-patrum, kind vendored), line 620, sec. 276: "Mother Sarah sent a message to Abbâ Paphnutius, saying, 'Dost thou think that thou art doing God's work in allowing thy brother to be reviled?'" Here a woman rebukes an abba. That bears straight on authority.
- Same file, more sayings of Mother Sarah: line 604 (sec. 268), line 926 (sec. 428), line 1210 (sec. 566), line 1524 (no. 75), and line 470 (sec. 203, "Mother Sarâ, who dwelt above the river").
- `cic/texts/palladius_lausiac-history_clarke1918.txt` (desert.source.palladius-lausiac-history, kind vendored), line 571, ch. LIX [1]: "Amma Talis, an old woman who had spent eighty years in asceticism ... With her dwelt sixty young women who loved her so greatly that no key even was fixed on the outer wall of the monastery ... but they were kept in by love of her." Line 409, ch. XXXIII [1]: the Tabennesiot "monastery of women with some 400 members".

The fixer saw line 620 and left it out for scope (notes, "Not settled"). Their change 4 still wrote a new limit sentence that these passages contradict. The unchanged `divergence_note` ("one of a small number of sayings ... genuinely thin material") is not spoken, but it leans the same way. It should be narrowed with the turn.

Minimal fix (replace the last sentence, and soften "one clear case"):
"But we do have one clear case." becomes "But we do tell of women like that."
Then, after "...what led her to say it.": "We tell other sayings of hers too. Once she sent word to Abba Paphnutius. She asked him if he thought he was doing God's work by letting his brother be reviled. And Amma Talis led sixty young women. They loved her so much that her convent needed no lock on its door. That is a few sayings carrying a large question, and we will not make them say more."
Add the line 620 locus to `sources`. Add a Palladius ch. LIX locus (line 571) if Talis is used.

### 2. BLOCKING. desert.demo.center-jesus-as-god (UNCHANGED record, second read), exchange[1].text, misattribution
Words: "About the word Trinity itself: we did not spend our days arguing doctrine. Athanasius says Antony held it by refusing communion with anyone who taught otherwise."

Here "it" can only point back to "the word Trinity". So the sentence makes Athanasius say that Antony held the Trinity. The Vita never uses the word. I searched `cic/texts/npnf204_athanasius-select-works-letters.xml`, lines 30986-33600 (the Vita), for "Trinity" and found 0 hits. What Athanasius says is narrower. SS68, lines 32906-32920: "he never held communion with the Meletian schismatics ... he loathed the heresy of the Arians, and exhorted all neither to approach them nor to hold their erroneous belief." SS69: "have no fellowship with the most impious Arians." The Meletians were a schism, not people who "taught otherwise" about God. So "anyone who taught otherwise" is also wider than the text.

Minimal fix: "About the word Trinity itself: we did not spend our days arguing doctrine. Athanasius says Antony would not hold communion with the Arians, and told everyone to keep away from them."

### 3. NON-BLOCKING. desert.demo.lament-suffering, exchange[1].text, the new sentences contradict each other
Changed words: "It was not death Antony wanted. When the persecution came, he prayed to be a martyr, and the Lord kept him back."

Each clause is sourced, but side by side a listener hears a contradiction. Vita SS46, lines 32364-32395: "he longed to suffer martyrdom" and "he prayed himself to be a martyr". The old turn bridged the two ideas with "It was to give the whole of ourselves", and that bridge was rightly held under OG-51. Without it, "not death" stands right before "prayed to be a martyr". The rest of the change is correct. It names Athanasius, keeps the martyrdom link to Antony alone (OG-51) and matches SS47, line 32396ff: "was there daily a martyr to his conscience, and contending in the conflicts of faith."

Minimal fix: "But Antony did not go to the tombs to die. Once, when the persecution came, he did pray to be a martyr, and the Lord kept him back."

### 4. NON-BLOCKING. desert.demo.center-how-we-know, exchange sentence 7 and sources, wrong class on a replaced claim
Old words: "A smaller circle among us went further, collecting verses into a weapon to speak back to a tempting thought the moment it arose." The notes class this as "RESTS ON UNVENDORED (the Antirrhetikos, consult-only)". The fixer also removed the desert.source.evagrius-praktikos entry, which is kind vendored, so no removal count is owed.

A vendored later teller does support the core of the old sentence. `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml`, line 13542 (Socrates IV.23; desert.source.socrates-historia-ecclesiastica has `kind: vendored`): "A third is designated Antirrheticus, and contains selections from the Holy Scriptures against tempting spirits, distributed into eight parts". `desert.dw.writings` (outside this set) already tells it that way: "Later tellers say he gathered verses into a book against the tempting spirits, in eight parts."

The new sentence is true and sourced. Conference X.10, lines 36317-36404, says "delivered to us by a few of those who were left of the oldest fathers, so it is only divulged by us to a very few" and "O God, make speed to save me: O Lord, make haste to help me". So nothing wrong was added. The record lost a supported strand, and the stated reason for dropping it was wrong.
Optional fix: add one sentence after the Cassian sentence: "Later tellers say Evagrius gathered verses against the tempting spirits into a book of eight parts." Add a Socrates IV.23 locus (line 13542).

### 5. NON-BLOCKING. desert.demo.center-how-we-know, exchange sentences 4-5 (new), unclear pronoun
Words: "Antony would not learn letters as a boy. But he listened so closely when they were read that he remembered all of it".
Grammatically, "they" points to "letters", not to the Scriptures. The facts are supported. SS1, lines 31214-31233: "he could not endure to learn letters ... attentive to what was read". SS3, lines 31293-31297: "he remembered all, and afterwards his memory served him for books."
Fix: "But he listened so closely when the Scriptures were read that he remembered all of it".

### 6. NON-BLOCKING. desert.demo.center-who-was-jesus, exchange last sentence and divergence_note
(a) The rewrite made the closing pronoun unclear. "The struggle had moved inward, fought now within him rather than before a sword. Following him meant following him into that." The "him" in the sentence before means Antony, so "Following him" now reads as following Antony. Fix: "Following Jesus meant following him into that."
(b) The `divergence_note` was not changed: "This world's own emic material answers who Jesus was obliquely ... rather than through direct theological statement". The fixer's own new locus shows otherwise. SS74, lines 33013-33040: "the Word of God was not changed, but, being the same, He took a human body for the salvation and well-being of man". SS69 has the same kind of statement. The note is not spoken, but it now disagrees with the record's own sources. Fix: "...answers who Jesus was mostly through what following him required, though Antony also says who he was when pressed (SS69, SS74)."

### 7. NON-BLOCKING. desert.demo.center-coming-to-belief, divergence_note and sources locus, line range
Both say "vendored lines 1414-1415" for the Scete elder. In `cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt`, line 1415 is blank. The sign at the Mysteries and "I believe, O Lord, that the bread is Thy Body" are on line 1416. Fix: "lines 1414-1416".
The spoken retelling checks out against lines 1414 and 1416. Line 1414: "a man of great labours but simple in the faith"; "not in very truth the Body of Christ, but a similitude of His Body"; "O Lord, Thou knowest that it is not from wickedness that I do not believe"; "Let us pray to God for the whole week". Line 1416: "there appeared to the three of them as it were a child on the table"; "he cried out with a loud voice". Only "Two fathers prayed with him" is loose: line 1414 says "each man went to his cell". It is still a fair telling of a shared week of prayer.

### 8. NON-BLOCKING. desert.demo.honest-limit-scripture-difficulty, divergence_note, process talk
New words: "An earlier version voiced a gap in our own teaching on Scripture's hard parts; those passages contradict it, so the turn no longer says it." This narrates the build history inside a record field, the same kind of thing OG-50 took out elsewhere. The field is not spoken. Fix: delete that sentence and keep the rest.
The spoken turn checks out. Budge line 1178, sec. 551: "each of them said, 'I have never yet understood it' ... Abbâ Joseph saith, 'I do not know.' And Abbâ Anthony said unto him, 'In truth, Abbâ Joseph, thou hast found the way to say, "I do not know."'" Cassian Conference XIV.10, lines 39090-39152: "endeavour first to secure steadfast humility of heart"; "the whole series of the Holy Scriptures should be diligently committed to memory and ceaselessly repeated"; "which while we were trying to commit them to memory we could not understand ... we can afterward see more clearly ... especially when we reflect on them in silence in our meditation by night." Nesteros is named, and Cassian is his reporter, which the world file allows.

## Other checks on the changed records (no finding)
- coming-to-belief, Arsenius: Budge lines 54 and 56 match the two-prayer telling ("flee from men"; "flee, keep silence, and lead a life of silent contemplation"). Moses: Lausiac ch. XIX, line 337, has six years of night prayer and a year of illness.
- how-we-know, sentence 1: "We also had what the church handed down to us with them" matches Budge line 1414: "according to what the Holy Catholic Church hath handed down to us, even so do we believe". The removed false limit ("nothing more, nothing of our own alongside them") was rightly removed. Sentences 9-10: "a small number of verses" and "a few verses" were rightly replaced. Conference XIV.10 says "the whole series of the Holy Scriptures should be diligently committed to memory".
- who-was-jesus: SS2-3, lines 31234-31297, support the two hearings, the land given to the villagers, "reserving a little however for his sister's sake", and "committed his sister to known and faithful virgins". The OG-51 fix is correct: Antony alone, with Athanasius named.
- divorce: "The reason Antony gave for turning him away was his age" matches Lausiac line 355: "You are an old man, sixty years old; you cannot become a monk here." The held universal was rightly held. The remarriage limit: I searched Budge vol. 2, the Lausiac and npnf211 for "marry again", "married again", "second marriage", "remarr", "digam" and "another husband". There were 0, 0 and 1 hits, and the one hit is in Vincent of Lerins, not the desert's voice. So the limit is true for the desert's own tellers.
- someone-like-me: the cut clause was archivist talk, and the limit that remains is about this participant.
- lament: "had himself shut inside one of the tombs far from his village" matches SS8, lines 31450-31470: "tombs, which happened to be at a distance from the village ... the other having shut the door on him". "His own answer was this" matches SS9: "If there had been any power in you, it would have sufficed had one of you come".
- quiet-head: Budge line 2120, no. 368 (in the Questions and Answers division that starts at line 1362): "Anthony said, '... he must expect temptation until the end.'" The new sentence is fair. The "So" that links it to "we looked for a fight" is a mild, fair link.
- Consistency in the set: who-was-jesus and lament now tell SS47 the same way ("Athanasius says", "a martyr every day in his own conscience"), and both keep it to Antony (OG-51). how-we-know and scripture-difficulty now agree with each other and with `desert.limit.f2-scripture-detail` ("But we also took up hard passages") and `desert.dw.writings` ("Many of us learned it by heart"). The same Arsenius and Moses material reads the same in coming-to-belief and someone-like-me.

## Dates to restore
None. No AD year or span was removed or changed in this set. "At sixty" is Palladius's own number (ch. XXII [2], line 355) and stands as it was.

## Rulings on the fixers' unsettled items
- coming-to-belief, the same false limit in desert.dw.someone-like-me and desert.limit.doubt-and-doctrine: this concerns other records. I grepped them for "doubted and then came to believe" and "doubt-confessed" and found none. doubt-and-doctrine's statement now opens "what to do when you cannot believe?" No ruling needed here.
- coming-to-belief, the apophthegmata entry has no license field: not spoken and was there before. No ruling.
- how-we-know, desert.dw.writings may carry "nothing more" and "small number of verses": I checked. It now says "We added no scripture of our own, though our fathers wrote rules, letters and teaching beside it" and "Many of us learned it by heart". Neither fault is present.
- who-was-jesus, "a second giving weeks or longer later" in desert.story.antony-call: a grep for "weeks or longer" across records/desert found 0 hits. Nothing to rule on.
- scripture-difficulty, the honest-limit tag: a policy question, under "For the project lead".
- scripture-difficulty, desert.limit.f2-scripture-detail and desert.gravity.scriptural-engagement: f2-scripture-detail is already corrected (see above). I did not read scriptural-engagement; it is listed below.
- scripture-difficulty, Origen's Philocalia not used: supported. It is Origen's voice, not the desert's.
- divorce, desert.dw.marriage-ending may carry the universal: its positions say "Paul's marriage ended through his wife's unfaithfulness, and that was not held against him". That is about Paul, not a universal, so it is fair.
- divorce, "at sixty": supported, Lausiac line 355, "sixty years old".
- womens-authority, Sarah's rebuke to Paphnutius (line 620): ruled CONTRADICTED. The turn's limit sentence is false against it. See finding 1 for the rewording.
- womens-authority, Sarah's seven years against the devil of fornication (line 1210): "What it cost her, we are not told" is FAIR. The participant asks what authority cost her, and line 1210 is about the cost of her ascetic fight. Optional: "What her authority cost her, we are not told."
- womens-authority, the Greek labels diakrisis and apophthegma: FAIR as labels. They rest on the world's term records, not on the Syriac-English text. Whether labels need a vendored Greek anchor is a policy question.
- lament, "We do not give you a reason why God allows such suffering.": FAIR. It speaks of what this answer does, not a claim that we give no reasons. The texts do give reasons in single cases: Vita SS10 ("I waited to see thy fight"), Lausiac ch. XIX [10], line 337 ("this is why you have been oppressed, for your good") and ch. XXIII [6], line 361. Optional, to be stronger: "We do not give you one reason that covers all suffering."
- lament, the editor's age note in SS10: not voiced. No ruling.
- quiet-head, sources that are records rather than source records: a policy question, under "For the project lead".
- quiet-head, the hesychia label the old body mentioned: the turn has no such label, so no spoken sentence is affected.
- center-jesus-as-god (unchanged), the editor's date "July 25-27, 338" in SS69: not voiced. No ruling.

## Second read of unchanged records
There was only one unchanged record, desert.demo.center-jesus-as-god, so I read it sentence by sentence.
- "We held plainly that he was not some lesser, created thing." Fair. SS68 has Antony "exhorted all neither to approach them nor to hold their erroneous belief".
- "Once we were pressed to say so in public. The bishops summoned one of us down from his own mountain to answer the Arians in Alexandria". Supported. SS69: "being summoned by the bishops and all the brethren, he descended from the mountain".
- The paraphrase of the formula: supported, SS69 ("not a created being, neither had He come into being from non-existence ... Eternal Word and Wisdom of the Essence of the Father ... impious to say, 'there was a time when He was not'").
- "we did not spend our days arguing doctrine": fair, a statement of manner.
- "Athanasius says Antony held it by refusing communion with anyone who taught otherwise.": see finding 2 (BLOCKING).
- "Visiting Greek philosophers came to test one of us more than once at his own mountain, and he answered them too." Supported. SS72-74: two philosophers "in the outer mountain", "others such as these", "certain others came".
- The closing line is the voice's own; no claim.
- The body is still present. That is not a finding, since the record was not changed in this pass.

## For the project lead
- Demonstration records have no `use_note` block. All nine changed records still say `status: ready` even though their spoken turns changed. Should a changed demonstration's top-level `status` go provisional, the way `use_note.status` does for other record types?
- desert.demo.honest-limit-scripture-difficulty is still tagged `honest-limit`, but its turn now gives what the texts say and keeps only a limit about the reader. Should the tag stay? (The fixer asked this.)
- desert.demo.quiet-head's `sources` cite two other records (desert.dw.the-heart-and-the-spirit, desert.quote.the-eight-generic-thoughts) rather than source records. This was there before the pass.
- desert.demo.identity-collision-womens-authority: the fix in finding 1 adds Amma Talis from Palladius. Do you want the turn to reach beyond the sayings collection for women's authority, or to stay with Sarah only (line 620 alone would cure the false limit)?

## For the build thread: same fault elsewhere
- desert.story.sarah-answer, `absent_detail`: "This is one of a small number of sayings we keep under the name of an amma - genuinely thin material". "A small number" is true, since Budge vol. 2 names Mother Sarah in about seven sayings. But "genuinely thin" and "we keep" (archivist talk) lean toward the same limit as finding 1. Worth a look with line 620.
- desert.gravity.scriptural-engagement: the scripture-difficulty fixer says it may carry the false limit on Scripture's hard parts. I did not read it.
- The fixers' other pointers (desert.dw.someone-like-me, desert.limit.doubt-and-doctrine, desert.dw.writings, desert.limit.f2-scripture-detail, desert.dw.marriage-ending, desert.story.antony-call): I checked each for the words named and found the fault no longer present.

## What was searched
- Diffs, base to HEAD, for all nine changed records, and the working-tree text of all ten records.
- Notes files for all ten in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/desert/`.
- `cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt`: lines 54-56, 98, 470, 604, 620, 926, 958, 1178, 1210, 1362, 1413-1417, 1524, 2120, 2438. I also grepped for division headings and for "Mother", "Amma" and "virgin".
- `cic/texts/palladius_lausiac-history_clarke1918.txt`: lines 331-337 (ch. XIX), 353-357 (ch. XXII), 409 (ch. XXXIII), 571 (ch. LIX), and the chapter list.
- `cic/texts/npnf204_athanasius-select-works-letters.xml`: Vita SS1-3 (31214-31297), SS8-10 (31450-31529), SS19 (31709-31730), SS46-47 (32364-32404), SS68-73 (32906-33012), SS74 (33013-33040). I also searched the Vita (30986-33600) for "Trinity" and found 0 hits.
- `cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml`: Conference X.10 (36317-36404, with the "passion of gluttony" line at 36381), Conference XIV.10 (39090-39152), and the Conference headings.
- `cic/texts/evagrius_praktikos_dysinger.txt`: searched for "antirrh", "scripture", "contradict", "answer", "psalm" and "reading". There is no Antirrhetikos method in the Praktikos.
- `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml`: searched for "antirrh" (line 13542, Socrates IV.23).
- The remarriage terms in Budge vol. 2, the Lausiac and npnf211 (see "Other checks").
- Source records `records/desert/source/`: kind and edition of apophthegmata-patrum, cassian-conferences, athanasius-vita-antonii, palladius-lausiac-history, evagrius-praktikos, macarian-homilies, socrates-historia-ecclesiastica and jerome-de-viris.
- For record-talk words, the spoken exchange text of all ten records. For the fixers' cross-record pointers, the records named above.
- Not checked: desert.gravity.scriptural-engagement; Greek-language anchors for the term labels.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 17 revise and 2 pass across the 19 files, with 41 blocking findings. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 2cec904c), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/desert/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Three things the build thread did itself after the fix round and before the commit. First, its fix brief had told the fixers that every `sources` entry needs a `license` line, though at the base many entries had none; the fixers therefore added license lines widely. The lines on entries for vendored public-domain sources and for the Praktikos (cc-by-4.0) agree with the source records and stay. The 14 lines reading `in-copyright-consultation` on entries for unvendored sources were a value taken by analogy from other worlds; they were taken out again, so those entries stand as at the base. Second, part 1 finding 6 was optional and the fixer applied it: two sentences on Abbot Piamun's "living martyrs" (Conference XVIII.7) in `desert.dw.death-wish`. They were taken out again, because they bear on OG-51 and that is the project lead's to weigh; the passage does say what they said. Third, part 19 finding 1 (`desert.quote.three-years-a-servant`, `modern_lens_note`) had not been applied; the build thread applied it in the reviewer's words.

Dates. One date was listed to restore (part 16, "second-century" in `desert.quote.never-kneel-saturday-to-sunday`) and it stands again as at the base. Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry for this read. Items under "For the project lead" were left as they are and are carried there too. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
