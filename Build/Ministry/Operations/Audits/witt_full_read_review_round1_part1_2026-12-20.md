# Witt full-read fix pass: independent review, round 1, part 1 (2026-12-20)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-witt`, HEAD `7cca0c00df0539b6450ec254e977fdf3efa2886a`, base `538bd05ad0c4b133c8554269f5e8aa4555c1009a`.

VERDICT: REVISE (2 blocking, 7 non-blocking; 0 dates to restore)

## Changed records

| Record | Spoken sentences changed or added | Result |
|---|---|---|
| witt.dw.a-confession-answered-not-a-vote | text 1 word ("a" to "this"); positions[0] rewritten (3 sentences); tensions[1] rewritten (4 sentences, unspoken) | Pass with non-blocking (findings 3, 4) |
| witt.dw.a-death-begun-that-a-child-receives | text paragraph 4 (5 sentences, 3 new); tensions[0]; use_note.means; not_for[0] | Pass with non-blocking (finding 5) |
| witt.dw.a-narrow-word-plainly-spoken | text paragraph 2 (4 new sentences); positions[1] (4 sentences); tensions[0]; use_note.means; not_for[0] | Pass with non-blocking (finding 6) |
| witt.dw.how-the-promise-reached-us | text paragraph 1 (3 sentences); positions[1]; positions[3] | REVISE (finding 1 blocking) |
| witt.dw.nothing-against-scripture-or-the-church-catholic | text sentence 1; positions[2] (4 sentences); use_note.means | Pass |

Front matter, all five: no confidence mark raised (the diffs touch no `confidence` grade); `use_note.status` is `provisional` in all five; the body below the front matter is empty in all five; each `use_note.means` is one sentence; no `not_for` list is over four lines. Spoken fields for doctrinal_witness are `text`, `positions` and `use_note.means` (engine/m1/spoken_fields.py lines 135-137 and 178). I searched those fields in all five for "source", "record", "survive", "reach us", "evidence", "attested", "documented", "preserved", "modern" and "library". The only hit is "appears nowhere in our texts" (a-death-begun, text paragraph 3), which is not record-talk. No modern scholar is named in a spoken field.

The build thread's gate edit in this set (a path added to the article-ii locus of witt.dw.a-death-begun-that-a-child-receives, "lines 194-198"): cic/texts/melanchthon_augsburg-confession_anon-pg275.txt lines 194-197 hold the quoted clause "bringing eternal death upon those not born again through Baptism and the Holy Ghost". The edit changed no meaning.

## Findings

### 1. BLOCKING. witt.dw.how-the-promise-reached-us, positions[3]
Words: "The household's own creed, said morning and evening, states it as a settled 'Yes, this is true.'"

The fixer added "said morning and evening" (from the old "weekly creed"). The morning and evening devotions tell the household to say the Creed itself: cic/texts/luther_small-catechism_smith1994.txt, lines 544-554: "How a Father Should Teach His Household to Conduct Morning and Evening Devotions ... Then, kneeling or standing, say the creed and pray the Lord's Prayer" (same words again at line 568). The words "Yes, this is true" are not in the Creed. They close the catechism's explanation that follows the Second Article, under "What does this mean?": same file, lines 201-211: "What does this mean? I believe that Jesus Christ is truly God ... just as He is risen from death, lives and reigns forever. Yes, this is true." So the new sentence ties a phrase of the explanation to the Creed said at morning and evening prayer. That is a misattribution created by the new specific. The text paragraph 3 says it rightly ("in the words our catechism gave every household to say").

Fix: "the resurrection is confessed, not argued. The household's catechism states it and ends with a settled 'Yes, this is true.' The household said the Creed itself morning and evening. It is not a case built to convince a doubter"

### 2. BLOCKING. witt.dw.cold-and-careless-among-us (unchanged record, second read), text paragraph 3 and positions[2]
Words: text "At our founder's own table, his wife Katharina asked why some prayed with such fervor under the old system while we, under the new one, prayed so coldly and carelessly." positions[2] "a question, asked once at our founder's own table".

Passage: cic/texts/luther_table-talk_bell1886.txt, lines 3142-3150: "When my wife, said Luther, was sick, I prayed to God that she might live, so he not only granted that request, but also therewith he hath given us a goodly farm at Zolfdorf ... At that time my wife said unto me, Sir! how is it, that in Popedom they pray so often with great vehemence, but we are very cold and careless in praying?" Luther tells the story. The text places her question "at that time", after her illness, and names no table. "At our founder's own table" is an unsupported specific. The fixer of witt.demo.record-thinnest changed this same claim for the same reason (notes, witt.demo.record-thinnest.md line 10: "the question was asked 'at the table'; the text has Luther telling it"), and witt.story.household-and-kate-on-prayer tells it rightly ("At that time, Katharina herself is remembered asking him a question"). So the world now tells the scene two ways.

Fix, text: "Our founder told of a question his wife Katharina once asked him. She asked why some prayed with such fervor under the old system while we, under the new one, prayed so coldly and carelessly." Keep the next sentences. Change "We have that answer in the notes kept at his table" to "He told this at his table, and others wrote it down, though the exact words are not certain."
Fix, positions[2]: "the same coldness was named from inside our own household: a question our founder's wife once asked him, which he later told at his table, about why prayer under the new teaching felt colder than under the old"

### 3. NON-BLOCKING. witt.dw.a-confession-answered-not-a-vote, positions[0]
Words: "We argued it from Scripture before the Emperor and Rome's own theologians."

The old line said "addressed to the Emperor and to Rome's own theologians". "Before" puts the written defense in their presence. The Confession was read before the Emperor (cic/texts/luther_letters-of-martin-luther_currie1908.txt lines 14461-14465: "read by Dr. Christian Beyer before his Imperial Majesty and the Princes and Bishops"). The Apology speaks to the Emperor in writing (cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt line 155: "His Imperial Majesty will discover that the writers of the Confutation ..."; lines 4914: "We therefore beseech thee, O Charles most invincible Emperor") and answers the writers of the Confutation. No passage I read puts the Apology before the theologians in person.
Fix: "We argued it from Scripture, and we addressed it to the Emperor and to Rome's own theologians."

### 4. NON-BLOCKING. witt.dw.a-confession-answered-not-a-vote, text paragraph 1 and positions[0] (could be stronger)
Words: "It was never settled by a show of hands." / "It was not settled by a vote."

True as worded. The vendored Kidd volume gives the Emperor's own reply that the few must yield to the many, which our side did not accept: cic/texts/kidd_documents-illustrative-of-the-continental-reformation-lat-deu-fra-eng_1911.txt, No. 122 (Imperial announcement, 7 Sept. 1530, header line 17074), lines 17126 and 17142-17143: "Caesar a multa consultatione, per Truccessium ... Nam aequum esse ut minor pars accommodet sese maiori". The Kidd file has source records in this world (witt.source.peace-of-augsburg-1555 and witt.source.leo-bull-exsurge-domine name it), though none names No. 122. The record could say: "The Emperor's side told us the smaller part should give way to the larger. We did not give way." Optional; a source locus would be needed.

### 5. NON-BLOCKING. witt.dw.a-death-begun-that-a-child-receives, fixer's "Not settled" item on the Treatise on Usury
The fixer wrote that the Treatise on Usury "has no source record in this world, so it carries nothing here". A volume-level source record does exist: records/witt/source/witt.source.philadelphia-edition-vols-iv.md, whose edition line says "Vol. IV and vol. VI are vendored as luther_works-v4-selected_various1931.txt". The passage, cic/texts/luther_works-v4-selected_various1931.txt lines 3528-3531: "The tithe, therefore, is the best of all fixed charges and it has been in use since the beginning of the world". It praises the tithe as a fair charge on land and loans, not as church giving. Nothing in the record is now wrong. The record could add one sentence if the lead wants the founder's view of the tithe itself, for example: "Elsewhere he praised the tithe as the fairest of all fixed charges."

### 6. NON-BLOCKING. witt.dw.a-narrow-word-plainly-spoken, text paragraph 2
Words: "Even those who worship the one true God do not know his mind toward them, for they have not the Lord Christ."

Passage: cic/texts/luther_large-catechism_bente-dau1921.txt, lines 2958-2965: "For all outside of Christianity, whether heathen, Turks, Jews, or false Christians and hypocrites, although they believe in, and worship, only one true God, yet know not what His mind towards them is ... For they have not the Lord Christ". The catechism says this of all the groups it names. "Even those who" makes it sound like a subset. The meaning is close, and the other new sentences match the passage: "divide and separate us Christians from all other people upon earth" and "abide in eternal wrath and damnation" (lines 2958-2964).
Fix: "Though they worship one true God, it says, they do not know his mind toward them, for they have not the Lord Christ."

### 7. NON-BLOCKING. witt.dw.born-in-sin-fed-at-the-table (unchanged record, second read), text paragraph 1
Words: "bringing death to those not born again through baptism and the Spirit."

Passage: cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 196-197: "truly sin, even now condemning and bringing eternal death upon those not born again through Baptism and the Holy Ghost". The record opens "we did not soften it", then drops "eternal". Not wrong, but softer than the article.
Fix: "bringing eternal death to those not born again through baptism and the Spirit."

### 8. NON-BLOCKING. Process and record talk in unspoken fields (three records)
- witt.dw.a-narrow-word-plainly-spoken, tensions[1] and retrieval.prefer_instead[0]: "our library was not independently verified on that specific question by this authoring pass". The library does treat divorce (cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt lines 9647-9688, Babylonian Captivity). Fix for tensions[1]: "the divorce-and-remarriage question this cell can also ask is not answered here. We decline it in this answer and leave it for its own."
- witt.dw.cold-and-careless-among-us, tensions[1]: "questions this authoring pass leaves for a future pass". Fix: "questions this answer does not take up".
- witt.dw.how-the-promise-reached-us, tensions[0]: "on our own record, unanswerable". Fix: "by what we hold, unanswerable".
These fields are not spoken (engine/m1/spoken_fields.py lines 135-137), so none blocks.

### 9. NON-BLOCKING. Consistency: witt.dw.cold-and-careless-among-us, retrieval.prefer_instead[1]
Words: "our record does not answer that honestly beyond a single question". The fixers of witt.demo.women-own-words and witt.demo.record-thinnest now voice two women's sayings, Katharina's question and the Eisleben matron's word (cic/texts/luther_table-talk_bell1886.txt lines 2831-2846). The matron's saying is about trust in God in a famine, not about authority, so the line is not false. It reads against the world's new count. Fix: "our texts hold no woman's word on that question, per witt.voice.craft's own declined-cells reasoning".

## Dates to restore
None. No AD year or span was removed or changed in the five diffs. "In 1530" (a-confession text), "centuries before our founder was born" (a-confession text), "More than fourteen hundred years" and "more than fourteen centuries" (how-the-promise text and positions[2]) and "four hundred years before our own founder's day" and "four centuries" (nothing-against text and positions[2]) all stand as before.

## Rulings on the fixers' unsettled items
- a-confession, "In 1530": supported. Luther's letters on the reading are dated July 6, 1530 (Currie 14457) and Kidd's Recess is "22 Sept. 1530" (line 17153).
- a-confession, "centuries before our founder was born": fair. Article I names the Council of Nicaea (Confession lines 165-172), and Luther says the Church "had the true faith for more than twelve hundred years" before transubstantiation was named (cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt lines 7100-7103). The exact year of Nicaea is a date question for the lead.
- a-confession, not_for[0] still barring "the Emperor's reaction": supported as kept. The letters pass on the Emperor's kindness only as hearsay ("we hear that no one at the Diet was kinder and more moderate than the Emperor", Currie 14486-14487). The line bars an eyewitness account, which we do not have.
- a-death-begun, Treatise on Usury: see finding 5. A volume-level source record exists. Adding the passage is optional. No spoken sentence is faulty.
- a-narrow-word, tensions[1] and prefer_instead[0] process talk: not spoken fields. Fair as a decline, but the stated reason is process talk; see finding 8.
- a-narrow-word, use_note.years {1530, 1530} with the 1529 Large Catechism now cited: a code field, not spoken. Widening to {from: 1529, to: 1530} would match. Policy for the lead.
- how-the-promise, "more than fourteen hundred years": fair. No vendored text contradicts it, and Luther's "more than twelve hundred years" of the Church's faith (vol. II line 7101) is consistent with it.
- nothing-against, "four hundred years before our own founder's day" / "four centuries before our own founder": fair. The Confession says "four hundred years ago" (line 732), counted from 1530, within the founder's lifetime. "Before our own founder" could be heard as before his birth. A truer form for positions[2] would be "four centuries before our confession was written". Not blocking.
- cold-and-careless, "In 1522", "In 1529": left under the dates rule. "across a decade": supported. Luther's complaint runs from the 1522 sermon (vol. II lines 14680-14689) to a letter dated September 24, 1536: "I fear greatly that at length we shall be deprived of the Word of God, because of our horrible ingratitude and our neglect of it" (Currie 19721-19734), and April 16, 1539: "our sins, ingratitude, and coldness" (Currie 21520-21537).
- cold-and-careless, tensions[1] process talk: see finding 8.
- born-in-sin, Concord of Wittenberg (Kidd No. 127): policy question; listed below.

## Second read of unchanged records
The unchanged list has two records; I read both, sentence by sentence.

- witt.dw.cold-and-careless-among-us: finding 2 (blocking), findings 8 and 9 (non-blocking). The rest holds: "an ass can almost intone the lessons" and "God does not want hearers and repeaters of words, but doers" (vol. II lines 14682-14687); "many pastors and preachers are very negligent" (cic/texts/luther_large-catechism_bente-dau1921.txt line 50); "the common people regard the Gospel altogether too lightly" (line 80); "No report from an actual parish stands beside it": true. Luther's letters mention a visitation report (Currie 10941: "The Prince sent me the report of the visitation") but do not hold it, and witt.source.saxon-visitation-protocols and witt.source.melanchthon-instructions-for-the-visitors-of-parish are both `kind: unvendored`.
- witt.dw.born-in-sin-fed-at-the-table: finding 7 (non-blocking). The rest holds: "a monstrous word for a monstrous idea" matches vol. II lines 7102-7103 exactly; "by faith alone" is in the Confession, line 270; true presence, iron in fire, reason captive, faith clinging to something outside itself all check against the lines the fixer gives. tensions[0] ("a single work") is unspoken; the Concord of Wittenberg question is for the lead.

## For the build thread: same fault elsewhere
- witt.story.household-and-kate-on-prayer, use_note.means: "At table Luther said his whole life was patience, and his wife Kate asked why the old church prayed hard ..." The "at table" may be read as placing her question at the table. Its telling is right. Worth a look by whoever holds that record.

## For the project lead
- Whether the Kidd volume, which is vendored and named by two witt source records, counts as a source for passages those records do not name (Kidd No. 122, the Emperor's "the smaller part should yield to the larger"; Kidd No. 127, the Concord of Wittenberg denying transubstantiation). This decides findings 4 and the born-in-sin tensions[0] question.
- Whether the volume-level record witt.source.philadelphia-edition-vols-iv lets a record cite any work in vol. IV (the Treatise on Usury, finding 5).
- The Nicaea and "fourteen hundred years" spans stand under the open dates rule.

## What was searched
- The five diffs between base and HEAD, read whole, and each record read whole in the working tree; the seven notes files.
- Passages opened and read: Currie letters 14455-14580, 10525-10545, 10600-10625, 10895-10950, 11940-12075, 19718-19735, 21517-21540; Admonition to Peace and the Twelve Articles, vol. IV lines 10000-10040 and 11490-11518; Treatise on Usury, vol. IV lines 3505-3540; Treatise on the Holy Sacrament of Baptism, vol. I lines 2312-2325; Augsburg Confession lines 190-200, 674-736, 1350-1358, 1544-1551; Apology lines 40-160; Large Catechism lines 46-82 and 2955-2967; Eight Sermons, vol. II lines 14676-14690 and 14918-14933; Babylonian Captivity, vol. II lines 7100-7106; Small Catechism lines 186-212 and 538-575; Table Talk lines 3130-3155; Kidd lines 17100-17200.
- Searches: "Emperor" and "Majesty" in the Apology; "recess", "majority", "vote" and "minor pars"/"maiori" in Kidd; "transubstantia" across cic/texts; "faith alone" in the Confession; "divorce" in vol. II, the Confession and the Apology; "visitation", "visitor", "ingratitude", "Sodom" and parish-condition words in Currie; "visitor" and "deplorable" in the Small Catechism; "damn", "outside of Christianity" and "tithe" across records/witt; "at ... table ... asked" across records/witt; the source records for the Admonition, the Treatise on Baptism, Currie, the Confutation, Kidd, Argula, the visitation protocols and the Instructions for the Visitors.
- Not checked: the Corpus Reformatorum 27 Confutation text itself; the Apology's own account of whether it was handed to the Emperor; any later Kidd passage beyond No. 123.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit c577aba2), except findings that ask to change a `name`, `names`, `dates`, `years`, `formation_confidence` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/witt/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record.

One error of the build thread's own is recorded here. The review brief told reviewers that `senses.evidential` in a term record "is a spoken field here". The spoken-field registry (`engine/m1/spoken_fields.py`) does not list it, though the answering model does read the whole of `senses` (`engine/m3/v7_read.py`). Findings raised as blocking on that premise (record-talk such as "Attested", "read this pass", "register", "library") were applied all the same, in every term record of each set, because the work order covers build commentary in live records and the Alexandrian pass had treated the same fault as one to fix. Whether the field counts as spoken is the project lead's question, carried in OG-113.

Dates. Two dates were listed to restore across the 18 parts and both were put back: "On the first of July, 1523" in `witt.dw.true-priests-of-gods-own-making` (now "as later editors date it", with the song heading's 1522 beside it) and "in the summer of 1518" in `witt.story.augsburg-before-cajetan` (`text` and `telling`; the reviewer notes the usual dating is October, which is for the project lead). Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-113. Items under "For the project lead" were left as they are and are carried in OG-113. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
