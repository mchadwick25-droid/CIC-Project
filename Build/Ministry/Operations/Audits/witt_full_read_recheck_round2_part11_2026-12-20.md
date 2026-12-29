# Witt full-read fix pass: independent review, round 2 (targeted recheck), part 11

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-witt`, fix round `7cca0c00..c577aba2`, base `538bd05a`. Set: witt.gravity.bodily-presence, embattled-christendom, estate-office-and-calling, german-for-the-people, hearers-and-repeaters-of-words, household-catechism, justified-by-faith-alone (the last unchanged this round; round 1 found it PASS).

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 1 non-blocking; 2 of 2 round 1 blocking findings fixed; 6 of 6 round 1 non-blocking findings fixed; 0 dates to restore)

## Round 1 items

| # | Item | Record | Fixed? | Checked against |
|---|---|---|---|---|
| F1 (blocking) | catechism "has each house pray ... against the evil enemy" | embattled-christendom | yes (other words) | SC 543-545 heading, 555 and 573 "If you wish", 561 and 578 "so that the evil enemy will not gain power over me" |
| F2 (blocking) | "Antichrist" renamed "the Church of Rome" (P4, P7) | embattled-christendom | yes (P4 item removed; P7 rewritten) | AC 631-634; grep "Antichrist" in the AC file: no hit; AC 50 Turk, AC 594 devil |
| F3 (non-blocking) | Baptism sentence under bodily presence; Co/Cole form | bodily-presence | yes | LC 3840-3841 (Baptism); LC 4069-4070, 4165 (Supper); Co 16090 |
| F4 (non-blocking) | "confession" repeated in P4 | embattled-christendom | yes | record text |
| F5 (non-blocking) | "fenced it in" / "That change" (P6, P8) | estate-office-and-calling | yes (P6 as worded; P8 other words) | v2 2217-2219; v2 14759-14779; AC 383-384 |
| F6 (non-blocking) | "learns and sings in German" | german-for-the-people | yes (other words) | v2 13181-13183 |
| F7 (non-blocking) | "old bishops"; SC loci 45, 557-558 | household-catechism | yes | Kidd 12225-12231; SC 51; SC 563-564 |
| F8 (non-blocking) | add the May 1530 letter to hearers P9 | hearers-and-repeaters-of-words | yes | Currie 13680-13684 (to the Elector John, May 20, 1530); 13716-13717 |
| Build item | TT locus "one question" | hearers-and-repeaters-of-words | yes | TT 3145-3151; Currie 26716-26717 |
| Build item | AC "Church of Rome" reading elsewhere | embattled-christendom | yes (only instance in this set) | AC 631-634 |
| Cross-set (part 3) | saints linked to the Word against the devil | embattled-christendom | yes (other words) | LC 130-138 (no saints); AC 620-624 "to ask help of saints" |
| Cross-set (brief) | visitation "own reports" | hearers-and-repeaters-of-words | yes | Currie 10941; Kidd 12120-12133 (No. 96 preface), 12200-12220 |
| Dates | none listed | all seven | n/a | `git diff 538bd05a c577aba2`: no year or span removed in this round |

Rulings in round 1 that found a sentence faulty: none beyond the findings above (the household loci ruling is finding 7). Policy rulings were left for the project lead and are not rechecked.

## Findings

1. NON-BLOCKING (outside the diff). witt.gravity.embattled-christendom, description P3. Words: "Even a table talk with Kate is framed by it. She asks why we are "very cold and careless in praying"". Passage: `cic/texts/luther_table-talk_bell1886.txt` 3144-3148: "When my wife, said Luther, was sick, I prayed to God ... At that time my wife said unto me, Sir! how is it". Luther tells the exchange as happening "At that time", during and after her sickness. Nothing places it at table. The brief's fixed shape for this matter is "told by Luther as 'at that time', not placed at table". "a table talk with Kate" reads as a talk held at table with her. The quotes themselves are exact. Fix: "Even a story Luther tells of Kate is framed by it. She once asked why we are "very cold and careless in praying"."

## Checks that held (new or changed sentences)

- bodily-presence P4: "When our catechism teaches the Supper, it answers the "fanatical spirits" and the "wise spirits"." LC 4069-4070 "the prating of nearly all the fanatical spirits can be repelled"; LC 4165 "But here our wise spirits contort themselves". Both in the Supper part. LC locus now names 4069-4070 and drops 3840-3843. Manifestation now reads "Co 16090-16092", same form as the locus; Co 16090 "Sacramentarians".
- embattled-christendom P3: "The catechism gives each house a prayer for morning and evening. It asks that "the evil enemy" may not gain power over us." SC 555 and 573 offer the prayers "If you wish"; "gives" does not make them required. SC 561 and 578 hold the petition. "us" for the text's "me" is fair. New SC locus 543-580, 555, 573 matches the file.
- embattled-christendom P4: list item on renaming removed; "catechism and preface" fixed. Nothing left in the record says the Confession renames Antichrist.
- embattled-christendom P7: "It does not call the pope "Antichrist."" True (no hit in the AC file). "It says our teaching does not vary from "the Church of Rome," as its own writers make it known." AC 631-633 "nothing that varies from the Scriptures, or from the Church Catholic, or from the Church of Rome as known from its writers". "its" points to the Church of Rome, as in the passage. "Yet it still names the devil and the Turk." AC 50, 594. "It also says the Scripture does not teach us to "ask help of saints."" AC 623-624 "the Scripture teaches not the invocation of saints or to ask help of saints". "Against the devil, our catechism puts the Word, "the true holy water and holy sign"." LC 130-137, exact. The saints and the Word are now two separate claims; no link remains. AC locus (620-624, 631-634) and LC locus (130-138) match.
- estate-office-and-calling P6: "By 1530 the rule of a regular call is written into the Confession." AC 383-384 "unless he be regularly called". P8: "In 1522 our founder said it against those who began the changes without being sent." v2 14759-14761 the mass abolished "not accomplished in an orderly way"; 14773-14775 "the devil reminds those who began this affair of texts like these ... "I have not sent them, yet they ran""; 14777-14779 "regularly called by the Council". Fair. New v2 locus 14770-14782 holds both quoted spans exactly.
- german-for-the-people P2: "The ordinary Christian "cannot read the Scriptures." Yet he must learn the Ten Commandments, the Creed and the Lord's Prayer, and he learns them in German." v2 13181-13183, exact; "sings" gone; the German link is the one round 1 judged fair. The new locus quotes a long span; loci are outside the embedded-quotation count (`engine/m1/embedded_quotations.py`, scope note), so not a finding.
- hearers-and-repeaters-of-words P6: "The visitors' written protocols on the parishes are not told here. What we have is the founder's word on what he found when he served as a visitor." Agrees with the brief's fixed shape: it does not say no report exists, and the Currie locus still names "the visitation begun and its report" (Currie 10941 "The Prince sent me the report of the visitation"). P9 addition: Currie 13716-13717 "so well instructed in / Scripture and Catechism", exact; letter "To THE Elector John of Saxony", "May 20, 1530" (13680-13684). TT locus: "question on prayer", "told by Luther 'At that time'" (TT 3146), "another saying of hers stands in Currie 26716-26717" (Currie 26716-26717 ""This book tells all about me""). No "one question" or "only" left.
- household-catechism P6: "The bishops pressed their own laws but never asked ..." Kidd 12225-12231, present tense, bishops of his day. SC 51 and SC 563-564 loci match the quotes. P3 "No visitation report, parish register, or lay witness tells that any household did it." left by the fixer: true as narrowly worded; Currie 13716-13720 speaks of young people, not households; Kidd No. 96-97 tell of ignorance found.
- justified-by-faith-alone: no change this round; nothing to recheck.
- Whole-record read after fixes, all six changed records: no new ranking, universal, staged scheme, causal or contrast link, or false limit. No "modern", scholar's name or post-window year in any description or manifestation (the only "Oberman" and "Modern" stand in embattled's unvoiced `divergence_note`, left for the lead). Every `sources` entry has exactly `source_id`, `locus`, `license`; no duplicate source_id in any of the seven (script check).
- Cross-set shapes: Brussels martyrs in estate-office-and-calling are the ones in "monkish garb" (Hy 1789-1800), consistent. bodily-presence's Marburg locus does not say "only" our founder's letters tell it. No record in the set says "father is a priest in his own house", "our only martyrs", or "one martyr story".

## What was searched

- The round 1 review file; the "Round 1 review fixes" section of each of the seven notes files.
- `git diff --word-diff=plain 7cca0c00 c577aba2` and `git diff --name-only 538bd05a c577aba2` for the seven records; each changed record read whole.
- Vendored texts at the cited lines: luther_small-catechism_smith1994 (51, 543-580); melanchthon_augsburg-confession_anon-pg275 (45-60, 383-384, 590-596, 615-636); luther_large-catechism_bente-dau1921 (128-139, 3838-3843, 4066-4072, 4163-4176); luther_bondage-of-the-will_cole1823 (16090); luther_works-v2-selected_jacobs-spaeth1916 (2215-2220, 13178-13186, 14740-14783); luther_letters-of-martin-luther_currie1908 (10900-10910, 10939-10942, 11526-11535, 13670-13720, 26712-26718); luther_table-talk_bell1886 (3140-3151); kidd 1911 (12120-12133, 12200-12232).
- Greps: "If you wish", "evil enemy", "Appendix I", "The Simple Way a Father" in SC; "Turk", "devil", "Church of Rome", "ask help of saints", "regularly called", "Antichrist" in AC; "Sacramentarians" in Cole; line checks in Currie, Table Talk, Kidd; in the seven records, "martyr", "Marburg", "Brussels", "only", "priest in his own", "Antichrist", "rename", "modern", "scholar", "Kate", "Katharina", "one question", "one sentence".
- Script check of `sources` entry shape and duplicates in the seven records; `engine/m1/embedded_quotations.py` scope note.
- Not checked: nothing in scope left unchecked.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 18 files it returned 15 pass (9 with non-blocking findings) and 3 revise, with 3 blocking findings: `witt.force.internal-radical-force` (part 3), `witt.term.indulgence` (part 7) and `witt.term.pope-and-antichrist` (part 8). The build thread applied the three blocking corrections and every non-blocking finding that gave a concrete fix (commit 89eb0796). One was declined: part 13 F1, long quoted spans inside `sources` loci, which are never spoken and which the long-quotation test does not scan. Notes that were not findings and touch dates or `divergence_note` fields are carried in OG-113 for the project lead. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
