# Witt full-read fix pass: independent review, round 1, part 8

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-witt`, HEAD `7cca0c00df0539b6450ec254e977fdf3efa2886a`, base `538bd05ad0c4b133c8554269f5e8aa4555c1009a`.

VERDICT: REVISE. 3 blocking findings, 6 non-blocking findings. 0 dates to restore. 3 rulings on the fixers' unsettled items.

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| witt.term.pastor | 3 (informational x2, personal) plus locus | Changes sound. Blocking only through finding 1 (evidential "Attested"). Non-blocking finding 9. |
| witt.term.patience | 3 (informational, evidential, personal) plus locus | Changes sound. Blocking through finding 1. Non-blocking findings 4, 7, 9. |
| witt.term.perfection | 1 (evidential, build talk removed) | Sound. Passes. |
| witt.term.pope-and-antichrist | 4 (world_word, false_friend, informational, translational) plus locus | Changes sound. Blocking through finding 1. |
| witt.term.prayer | 2 (informational, evidential) plus locus | Changes sound. Blocking through finding 1. Non-blocking findings 4, 7. |
| witt.term.promise-and-testament | 3 (informational x2, evidential) plus loci | Changes sound. Blocking through finding 1. Non-blocking finding 6. |
| witt.term.purgatory | 1 (informational) plus locus | Sound. Passes. |
| witt.term.repentance | 6 (informational x4, personal, false_friend) plus loci | Blocking finding 2 (new false_friend misleads). Blocking through finding 1. Non-blocking finding 8. |
| witt.term.sacrament | 6 (plain_meaning, quick_meaning, use_note.means, translational, personal, evidential) plus locus | Changes sound. Blocking through finding 1. Non-blocking finding 5. |

Front matter for all nine: no confidence mark raised (no line under `confidence` changed in the diff); `use_note.status` is `provisional`; body is empty (each file ends at the closing `---`); `use_note.means` is one sentence; `not_for` has two to three lines. No years were removed or changed.

## Findings

### 1. BLOCKING. "Attested" in `senses.evidential` (record-talk in a spoken field)
The brief names `senses.evidential` a spoken field in this world and names "Attested" as build talk there. Seven records in this set open their evidential with it. In four of them the fixer rewrote the very sentence and kept the word.
- witt.term.patience (sentence changed in this pass): "Attested at the 1522 sermons, the Apology's own list of the Spirit's fruits, and the household saying that later tellers give the founder at table." Fix: "We say it in the 1522 sermons and in the Apology's list of the Spirit's fruits. Later tellers also give the founder a saying on it at table."
- witt.term.prayer (changed): "Attested at both voices, and in a question the founder's wife put about this very practice, as he told it at table." Fix: "Both our voices speak of it. At table our founder told of a question his wife put about this very practice."
- witt.term.promise-and-testament (changed): "Attested across the founder's treatise on the New Testament, the sacramental treatises, and the confessional documents alike." Fix: "We say it in the founder's treatise on the New Testament, in the treatises on the sacraments, and in our confession and its Apology."
- witt.term.sacrament (changed): "Attested at both voices, from the 1519 treatises through the confession and the Apology XIII." Fix: "Both our voices say it, from the 1519 treatises through the confession and the Apology's thirteenth article."
- witt.term.pastor (unchanged sentence): "Attested at the catechism's own address and rebuke, and the confession's account of clerical marriage." Fix: "We say it in the catechism's own plea and rebuke, and in the confession's account of why our priests married."
- witt.term.pope-and-antichrist (unchanged sentence): "Attested at every register, both voices -- the confessional register (1530) and the polemical (1520-21, 1539-45) demonstrably differing on the adversary's own name." Fix: "Both our voices speak of him. Our confession (1530) and our polemics (1520-21, 1539-45) plainly name him differently." (Years kept as they are.)
- witt.term.repentance (unchanged sentence): "Attested in every register we use, from the founding Theses ..." Fix: "We use the word in every way we speak, from the founding Theses ..."
Note: the fixers' notes elsewhere (for example witt.term.contrition, witt.term.faith) say `senses.evidential` is not in `engine/m1/spoken_fields.py`, and I confirm that file lists only `senses.translational`, `senses.heard_today` and `senses.meant_here` among senses (lines 109-111). The brief says the field is spoken here. See "For the project lead".

### 2. BLOCKING. witt.term.repentance, `false_friend` (changed): the new line can be heard as the reverse of the founder's point
Words: "the Latin left untranslated as though the meaning were self-evident -- our founder had to argue that the Latin words name an action rather than a change of heart".
Passage: cic/texts/luther_works-v1-selected_jacobs-spaeth1915.txt, lines 1674-1681 (letter to Staupitz): "I ventured to think those men false teachers who ascribed so much to works of penitence ... because, forsooth, they had derived their idea from the Latin words _poenitentiam agere_, which indicate an action, rather than a change of heart, and are in no way an equivalent for the Greek _metanoia_."
Why: Luther's argument is that the Latin words misled the teachers, because they suggest an outward act and do not match the Greek, which means a change of heart. The rewrite keeps only the first half, so a voice can easily say "Luther argued repentance is an action, not a change of heart", which inverts the passage. Thesis 3 (same file, line 1162 on) also says it "means not inward repentance only", so the passage needs its full contrast to stay true.
Fix: "the Latin left untranslated as though the meaning were self-evident -- our founder had to argue that the Latin words point to an outward act, and so do not match the Greek word, which means a change of heart".

### 3. BLOCKING. witt.term.obedience (unchanged, second read): a false limit, "one limit"
Words: plain_meaning "This obedience has one limit: we never obey when we are told to sin."; personal "limited at the one point where obeying them would be sin"; translational "limited only where obedience would mean sin"; use_note.means "with the single limit that no one obeys a command to sin"; quick_meaning "One limit: we never obey an order to sin."
Passages against it:
- cic/texts/luther_works-v3-selected_various1930.txt, lines 13502-13510, Secular Authority (source record witt.source.luther-secular-authority-to-what-extent-it): "command me within the limits of your power on earth, and I will obey. But if you command me to believe, and to put away books, I will not obey; for in this case you are a tyrant and overreach yourself, and command where you have neither right nor power". The ground given is a ruler reaching past his power into faith, not only a command to sin.
- cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt, lines 15022-15024, Eight Wittenberg Sermons (source record witt.source.luther-eight-wittenberg-sermons): "what God has made free shall remain free, and you must not obey if some one forbids it, even as the pope has done".
The Augsburg Confession's "save only when commanded to sin" (cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 425-428) is quoted rightly in senses.informational and can stay there as the confession's own words. The trouble is the record's own claim that this is the one limit.
Fix:
- plain_meaning: "We owe obedience to parents and rulers as though to God himself. This obedience has limits. We never obey when we are told to sin, and no ruler may command what we believe."
- quick_meaning: "We owe honor to parents and rulers. We never obey an order to sin."
- personal: "... limited where obeying them would be sin, or where a ruler reaches past his power into faith."
- translational: "... limited where obedience would mean sin, or where a ruler commands our faith."
- use_note.means: "Obedience meant what is owed to parents and rulers as to God, limited where a command would be sin or would reach into faith."

### 4. NON-BLOCKING. Consistency: Table Talk sayings voiced two ways in this set
witt.term.patience (changed) hedges: "At table our founder was said to name it the whole of a life". witt.term.prayer (changed) does not: "And at table our founder told of his wife's question about it". Both rest on the same collection, both loci say "Contested as verbatim" (cic/texts/luther_table-talk_bell1886.txt, lines 3008-3015 and 3143-3150). Neither is wrong, but the voice should treat them alike.
Fix (prayer): "And at table our founder was said to tell of his wife's question about it:". Evidential likewise: "... as he was said to tell it at table."

### 5. NON-BLOCKING. witt.term.sacrament: the founder's strict count of two dropped
Old plain_meaning "We count two, or three counting confession, never seven." The fixer was right that "never seven" goes too far against the Apology (cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt, lines 6422-6430, 6478-6486, 6508-6512). But "two, or three counting confession" was supported and is now gone from plain_meaning, quick_meaning and use_note.means: cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt, lines 10360-10365, Babylonian Captivity: "there are, strictly speaking, but two sacraments in the Church of God--baptism and bread ... The sacrament of penance, which I added to these two". witt.gravity.promise-and-sign line 87 still says "cut to three, and then to two", so the term now tells less than the gravity.
Fix (plain_meaning, after "fixed count of seven."): "Our founder said that, strictly, there are two, baptism and the bread. The Apology adds absolution and calls all three truly sacraments. We do not quarrel over the number."

### 6. NON-BLOCKING. witt.term.promise-and-testament, informational (changed): "Our confession binds the two together"
Passage: cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt, lines 928-935: "Wherefore he puts them together ... [There Paul fastens and binds together these two ...]". The Apology says Paul binds them; the bracket is the Triglotta's insertion from the German text. Fair as is, but closer with: "Our confession, following Paul, binds the two together".

### 7. NON-BLOCKING. Confidence notes now say what the spoken fields no longer say
- witt.term.prayer, `confidence.divergence_note`: "the one non-founder voice in our library speaks about this very practice". The fixer removed this from the spoken field as a false limit and flagged the note. It is false: Melanchthon's Augsburg Confession and Apology are cited in this record, and the Table Talk also gives the words of a godly matron of Eisleben (cic/texts/luther_table-talk_bell1886.txt, lines 2831-2840, "She said, 'Yea, why not? for all things are possible to God ...'"). Fix: "Documented at both voices; at table Luther told of his wife's question about this very practice."
- witt.term.patience, `confidence.divergence_note`: "read this pass); the household sentence naming it 'my whole life' is the founder's own." This now disagrees with the spoken fields, which give it as said by later tellers. Fix: "... the household sentence naming it 'my whole life' comes to us through the Table Talk's tellers."
Neither field is spoken; both mislead the next reader.

### 8. NON-BLOCKING. witt.term.repentance, informational (changed): "The old teachers made three parts of penance"
Passage: cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt, lines 8952-8956: "Now let us see what they have put in the place of the promise ... Three parts have they made of penance". "They" are the teachers of the church under the pope in Luther's own day. "The old teachers" can be heard as the ancient fathers. Fix: "The teachers under the pope made three parts of penance".

### 9. NON-BLOCKING. witt.term.patience, personal (changed), and witt.term.pastor, translational (unchanged)
- patience: "and patience at home, even with one's own wife." The saying is Luther's own ("I must have patience with Kate my wife", cic/texts/luther_table-talk_bell1886.txt, line 3014). "One's own wife" turns it into a rule for every member and speaks only to husbands. Fix: "and patience at home, as our founder had with his own wife."
- pastor: "rebuked by name for not doing so". The preface rebukes "many pastors and preachers" (cic/texts/luther_large-catechism_bente-dau1921.txt, lines 49-52); no pastor is named. The new personal sentence already says "rebuke in print". Fix: "and rebuked in print for not doing so."

## Dates to restore
None. The diff for the nine changed records removes or changes no AD year or span. "1522" (patience), "1517" (purgatory locus, kept in the new locus), "1530" (repentance) and the pope record's years all stand. The removed "louder each year" in witt.term.pope-and-antichrist is a development claim, not a date, and its removal is warranted (finding-level check below).

## Rulings on the fixers' unsettled items
- witt.term.repentance, senses.evidential "every register we use": FAIR. The word stands in the Theses (cic/texts/luther_works-v1-selected_jacobs-spaeth1915.txt, lines 1154-1160), the Small Catechism (cic/texts/luther_small-catechism_smith1994.txt, lines 404-406), the Augsburg Confession XII (cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 338-348) and the Apology (cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt, lines 4936-4937). "Every register we use" names the community's own ways of speaking, all of which carry it. Reword only for finding 1.
- witt.term.pope-and-antichrist, quoted span "the papacy is the mighty hunting of the Roman bishop": SUPPORTED in words; the vendored text is in capitals (cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt, line 6512, "THE PAPACY IS THE MIGHTY HUNTING OF"). Case only. Leave to the quote checker.
- witt.term.sacrament, quoted span "accedat verbum ad elementum": SUPPORTED; case only ("Accedat" in cic/texts/luther_large-catechism_bente-dau1921.txt, lines 3861-3863).
The pastor note's lower-case Small Catechism locus is locus only, not voiced; no ruling needed. The prayer note's divergence_note item is taken up in finding 7.

Checks of the changed sentences that passed (for the record):
- pastor: Large Catechism preface title, lines 42-46 ("to All Christians, but Especially to All Pastors and Preachers, that They Should Daily Exercise Themselves in the Catechism"); quoted rebukes, lines 49-68, match with ellipses over bracketed glosses; Home Chart heading "What Hearers owe their Pastors", cic/texts/luther_small-catechism_smith1994.txt, line 621, lists 1 Cor. 9:14 and 1 Tim. 5:17-18, so "honor and a living" is fair; nobles and hunger, lines 93-97. Removal of "the one office" and "most-used" warranted (the preface also rebukes "even among the nobility ... louts and scrimps", line 92).
- pope-and-antichrist: "rising pitch" and "louder each year" rightly removed; the 1522 sermon already says "even as the pope has done, the Antichrist" (v2 lines 15022-15024). New false_friend stands on v2 lines 3362-3365 ("all his nature, work and doings are against Christ") and 4294-4296 ("He suppresses God's commandment ... if he is not Antichrist ..."). New translational's conditional is the Apology's own (Apology lines 6729-6731).
- purgatory: Theses 17-19 and 25-29 (v1 lines 1217-1262) show more questions than the keys; "among our questions" is true.
- promise-and-testament: "commandment and promise" matches Large Catechism line 3123; the old "besides this command also a promise" is from the Sacrament of the Altar (line 4370), so its removal from prayer was right; the 1522 New Testament preface has a source record (witt.source.luther-das-newe-testament-deutzsch) marked "NOT VENDORED", so the change to "treatise on the New Testament" was right.
- repentance: Thesis 2 now matches lines 1158-1160; "bodily" not in Small Catechism lines 404-406; "our whole doctrine runs on" rightly cut.
- sacrament: the Apology passages say what the notes say (lines 6423-6432, 6434-6443, 6478-6486, 6508-6512).

## Second read of unchanged records
All three unchanged records were read (there were exactly three): witt.term.neighbor, witt.term.obedience, witt.term.office.
- witt.term.neighbor: sound. Kurze Form second table, v2 lines 13262-13265 ("to other men, that is, to his neighbor"); Small Catechism lines 99, 117, 128, 144; Eight Sermons v2 lines 14713-14714 ("we must not look upon ourselves, or our strength, or our rank, but upon our neighbor") and 14760-14763 ("in itself a good undertaking ... with offence to your neighbor"). Only finding 1 applies to its evidential ("Attested in the household catechism ..."); fix: "We say it in the household catechism and, for the 1522 sense, in the founder's own sermons."
- witt.term.obedience: finding 3 (false limit). Other sentences supported: Large Catechism lines 1050-1073 and 1286-1304; Table Talk line 2422; Augsburg Confession lines 425-428. Evidential falls under finding 1; fix: "We say it in both catechisms and in the confession's own limit."
- witt.term.office: sound. v2 lines 2163-2164, 2221-2231, 2248-2250; Large Catechism lines 2762-2763; Augsburg Confession line 1330. Evidential falls under finding 1; fix: "We say it in the founder's own argument, and the confession uses the word for the two governments' separate powers."

## For the project lead
- Whether `senses.evidential` is a spoken field. The brief says yes; `engine/m1/spoken_fields.py` (lines 109-111) lists only three senses keys, and the fixers in this world left "Attested" on that ground. About 47 of 72 witt term records open their evidential with "Attested" (count by grep of the line after `evidential:`). A ruling decides whether finding 1 is a world-wide sweep.

## For the build thread: same fault elsewhere
- "Attested" in `senses.evidential`: present across most witt term records outside this set (for example witt.term.assurance, witt.term.contrition, witt.term.faith, witt.term.given-for-you, whose notes say so).
- The prayer divergence_note's false limit ("the one non-founder voice in our library") appears in no other record by grep. witt.figure.katharina-von-bora, bridge_line, says "it is the one question of hers that our table talk holds"; in Bell's Table Talk as vendored I found no other words of hers (searched "my wife", "Kate", "Katherine", "Katharine": lines 3014 and 3143-3150 only, plus the translator's own wife at lines 264-281), so that line is not the same fault.

## What was searched
- Diffs of the nine changed records between base and HEAD; each record read whole; the fixers' notes for all twelve records.
- cic/texts/luther_large-catechism_bente-dau1921.txt: lines 40-100, 1048-1075, 1286-1304, 2760-2765, 2808, 3116-3126, 4366-4374.
- cic/texts/luther_small-catechism_smith1994.txt: lines 400-408, 610-632; grep for the neighbor quotations.
- cic/texts/luther_table-talk_bell1886.txt: lines 255-285, 2418-2424, 2829-2845, 3000-3018, 3083, 3138-3155; grep for "matron", "Eisleben", "my wife", "Kate", "Katherine", "Katharine", "she said".
- cic/texts/luther_works-v1-selected_jacobs-spaeth1915.txt: lines 1150-1162, 1205-1262, 1515-1525, 1668-1684; grep for "preface" to check whether the 1522 New Testament preface is vendored (it is not).
- cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt: lines 2117-2165, 2219-2254, 3356-3368, 4288-4298, 6512, 6693-6700, 8948-8962, 9155-9165, 10356-10368, 13260-13266, 14692-14722, 14755-14766, 15018-15026; grep "not obey".
- cic/texts/luther_works-v3-selected_various1930.txt: lines 2662-2668, 13500-13512, 19256-19264, 19346-19353; grep "not obey", "not bound to obey".
- cic/texts/melanchthon_augsburg-confession_anon-pg275.txt: lines 338-350, 420-430, 633, 1325-1331.
- cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt: lines 926-936, 2540-2548, 6420-6450, 6476-6514, 6720-6733.
- records/witt/source/ listing; witt.source.luther-das-newe-testament-deutzsch and witt.source.luther-selections-from-luthers-prefaces-to-his.
- grep across records/witt for "seven sacrament", "two sacraments", "non-founder voice", "one question", and for the brief's consistency matters (Marburg, martyrs, Confutation, visitation, "priest in his own house") in the twelve records of this set (none present).
- grep of the spoken fields of all twelve records for record-talk words ("source", "record", "surviv", "reach us", "evidence", "attested", "documented", "preserved", "modern", "this pass", "editor"); only "Attested" in evidential was found.
- engine/m1/spoken_fields.py lines 109-111.
Not checked: the Currie letters were not read for words of Katharina beyond the fixer's own search.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit c577aba2), except findings that ask to change a `name`, `names`, `dates`, `years`, `formation_confidence` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/witt/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record.

One error of the build thread's own is recorded here. The review brief told reviewers that `senses.evidential` in a term record "is a spoken field here". The spoken-field registry (`engine/m1/spoken_fields.py`) does not list it, though the answering model does read the whole of `senses` (`engine/m3/v7_read.py`). Findings raised as blocking on that premise (record-talk such as "Attested", "read this pass", "register", "library") were applied all the same, in every term record of each set, because the work order covers build commentary in live records and the Alexandrian pass had treated the same fault as one to fix. Whether the field counts as spoken is the project lead's question, carried in OG-113.

Dates. Two dates were listed to restore across the 18 parts and both were put back: "On the first of July, 1523" in `witt.dw.true-priests-of-gods-own-making` (now "as later editors date it", with the song heading's 1522 beside it) and "in the summer of 1518" in `witt.story.augsburg-before-cajetan` (`text` and `telling`; the reviewer notes the usual dating is October, which is for the project lead). Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-113. Items under "For the project lead" were left as they are and are carried in OG-113. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
