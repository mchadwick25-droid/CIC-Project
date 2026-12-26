# alx full-read fix pass: independent recheck, round 2, parts 9 and 14

Reviewer: independent Opus review, round 2 (targeted recheck)

VERDICT: PASS. Blocking findings: 0. Non-blocking findings: 0. Round 1 findings rechecked: 6 (6 fixed). Faulty rulings rechecked: 2 (both in `dates` fields, left for the lead by rule). Dates to restore: 0 listed, 0 missing.

Repo `/home/claude/cic-project`, branch `claude/records-full-read-alx`, HEAD `310dbeba`. Fix round diff read as `ef6f6dd8..310dbeba`; dates checked as `6a47f10f..310dbeba`. Read-only. Only this file was written.

Records: part 9 (`alx_A9.txt`): alx.figure.antony, athanasius, clement, demetrius, didymus, dionysius, gregory-thaumaturgus, heraclas, origen, pantaenus. Part 14 (`alx_A14.txt`): alx.contested.didaskaleion-institution, alx.demo.couldnt-believe, going-to-hell, marriage-ending, want-to-believe, women-own-words. The fix round touched five of these: alx.figure.athanasius, alx.figure.pantaenus, alx.demo.couldnt-believe, alx.demo.marriage-ending, alx.demo.women-own-words. The other eleven have no diff in this round.

## Recheck table

| Id | Record | Item | Fixed? | Checked against |
|---|---|---|---|---|
| P9-F1 | alx.figure.athanasius | `bridge_line` "some forty-six embattled years" against floruit | yes (other words) | Socrates IV.20, npnf202 lines 13310-13322 ("amidst the greatest perils forty-six years", lines 13320-13321) |
| P9-F2 | alx.figure.pantaenus | `bridge_line` dropped that he was a philosopher | yes (as worded) | Jerome, On Illustrious Men 36, npnf203 line 40208 ("a philosopher of the stoic school") |
| P9-F3 | alx.figure.didymus | headship clause in `dates.floruit` | not changed; a `dates` field, left for the lead by rule | npnf202 lines 31953-31954; no diff in this round |
| P9-R1 | alx.figure.athanasius | ruling STRETCH on `dates.floruit` "the dominant late-horizon voice" | not changed; a `dates` field, left for the lead by rule | record line 42 still reads it |
| P9-R2 | alx.figure.didymus | ruling UNSUPPORTED on floruit headship clause | not changed; a `dates` field, left for the lead by rule | same as P9-F3 |
| P14-F1 | alx.demo.couldnt-believe | `exchange[3].text` "those who would not sign"; same fault in Socrates locus | yes, in both fields | Socrates I.8, npnf202 lines 2950-2966 |
| P14-F2 | alx.demo.marriage-ending | `exchange[1].text` "counted it as adultery" | yes (as worded) | Stromata II.23, anf02 lines 34980-34983 |
| P14-F3 | alx.demo.women-own-words | `exchange[1].text` "none of their own writings were kept" | yes (as worded) | record whole; alx.limit.f5-women-own-words `statement` |
| P14-R1 | alx.demo.want-to-believe | removal of "sometimes for years" upheld | stands; record holds no "for years" | grep of record; Eusebius VI.30, npnf201 line 36681 (round 1) |
| P14-R2 | alx.contested.didaskaleion-institution | `held_against` "Modern scholarship divides..." | for the lead; no change, none owed | no diff in this round |
| Dates P9 | all ten figures | none listed | n/a | `git diff 6a47f10f 310dbeba`: no `dates` or `years` line changed |
| Dates P14 | all six | none listed | n/a | same; "c. 215-230" and "from the late second century on" unchanged |

## Sentence checks on the fix round's changes

alx.figure.athanasius, `bridge_line`: "the bishop who held the line drawn at Nicaea through what later tellers count as forty-six hard years, and wrote the treatise on the Word made flesh". Socrates IV.20, npnf202 lines 13319-13321: "departed this life in the second consulate ... of Gratian and Probus, having governed that church amidst the greatest perils forty-six years." "Forty-six" now carries its witness; "later tellers" is right for Socrates, who writes after the window; "hard" is a fair plain word for "amidst the greatest perils". The `dates.floruit` "328-373" no longer sits against a bare figure, since the bridge line names the count as the tellers' own. The new `sources` locus quotes the passage in words that match lines 13320-13321 and gives the right file and range.

alx.figure.pantaenus, `bridge_line` sentence 2: "Jerome calls him a philosopher of the Stoic school." npnf203 line 40208 (grep confirms the line): "a philosopher of the stoic school". The words before it on that line ("At Alexandria about 179, died about 216") are the editor's endnote 2440 and are not used. The fixer's line number is right; round 1 had given about line 40205, which is the chapter number line. Jerome is an ancient writer, not a modern scholar, and no year is voiced. No conversion claim came back. The new locus is right.

alx.demo.couldnt-believe, `exchange[3].text`: "The bishops there condemned Arius, and later tellers say the emperor sent him into exile with some who would not sign." npnf202 lines 2950-2954 ("Five only would not receive it ... Eusebius bishop of Nicomedia, Theognis of Nice, Maris of Chalcedon, Theonas of Marmarica, and Secundus of Ptolemaïs"), lines 2961-2962 ("they would not subscribe to the deposition of Arius. Upon this the Synod anathematized Arius"), lines 2963-2965 ("an edict of the emperor sent Arius himself into exile, together with Eusebius and Theognis and their followers"). "Some" now matches two of five. The Socrates locus was fixed the same way ("an edict of the emperor sent Arius into exile together with two of the five, Eusebius and Theognis, and their followers"; lines 2950-2966). True in both fields.

alx.demo.marriage-ending, `exchange[1].text`: "He said Scripture counts it as sexual sin to marry again while the other spouse still lives." anf02 lines 34980-34983: "the Scripture counsels marriage, and allows no release from the union ... and it regards as fornication, the marriage of those separated while the other is alive." Attribution to Scripture and the plain word "sexual sin" for "fornication" are right. "Origen taught the same from the Gospel" still stands on anf09 lines 37793-37797 in the locus. The locus already said "counts as fornication", so no locus change was owed.

alx.demo.women-own-words, `exchange[1].text`: "But we have no writings by any of them." It no longer implies lost writings. Read whole, the record agrees with itself ("The writings we have are men's" at the start; "we do not have them to give" at the end) and with alx.limit.f5-women-own-words `statement` ("The writings we have are men's ... When a woman speaks in them, it is a man who tells what she said.").

## Whole reads after the fixes

I read each of the five changed records whole. No new ranking, universal, causal or contrast link, staged scheme, or unsupported specific. No "modern", scholar's name or late year in an emic spoken field. Every `sources` entry has exactly `source_id`, `locus` and `license`. Athanasius lists alx.source.athanasius-festal-letters twice and Pantaenus lists alx.source.eusebius-historia-ecclesiastica twice, each pair with different loci; both pairs stood before this round and are not exact duplicates, so neither is a finding. The Clement knowledge matter (Paedagogus I.6 against Stromateis IV.15) does not come up in any record in these two sets.

## Findings

None.

## Items still with the lead (not findings)

- alx.figure.athanasius `dates.floruit` "the dominant late-horizon voice" (round 1 ruled it a ranking).
- alx.figure.didymus `dates.floruit` headship clause, and whether to add a Sozomen source record.
- alx.contested.didaskaleion-institution `held_against` "Modern scholarship divides on whether any formal institution predates c. 215-230".

## Outside these sets (for information)

Both round 1 "same fault elsewhere" items in the build thread look handled at HEAD: alx.story.origen-demetrius no longer has "the city's greatest teacher" in `tellable_as`, and alx.dw.doubt no longer has "three days of open argument, not a condemnation". I did not review those records.

## What was searched

- Round 1 files: alx_full_read_review_round1_part9_2026-12-20.md and alx_full_read_review_round1_part14_2026-12-20.md, read whole.
- `git diff --name-only ef6f6dd8 310dbeba -- records/alx`; `git diff ef6f6dd8 310dbeba` for the five changed records; `git diff --stat` for didymus, didaskaleion-institution, want-to-believe, going-to-hell (no change).
- `git diff 6a47f10f 310dbeba` for all sixteen records, filtered for lines with years, "forty" and "century", to confirm no date or span was lost.
- The "Round 1 review fixes" section of each of the sixteen notes files in records_full_read_2026-12-20/alx/.
- Vendored texts: npnf202 lines 2948-2968 and 13310-13322 (grep "perils forty-six"); npnf203 lines 40200-40212 (grep "philosopher of the stoic school"); anf02 lines 34974-34986 (grep "regards as fornication").
- Whole text of the five changed records and of alx.limit.f5-women-own-words; grep of want-to-believe for "for years" and "five years"; grep of didymus and athanasius for the held floruit words; grep of alx.story.origen-demetrius and alx.dw.doubt for the round 1 build-thread words; grep of records/alx for "perpetua", "egeria", "macrina" (none).

## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix (commit 59a98735), with one choice noted: in `alx.term.theosis` the reviewer offered two fixes and the second was taken (the `not_for` guard now reads "by nature or in their own right"). Parts 6 and 16 held one blocking finding each, so the round 2 fixes across all parts went to one round 3 recheck, the last the three-round cap allows: `alx_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
