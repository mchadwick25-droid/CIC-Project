# Don full read: independent recheck, round 2, part 17

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-don`, HEAD `5e6a07e4`, round 1 state `3fa0df13`, base `bf700a7e`. Records: the eight ids in `don_N17.txt`. Changed in the fix round: 6 (woman-authority, bagai-violence-no-account, doubt-and-reception, no-ordinary-day-survives, questions-we-never-argued, the-room-we-cannot-show-you). Unchanged: 2 (fate-of-those-who-end-their-own-lives, theology-beyond-tyconius). No other round 1 review file names any of these eight records.

VERDICT: PASS WITH NON-BLOCKING (blocking 0, non-blocking 3)

## Round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| F1 (blocking) why field, "sets the law against faith" | questions-we-never-argued | yes | tyconius_liber-regularum_burkitt1894.txt lines 7374-7376, 7504-7512 |
| F2 (optional) statement, the other half of Rule III | questions-we-never-argued | yes | same, lines 7507-7512 ("sicut lex numquam fidei obfuit, ita nec fides legem destruxit ... Inuicem namque firmant") |
| F3 statement and means, "one thing of ours" | questions-we-never-argued | yes | wording only; both fields now say "we can show" |
| F4 statement, "a few court records" | the-room-we-cannot-show-you | yes | optatus_against-the-donatists.txt lines 5468, 5944-5946 |
| F5 means, "dated" | bagai-violence-no-account | yes | npnf104 lines 19634-19645 (no year given) |
| F6 (optional) statement, "a second time" | bagai-violence-no-account | yes | npnf104 lines 17444-17447 |
| F7 Letter 185 locus order | doubt-and-reception | yes | npnf104 lines 19663-19666 |
| F8 why field, "four short martyr texts" | no-ordinary-day-survives | yes | now agrees with the room record's "three martyr texts" and with the fate record's why field ("three Donatist texts") |
| F9 no `use_note` block | woman-authority | left for the lead (by rule) | front matter |
| Ruling: Victoria and Hilarianus | no-ordinary-day-survives | fair; lead's question; left | not re-raised |
| Ruling: "we stood at the grave" | no-ordinary-day-survives | fair; left | monumenta-vetera-donatistarum_migne-pl8.txt lines 247-249 |
| Ruling: no Numidian church building | the-room-we-cannot-show-you | fair; left | not re-raised |
| Ruling: held "Cebarsussi" removal warranted | woman-authority | yes, the name is absent | record text |
| Rulings put to the lead (presence-only why field, build documents, Vandals) | questions, theology, doubt | not findings | not re-raised |
| Dates to restore | none listed | n/a | see "Dates" below |

## Checks on the fix round's new or changed words

- questions-we-never-argued, statement, new: "He also held that the law and faith never worked against each other." Tyconius speaks in his own person at line 7507 ("videmus legem ad promissionem non pertinere nec aliquando alteram in alteram inpegisse") and line 7509 ("sicut lex numquam fidei obfuit, ita nec fides legem destruxit"). Supported. No praise or ranking of Tyconius (matter 2).
- Same record, why field, new: "With Paul it says no one is justified by works of the law. It also says the law and faith never worked against each other." Lines 7374-7375 ("neminem aliquando ex operibus legis iustificari potuisse") and 7504-7512. Supported. New locus range "lines 7504-7512": line 7504 holds "Lew ergo aduersus promissa?", line 7512 holds "Inuicem namque firmant." Range right.
- Same record, `use_note.means`: "on faith and works we can show Tyconius's rule." Fine.
- doubt-and-reception, Letter 185 locus: sec. 30 runs lines 19663-19666 (line 19667 blank, sec. 31 at 19668). Order now matches the passage ("Even of these the greater number communicated in feigned reconciliation ... especially after the conference ... were to a great extent brought to a right belief. Yet in certain places ... our difficulties continued somewhat longer"). License value public-domain, as before.
- doubt-and-reception, `use_note.means`: "No Donatist account can be shown of how doubters felt". Fine.
- no-ordinary-day-survives, statement: "Our own sermon, preached for a day we kept each year" (matter 11 shape). New locus clause "chapter IX - the yearly day is kept with devotion (lines 541-543)": line 541 "IX. Nam et anniversalis dies religiosa devotione", line 542 "non immerito celebratur". Range right. "That is the shape of what we cannot show. And the reason is not the usual one." Fine.
- no-ordinary-day-survives, why field: "three short martyr texts of ours, and the contested Acts of the Abitinian martyrs" agrees with don.source.acta-saturnini-abitinian-martyrs (transmission contested).
- the-room-we-cannot-show-you: "the written acts of a few court hearings". Line 5468 "ACTA PURGATIONIS FELICIS EPISCOPI AUTUMNITANI"; line 5944 "The Commencement of the Proceedings before Zenophilus". Supported.
- bagai-violence-no-account: "people on a farm said to have been made to take our washing against their will". Line 17447: "immerse in the waters of a second baptism no less than eighty souls, murmuring with miserable groans under the sole influence of terror; and this in a farm". Supported; held as a charge.
- woman-authority, changed sentence: "Our opponents' accounts are all we can show you". Fine on its first half; see finding 1 on its second half.
- No new `sources` entry, no duplicate entry, no license value changed, no new quoted span of 8 or more words, no "modern", scholar's name or year after 439 in a spoken field, no archivist wording in a changed spoken sentence ("our record", "survives", "evidence"). No telling in this set.

## Dates

Round 1 listed none. Compared every year from 250 to 499 in each record at `bf700a7e` and `5e6a07e4`. Only two counts fell: "411" in doubt-and-reception (the removed lines are the body text and two reworded `use_note` lines; "411" still stands in the statement, means and not_for), and "453", "462" in no-ordinary-day-survives (file line numbers in a removed body, not years). No year is missing.

## Findings

All three are matter 20 ("Limits are said as what we can show or tell ... never as what the tradition lacked", FIX_FULL_DON.md; OG-65, OG-73: "the world never says it lacked what it held"). No vendored text I opened contradicts any of them, so they are non-blocking. Each states what the whole communion never wrote, which is a library limit voiced as the tradition's own absence.

### 1. NON-BLOCKING. don.demo.woman-authority, exchange (representative turn)
Words: "We have to answer this crookedly, because no woman among us left a line." and, in the sentence this round changed: "we will not build a role out of them that nothing of ours ever set down."
Why: both say what the communion never wrote. The fix round recast the first half of the last sentence to "all we can show you" (its notes cite matter 20) but left the second half as a lack.
Fix: "We have to answer this crookedly, because we can show you no line a woman of ours wrote." And: "we will not build a role out of them that we cannot show you in anything of ours."

### 2. NON-BLOCKING. don.limit.doubt-and-reception, `statement`
Words: "none of that is in our own words anywhere" and "What they felt like from inside, no word of ours says."
Why: both say the tradition held no such words. The fix round moved `use_note.means` to "can be shown" for matter 20 but left the statement.
Fix: "none of that can I show you in our own words." And: "What they felt like from inside, I cannot show you in any word of ours."

### 3. NON-BLOCKING. don.limit.no-ordinary-day-survives, `statement`
Words: "No letter of ours describes a meal, a field, a workshop, or a bed where someone lay dying."
Why: a universal about every letter the communion wrote. The fix round recast "what was lost" to "what we cannot show" in the next sentence but left this one.
Fix: "We can show you no letter of ours that tells of a meal, a field, a workshop, or a bed where someone lay dying."

## Matters several records tell (all eight records, spoken fields)

- 2 (Tyconius): theology-beyond-tyconius "It is reported that a council of ours condemned him" (perhibent); questions-we-never-argued names him with no title, praise or ranking. Neither says he drew the conclusion about Africans and the worldwide church. Consistent.
- 4 (money): woman-authority "four hundred pieces"; locus "pieces of money" (optatus line 6198). Consistent.
- 8 (Maximianists): woman-authority "the later breakaway of Maximian"; no place name, no "ordained again". Consistent.
- 10 (Deo laudes): the room record gives "Deo laudes. Praise to God." with no contrast to "Deo gratias". Consistent.
- 11 (yearly day): no-ordinary-day-survives now matches the shape. Consistent.
- 15 (Numidia): "In whole regions we were simply the church, most of the people in it" is not the editor's-note claim; fair on npnf104 line 17440 ("the scanty numbers of the Catholics in the place") and Letter 185 sec. 30 line 19663 ("the great masses of the people"). Consistent.
- 20: see findings 1 to 3. bagai-violence-no-account, the room record, questions-we-never-argued, theology-beyond-tyconius and the fate record say their limits as what we can show or tell.
- Not touched by these records: 1, 3, 5, 6, 7, 9, 12, 13, 14, 16, 17, 18, 19.
- Suicide-question record (don.limit.fate-of-those-who-end-their-own-lives): unchanged; no verdict, no crisis wording, no new framing.

## For the project lead

- Matter 20 in non-spoken fields: no-ordinary-day-survives `divergence_note` ("What survives on women", "The passage survives only in raw ... OCR") and the `sources` locus "the whole of what survives on women among us"; questions-we-never-argued `divergence_note` ("the record says nothing survives") and the Lucilla locus "the nearest our record comes to the cup"; doubt-and-reception and bagai-violence-no-account why fields quoting build documents ("not recoverable from surviving sources", "no surviving account").
- Matter 2 in a non-spoken field: theology-beyond-tyconius why field quotes build documents that state the condemnation without a hedge ("a figure his own party ultimately condemned"; "his own party's council condemned him"). Already listed in round 1.
- Carried from round 1, not re-raised: woman-authority has no `use_note`; whether the Abitinians are "ours"; Letter LXXXVIII and Letter LXVI behind bagai; "the day the Vandals took Carthage"; "never once have to correct" on presence-only texts; the "twelfth of March" locus.

## What was searched

- `git diff 3fa0df13 5e6a07e4` and `git diff bf700a7e 5e6a07e4` for all eight records; each record read whole at HEAD.
- Notes files, section "Round 1 review fixes", for all eight records.
- `grep` of all round 1 review files for each id (no other part names them).
- cic/texts/tyconius_liber-regularum_burkitt1894.txt lines 7371-7388, 7440-7446, 7500-7514.
- cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml lines 17440-17447, 19660-19668.
- cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt lines 225-250, 538-546.
- cic/texts/optatus_against-the-donatists.txt, grep for "ACTA PURGATIONIS FELICIS" (line 5468) and "Zenophil" (lines 5937-5970).
- records/don/source/don.source.tyconius-liber-regularum.md (no scope limit on the rules).
- Years 250 to 499 counted in each record at both commits.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the twenty shared matters in the spoken fields of every record, changed or not. Across the 20 files it returned 11 pass (parts 1, 3, 8, 9, 11 and 13 clean; parts 6, 12, 17, 18 and 19 with non-blocking findings) and 9 revise (parts 2, 4, 5, 7, 10, 14, 15, 16 and 20), with 15 blocking and 27 non-blocking findings. Every round 1 finding was found fixed or rightly declined, and no date was missing. Most of the blocking findings stood in sentences the fix round had not touched: a shared matter still told another way (the Maximianists, Marculus's vision, a limit said as a lack), four line ranges, and one false limit. The build thread opened each passage and applied all 42 (commit 4781c580, 33 records). Where its words differ from the reviewer's, the record's notes file gives OLD and NEW under "Round 2 review fixes (applied by the build thread)". The departures: `don.story.bagai-reconciliation` (telling, `tellable_as` and `use_note.means` brought to one shape for the reception of the two bishops); `don.dw.the-emperor-and-the-church` (the limit on Donatus's sentence, raised from outside its part); `don.story.tyconius-condemnation` (two telling sentences made true to the letter's words); `don.contested.bishop-count-411-conference` (`use_note.means`); `don.contested.rebaptism-boundary` (the limit kept in the record's own third person); `don.demo.did-the-empire-change-you` (the list opens "Among those times,"). The line range in the notes file of `don.figure.augustine` was corrected there. Items the reviewers listed for the project lead are in the tracker entry OG-74.

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
