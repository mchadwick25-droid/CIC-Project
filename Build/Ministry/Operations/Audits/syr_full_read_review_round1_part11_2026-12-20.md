# syr full-read fix pass: independent review, round 1, part 11 (contested-claim and demonstration records)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-syr`, HEAD `db7a083a2f9438d62af45883f0d5cc57f0918f46`, base `aeb86dcdc943a4d5455c239d1f830b43865761d9`.

VERDICT: REVISE (2 blocking, 4 non-blocking; 0 dates to restore; 8 rulings)

| Record | Sentences changed | Result |
|---|---|---|
| syr.contested.bardaisan-nicene-floor | 5 (held_against 0 and 1, concedes 2, means) plus loci | Pass with one non-blocking finding (6) |
| syr.contested.diatessaron-name | 3 (held_against 0 and 1, means) plus loci and status | Pass with one non-blocking finding (5) |
| syr.contested.qyama-structure | 1 rewritten, 1 removed | Pass |
| syr.contested.rabbula-peshitta | 3 (held_against 0 and 1, concedes) plus loci and status | REVISE: finding 1 (blocking) |
| syr.demo.jesus | 2 | Pass |
| syr.demo.marriage-ending | 5 (turn, divergence_note, loci) | Pass with one non-blocking finding (3) |
| syr.demo.room-for-doubt | 5 (turn 1 and turn 2) plus loci | Pass in itself; see finding 2 (blocking, consistency with syr.dw.doubt) |
| syr.demo.suffering | 2 plus loci | Pass with one non-blocking finding (4) |

## Findings

### 1. BLOCKING. syr.contested.rabbula-peshitta, `held_against[0]`

Record words: "Gwynn, introducing Aphrahat, finds that Aphrahat already follows the Peshitto in the Old Testament, that his New Testament canon is apparently that of the Peshitto, and that he cites the separate Gospels as well as the Diatessaron."

Source: cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml. Line 13650: "He follows the Peshitto rather than the Greek, but not seldom departs from both". Line 13653: "His New Testament Canon is apparently that of the Peshitto". Lines 13669-13671: "his references seem to be to the separate Gospels as commonly read. It cannot be claimed for the Peshitto that he always or even usually follows its text".

Why: the claim under contest is about the four Gospels of the Peshitta. The record gives the two Gwynn points that favor an early Peshitta (Old Testament text, list of New Testament books) and leaves out the one point on the Gospels themselves, where Gwynn says Aphrahat does not usually follow the Peshitto text. Gwynn's "canon" means which books, not which text. As written, the sentence reads as if Aphrahat already used the Peshitta Gospels. That is misleading by selection. The Hogg sentence (anf09, lines 1943-1945, "from the fourth century onwards became more and more exclusively used—the Peshitta") can carry the "shift already under way" conclusion on its own.

Minimal fix: "Gwynn, introducing Aphrahat, finds that Aphrahat follows the Peshitto rather than the Greek in the Old Testament, though not always. In the Gospels he cites the separate Gospels as well as the Diatessaron, but he does not usually follow the Peshitto text. Hogg writes that the Peshitta came into more and more exclusive use from the fourth century onwards. On that reading Rabbula promoted a shift already under way rather than originating it."

### 2. BLOCKING. Consistency: syr.dw.doubt against syr.demo.room-for-doubt (both changed in this pass)

syr.demo.room-for-doubt, `exchange[1].text` (new): "They did warn against doubt. The same teacher tells how Simon began to sink when he doubted. They also warned against taking God apart like a puzzle to be solved." This is supported: npnf213, lines 24960-24972 ("when in respect of his faith he doubted, and began to sink, our Lord called him, thou of little faith ... Doubt ye not, lest ye sink down in the midst of the world, even as Simon when he doubted began to sink").

syr.dw.doubt (outside this set, but changed in this pass and named in the task) still says:
- `use_note.means`: "... and that only prying scrutiny of the Godhead was warned against."
- `positions[2]`: "what is warned against is prying dissection of God, not the struggling questioner"
- `text`: "What we distrusted was not the struggling believer. It was the prying scrutinizer".

Why: "only" is a false limit. The same Aphrahat Demonstration I that syr.dw.doubt cites for the building image warns "Doubt ye not" (lines 24960-24972), and syr.dw.doubt's own new sentence ("We prayed that we would not perish among doubts", npnf213 lines 23929-23930) treats doubt as a danger too. The two records now tell the same teaching two ways: the demo says doubt was warned against; the doctrinal witness says only prying was. The fixer of the demo flagged this as unsettled; it is a real contradiction.

Minimal fix for syr.dw.doubt: `use_note.means`: "We say faith was a building rising over a lifetime, that hard outside questions were answered openly, and that our teachers warned against doubt and against prying scrutiny of the Godhead." `positions[2]`: "what is warned against is doubt and the prying dissection of God; the believer still being built is not cast off". In `text`, after "A building is not finished in a day.", replace the two sentences with: "Our sage did warn against doubt. He told how Simon began to sink when he doubted. We distrusted most the prying scrutinizer, the one who would take the Godhead apart like a problem to be solved." (If "most" is felt as a ranking, use "We also distrusted the prying scrutinizer".)

### 3. NON-BLOCKING. syr.demo.marriage-ending, `exchange[1].text` and `confidence.divergence_note`

Record words: "A dialogue from Edessa, told by the pupils of Bardaisan, says our brethren there did not kill a wife who was unfaithful. They withdrew from her and gave her over to the judgment of God." Divergence note: "No text of this world gives a ruling on divorce or on marrying again. Two texts come near. In the Book of the Laws, Christians at Edessa do not kill a wife who commits impurity."

Source: cic/texts/anf08_twelve-patriarchs-clementina-apocrypha-edessa-syriac.xml, lines 68982-68984: "nor do those who are in Edessa kill their wives or their sisters when they commit impurity, but they withdraw from them, and give them over to the judgment of God". The fact is supported, and the turn names who told it.

Why: records/syr/source/syr.source.bardaisan-book-of-laws.md, `attribution_status`, calls the dialogue a "NAMED COMPARANDUM ... excluded as a founding voice of this world", and its body says Bardaisan "is quoted as a documented contemporary the world answered, never as its own voice". syr.limit.marriage (changed in this pass) calls it "The comparandum dialogue". The demo's "our brethren" folds that text's Christians into the voice's own "we". The dialogue does say "brethren" and "us Christians", so this is a framing tension, not a false claim. Also "unfaithful" narrows "commit impurity" (the passage covers sisters too); see ruling 6.

Minimal fix: "A dialogue from Edessa, written down by Bardaisan's pupils, says the Christians there did not kill a wife who fell into impurity. They withdrew from her and gave her over to the judgment of God." Whether this comparandum may be voiced on a pastoral question at all is under "For the project lead".

### 4. NON-BLOCKING. syr.demo.suffering, `exchange[1].text` (changed sentence)

Record words: "What we held instead was that God's answer was not a promise of exemption. It was presence, and resurrection after."

Source: npnf213, lines 27988-27990 (Dem. XXI.23): "And also in our days these things happened to us also on account of our sins; but also that what is written might be fulfilled, even as our Redeemer said:—These things are to be."

Why: the participant asks "Why does God allow suffering like this?" The same Demonstration that the turn draws on gives the teacher's own answer to why: our sins, and that what is written must come to pass. The turn gives presence and resurrection as "what we held instead" and leaves that answer out. Nothing said is false, and "presence" stands on XXI.21 ("the spirit that preserved Daniel", line 27950 area). But the turn is thinner than its source on the exact question asked.

Minimal fix: after "It was presence, and resurrection after." add: "Our teacher also said these things came on us because of our sins, and so that what is written would come true."

### 5. NON-BLOCKING. syr.contested.diatessaron-name, `held_against[0]` and `use_note.means`

Record words: "The one text of this world's own that names the harmony, the Doctrine of Addai, calls it the Diatessaron"; means: "since the one text of ours that names the harmony, our story of Addai, calls it the Diatessaron."

Sources: Doctrine of Addai, cic/texts/addai_doctrine-of-addai.txt, line 65 ("to the reading of the Old and New Testament, of the Diatessaron") and note 62, lines 219-221: confirmed. Searched all syr vendored files for "Diatessaron", "mixed", "Mhallete", "Mepharr", "Distinct Gospel": no in-window text other than the Doctrine of Addai (and its Cureton fragment in anf08, lines 62105-62109, the same work) uses a title for it. So the limit, read as "names it by a title", holds.

Why it could be stronger: the removed point (Ephrem "says simply 'the Gospel'") was rightly held, since Ephrem's commentary is not vendored. But Aphrahat, a vendored voice of this world, quotes the harmony's opening as "the beginning of the Gospel of our Saviour:—In the beginning was the Word" (npnf213, lines 24765-24766), and Parisot's preface reads that as the Diatessaron's opening (cic/texts/aphrahat_demonstrationes-1-22-syr-lat_parisot1894.txt, lines 2262-2265: "Sicut scriptum est in capite Evangelii Vivificatoris nostri : In principio erat Verbum ; his revera Diatessaron orditur"). That is vendored support for the old "simply the Gospel" point in another voice. Note also Parisot line 2258: "seu « mixtum », ut vocant Syri" (an undated editor's remark that the Syrians call it "mixed"); it does not date the name, so it does not undercut the contest, but the record does not mention it.

Minimal fix: add to `held_against[0]`: "Aphrahat, quoting its opening words, calls it only the Gospel of our Saviour, as Parisot reads him." Same fault elsewhere: syr.term.ewangeliyon-da-mhallete `senses.evidential` (below).

### 6. NON-BLOCKING. syr.contested.bardaisan-nicene-floor, `concedes` closing sentence

Record words: "Eusebius himself calls him a most skillful disputant who wrote dialogues against Marcion's followers, and a powerful defender of the faith. Ecclesial standing and doctrinal content are separate tests: both truths stand together."

Source: npnf201, lines 26633-26638 (supported: "a most skillful disputant ... (for he was a powerful defender of the faith)"); line 26656: "Nevertheless he did not entirely wash off the filth of the old heresy."

Why: the fixer rightly held the deacon or presbyter tradition (Ramelli, unvendored; I found no vendored text carrying it: searched Bar Hebraeus vol. 3, npnf201, npnf202, npnf203, anf08, Mitchell for "deacon", "presbyter", "Bardes", "Bardai"). With it gone, "ecclesial standing" now rests on Eusebius's praise alone, and the same chapter says he kept some of the old heresy. "Both truths stand together" still reads well, but "ecclesial standing" claims a little more than Eusebius gives.

Minimal fix: "Eusebius's praise of him and the faults in his teaching can both be true."

All other changed and added sentences in the set were checked against their passages and found supported or fair. Specific checks: Bardaisan stanzas I and XCI (Mitchell lines 1940, 2122), Burkitt lines 2656, 2660, 2664, McGiffert note 2 lines 26529-26559; Hogg anf09 lines 1914-1923 and 1929-1945; McGiffert on IV.29 lines 26437-26443; Aphrahat Dem. VI.4 lines 25835-25846, VI.8 lines 25962-25975; Hallock VII.20 line 57, VII.3-4 lines 40-41; Dem. I lines 24955-24972; Ephrem homily line 23930; Dem. XXI.1-2 lines 27416-27440, XXI.21-23 lines 27940-27994; On Our Lord lines 22300-22318; Nativity Hymn I line 17530 and Hymn III lines 17871-17873. Quoted spans of 3+ words in the changed fields match their sources.

## Dates to restore

None. The diff shows no AD year or span removed or changed for dating reasons. "(420s-430s)" (diatessaron-name) and "two-century normative run" and "early fifth century" (rabbula-peshitta) were kept. The removed "Malki 2024" and "fourth- through eighth-century" (qyama-structure) went with an unvendored scholar's argument, not for dating.

## Rulings on the fixers' unsettled items

1. bardaisan-nicene-floor, Theodoret's letters on docetism (npnf203, lines 35084-35087): no spoken sentence; policy. Under "For the project lead".
2. bardaisan-nicene-floor, diatessaron-name, qyama-structure, rabbula-peshitta: etic fields above grade 10. Policy; not a spoken sentence. Unchanged.
3. diatessaron-name, "(420s-430s)": dates rule; stays as before. Not a finding.
4. rabbula-peshitta, "two-century normative run", "early fifth century": dates rule; stays. Gwynn (line 13667, "circulated largely in the East until far on in the following century") and Hogg (d. 435) do not contradict it.
5. qyama-structure, unvendored Malki source entry left with no sentence resting on it: no spoken sentence; fine as is.
6. marriage-ending, "unfaithful" for "commit impurity" (anf08, line 68983): fair liberty for a wife, but narrower than the text. Minimal true rewording: "a wife who fell into impurity".
7. marriage-ending, voicing the Book of the Laws on a pastoral question: the sentence is supported by the passage and attributed. Framing conflicts with the source record's comparandum rule (finding 3). The policy question goes to the lead.
8. room-for-doubt, syr.dw.doubt's frame that only prying was warned against: contradicted by Dem. I (npnf213, lines 24960-24972). Made finding 2 (blocking) with rewording.

## Second read of unchanged records

Only one record was left unchanged in this set, so I read it: syr.demo.unsettled.

- "In 344 our sage's letter grieved that men asked who was senior in ordination, not who feared God.": Parisot, Dem. XIV, lines 36245-36248 ("nec nostro tempore cito reperitur vir qui roget : Quis timet Deum? sed magis : Quis est in ordinatione antiquior ?"); the letter's own dating, lines 42450-42454. Supported.
- The synod of 410 under Yazdgird's peace, the seat of Seleucia and Ctesiphon first, its bishop "le chef de tous les évêques", and bishops who each "s'applique à ravir l'autorité à son profit": Chabot, lines 16153-16172 and 17640-17656, 17716-17717. Supported. "That was the open question, honestly told" is fair: the canon itself names the disorder it settles at the window's end.
- Argument with the Jews face to face (Dem. XXI.1, npnf213 lines 27420-27424); writings against circumcision, sabbath and foods (Dem. XI, XIII, XV): supported.
- "In our writings, we have their words only as our own writers set them down.": true; no Jewish-authored text among the files the syr source records name.
- "He called the followers of Mani sons of the Serpent." (Mitchell lines 903-909, "the Sons of the Serpent" under the heading on why the Manichaeans charm serpents) and "He named Satan the father of Mani, Marcion and Bardaisan alike." (Mitchell lines 660-664, "Satan, their father", in the passage comparing the three): supported.
- Guards and framing sentences: fair.

No faulty sentence found.

## For the project lead

- Comparandum in a pastoral answer: syr.source.bardaisan-book-of-laws says the dialogue is "never" this world's own voice, yet syr.demo.marriage-ending now voices its Christians as "our brethren", and syr.limit.marriage cites it as a comparandum. Should a comparandum text be used in a demonstration answer at all, and if so, in what framing?
- Theodoret's letters (npnf203, lines 35084-35087) carry a docetic charge against Bardaisan, but the Theodoret source record covers only the Ecclesiastical History. A new source record would be needed to voice it.
- Demonstration records carry no `use_note`, so the "status provisional where spoken fields changed" check cannot apply to them. All four changed demonstrations have changed spoken turns.
- Parisot's preface (line 2258) says the Syrians call the harmony "mixtum". It does not date the name, but it bears on the naming contest and may deserve a line in held_against or concedes.

## For the build thread: same fault elsewhere

- syr.dw.doubt: `use_note.means` "only prying scrutiny of the Godhead was warned against", `positions[2]`, and `text` "What we distrusted was not the struggling believer" (finding 2).
- syr.term.ewangeliyon-da-mhallete, `senses.evidential`: "Of our own writings, only our story of Addai names the harmony, and it calls it the Diatessaron." Same limit as finding 5; true if "names" means a title, but Aphrahat's "Gospel of our Saviour" (npnf213 line 24765) could be added.

## What was searched

- Diffs base to HEAD for all eight changed records, and for syr.dw.doubt; whole working-tree text of each; each record's notes file.
- Vendored files named by records/syr/source/*.md, searched for: Diatessaron, mixed, mixtum, Mhallete, Mepharr, Distinct Gospel (all syr files); Bardes, Bardai, deacon, presbyter (npnf201, npnf202, npnf203, Bar Hebraeus vol. 3, Mitchell, anf08); Peshit, Peshitto (npnf213 Gwynn, anf09 Hogg); répudi, divorc, femme, épous, mari, noces (Chabot, synod of 410 and 420, lines 16074-18550; later-synod hits at 22315 and 27792 are outside the window); doubt (Aphrahat and Ephrem in npnf213); the Gospel of our Saviour (npnf213).
- Consistency checked against syr.limit.marriage, syr.term.ewangeliyon-da-mhallete, syr.source.bardaisan-book-of-laws, and the other records in this set (the Rabbula and Theodoret sequence agrees between diatessaron-name and rabbula-peshitta).
- Front matter: no confidence mark raised; changed contested records have `use_note.status: provisional`; bodies empty where changed; `means` one sentence; `not_for` at most three lines; no record-talk words in the changed emic turns; no "modern" or scholar name in any contested `claim`.
- Not checked: the unvendored books (Possekel, Ramelli, Drijvers, Petersen, Malki, Griffith, Vööbus, Crawford), since they are not in the repo.


## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit e6f81dc3), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead. Dates listed to restore were put back as they stood before the pass, except where the fixer's notes say why not; whether such dates may be voiced is the project lead's open question, carried in this world's Open Gaps entry 70. Each record's notes file in `records_full_read_2026-12-20/syr/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in entry 70. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
