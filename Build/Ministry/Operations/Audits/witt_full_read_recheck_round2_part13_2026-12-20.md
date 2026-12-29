# Witt full-read fix pass: independent review, round 2 (targeted recheck), part 13 (figures and contested claims)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-witt`, HEAD `c577aba2`. Round 1 state `7cca0c00`. Base `538bd05a`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 3 non-blocking)

## Round 1 findings, rulings and dates

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| B1 | witt.figure.speratus, `bridge_line` s2 | yes (sentence removed) | v6 3527-3531; Kidd 10069-10070, 11184-11185, 11206-11207 |
| B2 | witt.contested.household-catechism-reception, `held_against[3]` | yes (as worded) | Kidd 12205-12214 |
| B3 | witt.contested.theses-door-posting, `held_against[2]` | yes (as worded) | v1 473-474, 853; Table Talk 100-103; Currie 3109-3112, 3400-3402 |
| N1 | witt.figure.brussels-martyrs-john-and-henry, `divergence_note` | no; left for the lead by rule (divergence_note) | Currie 8295 |
| N2 | witt.figure.melanchthon, `dates.display` | no; left for the lead by rule (dates) | Apology 97; AC 35 |
| N3 | witt.contested.household-catechism-reception, `held_against[3]` | yes (as worded) | LC 4258-4264 |
| N4 | witt.contested.theses-door-posting, `held_against[1]` | yes (in other words); one line cite off, see F2 | v1 1892-1896; Currie 3670-3690 |
| N5 | witt.figure.speratus, `prefer_instead`, `divergence_note`, `dates.display` | partly: `prefer_instead` fixed; the other two left for the lead by rule | v6 3527-3531; Kidd 11206-11207 |
| N6 | witt.figure.luther, `divergence_note` and body | partly: body cut (its false limit is gone); `divergence_note` left for the lead by rule | Currie source record |
| N7 | fixer notes, witt.figure.speratus | yes (notes now name v6 and Kidd) | notes file |
| Ruling | household catechism, faulty "not a visitor's report" | yes (same as B2) | Kidd 12205-12214 |
| Ruling | theses, `concedes` "in print" removal | stands | v1 488-490 |
| Ruling | two governments, "and only through 1531" removal | stands (no change this round) | v6 19622-19623, 19880-19883 |
| Ruling | Melanchthon `dates.display` contradicted | left for the lead by rule | as N2 |
| Dates | Round 1 listed none to restore | n/a. Brussels "1523" and "1524", Speratus "1524" still stand as at `538bd05a` | `git diff 538bd05a c577aba2` |
| World rule | Brussels date, 1523 "as later editors date it" with heading's 1522 | yes | hymns 148-150, 1744-1745 |
| World rule | Women's words, no "one question" or "no second saying" | yes in spoken fields | Table Talk 3142-3150; Currie 26704-26717 |
| World rule | Visitation, protocols absent but reports not denied | yes | Kidd 12120-12131, 12205-12214 |
| Cross-set | household catechism, the 20 May 1530 letter | yes; one word off, see F3 | Currie 13680-13719 |
| Cross-set | Luther, Table Talk locus "collected by students" | yes | Table Talk 129-143 |

Records with no change this round: witt.figure.johann-walter, witt.figure.melanchthon, witt.contested.justification-accounted-and-made, witt.contested.two-governments-historical-scope. Round 1 passed these or left their items with the lead.

## Findings

### F1. NON-BLOCKING. Long quoted spans added in `sources` loci (witt.contested.household-catechism-reception; witt.contested.theses-door-posting)

Words:
- household catechism, new Currie locus: "The young people, too, are so well instructed in Scripture and Catechism that I feel quite touched" (17 words).
- theses, Currie locus, new part: "I did not wish to have them widely circulated" (9 words) and "now they are being spread abroad and translated everywhere" (9 words).

Passages: cic/texts/luther_letters-of-martin-luther_currie1908.txt, lines 13716-13717 ("The young people, too, are so well instructed in Scripture and Catechism that I feel quite touched when I see"); lines 3683-3684 ("But I did not wish to have them widely circulated"); lines 3688-3689 ("But now they are being spread abroad and translated everywhere").

The words match the text. But the brief bars new quoted spans of 8 or more words, and a test pins the count of long quotations. If that test counts loci, these three spans will move it. Nothing here is untrue.

Minimal fix: shorten each to under 8 words. For example: "so well instructed in Scripture and Catechism"; "widely circulated"; "spread abroad and translated everywhere".

### F2. NON-BLOCKING. witt.contested.theses-door-posting, `held_against[1]`, line cite

Words: "To Leo X he wrote that the Disputation was made public at his university and for it only (v1 1892-1894)."

Passage: cic/texts/luther_works-v1-selected_jacobs-spaeth1915.txt, lines 1892-1896: "It is a miracle to me by what fate it has come about that this / single Disputation of mine should ... have gone out into very nearly the / whole land. It was made public at our University and for our / University only". The words "made public at our University" stand on line 1895 and "University only" on line 1896. Lines 1892-1894 do not hold them. The record's own `sources` locus gives the right span (v1 1892-1896). The paraphrase itself is true.

Minimal fix: change "(v1 1892-1894)" to "(v1 1895-1896)".

### F3. NON-BLOCKING. witt.contested.household-catechism-reception, `held_against[3]`, one word

Words: "he also writes that the young people of the land are \"so well instructed in Scripture and Catechism\" that he is touched to hear them pray (Currie 13716-13719)."

Passage: Currie lines 13716-13719: "The young people, too, are so well instructed in Scripture and Catechism that I feel quite touched when I see young boys and girls praying and talking more of God and Christ". Luther says "see", not "hear". The sense holds; the verb is not his.

Minimal fix: "that he is touched to see them pray".

## Checks that found nothing wrong

- B1, Speratus: the false limit is gone from the spoken `bridge_line`. The new `prefer_instead` words, "only later editors tell more of him, such as his German version of Luther's order of the Mass and his later office in Prussia", are true to v6 lines 3527-3531 ("Luther commissioned I'aul Speratus to translate it") and Kidd lines 11184-11185 and 11206-11207 ("Paul Speratus"; "Speratus, now 'bishop' of Pomesania"). They frame these as editors' facts, not our own. The record still reads whole, except that `divergence_note` and `dates.display` keep the old limit; those fields are the lead's.
- B2 and N3, household catechism: "not the visitors' written protocols" fits Kidd No. 97 (lines 12205-12214), which is testimony, not protocols. "of coming to the Sacrament" fits LC lines 4258-4264 ("be the more incited ... there is need also of daily exhortation"). The new letter sentence is true to Currie 13680-13719 (heading "To THE Elector John of Saxony", "May 20, 1530"). It sits fairly beside the founder's complaint, and "How well it worked ... this library cannot show either way" stays true. The visitation fixes in `held_against[0]`, the saxon-visitation-protocols locus and `use_note` now say only that the protocols are not vendored. None of them says no report exists (Kidd 12120-12131 tells of what the visitors wrote to the Elector). LC line cites 51, 89 and 4262-4265 hold.
- B3 and N4, theses: `held_against[2]` now agrees with `held_against[0]`. The Scheurl letter is dated "March 5, 1518" (Currie 3672), and the paraphrase "meant to submit the theses only to a few learned men" fits lines 3683-3686 ("I only intended submitting them to a few learned men for examination"). The letter speaks of "my Latin and German propositions" (line 3682); reading these as the theses is fair, and the headnote says so ("Luther laments the spread of his theses", line 3670). No new ranking, universal or link. "Modern" stands only in etic `held_against`, not in `claim`.
- Brussels: the bridge line follows the world rule. Hymns lines 148-150 and 1744-1745 give the heading's 1522 and Bacon's bracket "[July 1, 1523]". "his only martyr-ballad" stays fair ("our one martyr-song"). "In a later letter he told of another who died" makes no "only" claim. The new locus "in the year MDXXII" matches line 1745.
- Katharina: the bridge line no longer says "one question". The new saying is exact (Currie 26716-26717, "This book tells all about me"), in a letter dated "February 7, 1546" (line 26705), so "a late letter" is fair. "a question she put to him in a good year after her sickness" fits Table Talk 3142-3147 ("At that time my wife said unto me"). `prefer_instead` now names both her question and her saying. The Table Talk locus still says "Her one recorded question"; that is true of Table Talk (no other question of hers there: lines 3014 and 3143-3146 are the only hits for her), so it is not a finding.
- Luther: the new locus is true to Table Talk lines 131-142 ("Anthony Lauterbach himself noted and wrote out of the holy mouth of Luther"; "I, Joannes Aurifaber ... writ and noted down"). The body was cut whole; nothing in the front matter changed in meaning.
- `sources` lists in the six changed records: every entry has exactly `source_id`, `locus`, `license`, and no source id repeats within a record.
- Emic spoken fields in the changed figure records: no "modern", no modern scholar's name, no year after 1546.

## What was searched

- `git diff 7cca0c00 c577aba2` for the ten records (six changed); `git diff 538bd05a c577aba2` for years in the Brussels record; each changed record read whole; each notes file, section "Round 1 review fixes".
- cic/texts/luther_hymns_bacon-allen.txt lines 146-150, 683-693, 1740-1762.
- cic/texts/luther_letters-of-martin-luther_currie1908.txt lines 3660-3692, 9354-9362, 13678-13722, 26700-26720; searches for "so well instructed", "touched when", "tells all about", "widely circulated", "spread abroad", "few learned".
- cic/texts/luther_table-talk_bell1886.txt lines 127-144, 3138-3152; search for "my wife", "Kate", "Katharin", "his wife".
- cic/texts/luther_works-v6-selected_various1932.txt lines 3524-3532.
- cic/texts/kidd_documents-illustrative-of-the-continental-reformation-lat-deu-fra-eng_1911.txt lines 10066-10071, 11182-11186, 11204-11208, 12118-12132, 12203-12215.
- cic/texts/luther_large-catechism_bente-dau1921.txt lines 49-52, 87-90, 4255-4266.
- cic/texts/luther_works-v1-selected_jacobs-spaeth1915.txt lines 1886-1896; search for "our University only".

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 18 files it returned 15 pass (9 with non-blocking findings) and 3 revise, with 3 blocking findings: `witt.force.internal-radical-force` (part 3), `witt.term.indulgence` (part 7) and `witt.term.pope-and-antichrist` (part 8). The build thread applied the three blocking corrections and every non-blocking finding that gave a concrete fix (commit 89eb0796). One was declined: part 13 F1, long quoted spans inside `sources` loci, which are never spoken and which the long-quotation test does not scan. Notes that were not findings and touch dates or `divergence_note` fields are carried in OG-113 for the project lead. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
