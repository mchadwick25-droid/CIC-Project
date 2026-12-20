# Witt full-read fix pass: independent review, round 1, part 11

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, branch `claude/records-full-read-witt`, diff `538bd05a..7cca0c00`. Set: seven CHANGED gravity records; the UNCHANGED list is empty.

VERDICT: REVISE (2 blocking, 7 non-blocking; 0 dates to restore)

| Record | Sentences changed (per notes) | Result |
|---|---|---|
| witt.gravity.bodily-presence | 6 (plus 2 not_for lines) | PASS WITH NON-BLOCKING (finding 3) |
| witt.gravity.embattled-christendom | 8 | REVISE (findings 1, 2; non-blocking 4) |
| witt.gravity.estate-office-and-calling | 3 | PASS WITH NON-BLOCKING (finding 5) |
| witt.gravity.german-for-the-people | 8 | PASS WITH NON-BLOCKING (finding 6) |
| witt.gravity.hearers-and-repeaters-of-words | 7 | PASS WITH NON-BLOCKING (finding 8) |
| witt.gravity.household-catechism | 6 | PASS WITH NON-BLOCKING (finding 7) |
| witt.gravity.justified-by-faith-alone | 7 | PASS |

Front matter, all seven: no confidence field changed in the diff; `use_note.status` is `provisional`; body is empty; `means` is one sentence; `not_for` has three or four lines. No record-talk word ("source", "record", "survives", "evidence", "attested", "documented", "preserved", "modern", "scholar") appears in any description or manifestation (grep run on each record). The gate edit in bodily-presence ("his later word on Erasmus" to "another word of his on Erasmus") changes no meaning and drops a time claim the passage does not fix.

## Findings

1. BLOCKING. witt.gravity.embattled-christendom, description P3. Words: "It shaped people, since the catechism has each house pray morning and evening against "the evil enemy."" Passage: `cic/texts/luther_small-catechism_smith1994.txt` 556-557: "If you wish, you may then pray this little prayer as well:" and 562-563: "Let Your holy Angels be with me, so that the evil enemy will not gain power over me." The evening prayer is offered the same way (571-572 "If you wish, then you may pray this little prayer as well"). The line against "the evil enemy" stands in an optional prayer. "has each house pray" makes it a requirement, and "It shaped people, since" rests the shaping on that requirement. This repeats in softer form the "as prescribed" stretch the fixer removed. Fix: "The catechism gives each house a morning and evening prayer that asks that "the evil enemy will not gain power over me.""

2. BLOCKING. witt.gravity.embattled-christendom, description P4 and P7 (left unchanged by the fixer and marked "Fair" in the notes). Words: "the shift in naming from "Antichrist" to "the Church of Rome,"" (P4) and "In the confession written for the Emperor, its naming shifted: "Antichrist" in the polemical writing became "the Church of Rome" in the confessional writing. The names changed, but the frame did not." (P7). Passage: `cic/texts/melanchthon_augsburg-confession_anon-pg275.txt` 631-634: "there is nothing that varies from the Scriptures, or from the Church Catholic, or from the Church of Rome as known from its writers. This being the case, they judge harshly who insist that our teachers be regarded as heretics." This is the only "Church of Rome" in the Confession (grep, also no "Antichrist" anywhere in that file). The Confession names the Church of Rome as an authority it agrees with, not as the adversary under a new name. Reading it as the old enemy renamed, inside an unchanged "frame", misreads the text. Fix for P7: "In the confession written for the Emperor, the tone changed. The Confession does not call the pope "Antichrist." It says our teaching does not vary "from the Church of Rome as known from its writers." Yet the devil and the Turk are still named there." Fix for P4: replace the item with "the milder tone of the Confession toward Rome".

3. NON-BLOCKING. witt.gravity.bodily-presence, description P4. Words: "The internal radical force also pressed on it. The catechism answers the "new spirits" who "mock at Baptism"." Passage: `cic/texts/luther_large-catechism_bente-dau1921.txt` 3840-3841 "our new spirits, to mock at Baptism", inside the Baptism part (Part Fifth, the Supper, begins at 4031). The quotes are exact and the fixer rightly cut "in the same breath". But a sentence about Baptism is offered as pressure on the bodily presence, which it does not touch. Fix: drop the Baptism sentence and keep "When it teaches the Supper, it answers the "fanatical spirits" and the "wise spirits" too." Minor: locus reads "Co 16089-16092", manifestation reads "Cole 16090-16092"; use one form.

4. NON-BLOCKING. witt.gravity.embattled-christendom, description P4. Words: "in Luther's voice and in the Confession's, in sermon, hymn, catechism, preface and confession." "confession" repeats "the Confession's". Fix: "in Luther's voice and in the Confession's, in sermon, hymn, catechism and preface." Consistency: P3 now voices Kate's question and Luther's answer as plain fact, while hearers-and-repeaters carries the same exchange marked "Contested as verbatim" (manifestations[4]). Both are fair to TT 3145-3150; the project may want one handling.

5. NON-BLOCKING. witt.gravity.estate-office-and-calling, description P6 and P8. The fixer's change 1 is right: `luther_works-v2-selected_jacobs-spaeth1916.txt` 2217-2219 "no one must put himself forward and undertake, without our consent and election, to do what is in the power of all of us." But the record still tells a fencing that came later: P6 "By 1530 its 1520 form is also fenced by the rule of a regular call", P8 "Then the reform's own inner pressure fenced it in" and "That change came as the reform's own radicals pressed ahead." With the 1520 consent rule now in the record, "That change" has no clear change to point to, and "fenced it in" implies the 1520 form was open. Nothing is false word for word (v2 14778-14779 "I was regularly called by the Council" answers the 1522 disorder). Fix for P8: "The universal priesthood of 1520 already asked for the community's consent. The Sermons of 1522 and Article XIV of 1530 speak of a regular call. The 1522 sermons say it against those who acted without order." Fix for P6: "By 1530 the rule of a regular call is written into the Confession."

6. NON-BLOCKING. witt.gravity.german-for-the-people, description P2. Words: "The Word reaches "the ordinary Christian," who "cannot read the Scriptures," through what he learns and sings in German." Passage: v2 13182-13183 "The ordinary Christian, who cannot read the Scriptures, is required to learn and know the Ten Commandments, the Creed, and the Lord's Prayer". Quotes exact; the passage names neither German nor singing. The link is fair in a record about German teaching, but "sings" adds a medium the passage does not give. Fix: "The ordinary Christian, who "cannot read the Scriptures," must still learn the Ten Commandments, the Creed and the Lord's Prayer, and he learns them in German."

7. NON-BLOCKING. witt.gravity.household-catechism, description P6. Words: "The old bishops pressed their own laws but never asked whether the people knew the Lord's Prayer, the Creed or the Commandments." Passage: `cic/texts/kidd_documents-illustrative-of-the-continental-reformation-lat-deu-fra-eng_1911.txt` (No. 97) 12224-12231: "O ye bishops, how will ye ever answer for it to Christ ... Ye forbid the taking of the Sacrament in one kind, and insist on your human laws, but never inquire whether they know the Lord's Prayer, the Belief, the Ten Commandments". Luther addresses bishops of his own day, in the present tense. "old" makes them past. Fix: "The bishops pressed their own laws but never asked ...". Also manifestations loci are off, as the fixer notes: "SC 45" stands at Smith line 51; "SC 557-558" stands at 563-564. Quotes match.

8. NON-BLOCKING. witt.gravity.hearers-and-repeaters-of-words, consistency with household-catechism. Hearers P9 (unchanged): "while its own founder keeps saying, in his own voice, that it does not yet land." Household P4 and P5 (changed) now cite `luther_letters-of-martin-luther_currie1908.txt` 13716-13720: "The young people, too, are so well instructed in Scripture and Catechism that I feel quite touched". Hearers is true word for word (1522, 1529, 1543 complaints), but within the set the founder now says both, and hearers gives only one side. Fix: add to hearers P9: "Yet in May 1530 he also wrote to the Elector that the young people were "so well instructed in Scripture and Catechism.""

## Dates to restore

None. One span left the record: justified-by-faith-alone P6 "by the 1540s it thins to hymn and Table Talk only". It was removed as a false limit, not for its dating (Currie 19400, 1536; Currie 26574-26575 on a page headed 1546), so it is not a date to restore. All other years in the seven records stand as before (estate "By 1522-30" and "By 1530" kept; household "1580" kept, "by reference" dropped; bodily "1519/1520" kept as "1519 and 1520").

## Rulings on the fixers' unsettled items

- bodily-presence, dates: policy, for the project lead.
- bodily-presence, divergence_note: unvoiced; no ruling. Also noted, not a fixer item: manifestations[3] leaves out the editor's bracket "[2 Cor. 10:5]" (v2 7186) with no ellipsis. Ruling: fair; the bracket is the editor's insertion, not Luther's word.
- embattled-christendom, dates: policy. use_note.years 1522-1530 narrower than the description's 1520-1545: code field, for the project lead.
- estate-office-and-calling, dates: policy.
- german-for-the-people, Karsthans (description P3 and manifestations[2]): FAIR. v3 10555-10558 quotes the 1521 dialogue's own words ("Dear Luther, write the divine truth in our language, in German, that we simple laymen also may read it"); the record voices them as a dialogue's, not as the editor's, and "popular" follows the editor's "popular pamphlet" (v3 10555), a description, not a quotation. Whether words reached only through an editor's quotation may be voiced is a policy question, listed below.
- german-for-the-people, dates and divergence_note ranking: policy / unvoiced.
- hearers-and-repeaters, Kidd No. 97 under witt.source.luther-small-catechism: policy (source record or edition note), for the project lead.
- hearers-and-repeaters, Table Talk locus "one question" (unvoiced): the locus is now false as a limit. Currie 26716-26717 (letter of February 7, 1546) quotes Katharina: "the little catechism of which you once said, "This book tells all about me"". For the build thread.
- household-catechism, "1580": policy (standard chronology; within the sixteenth century, so no window gate failure).
- household-catechism, manifestation loci a few lines off: NON-BLOCKING, finding 7.
- household-catechism, Kidd No. 97: policy, as above.
- justified-by-faith-alone, dates: policy. use_note.years and means narrower than the description: means is true as worded ("traced from the 1517 disputation to 1531"); code field for the project lead.

## Second read of unchanged records

The UNCHANGED list for this set is empty; no second read was possible.

## Checks that held (changed sentences)

- bodily-presence: "Sacramentarians" in letters, Currie 10737 "I am also attacking the Sacramentarians."; in the Judgment of Erasmus, Cole 16090 (heading "MARTIN LUTHER'S JUDGMENT", Cole 15209). LC 4171-4174 "the only way in which it is conveyed and appropriated to us is in the words (Given and shed for you). For herein you have both truths". 1519: v2 541-543. Marburg letter, Currie 12745-12757. "fanatical spirits" LC 4069-4070 and "wise spirits" LC 4165, both in Part Fifth.
- embattled-christendom: TT 3145-3150 quotes exact and speaker now right; LC 130-138 manifestation now quotes exactly; LC 449-456 saints; AC 594; v2 2507; v2 15694-15695.
- estate-office-and-calling: v2 2217-2219; AC 383-384; v2 14778-14779.
- german-for-the-people: v6 8579-8580 "clamor for German masses and services everywhere"; v3 13519-13521 (Meissen, Bavaria, the Mark); Hy 766-768; LC 51-52; AC 76-88. Held claim (Polentz): searched all vendored witt files; hits only in v3 editorial matter (20785, 20802, 21586, index 22239, 22912). Removal warranted. "Duke George": hits only in v3 editorial matter (11687, 11737, 11744, 11937, 14444-14570); none in Currie or Table Talk. Replacement with Luther's own words is warranted.
- hearers-and-repeaters: Currie 10084-10086; Kidd 12212-12220; Currie 10941 "The Prince sent me the report of the visitation"; LC 4238-4241 "freed from his laws and coercion". Visitation protocols and Instructions for the Visitors are unvendored (their source records say "NOT VENDORED"), so "The visitors' own reports on the parishes are not told here" is true.
- household-catechism: LC 329-332; Ap 6896-6900 "this ceremony produces the best fruits"; Currie 13716-13720.
- justified-by-faith-alone: Th. 43 v1 1311-1312; Th. 62 v1 1387-1388; v2 7791-7792 "by faith alone, without any works or merits"; v2 14665-14666 and 14744-14745; v3 2852-2855 (Tenth Article), and the bull's article in Kidd 5461 "(10) Peccata non sunt ulli remissa"; Currie 19400 and 26574-26575; Hy 1284.

## For the project lead

- Whether words known only through a modern editor's quotation (Karsthans in v3 10555-10558) may be voiced as the dialogue's words.
- Kidd No. 97 (the 1529 Small Catechism preface) is now cited under witt.source.luther-small-catechism, whose edition names only the Smith file.
- use_note.years narrower than descriptions in embattled-christendom (1522-1530 vs 1520-1545), justified-by-faith-alone (to 1531 vs letters to 1546) and bodily-presence (1520-1530 vs 1519 and the Judgment of Erasmus).
- All dates noted by the fixers stay until the dates ruling.

## For the build thread: same fault elsewhere

- Katharina's words: Currie 26716-26717 holds a second saying of hers ("This book tells all about me", of the little catechism). Any record or locus that says her Table Talk question is her "one question" or "one sentence" (the hearers Table Talk locus says "one question"; embattled's old wording said "Kate's one sentence") carries a false limit.
- The AC "Church of Rome" reading in finding 2 may recur in other witt records that tell the shift from "Antichrist" to "the Church of Rome"; not searched beyond this set.

## What was searched

- Diffs of all seven records (`git diff --word-diff=plain 538bd05a 7cca0c00`), each record whole, each notes file.
- Vendored files read at the cited lines: luther_large-catechism_bente-dau1921, luther_small-catechism_smith1994, luther_letters-of-martin-luther_currie1908, luther_bondage-of-the-will_cole1823, luther_works-v1/v2/v3/v6, melanchthon_augsburg-confession_anon-pg275, melanchthon_apology (Ap 6889-6902), luther_table-talk_bell1886, luther_hymns_bacon-allen, kidd 1911 (No. 38, No. 97).
- Greps: "Church of Rome", "Antichrist", "Roman church" in the Augsburg Confession; "Duke George" and "Polentz" in Currie, Table Talk, v3, v6; "consent" in v2; "catechism" in Currie; "Triglot"/"Concord" in the Large Catechism file; "remissa" in Kidd; record-talk words in the seven records' spoken fields.
- Source records for visitation protocols and Instructions for the Visitors (both unvendored), and for the Judgment of Erasmus.
- Could not check: the Weimar Bd 30.3 Marburg Articles text (not needed for these sentences); nothing else left unchecked.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit c577aba2), except findings that ask to change a `name`, `names`, `dates`, `years`, `formation_confidence` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/witt/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record.

One error of the build thread's own is recorded here. The review brief told reviewers that `senses.evidential` in a term record "is a spoken field here". The spoken-field registry (`engine/m1/spoken_fields.py`) does not list it, though the answering model does read the whole of `senses` (`engine/m3/v7_read.py`). Findings raised as blocking on that premise (record-talk such as "Attested", "read this pass", "register", "library") were applied all the same, in every term record of each set, because the work order covers build commentary in live records and the Alexandrian pass had treated the same fault as one to fix. Whether the field counts as spoken is the project lead's question, carried in OG-113.

Dates. Two dates were listed to restore across the 18 parts and both were put back: "On the first of July, 1523" in `witt.dw.true-priests-of-gods-own-making` (now "as later editors date it", with the song heading's 1522 beside it) and "in the summer of 1518" in `witt.story.augsburg-before-cajetan` (`text` and `telling`; the reviewer notes the usual dating is October, which is for the project lead). Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-113. Items under "For the project lead" were left as they are and are carried in OG-113. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
