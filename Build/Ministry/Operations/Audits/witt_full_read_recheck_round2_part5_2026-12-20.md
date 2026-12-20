# Wittenberg full-read fix pass: recheck, round 2, part 5 (term records, assurance to conscience)

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-witt`, HEAD `c577aba2`. Round 1 state `7cca0c00`; base `538bd05a`. Round 1 file rechecked: `witt_full_read_review_round1_part5_2026-12-20.md`. Records: the twelve ids in `witt_W5.txt`.

VERDICT: PASS WITH NON-BLOCKING. 0 blocking, 2 non-blocking. Every round 1 finding is fixed. No dates were listed to restore, and none were lost.

## Round 1 findings, rulings and dates

| # | Record | Round 1 item | Fixed? | Checked against |
|---|---|---|---|---|
| F1 | witt.term.assurance | "Attested" in `senses.evidential` | yes | v1 line 1348 (thesis 53); SC line 357; LC line 3123; Apology line 1191; hymns line 1288 |
| F1 | witt.term.baptism | "Attested" in `senses.evidential` | yes | v1 lines 2318-2321 ("Concerning Baptism", "from baptism to the grave"); LC; SC lines 404-406 |
| F1 | witt.term.both-kinds | "Attested" in `senses.evidential` | yes (other words; years kept) | v2 line 6963 (Babylonian Captivity, 1520, "wicked and despotic to deny both kinds"); v2 Eight Sermons |
| F1 | witt.term.confession-and-absolution | "Attested" in `senses.evidential` | yes | v2 Eighth Sermon; SC lines 420-421; AC lines 904-908 |
| F1 | witt.term.christendom | "attests", "bracketed German text" in `senses.evidential` | yes (other words) | LC lines 2838-2842; Apology lines 5625-5627 |
| F1 | witt.term.congregation | "Attested" in `senses.evidential` | yes | LC lines 2827-2842; AC VII lines 276-278 |
| F2 | witt.term.congregation | entry "by knowing three parts" in `senses.personal` and `senses.translational` | yes, both fields | LC lines 229-233, 249-251, 3769-3770, 4498-4500 |
| F3 | witt.term.both-kinds | `use_note.not_for[2]` "our preachers" | yes | v2 line 6995; v2 line 15392 ("not have forced it into a law") |
| F4 | witt.term.catechism | Currie locus lines and file name | yes (other span) | Currie lines 13678-13684, 13716-13720, 26705-26717 |
| F5 | witt.term.calling | "Weighted to the confessional register" | yes (other words) | AC file "calling" 9; Apology 20 (whole word) |
| Ruling | witt.term.christendom, witt.term.congregation | gate word in evidential ruled a fault | yes (as F1) | as F1 |
| Dates | none listed | none to restore | n/a | `git diff 538bd05a c577aba2`: years 1519, 1522, 1530 (both-kinds) and 1529 (catechism) still stand |

## Fixes judged where the fixer used other words or declined

- assurance, new evidential: "We speak of it in our founder's Theses, in both catechisms, in our confession's own reasoning, and in our founder's own hymn." Thesis 53 stands at luther_works-v1-selected_jacobs-spaeth1915.txt, line 1347-1348: "The assurance of salvation by letters of pardon is vain". Dropping "founding" is right; no passage ranks the Theses so. True.
- both-kinds, new evidential: "We said it more than once in our own history: in 1519, in 1522 and in 1530." The fixer's reason for "more than once" over round 1's "at three times" holds: luther_works-v2-selected_jacobs-spaeth1916.txt, line 6963, "it is wicked and despotic to deny both kinds to" (Babylonian Captivity, 1520). True; years kept.
- both-kinds, `use_note.not_for[2]`: "a claim that our founder taught the cup should be forced by law". v2 lines 6994-6995: "Therefore I do not urge that both kinds be seized by force". v2 line 15392: "allowed it to remain thus and not have forced it into a law". True. (The notes cite 15385-15388 for this phrase; it stands at 15392. Notes only, not a record field.)
- calling, new evidential: "Our confession speaks of it often." Round 1 offered "most in our confession". The fixer declined the rank: whole-word "calling" is 9 in melanchthon_augsburg-confession_anon-pg275.txt and 20 in the Bente Apology, which I recounted. "often" claims no rank and is true. The second sentence is unchanged in substance.
- catechism, new locus: "luther_letters-of-martin-luther_currie1908.txt, to the Elector John, May 20, 1530 ... (lines 13716-13719); to Katherine Luther, February 7, 1546 ... (lines 26705-26717)". Currie line 13678 "To THE Elector John of Saxony", line 13684 "May 20, 1530.", lines 13716-13717 "The young people, too, are so well instructed in / Scripture and Catechism". Line 26705 "February 7, 1546.", lines 26707 "To my dear wife, Katherine Luther", lines 26716-26717 "the little catechism of which you once said, 'This book tells all about me'". The wider Katherine span starts at the date line, as the notes say. Quoted spans match. Entry has exactly `source_id`, `locus`, `license`. True.
- christendom, new evidential: "Our founder names it as the best German word for the church. Our confession uses the word once, where it calls our cause the cause of all Christendom." luther_large-catechism_bente-dau1921.txt, lines 2838-2842: "in genuine German, in our mother-tongue, it ought to be called a Christian congregation or assembly ... or, best of all and most clearly, holy Christendom (eine heilige Christenheit)." Apology lines 5625-5627: "this cause, which is / not only ours, but that of all Christendom". "once" was confirmed by round 1. The fixer's reason for leaving out "in its German wording" is sound: it would rest on the edition's brackets. True.
- congregation, new `senses.personal` and `senses.translational`. "We are received into the church by baptism" and "entered by baptism": LC lines 3769-3770, "we take up Baptism, by which / we are first received into the Christian Church." "One who does not know the three parts is not counted among Christians or let come to the Sacrament": LC lines 231-233, "so that he who does not know this could not be numbered / with the Christians nor be admitted to any Sacrament", with line 251, "for the common people we are satisfied with the three parts". Fair synthesis. "It is kept by knowing the three parts and coming to the table together" carries the old wording's "kept" and no longer makes it the entry. True. No other field repeats the old entry claim (plain_meaning, quick_meaning, use_note, false_friend read).
- congregation, new evidential: "The German words are our founder's own." LC lines 2827-2842 give "eine Versammlung" and "eine christliche Gemeinde oder Sammlung" in Luther's own text. True.
- christendom and congregation: `use_note.status` set to provisional and body cut. Both are allowed; not findings.

## Whole read of each changed record

assurance, baptism, both-kinds, calling, catechism, christendom, confession-and-absolution and congregation each read whole. No field now disagrees with another. congregation's entry by baptism now agrees with baptism's record (baptism as the ground of the priesthood). No emic spoken field holds "modern", a modern scholar's name, or a year after the founder's life. No duplicate or malformed `sources` entry in the twelve.

Evidential lines in all twelve: none now holds "Attested", "attests", "register", "library", "read this pass" or a translator's name. One count stands (Finding 1). `confidence.divergence_note` in christendom ("attested", "read this pass"), calling and chastity ("register") is left for the lead by rule; not a finding.

## Findings

### Finding 1. NON-BLOCKING. witt.term.conscience, `senses.evidential` (outside the diff)

Words: "'Terrified' is the Apology's most repeated word for the troubled conscience, used 29 times in all."

The brief asks that no count or untested rank be left in a term record's evidential line. This line counts a word of the 1921 English translation (melanchthon_apology-augsburg-confession_bente-dau1921.txt, header lines: "F. Bente and W. H. T. Dau (Translators ...)"), not a word of the Apology as it was written. The count of 29 holds by my own search. But the rank holds only among adjectives: the noun "terrors" occurs 60 times in the same file, often of the conscience, as at line 1590 "is conceived in the terrors of conscience", line 2069 "evident in the terrors of conscience", line 2550 "which resists the terrors of conscience". And not all 29 uses are of the conscience: line 10261 "our adversaries are in no way terrified". Nothing is false in a way that misleads on doctrine, so this is non-blocking.

Fix: "'Terrified' is a word our Apology uses again and again for the troubled conscience. Our founder's writings and our confession both speak of it."

### Finding 2. NON-BLOCKING. witt.term.congregation, `sources` (Large Catechism locus)

Locus: "the Large Catechism, Creed Third Article -- 'eine christliche Gemeinde oder Sammlung... holy Christendom'". The two new spoken claims (entry by baptism; the three parts as the condition) stand on LC lines 3769-3770 and 231-233, 251, which no locus names. The claims are true; the record would be stronger if its locus pointed to them.

Fix: add to the locus: "; Baptism, 'by which we are first received into the Christian Church' (lines 3769-3770); Short Preface, the three parts (lines 229-233, 251)".

## What was searched

- `git diff 7cca0c00 c577aba2` for the eight records of this set it touched; `git diff 538bd05a c577aba2` over all twelve for AD years.
- The "Round 1 review fixes" section of all twelve notes files.
- Whole working-tree record for the eight changed records; evidential lines of all twelve.
- The twelve records for "attest", "register", "library", "read this pass", "translator", "modern".
- luther_large-catechism_bente-dau1921.txt lines 229-234, 249-252, 2827-2843, 3767-3771, 4498-4501.
- melanchthon_apology-augsburg-confession_bente-dau1921.txt lines 5620-5628; header; whole-word counts of terrified, frightened, alarmed, troubled, anxious, timid, afflicted, distressed, trembling, despairing, terrors; "terrors of (the) conscience".
- luther_letters-of-martin-luther_currie1908.txt lines 13674-13720, 26703-26718.
- luther_works-v2-selected_jacobs-spaeth1916.txt lines 6962-6964, 6994-6996, and "forced it into a law".
- luther_works-v1-selected_jacobs-spaeth1915.txt lines 1347-1348, 2316-2321.
- Whole-word "calling" in the AC and Apology files.
- Not rechecked: the fixer's counts of "office" and "estate" in Luther's files (calling notes); the second sentence of calling's evidential is unchanged in substance from round 1.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 18 files it returned 15 pass (9 with non-blocking findings) and 3 revise, with 3 blocking findings: `witt.force.internal-radical-force` (part 3), `witt.term.indulgence` (part 7) and `witt.term.pope-and-antichrist` (part 8). The build thread applied the three blocking corrections and every non-blocking finding that gave a concrete fix (commit 89eb0796). One was declined: part 13 F1, long quoted spans inside `sources` loci, which are never spoken and which the long-quotation test does not scan. Notes that were not findings and touch dates or `divergence_note` fields are carried in OG-113 for the project lead. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
