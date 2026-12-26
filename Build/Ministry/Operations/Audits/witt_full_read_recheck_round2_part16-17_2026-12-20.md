# Witt full-read fix pass: independent recheck, round 2, parts 16 and 17

Reviewer: independent Opus review, round 2 (targeted recheck)

World: witt. Repo `/home/claude/cic-project`, branch `claude/records-full-read-witt`, HEAD `c577aba2`. Round 1 state `7cca0c00`; base of the pass `538bd05a`. Round 1 file: `witt_full_read_review_round1_part16-17_2026-12-20.md`. Records: the 13 quote records in `witt_W16.txt` and `witt_W17.txt`.

VERDICT: PASS (0 blocking, 0 non-blocking; 6 of 6 round 1 findings fixed; 0 dates to restore; 1 faulty ruling left for the lead by rule)

## Table of round 1 items

| Item | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (`use_note.means`, "the household", "labourer") | witt.quote.the-poor-man-who-comes-to-you | yes | Large Catechism (`luther_large-catechism_bente-dau1921.txt`) lines 1904-1906, 1946-1956 |
| Finding 2 (`retrieval.prefer_instead`, "our library names no individual by wealth") | witt.quote.the-poor-man-who-comes-to-you | yes | `luther_works-v2-selected_jacobs-spaeth1916.txt` lines 4912-4915; Large Catechism lines 1946-1956 |
| Finding 3 (`modern_lens_note`, hidden "certain Jewish opinions" label) | witt.quote.christs-return-to-judgment | yes | `melanchthon_augsburg-confession_anon-pg275.txt` lines 435-446 |
| Finding 4 (body, stray "The" and search claim) | witt.quote.neither-court-nor-mercy | yes | `luther_works-v4-selected_various1931.txt` lines 12105-12109, 12216-12230 |
| Finding 5 (`modern_lens_note`, fuller Apology gloss) plus new `sources` entry | witt.quote.article-ii-of-original-sin | yes (other words) | `melanchthon_apology-augsburg-confession_bente-dau1921.txt` lines 150, 344-350, 542 |
| Finding 6 (`sources` locus start 2711) | witt.quote.second-article-of-the-creed | yes | Large Catechism lines 2709-2737 |
| Faulty ruling: `divergence_note` "the household's weekly confession" | witt.quote.second-article-of-the-creed | left for the lead by rule (not a finding) | Large Catechism lines 241-242, 330-332 (per round 1) |
| Ruling: retrieval false limit "names no individual by wealth" | witt.quote.the-poor-man-who-comes-to-you | yes (same as Finding 2) | as Finding 2 |
| Dates to restore | none listed | n/a | year sets at `538bd05a` and `c577aba2` match in all 13 records |

## Checks on each changed sentence

- article-ii, `modern_lens_note`: new "a desire that, as our Apology explains, seeks fleshly things against God's Word and trusts in them instead of God." Apology lines 344-350: "the having concupiscence, which seeks carnal things contrary to God's Word, i.e., seeks not only the pleasure of the body, but also carnal wisdom and righteousness, and, contemning God, trusts in these as god things." The gloss is put in the Apology's mouth, not Article II's, which is right: Article II says only "with concupiscence" (Confession lines 194-196). "Fleshly" for "carnal" and "instead of God" for "contemning God, trusts in these" are fair. The Apology (1531) falls inside the world's window, so "our Apology" in a "we" field is sound. No modern editor is named.
- article-ii, new `sources` entry: `witt.source.melanchthon-apology-of-the-augsburg-confession` exists and vendors this file (source record line 19). Locus lines 344-350 sit inside Article II (heading line 150; Article III heading line 542). Line 344 opens the sentence ("We, therefore, have been right"). The quoted span "seeks carnal things contrary to God's Word" matches lines 347-348 exactly. The entry has exactly `source_id`, `locus`, `license`.
- christs-return, `modern_lens_note`: new "It names the Anabaptists. It also names others who spread what it calls certain Jewish opinions. It names no other group." Lines 440-441 "They condemn the Anabaptists"; lines 443-446 "They condemn also others who are now spreading certain Jewish opinions". True; the label is now shown. The earlier sentence that the article does not name who counts as "the ungodly" still holds, since the two named groups are named for views it rejects, not as the ungodly.
- neither-court, body: now two citation sentences. "offer of terms is at lines 12107-12109" matches "offer the mad peasants an opportunity to come to terms" (12107); "plea for mercy on those the peasants forced to join is at lines 12218-12230" matches "Now the rulers ought to have mercy on these prisoners of the peasants" (12218-12219) and "souls, whom the peasants have forced into their devilish league" (12223-12224). Stray "The" line is gone.
- second-article, `sources[1].locus`: now "lines 2709-2737". Line 2709 opens "For when we had been created by God the Father"; line 2737 closes "nor had He any need of it." The locus summary "no help or comfort until the eternal Son came" matches lines 2713-2714 "There was no counsel, help, or comfort until this only and eternal Son of God".
- poor-man, `use_note.means`: new "warns that whoever turns away a poor day laborer with harshness and pride will face God's vengeance, as dangerous as the devil." Lines 1946-1956: "who must buy with the penny of his daily wages", "you are harsh to him", "with pride and haughtiness turn him off", "beware (I say again) as of the devil himself", "will not allow them to go unavenged". True. American spelling. One sentence.
- poor-man, `retrieval.prefer_instead[0]`: new "this passage names no one". Lines 1946-1956 name no person. The false library-wide limit is gone; the Fuggers passage (v2 lines 4912-4915) no longer contradicts the record.

No new ranking, universal, staged scheme, causal or contrast link, or unsupported specific was added. No new quoted span of 8 or more words. No "modern", modern scholar's name or late year was added to an emic spoken field.

## Whole read after the fixes

I read all five changed records whole (article-ii, christs-return, neither-court, second-article, poor-man). Each is consistent with itself: poor-man's `means`, `modern_lens_note` and `not_for` now agree that the warning falls on whoever turns the poor man away and that no one is named. Article II and Article IX still point to each other in the same terms. neither-court's body, `modern_lens_note` and `not_for` agree that the earlier tract offers terms and asks mercy for those forced to join and does not speak of surrender.

## Shared matters

No record in this set tells Marburg, the martyrs, the women's words, "a father is a priest in his own house", the visitation, or the Brussels date. congregation-of-saints only routes Marburg questions elsewhere (lines 30, 32, 72). nothing-that-varies `not_for` (line 67) speaks of the Article XXI summary that "our doctrine varies from neither Scripture, the Church Catholic, nor Rome's writers", which agrees with the fixed shape (no variance claimed; nothing about renaming Antichrist). No term record is in this set, so the `senses.evidential` check does not apply.

## Findings

None.

## What was searched

- Round 1 review file in full; "Round 1 review fixes" sections of all 13 notes files (8 have none, matching the unchanged records).
- `git diff --name-only 7cca0c00 c577aba2 -- records/witt` (5 of my records changed; `witt.dw.the-poor-man-at-the-door` changed too but is not in my set); full diffs of the 5 changed records.
- Year sets of all 13 records at `538bd05a` and `c577aba2` (identical); diff of `538bd05a..c577aba2` for added or removed years.
- `sources` of all 13 records parsed for entries without exactly `source_id`, `locus`, `license` and for duplicates (none).
- `melanchthon_apology-augsburg-confession_bente-dau1921.txt` lines 148-152, 340-352; article headings.
- `melanchthon_augsburg-confession_anon-pg275.txt` lines 433-447.
- `luther_large-catechism_bente-dau1921.txt` lines 1898-1910, 1940-1958, 2705-2738.
- `luther_works-v4-selected_various1931.txt` lines 12105-12110, 12216-12231, 13430-13464.
- `luther_works-v2-selected_jacobs-spaeth1916.txt` lines 4908-4916.
- Source records `witt.source.melanchthon-apology-of-the-augsburg-confession`, `witt.source.luther-large-catechism`, `witt.source.luther-open-letter-to-the-christian-nobility`.
- All 13 records for "marburg", "martyr", "antichrist", "visitation", "varian", "priest in his own", "brussels", "matron", "katharina", "Rome".

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 18 files it returned 15 pass (9 with non-blocking findings) and 3 revise, with 3 blocking findings: `witt.force.internal-radical-force` (part 3), `witt.term.indulgence` (part 7) and `witt.term.pope-and-antichrist` (part 8). The build thread applied the three blocking corrections and every non-blocking finding that gave a concrete fix (commit 89eb0796). One was declined: part 13 F1, long quoted spans inside `sources` loci, which are never spoken and which the long-quotation test does not scan. Notes that were not findings and touch dates or `divergence_note` fields are carried in OG-113 for the project lead. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
