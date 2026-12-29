# Witt full-read fix pass: independent review, round 1, parts 16 and 17

Reviewer: independent Opus review, round 1

World: witt. Repo `/home/claude/cic-project`, branch `claude/records-full-read-witt`, HEAD `7cca0c00df0539b6450ec254e977fdf3efa2886a`, base `538bd05ad0c4b133c8554269f5e8aa4555c1009a`. Notes folder: `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/witt/`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 6 non-blocking; 0 dates to restore)

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| witt.quote.article-ii-of-original-sin | 1 (modern_lens_note), status, body emptied | Pass. Change warranted. Finding 5 (could be stronger). |
| witt.quote.christs-return-to-judgment | 1 (modern_lens_note), status, body emptied | Pass. Change warranted. Finding 3. |
| witt.quote.neither-court-nor-mercy | 2 (modern_lens_note), body trimmed | Pass. Both changes warranted. Finding 4 (body). |
| witt.quote.second-article-of-the-creed | 2 (modern_lens_note), sources locus added, status, body replaced | Pass. Both changes warranted. Finding 6 (locus start). |
| witt.quote.the-poor-man-who-comes-to-you | 2 (modern_lens_note), status, body replaced | Pass. Both changes warranted. Findings 1 and 2. |
| witt.quote.the-sword-is-at-your-throats | 1 (use_note.means doubled word), body trimmed | Pass. |

Front matter, all six: `text`, `speaker_or_author` and `license` are untouched in the diff. No confidence field changed. `use_note.status` is `provisional` in all six. Each `use_note.means` is one sentence. `not_for` has three or four lines in each. Each body holds only a citation sentence or two (allowed for quote records), except as Finding 4 says. Note: `modern_lens_note` is stripped at compile and never shipped to the voice (`engine/m2/builders.py` line 765, `_PACKAGE_STRIPPED_FIELDS`), so record ids and the word "modern" inside it are not gate matters. I still checked every changed sentence there for truth.

## Checks on each changed sentence

- article-ii, modern_lens_note: "a disordered desire turned toward the self instead" became "a disordered desire instead". Article II has only "without the fear of God, without trust in God, and with concupiscence" (`melanchthon_augsburg-confession_anon-pg275.txt` lines 194-196). "Disordered desire" stands on the Apology's gloss, concupiscence "which seeks carnal things contrary to God's Word" (`melanchthon_apology-augsburg-confession_bente-dau1921.txt` lines 347-348). "Toward the self" is not in either text. Removal warranted.
- christs-return, modern_lens_note: the old "Nothing here characterizes any other living tradition" was a false limit. Lines 440-441 read "They condemn the Anabaptists, who think that there will be an end to the punishments of condemned men and devils." New sentence "It names the Anabaptists and those who spread the second rejected view, and no other group" is true of lines 435-446. See Finding 3.
- neither-court, modern_lens_note: "draws two limits" is right. Lines 13457-13462: "I did not teach, however, that mercy ought not to be shown to the captives and those who have surrendered" and "It was not my intention, either, to strengthen the raging tyrants, or to praise their raving." The Turks gloss: I searched the 16 vendored witt files for "ottoman" (0 hits in each). "the common word then" has no support. The new "means the Muslim Turks" stands on "the Turks, Mohammedans" (Apology lines 4252-4253). The unchanged claims check out: "offer the mad peasants an opportunity to come to terms" (`luther_works-v4-selected_various1931.txt` lines 12107-12108); "Now the rulers ought to have mercy on these prisoners of the peasants" (12218-12219); the tract runs 11802-12266 and has no "surrend".
- second-article, modern_lens_note: (a) "The price is named first by what it was not" matches "It did not cost Him gold or silver, but His holy, precious blood" (`luther_small-catechism_smith1994.txt` lines 205-207). The old "The point of naming a price at all is to name what it was not" added a purpose. Removal warranted. (b) "The eternal Son of God became man, and suffered and died, so that he might pay what we owe" stands on the Large Catechism: "this only and eternal Son of God" (`luther_large-catechism_bente-dau1921.txt` lines 2714-2715) and "that He became man ... that He suffered, died and was buried, that He might make satisfaction for me and pay what I owe, not with silver nor gold" (2731-2736). The catechism gives "that He might overcome sin" as the purpose next to "became man" (2733-2734). But it also says all these points tell "how much it cost Him, and what He spent and risked that He might win us" (2729-2731). So joining them is fair synthesis. The old "it is why the price could be paid at all" was an added causal link. Removal warranted. The new source entry names an existing source record (`witt.source.luther-large-catechism`, edition vendored as that file).
- poor-man, modern_lens_note: (a) "the sharpest language this household book uses anywhere" became "sharp language". It was a ranking, and the record's own `not_for` denied it. Warranted. (b) "a household duty toward whoever among the neighbors is poor ... the household's own pride" became "a duty toward the poor man who comes to us ... whoever turns him away". The paragraphs just before speak to sellers who "change the open free market into a carrion-pit of extortion ... where the poor are daily overcharged" (Large Catechism lines 1904-1906). The poor man "must buy with the penny of his daily wages" (1947). So the warning is to whoever sells to him or turns him away. Warranted. See Finding 1.
- sword, use_note.means: only the doubled "that" removed. The rest stands on lines 10420-10421 and 10428-10430.

No new ranking, universal, scheme or link was added in any rewrite.

## Findings

1. NON-BLOCKING (consistency). witt.quote.the-poor-man-who-comes-to-you, `use_note.means`: "warns the household that turning away a day-labourer with harshness and pride brings God's vengeance". The fixer removed "the household's own pride" from the lens note as an unsupported specific, because the passage speaks to whoever sells to or turns away the poor man (Large Catechism lines 1904-1906, 1946-1950). The same record's `means` still fixes the warning on "the household". It also uses the British "labourer". Minimal fix: "The Large Catechism's Seventh Commandment (1529) warns that whoever turns away a poor day laborer with harshness and pride will face God's vengeance, as dangerous as the devil."

2. NON-BLOCKING (false limit in a field that is not voiced). witt.quote.the-poor-man-who-comes-to-you, `retrieval.prefer_instead`: "our library names no individual by wealth". Luther names the Fuggers by their wealth: "Here, too, we must put a bit in the mouth of the Fuggers and similar corporations. How is it possible that in the lifetime of a single man such great possessions, worthy of a king, can be piled up" (`luther_works-v2-selected_jacobs-spaeth1916.txt` lines 4912-4915, An Open Letter to the Christian Nobility; source record `witt.source.luther-open-letter-to-the-christian-nobility` vendors that file). The fixer listed this as not settled and did not test it. It is a routing field, not a spoken one, so I do not hold it blocking. Minimal fix: "participant wants our own account of a specific rich or poor person -- this passage names no one".

3. NON-BLOCKING (could mislead by leaving out the label). witt.quote.christs-return-to-judgment, `modern_lens_note`: "It names the Anabaptists and those who spread the second rejected view, and no other group." The article calls that view "certain Jewish opinions" (`melanchthon_augsburg-confession_anon-pg275.txt` line 443). The new sentence is true, but it hides that label from a reader who asks whether the article says anything about Jews. Minimal fix: "It names the Anabaptists. It also names others who spread what it calls certain Jewish opinions. It names no other group."

4. NON-BLOCKING (body form). witt.quote.neither-court-nor-mercy, body: "The" now stands alone on its own line (record line 111), and the kept sentence "the word 'surrender' does not occur in that tract (lines 11802-12266)" is a search claim, not a citation sentence. The claim is true (no "surrend" in lines 11802-12266). Minimal fix: join "The" to the next line. Optionally keep only the loci: "The earlier tract's offer of terms is at lines 12107-12109, and its plea for mercy on those the peasants forced to join is at lines 12218-12230."

5. NON-BLOCKING (could be stronger). witt.quote.article-ii-of-original-sin, `modern_lens_note`: "a disordered desire instead". The Apology, which has a source record in this world (`witt.source.melanchthon-apology-of-the-augsburg-confession`), gives a fuller gloss: concupiscence "seeks carnal things contrary to God's Word, i.e., seeks not only the pleasure of the body, but also carnal wisdom and righteousness, and, contemning God, trusts in these" (lines 347-350). Optional richer wording: "and a desire that seeks fleshly things against God's Word, and trusts in them instead of God."

6. NON-BLOCKING (locus). witt.quote.second-article-of-the-creed, new `sources` locus "lines 2711-2737". Line 2711 starts mid-sentence ("sin, death, and all evil"). The sentence opens at line 2709 ("For when we had been created by God the Father"). Minimal fix: "lines 2709-2737".

## Dates to restore

None. No AD year or span was removed or changed in the six diffs. The removed body texts held no year that a spoken field now lacks.

## Rulings on the fixers' unsettled items

- article-ii: dates "(1530)" and "the 1530 Diet of Augsburg". Policy; left for the project lead. No change made, which is right.
- christs-return: date "(1530)". Policy; left for the lead.
- neither-court: date "(1525)". Policy; left for the lead. Held claim ("the common word then", "of the Ottoman Empire"): removal warranted. No vendored witt file has "Ottoman" (0 hits in all 16). Luther's letters speak of "the Sultan" (`luther_letters-of-martin-luther_currie1908.txt` lines 623-625) and Luther writes of "the Turkish Empire" (v2 line 4712), but neither says "Turk" was the common word for the Muslims of an empire. Not an over-removal.
- second-article: date "(1529)". Policy; left for the lead. Old body line numbers: the fixer is right. The passage is at lines 192-211 in the file as it stands (heading 192-193, text 195-211). New body: a fresh citation sentence; fine. `divergence_note` "the household's weekly confession" (not voiced): unsupported as worded. The Large Catechism says the father examines the household "at least once a week" (lines 241-242) and the children "recite daily" (lines 330-332). Minimal fix: "the household's daily confession, which the father was to examine at least once a week".
- poor-man: date "(1529)". Policy; left for the lead. Retrieval limit "our library names no individual by wealth": contradicted. See Finding 2.
- sword: dates "(1525)", "begun after mid-April 1525", "the same spring". Policy; left for the lead. The editor's introduction (v4 lines 11814-11815) says Luther "received them shortly before April 16, and the Admonition to Peace was published early in May", so these words match the editor's dating. Note "Psalm 107:40" rests on the 1931 margin note (lines 10464-10466); the fixer's reading is right, and the field is not voiced.

## Second read of unchanged records

I read these three sentence by sentence against their sources: witt.quote.the-time-of-the-sword, witt.quote.nothing-that-varies, witt.quote.as-when-one-must-kill-a-mad-dog. No faulty sentence found.

- the-time-of-the-sword: "a page earlier Luther tells a Christian ruler first to pray and to offer the peasants terms, and only then to take up the sword" stands on lines 12094-12109 ("But if the ruler is a Christian and tolerates the Gospel ... First he must take the matter to God ... offer the mad peasants an opportunity to come to terms ... Finally, if that does not help, then swiftly grasp the sword"). The quote (12155-12163) runs on from "For a prince and lord must remember in this case" (12110), so "said of rulers facing peasants in arms" holds. The last-sentence gloss matches "any peasant who is killed is lost in body and soul and is eternally the devil's" (12162-12163). `not_for` "how many died, which our texts do not measure": the fixer's search holds; I found no death count in v4.
- nothing-that-varies: the quote and the "keeping new and ungodly doctrine OUT" claim stand on lines 1543-1549. "the universal Church's own older custom" stands on "among us, in large part, the ancient rites are diligently observed" (line 641). "We are not claiming a direct chain of ordination back to the apostles": no claim of succession in the Confession; "succession" has 0 hits in the Confession and the Apology. Not a false limit.
- as-when-one-must-kill-a-mad-dog: "The call is to anyone" stands on "let everyone who can, smite, slay, and stab, secretly or openly" (11958-11959). "the target is anyone who can be shown to be a rebel" stands on "any man against whom it can be proved that he is a maker of sedition" (11949-11950). "the Admonition to Peace had blamed the princes for the rising" stands on "We have no one on earth to thank for this mischievous rebellion, except you princes and lords" (10396-10397). "earlier the same spring" rests on the editor's introduction (11814-11815, 11841-11847); the fixer listed it as a date left in place.

Consistency in the set: neither-court and the-time-of-the-sword agree that the tract offers terms and asks mercy for those the peasants forced to join, and never speaks of surrender. The-sword-is-at-your-throats and as-when-one-must-kill-a-mad-dog tell the order of the two 1525 writings the same way. Article II and Article IX point to each other in the same terms. None of the brief's shared matters (Marburg, martyr accounts, the matron of Eisleben, "a father is a priest in his own house", the Confutation's text, the visitation) is told in any record of this set; congregation-of-saints only routes Marburg questions elsewhere.

## For the build thread: same fault elsewhere

- witt.dw.the-poor-man-at-the-door (changed in this pass by another fixer) keeps the "household" framing that the poor-man quote's fixer removed as unsupported: line 61 "What it does is warn the household sharply against harshness toward the poor", line 70 "aimed at the household's own conscience", line 79 "our catechism sharply warned households". It also says "A poor man may come to your door" where the text has "comes to you" (Large Catechism line 1946). The two fixers read the same passage two ways; one reading should be chosen for both.

## For the project lead

- Dates: all six changed records keep their years ("1525", "1529", "1530") pending your ruling. Nothing to restore.
- Whether a false limit in a routing field (`retrieval.prefer_instead`) counts as blocking. I held Finding 2 non-blocking because the field is not voiced.
- `modern_lens_note` is stripped at compile (`engine/m2/builders.py` line 765). The fixers still treat it as voiced ("we"). If it is truly author-facing, the record ids in it (for example "witt.quote.article-ix-of-baptism" in article-ii, "witt.term.justification, witt.term.faith" in christs-return) need no change.

## What was searched

- Diffs of all six changed records, base to HEAD; full text of all thirteen records; all thirteen notes files.
- `melanchthon_augsburg-confession_anon-pg275.txt` lines 190-204, 430-450, 636-645, 1530-1560; "succession" and "apostolic".
- `melanchthon_apology-augsburg-confession_bente-dau1921.txt` lines 176-200, 340-352, 4248-4256; "concupiscence"; "succession".
- `luther_works-v4-selected_various1931.txt` lines 10392-10436, 10460-10468, 11808-11850, 11884-11966, 12090-12166, 12214-12232, 13430-13465; "surrend" in 11800-12270.
- `luther_large-catechism_bente-dau1921.txt` lines 238-244, 328-337, 1898-1960, 2705-2740.
- `luther_small-catechism_smith1994.txt` lines 190-212; "week".
- All 16 vendored files named by witt source records: "ottoman", "sultan", "turkish empire", "mohammedan", "mahomet", "saracen", "Fugger".
- `luther_works-v2-selected_jacobs-spaeth1916.txt` lines 4908-4918; source records for the Christian Nobility, Large Catechism and Apology.
- All witt records for "ottoman", "sharpest language", "characterizes any other living tradition", "turned toward the self", "why the price could be paid", "names no individual by wealth", "household's weekly"; `witt.dw.the-poor-man-at-the-door` for "household" and "rich".
- `engine/m2/builders.py` and `engine/m1/gates.py` for how `modern_lens_note` is used.

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit c577aba2), except findings that ask to change a `name`, `names`, `dates`, `years`, `formation_confidence` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/witt/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record.

One error of the build thread's own is recorded here. The review brief told reviewers that `senses.evidential` in a term record "is a spoken field here". The spoken-field registry (`engine/m1/spoken_fields.py`) does not list it, though the answering model does read the whole of `senses` (`engine/m3/v7_read.py`). Findings raised as blocking on that premise (record-talk such as "Attested", "read this pass", "register", "library") were applied all the same, in every term record of each set, because the work order covers build commentary in live records and the Alexandrian pass had treated the same fault as one to fix. Whether the field counts as spoken is the project lead's question, carried in OG-113.

Dates. Two dates were listed to restore across the 18 parts and both were put back: "On the first of July, 1523" in `witt.dw.true-priests-of-gods-own-making` (now "as later editors date it", with the song heading's 1522 beside it) and "in the summer of 1518" in `witt.story.augsburg-before-cajetan` (`text` and `telling`; the reviewer notes the usual dating is October, which is for the project lead). Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-113. Items under "For the project lead" were left as they are and are carried in OG-113. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
