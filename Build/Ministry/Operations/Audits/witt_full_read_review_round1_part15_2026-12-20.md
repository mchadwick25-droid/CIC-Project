# Witt full-read fix pass: independent review, round 1, part 15

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-witt`, HEAD `7cca0c00df0539b6450ec254e977fdf3efa2886a`, base `538bd05ad0c4b133c8554269f5e8aa4555c1009a`.

VERDICT: REVISE (1 blocking, 5 non-blocking; 0 dates to restore)

| Record | Sentences changed | Result |
|---|---|---|
| witt.story.household-catechism-lesson-typical-practice | 6 spoken (text 5, telling 1), modern_contrast 1, sources locus, status | Pass. Every change checked against the catechisms. |
| witt.story.letter-to-albrecht-and-theses-circulation | 3 spoken (text 2, tellable_as 1), modern_contrast 1, sources, status | Revise. Changes are sound, but one unchanged sentence in the same paragraph block is contradicted by the letter (Finding 1). |
| witt.story.prayer-for-rain-1532 | 2 spoken (text), modern_contrast 1, sources, status | Pass. |
| witt.story.return-and-the-eight-sermons | 3 spoken (text), modern_contrast 1, sources, status | Pass, one locus note (Finding 5). |
| witt.story.speratus-hymn-under-the-window | 1 spoken paragraph (text), modern_contrast 2, sources, status | Pass. Front matter left out of step with the fix (Finding 4). |
| witt.story.worms-1521 | 3 spoken (text 2, telling 1), modern_contrast rewritten, sources, status | Pass. Front matter left out of step with the fix (Finding 6). |

Front matter on all six: no confidence mark changed in the diff; `use_note.status` is `provisional`; body is empty; `use_note.means` is one sentence; `not_for` has three or four lines. A scan of the story spoken fields (`tellable_as`, `text`, `telling`, `heart`, per `engine/m1/spoken_fields.py` lines 123-131) found none of these words: source, record, survive, reach us, evidence, attest, document, preserv, modern, scholar, library, Bacon, Carlyle, Coleridge, Jacobs, Currie, nineteenth, twentieth. No record in the set has `telling_short` or `telling_medium`, so the 103 and 184 word ceilings do not apply.

## Findings

### 1. BLOCKING. witt.story.letter-to-albrecht-and-theses-circulation, `text`, second paragraph (unchanged sentence that the fixer marked as checked)

Record: "Luther did not attack the preaching itself, which he said he had not heard. He grieved over what the people who heard it now believed."

Source: `cic/texts/luther_works-v1-selected_jacobs-spaeth1915.txt`. Lines 1015-1018: "I do not bring accusation against the outcries of the preachers, which I have not heard, so much as I grieve over the wholly false impressions which the people have conceived from them". Lines 1043-1044, in the same letter: "Why, then, do the preachers of pardons, by these false fables and promises, make the people careless and fearless?" Line 1074 also asks the Archbishop to "impose upon the preachers of pardons another form of preaching".

Why: Luther only says he is accusing the preachers less than he is grieving. A few lines later he calls their preaching "false fables and promises." The record states his framing as a flat fact, so a listener hears that he made no attack on the preaching. The letter itself says otherwise. The `telling` handles this correctly ("Luther said he had not heard the preaching himself, and he grieved over what its hearers now believed").

Fix: "He said he was not so much accusing the preachers, whom he had not heard, as grieving over what the people who heard them now believed."

### 2. NON-BLOCKING. witt.story.letter-to-albrecht-and-theses-circulation, `text`, first paragraph (changed sentence)

Record (new): "He addressed him with every mark of deference - "Most Reverend Father in Christ and Most Illustrious Prince""

Source: lines 1001-1011 show heavy deference ("the dregs of humanity", "one speck of dust"). Nothing shows that he used every possible mark of deference.

Why: The fixer removed "the age required" but kept "every". That word makes the same kind of universal claim the fixer was cutting. It is a figure of speech, not a factual error.

Fix: "He addressed him with deep deference, as "Most Reverend Father in Christ and Most Illustrious Prince," and named himself..."

### 3. NON-BLOCKING. witt.story.letter-to-albrecht-and-theses-circulation, `text`, last paragraph (thinner after the change)

Old: "What happened to the Theses after that is a separate and much less certain question." The fixer was right to remove this as a false limit. But the record's id and title promise the theses' circulation, and now no spoken field says anything about it. The Scheurl sentence is only in `absent_detail`, which is not a spoken field.

Source: `cic/texts/luther_letters-of-martin-luther_currie1908.txt`, lines 3688-3690: "But now they are being spread abroad and translated everywhere, which I never could have credited". The source record witt.source.luther-letters-currie is now on the record.

Fix: add to `text` after "...rather than announcing a break.": "By March of the next year he wrote to a friend that the theses were "being spread abroad and translated everywhere, which I never could have credited.""

### 4. NON-BLOCKING. witt.story.speratus-hymn-under-the-window, `confidence.divergence_note` and `narrative_tier_justification` (not spoken)

Record: "Bacon's own language marks this as tradition, not direct report: the anecdote is "related" (twice, at both loci read)". Also: "Bacon's own language marks the anecdote as related, not documented from his own witness or from a dated primary source".

Source: `cic/texts/luther_hymns_bacon-allen.txt`, lines 689-692, state it flatly: "the hymn _Es ist das Heil_, which caused Luther such delight when sung beneath his window by a wanderer from Prussia.4". Note 4 at line 872 cites "Merle d'Aubigne, History of the Reformation, Vol. III." Only the tune-note, lines 105-107, says "is related".

Why: the fixer correctly fixed `text` on these grounds but left the two front-matter fields stating what the fixer showed to be untrue. The record now disagrees with itself.

Fix: "Bacon's tune-note calls the anecdote "related"; his Introduction states it outright and cites Merle d'Aubigne. No one tells it from his own witness, and no dated text of the time tells it."

### 5. NON-BLOCKING. witt.story.return-and-the-eight-sermons, `sources[1].locus` (not spoken)

Record (new): "Luther's letter to the Wittenberg congregation from the Wartburg".

Source: Currie, lines 7148-7153, heading of LXXI: "A fragment. Probably written after Luther had been in Wittenberg. He disapproves of their way of reforming abuses. Perhaps December 1521." The heading does not say where it was written, and its date is the translator's guess.

Why: "from the Wartburg" is an inference stated in a locus as if it were the text's own words. No spoken sentence depends on it.

Fix: "Luther's fragment to the Wittenbergers (LXXI; the translator dates it perhaps December 1521)".

### 6. NON-BLOCKING. witt.story.worms-1521, `confidence.divergence_note` and `retrieval.prefer_instead[0]` (not spoken; the fixer raised it)

Record: "That famous sentence ... both reach this library only as quoted together, at one remove, inside Bacon's Introduction". Also: "using "Here I stand" without disclosing its separate, weaker Carlyle-transmitted provenance".

Source: `cic/texts/kidd_documents-illustrative-of-the-continental-reformation-lat-deu-fra-eng_1911.txt`, lines 5951-5952: "Hie stehe ich. Ich lean nicht anders. Gott helff mir. Amen." This closes the 1521 account of Luther's answer in No. 42. "lean" is an OCR error for "kan".

Why: these lines are untrue of this world's files. The new spoken text is true as worded ("One later writer, quoted by a hymn-book editor, gives it as ..."). It does not claim that this is the only place the words appear.

Fix: revise both lines together with the source-record decision under "For the project lead". Leave the spoken text as it is until then.

## Dates to restore

None. The diff removes or changes no AD year or span. The removed phrase "a nineteenth-century writer's translation" in witt.story.worms-1521 `text` names a century, not a dated event. It was correctly reworded to "one later writer" under the horizon gate.

## Rulings on the fixers' unsettled items

- household-catechism: `use_note.years` 1529. This is a policy item for the project lead. It is unchanged, and the dates rule leaves it alone.
- household-catechism: the Currie letter to Hans is named in `absent_detail` but its source record is not listed. Ruling: supported. Currie lines 14041-14042 ("I am very pleased to see you so diligent, and also praying") and 14071-14072 ("learn your lessons and pray, and tell Lippus and Jost to do so too"). `absent_detail` is not a spoken field. Adding witt.source.luther-letters-currie to `sources` is advised.
- letter-to-albrecht: Iserloh and "modern historiographical dispute" in `divergence_note` and `narrative_tier_justification`. These are not spoken fields, so this goes to the project lead.
- letter-to-albrecht: the Jacobs claim of three editions before the end of 1517. Not voiced, so there is nothing to rule on. If it is ever voiced, it must be told as later editors' words (Jacobs lines 488-492).
- prayer-for-rain: "In 1532", "On the ninth of June that year". Ruling: supported. Table Talk lines 3157-3158 ("In the year 1532 ... On the ninth of June the same year") and line 3192 ("This happened June 9, 1532").
- return-and-the-eight-sermons: Kessler's words rest on an unvendored source record. Ruling: supported as an eyewitness's words reported by the editor. Jacobs v2 lines 14507-14510: "an eye and ear witness--Johann Kessler--... after which "he dropped the text and took up the present affair."" The quoted span matches exactly, and the record credits the words to Kessler, not to Luther. The source record's kind is a policy question for the project lead.
- return-and-the-eight-sermons: "In March of 1522". Ruling: supported. Currie line 7512 "March 5, 1522" (translator's heading); Luther's own letter (lines 7517-7519) says he began his journey after receiving the Elector's letter. Jacobs v2 lines 14420-14424 is the editor's dating. Left under the dates rule.
- speratus-hymn: whether a story resting only on later editors belongs in the voice. Policy, for the project lead.
- speratus-hymn: "printed in 1524". This is the editor's date (Bacon lines 685-687). Left under the dates rule.
- worms-1521: a source record for Kidd No. 42. Policy, for the project lead (see Finding 6).
- worms-1521: `divergence_note` made untrue by Kidd No. 42. Ruling: this is a real fault, but not in a spoken field. See Finding 6.
- worms-1521: "Anno 1520" heading and `use_note.years`. Left under the dates rule. The record already marks the heading's 1520 as the compiler's and not the year of the Diet.

## Second read of unchanged records

The unchanged list for this set (`witt_R15_unchanged.txt`) is empty, so no record was read under this heading. Instead I read every unchanged sentence of the six changed records against its passage, and found Finding 1 that way. Other unchanged sentences checked and found sound:
- household-catechism: the morning devotion, the confession scripts, the weekly examination, and the "neither food nor drink" line (Small Catechism lines 450-462 and 551-564; Large Catechism lines 240-244 and 330-337).
- prayer-for-rain: every quotation (Table Talk lines 3157-3192).
- eight-sermons: the First Sermon quotations (Jacobs v2 lines 14674-14692).
- worms: the Eck, Bishops and safe-conduct exchange (Table Talk lines 3547-3584).

## Consistency

- prayer-for-rain no longer claims it is "the one story" where a congregation is addressed. This agrees with return-and-the-eight-sermons, where Luther addresses the Wittenberg congregation.
- Door-posting: letter-to-albrecht ("Later editors tell it so ... Luther's own words do not tell it") agrees with witt.dw.what-we-have-never-settled (line 77-78, "His own letter from those very days says nothing of a door or a hammer") and with witt.contested.theses-door-posting. The record still has "hammer-and-door" in `modern_contrast` and `absent_detail`, which describe the popular image. These fields are not spoken, so this is not a finding.
- Worms: the text gives "Here I stand" only as a later writer's words and says "We do not give it as his words from the table". This fits witt.core.witt line 72, which says the formula must never be voiced as ours.
- None of the cross-world matters in the brief (Marburg, martyr accounts, the matron of Eisleben, "a father is a priest in his own house", the Confutation, the visitation) appears in these six records.

## For the project lead

- Whether to add a source record for Kidd No. 42 (the 1521 account of Luther's answer at Worms, ending "Hie stehe ich. Ich kan nicht anders. Gott helff mir. Amen.", Kidd lines 5791-5952). If added, witt.story.worms-1521 could tell the words as the 1521 printed account's, and its `divergence_note`, `prefer_instead` and witt.source.coleridge-heine's note "Not licensed for the "Here I stand" sentence" would need revision.
- Whether a story resting only on nineteenth-century editors (witt.story.speratus-hymn-under-the-window) belongs in the voice.
- The source-record kind of Kessler's eyewitness report, whose words are vendored inside the Jacobs v2 introduction.
- Iserloh in the Albrecht record's non-spoken fields.
- The dates questions listed above. None of them changed in this pass.

## For the build thread: same fault elsewhere

The fixers' notes for this set name no other record outside the set that carries the same fault.

## What was searched

- Diffs of all six records between the base and HEAD.
- Small Catechism lines 44-56, 445-465, 545-566 and 612-680. Large Catechism lines 236-250 and 326-342.
- Jacobs v1 lines 455-495, 985-1100 and 1136-1152, plus its footnotes to the introduction (lines 495-990, searched for posted, door, night).
- Currie lines 3105-3111, 3398-3403, 3660-3700, 7120-7215, 7500-7600 and 14030-14080. Table Talk lines 2390-2398, 3150-3195 and 3492-3590. Jacobs v2 lines 14405-14430, 14500-14515 and 14620-14695. Bacon-Allen lines 98-112, 600-660, 680-695 and 866-875. Kidd lines 5940-5955.
- Door posting: searched Kidd, Currie, Table Talk, Jacobs v2, v3, v4 and v6, Wace-Buchheim and Bacon-Allen for church door, castle church, nailed and posted. Hits are only in later editors: Currie notes, Morley's introduction to Table Talk, and Kidd's own heading at lines 2413-2414. Searched Kidd for Latin terms (templo, affix, valvas, arcis) with no posting account found.
- Drought: searched Currie, Table Talk, de Wette Theil 4 and the Philadelphia volumes for drought, Duerre and Trockenheit, and de Wette Theil 4 for Regen. There is no other account of 1532.
- Records: searched records/witt for "hammer" and "Here I stand" to check consistency.
- Code: read the story spoken-field registry in engine/m1/spoken_fields.py.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit c577aba2), except findings that ask to change a `name`, `names`, `dates`, `years`, `formation_confidence` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/witt/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record.

One error of the build thread's own is recorded here. The review brief told reviewers that `senses.evidential` in a term record "is a spoken field here". The spoken-field registry (`engine/m1/spoken_fields.py`) does not list it, though the answering model does read the whole of `senses` (`engine/m3/v7_read.py`). Findings raised as blocking on that premise (record-talk such as "Attested", "read this pass", "register", "library") were applied all the same, in every term record of each set, because the work order covers build commentary in live records and the Alexandrian pass had treated the same fault as one to fix. Whether the field counts as spoken is the project lead's question, carried in OG-113.

Dates. Two dates were listed to restore across the 18 parts and both were put back: "On the first of July, 1523" in `witt.dw.true-priests-of-gods-own-making` (now "as later editors date it", with the song heading's 1522 beside it) and "in the summer of 1518" in `witt.story.augsburg-before-cajetan` (`text` and `telling`; the reviewer notes the usual dating is October, which is for the project lead). Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-113. Items under "For the project lead" were left as they are and are carried in OG-113. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
