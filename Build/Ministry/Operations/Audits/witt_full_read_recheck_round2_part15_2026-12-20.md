# Witt full-read fix pass: independent recheck, round 2, part 15

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-witt`, HEAD `c577aba2`. Round 1 saw `7cca0c00`. Base of the pass `538bd05a`.

VERDICT: PASS (0 blocking, 0 non-blocking)

Records: witt.story.household-catechism-lesson-typical-practice, witt.story.letter-to-albrecht-and-theses-circulation, witt.story.prayer-for-rain-1532, witt.story.return-and-the-eight-sermons, witt.story.speratus-hymn-under-the-window, witt.story.worms-1521.

## Round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking) | letter-to-albrecht, `text` para 2 | yes | Jacobs v1 lines 1013-1018 ("I do not bring accusation against the outcries of the preachers, which I have not heard, so much as I grieve over the wholly false impressions"). New sentence: "He said he was not so much accusing the preachers, whom he had not heard, as grieving over what the people who heard them now believed." The fault stood only in `text`; `telling` was already right and is unchanged. |
| Finding 2 | letter-to-albrecht, `text` para 1 | yes | Jacobs v1 lines 1001-1011. "every mark of deference" is now "deep deference, as "Most Reverend Father in Christ and Most Illustrious Prince,"". The quoted span matches line 1003 exactly. |
| Finding 3 | letter-to-albrecht, `text` last para | yes, in other words | Currie letter XX, lines 3672-3690: "my esteemed friend in Christ"; "my Latin and German propositions"; "I only intended submitting them to a few learned men for examination"; "now they are being spread abroad and translated everywhere, which I never could have credited". The paraphrase ("to a friend, Christoph Scheurl", "his propositions", "never could have believed it", "only for a few learned men") is true to these lines. "By March of the next year" rests on the translator's heading "March 5, 1518" (line 3672), the same date the record already carried in `absent_detail` and `sources`. No new long quotation. |
| Finding 4 | speratus-hymn, `narrative_tier_justification` | yes | Bacon-Allen lines 105-107 ("is related to have made so deep an impression"), lines 689-692 (stated outright, note 4), line 872 ("Merle d'Aubigne, History of the Reformation, Vol. III."). "No dated text of the time tells it" holds: a search of the Luther-era vendored texts for Speratus and for the window finds no other telling. The same fault in `confidence.divergence_note` was left for the lead by rule; not a finding. |
| Finding 5 | return-and-the-eight-sermons, `sources[1].locus` | yes | Currie lines 7147-7153 (LXXI heading, "Perhaps December 1521"); line 7206 "no matter how many Carlstadts approve of it"; LXXII begins at line 7281, so the quote lies inside LXXI. |
| Finding 6 | worms-1521, `retrieval.prefer_instead[0]` and `divergence_note` | yes for `prefer_instead`; `divergence_note` left by rule | New line: "using "Here I stand" as words from Luther's own Table Talk retelling, which does not contain them, or without saying who reports them". True: a search of the whole Table Talk file for "here I stand", "cannot do otherwise" and "can do no other" finds nothing. It no longer says the words come only through Carlyle, which Kidd No. 42 (lines 5790-5791, 5951-5952, "Hie stehe ich. Ich lean nicht anders. Gott helff mir. Amen.") would contradict. |
| Ruling: letter to Hans source | household-catechism, `sources` | yes | New entry is well formed (`source_id`, `locus`, `license`). Currie lines 14036-14072: heading (line 14038) "June 19, 1530"; "I am very pleased to see you so diligent, and also praying" (14041-14042); "learn your lessons and pray, and tell Lippus and Jost to do so too" (14071-14072). Both quoted spans match exactly. No spoken field changed. |
| Part 14 cross-set item: "students" | prayer-for-rain (`text`, `retrieve_when[1]`, `narrative_tier_justification`); worms-1521 (`text` twice, `telling`, `narrative_tier_justification`) | yes, in every field | Table Talk lines 3152-3192 and the Worms retelling name no students. Aurifaber's preface (lines 129-146) says Lauterbach "noted and wrote out of the holy mouth of Luther" and that Aurifaber "was much with and about him". "Those who sat with him at table" fits. The only "students" in the file (line 2027) is another matter. |
| Dates to restore | (none listed for this set) | n/a | Round 1 listed none. A year count of `git diff 538bd05a c577aba2` on all six files shows every removed year (1532, 1524, 1521) standing again in the rewritten line. The one removed "century" (worms `text`) was round 1's accepted change. The brief's two restored dates belong to records outside this set. |

## Findings

None.

## Notes (not findings)

- Self-consistency after the fixes. Albrecht: `text`, `telling` and `absent_detail` now agree on what Luther said of the preachers and on the Scheurl letter. Speratus: `narrative_tier_justification` now disagrees with the unchanged `divergence_note` ("related" twice), which is left for the lead by rule. Worms: `absent_detail` "We do not give that sentence as his" and `divergence_note` still bear on the lead's Kidd No. 42 decision; both unchanged this round and not spoken.
- The Albrecht fixer's notes say "theses" is only the translator's heading. In fact Currie line 3699 has "From the rapid spread of the theses" in the letter body. This error is in the notes only. The record's word "propositions" is still true to line 3682.
- `sources` on all six parse cleanly. Every entry has exactly `source_id`, `locus` and `license`, and none is duplicated.
- A scan of the spoken fields (`tellable_as`, `text`, `telling`, `heart`) for modern, scholar, record, source, library, student, evidence and attest found none of them. It also found no translator names (Currie, Bacon, Jacobs, Carlyle). The only "editor" hits are in sentences this round did not touch, which round 1 accepted.
- None of the cross-set matters (Marburg, martyrs, women's words, the household priest saying, visitation, Augsburg Confession, Brussels date) appears in this set.

## What was searched

- `git diff 7cca0c00 c577aba2` and `git diff 538bd05a c577aba2` for the six records. I also read the "Round 1 review fixes" section of each notes file.
- I read the Albrecht record whole after the fixes.
- Jacobs v1 lines 995-1020. Currie lines 3655-3700, 7144-7216 and 14030-14074. Table Talk lines 125-150 and 3152-3194. Kidd lines 5785-5795 and 5945-5953. Bacon-Allen lines 103-112, 683-693 and 870-873.
- Table Talk, searched for "here I stand", "cannot do otherwise", "can do no other" and "student". Kidd, the Luther files, Foerster and Seipt, searched for the forms of Speratus. All vendored texts, searched for "beneath his window" and "under the window".
- A YAML parse of each record's front matter, to check the `sources` shape and duplicates and to scan the spoken fields.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 18 files it returned 15 pass (9 with non-blocking findings) and 3 revise, with 3 blocking findings: `witt.force.internal-radical-force` (part 3), `witt.term.indulgence` (part 7) and `witt.term.pope-and-antichrist` (part 8). The build thread applied the three blocking corrections and every non-blocking finding that gave a concrete fix (commit 89eb0796). One was declined: part 13 F1, long quoted spans inside `sources` loci, which are never spoken and which the long-quotation test does not scan. Notes that were not findings and touch dates or `divergence_note` fields are carried in OG-113 for the project lead. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
