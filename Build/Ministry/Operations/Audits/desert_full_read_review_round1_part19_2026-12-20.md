# Desert full-read fix pass: independent review, round 1, part 19

Reviewer: independent Opus review, round 1

Date: 2026-12-20. Branch `claude/records-full-read-desert`, HEAD `e9c840b9db7b0e82f2606178d34493146cde403d`, base `d958f510fb016d07c64d430021f55b8be1db1347`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 2 non-blocking; 0 dates to restore; 4 rulings on unsettled items, all on unspoken fields; 1 unchanged record read, no faulty sentence)

## Records reviewed

| Record | Sentences changed | Result |
|---|---|---|
| desert.quote.three-renunciations-solomon | 1 (`modern_lens_note`) plus status | Pass |
| desert.quote.three-years-a-servant | 5 (`modern_lens_note` x2, `modern_rendering`, `use_note.means`, `divergence_note`) plus status | Pass with 1 non-blocking |
| desert.quote.twelve-psalms-by-an-angel | 2 (`modern_lens_note` x2), locus extended, plus status | Pass with 1 non-blocking |
| desert.quote.when-the-cross-of-christ-arose | 1 (`modern_lens_note`), locus extended, plus status | Pass |
| desert.quote.womens-house-across-the-river | 4 (`modern_rendering`, `modern_lens_note` x3) plus status | Pass |

In all five, `text`, `speaker_or_author` and `license` are untouched in the diff. No confidence mark was raised. `use_note.status` is `provisional` in all five. Each `means` is one sentence. No `not_for` list has more than four lines. Four bodies keep citation sentences only (allowed for quote records); the body of `when-the-cross-of-christ-arose` is empty.

## Findings

1. NON-BLOCKING. `desert.quote.three-years-a-servant`, `modern_lens_note`, new words: "\"Association\" is the rule's own word." The word is Schodde's English. The fixer removed the old claim about the Ethiopic word because the file gives no Ethiopic word; "the rule's own word" now makes a smaller claim of the same kind about the original. Palladius, telling the same rule, uses other words: "twenty-four sections" for the lettered groups and "they do not allow to enter into the sanctuary for three years" for the newcomer (cic/texts/palladius_lausiac-history_clarke1918.txt, line 401). Nothing is false in the English file, which uses "association" in both places (cic/texts/pachomius_rules-ethiopic_schodde1885.txt, line 174: "And they each shall consist of twenty-four associations"; "let them not receive him into the association"). Minimal fix: "\"Association\" is the word this English text of the rule uses."

2. NON-BLOCKING. `desert.quote.twelve-psalms-by-an-angel`, body citation sentence: "Text verified directly against cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml at line 17133". Line 17133 is the end of chapter IV, just before the chapter V division opens at line 17134. The quoted span is lines 17184-17211 (from "And when each man in proportion to his own" to "their discussion and their service."). The `sources` locus is right. Minimal fix: change "at line 17133" to "at lines 17184-17211".

No other faults found. Each changed sentence was checked as follows.

- `three-renunciations-solomon`, new lens sentence "In this passage the Song of Songs stands for the soul joined to the Word of God by contemplation." Conference III.6, npnf211 lines 28484-28486: "to the third the Song of Songs, in which the soul soaring above all things visible, is actually joined to the word of God by the contemplation of heavenly things." Supported. The removed words ("which is why this world's most erotic-sounding language is about prayer") were an added causal link and a ranking; removal warranted.
- `three-years-a-servant`, "Just before, the rule splits the brothers into twenty-four associations. Each is called by a Greek letter." Schodde line 174: "And they each shall consist of twenty-four associations, and each of the associations thou shalt call according to the Greek letters". Supported. "The rule gives no reason for the three years. It says only that he waits three years, and in the meantime he serves." I searched the Schodde file for "three years" and "probation" (one hit, line 174, the rule itself), and read Palladius XXXII line 401 and Sozomen III.14, npnf202 lines 31722-31724. None gives a reason. The limit is true and is said of the rule only. `modern_rendering` and `means` "association" now match the text. `divergence_note`: Sozomen in npnf202 (translator Chester D. Hartranft, line 21654) reads at lines 31722-31724 "were first to undergo a probation of three years, during which time the most laborious tasks were to be done"; the quoted span matches. A search of npnf202 for "trienn" returns 0, so the removed Latin claim was rightly removed.
- `twelve-psalms-by-an-angel`, new lens. "In the story's own telling, the number was no human invention": Institutes II.4, lines 17126-17130, "it is said that it was no appointment of man's invention, but was brought down from heaven to the fathers by the ministry of an angel." "the fathers took this as an angel's direction. They then decreed that number for both the evening and the night services": II.6, lines 17224-17228, "the venerable assembly of the Fathers understood that by Divine Providence a general rule had been fixed for the congregations of the brethren through the angel's direction, and so decreed that this number should be preserved both in their evening and in their nocturnal services". "a fixed number of psalms, prayers between them, an Alleluia at the close, and hearers sitting down": II.5, lines 17203-17211, "while they were all sitting", "separated by prayers introduced between them", "he finished the twelfth with a response of Alleluia". Supported. The removed "not a rule handed down by a superior" is contradicted by II.6 (the Fathers decreed it); removal warranted. "throughout the communities Cassian describes" keeps the scope as Cassian's, which agrees with the record's `not_for` line on uniform practice.
- `when-the-cross-of-christ-arose`, new lens. "In this passage it is the martyr despising death for the sake of Christ": Life of Antony 79, npnf204 lines 33145-33147, "this no one doubts when he sees the martyr despising death for the sake of Christ". "Athanasius also tells that when the persecution ceased, Antony went back to his cell and was daily a martyr to his conscience": Life of Antony 47, lines 32396-32400, "when at last the persecution ceased ... Antony departed, and again withdrew to his cell, and was there daily a martyr to his conscience". Supported and attributed to Athanasius, for Antony alone. This follows OG-51. The removed "this world reads its own discipline as the same refusal carried on after persecution ended" is the wider succession OG-51 bars; removal warranted.
- `womens-house-across-the-river`. Rendering "buried her in their place" now matches Schodde line 206, "buried her in their place". "one hundred and eighty women to three hundred and forty men, by Schodde's brackets. About a third of all those the passage counts lived at this house": line 206, "[the women] reached the number of one hundred and eighty, and these [the men] three hundred and forty"; 180 of 520 is about 35 percent. Supported. The removed "a third of the federation" is contradicted by Palladius XXXII, line 405 ("amounting to 7000 men"; the first monastery "has 1300 members"); removal warranted. "they receive her body on a raft and bury her in their place" and "also tells of them burying her": line 206. Supported. The removed "requires them her funeral" turned a told act into a command; line 206 commands only the separation ("he commanded them that they should be exceedingly careful not to see their [the women's] faces"). Removal warranted.

Consistency: the set agrees with itself. `three-years-a-servant` calls Part I the angel's ordinance (Schodde line 168: "The ordinance which the angel of the Lord commanded to Abba Pachomius"); `womens-house-across-the-river` calls Part II the rule handed down under Pachomius's name. `twelve-psalms-by-an-angel` keeps the `not_for` "evidence of what the Pachomian rule itself prescribed for prayer", which fits Schodde line 174, where the rule speaks of twelve prayers, not twelve psalms. No changed record tells the martyrdom link more widely than Life of Antony 47.

## Dates to restore

None. No AD year or span was removed or changed in the five diffs. `use_note.years` is unchanged in all five.

## Rulings on the fixers' unsettled items

1. `three-renunciations-solomon`, `confidence.divergence_note` (unspoken): "an exegetical convention older than he is". UNSUPPORTED in the vendored texts. I searched anf09 (Origen's commentaries), origen_philocalia_lewis1911.txt and anf04 for lines with "Ecclesiastes" beside "Proverbs" or "Song"; the scheme was not found. Not a spoken field. Minimal fix if the lead wants one: "Paphnutius is mapping a monastic scheme onto the three books ascribed to Solomon. This is not a claim about how the books were written."
2. `twelve-psalms-by-an-angel`, body "line 17133": WRONG as a place for the quote. See finding 2. `divergence_note` build talk ("Doc_02 SS4") and "never claim to have surveyed comprehensively": unspoken; left to the project lead.
3. `womens-house-across-the-river`, `confidence.divergence_note` (unspoken): "which Schodde places later" and "not Pachomius' own legislation". STRETCH against Schodde. Line 162 says only that the three parts "are undoubtedly different in origin and date", and that Part I "reaches up almost to the days of Pachomius himself". Part II's own heading reads "An ordinance and command of the holy Abba Pachomius" (line 186) and "the second word of the holy Pachomius" (line 206). Minimal fix: "Part II of the Ethiopic collection. Schodde says the three parts differ in origin and date. It is cited as Pachomian tradition of uncertain date." The spoken `not_for` line ("Pachomius's own legislation, when this part is tradition of uncertain date") is fair on line 162 and needs no change.
4. `whence-canst-thou-prove-to-us` (unchanged), `confidence.divergence_note` (unspoken): "The elder is unnamed here, as he is throughout this run of questions." FAIR if the run is 608-610, the locus's own span (lines 2746-2750, "the old man" with no name). Saying 607 (line 2738) puts the brethren's question to "Abbâ Pambô". Minimal fix: "The elder is unnamed in sayings 608-610."

## Second read of unchanged records

The unchanged list has one record, `desert.quote.whence-canst-thou-prove-to-us`; I read it whole against cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt, lines 2738-2752.

- `text` matches line 2750 exactly.
- `modern_rendering` is faithful; it drops Budge's scripture reference and brackets only.
- `modern_lens_note`: "points back two sayings" and the three orders: lines 2746-2748 ("Into three orders"; "The perfect, those who are half perfect, and the beginners"). Supported. "'the words of our Lord in the Gospel', with no appeal to a rule, an office, or a council": line 2750. Supported. "the three failed soils are people in the world, and the three yields are the three grades of monk": line 2750 ("these three [kinds of] seed are those who are in the world"; "these are the grades of monks"). Supported. "not about farming and not about four kinds of listener" and "The text is being made to answer the question the community actually had": fair readings of 608-610.
- `means` and `not_for`: supported by line 2750.
- No faulty sentence found.

## For the project lead

- Whether `modern_lens_note` counts as an emic spoken field. If it does, "A modern reader" (`three-years-a-servant`, `womens-house-across-the-river`) and the editor's name "Schodde" (`womens-house-across-the-river`, three times, carried over from before this pass) would fail the gate on "modern" and on a modern editor's name. I did not count them as findings because the field is the modern lens by its name.
- The unspoken `divergence_note` items in rulings 1 to 4.

## For the build thread: same fault elsewhere

None reported in the fixers' notes for this set.

## What was searched

- Diffs base to HEAD for all five changed records; each record read whole in the working tree; each notes file read.
- npnf211 Cassian: Conference III.6, lines 28437-28487; Institutes II.4-II.6, lines 17105-17230.
- pachomius_rules-ethiopic_schodde1885.txt: lines 160-176, 186-188, 204-208; grep "three years" and "probation".
- npnf204 Life of Antony 46-47 (lines 32370-32402) and 79 (lines 33125-33150).
- npnf202 Sozomen III.14 (lines 31718-31726); grep "trienn" (0 hits) and "Hartranft".
- palladius_lausiac-history_clarke1918.txt lines 401 and 405.
- anan-isho_paradise-v2-sayings_budge1907.txt lines 2736-2752.
- anf09, origen_philocalia_lewis1911.txt, anf04: lines with "Ecclesiastes" and "Proverbs" or "Song".
- Source records for `kind`: pachomian-corpus, cassian-institutes, cassian-conferences and athanasius-vita-antonii all say `kind: vendored` with a vendored edition. No source entry was added or removed.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 17 revise and 2 pass across the 19 files, with 41 blocking findings. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 2cec904c), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/desert/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Three things the build thread did itself after the fix round and before the commit. First, its fix brief had told the fixers that every `sources` entry needs a `license` line, though at the base many entries had none; the fixers therefore added license lines widely. The lines on entries for vendored public-domain sources and for the Praktikos (cc-by-4.0) agree with the source records and stay. The 14 lines reading `in-copyright-consultation` on entries for unvendored sources were a value taken by analogy from other worlds; they were taken out again, so those entries stand as at the base. Second, part 1 finding 6 was optional and the fixer applied it: two sentences on Abbot Piamun's "living martyrs" (Conference XVIII.7) in `desert.dw.death-wish`. They were taken out again, because they bear on OG-51 and that is the project lead's to weigh; the passage does say what they said. Third, part 19 finding 1 (`desert.quote.three-years-a-servant`, `modern_lens_note`) had not been applied; the build thread applied it in the reviewer's words.

Dates. One date was listed to restore (part 16, "second-century" in `desert.quote.never-kneel-saturday-to-sunday`) and it stands again as at the base. Whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry for this read. Items under "For the project lead" were left as they are and are carried there too. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
