# hal full-read fix pass: independent review, round 2, part 15

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-hal`, HEAD `78df7a85`. Round 1 state `79918c49`. Base `3a71d46a`. Set: eight quote records. The fix round changed five of them.

VERDICT: PASS (0 blocking, 0 non-blocking)

## Round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1, "complaint" | hal.quote.innocent-ravages, use_note.means | Yes, as worded | npnf206 lines 28468-28474, "have deplored to me the ravages, murders, fires and outrages of all kinds"; lines 28490-28492, "These ladies tell me ... too great apprehension to complain". The word "complaint" is in no other field of the record. |
| Finding 2, locus start | hal.quote.no-one-preferred-to-the-seventy, sources[0].locus | Yes, as worded | npnf102 line 36721 opens "For while there were other"; chapter 43 opens at 36715. The cited words run to 36755, inside registered XVIII.42-44. |
| Finding 3, "source" | hal.quote.i-gather-the-rose-from-the-thorns, modern_lens_note | Yes, in other words | npnf206 lines 6021-6023, "I gather the rose from the thorns, the gold from the earth, the pearl from the shell". "What it is gathered from" fits all three images. The reviewer's "what it grows from" fits only the rose. The new words are better. |
| Ruling, "gives away every point" | hal.quote.no-one-preferred-to-the-seventy, modern_lens_note | Left on purpose | Waits on the project lead (OG-24). Not a finding. |
| Dates to restore | none listed | Not needed | `git diff 3a71d46a 78df7a85` on all eight records: no AD year or span is lost. The only years cut stood in bodies, and none was listed. |
| Part 16, "Origenist-adjacent milieu" | hal.quote.hindered-by-jerome, body | Yes, body cut to its citing sentence | Palladius (Clarke) line 475 holds the quoted text. |

## New or changed sentences in this round

- hal.quote.house-destroyed, `modern_lens_note`: "fellow Christians whose teaching he opposed", and `not_for[0]`: "they were Christians whose teaching Jerome opposed". True to Ep. 139, npnf206 lines 28590-28592, "The heretics have not, it is true, purged the venom from their breasts, but they do not venture to open their impious mouths", and lines 28598-28600, "completely destroyed by the onslaughts of the heretics". The party name is gone from every field. Only the editor's notes gave it for this letter (28558-28559, 28576-28578).
- hal.quote.house-destroyed, body: lines 28596-28602 hold the quoted text. Correct.
- hal.quote.hindered-by-jerome, body: line 475 is right, and it is ch. XLI. The record is etic and its other fields did not change.
- hal.quote.innocent-ravages, `means`: "what Eustochium and the younger Paula told him". Supported by "deplored to me" and "tell me". "Perpetrator unnamed" is supported by "have left untold the name and motive of his human agent" (28473-28474).
- No new `sources` entry was added in this set in this round. The rufinus-apology entry on the rose record dates from the first pass. Its range (npnf203 50566-50570) stands inside Book II.39 and holds "declare marriage to be so disgraceful a state". It is in registered div vi.xi. License lines are sound, and no record has a duplicate entry.

Each changed record was read once whole. All are consistent with themselves.

## Matters several records tell

- 3, the attack: innocent-ravages and house-destroyed both tell it in the set shape. The women "told" Innocent. The attackers are "heretics". No party, leader or letter of the women is voiced. No burned monastery is claimed.
- 6, Paula: hail-bethlehem sets the cry at her arrival (Ep. 108 sec. 10, npnf206 line 21151). No spoken field gives a length of years. Agrees.
- 8, Augustine: no-one-preferred gives the claim that the Seventy erred as the Jews' word (npnf102 lines 36738-36741). It never says Augustine granted it. The one waiting sentence stands as told.
- 12, names: "the younger Paula" is kept apart from the elder. No "Pelagius" is added.
- 14, limits: the new sentences hold no archivist wording.
- 15, commentaries and prefaces: helmeted-preface speaks of one preface only. Agrees.
- Matters 1, 2, 4, 5, 7, 9, 10, 11 and 13 are not told in a spoken field of this set. The rose record cites Rufinus, but its spoken sentence says only that the ranking "drew attack". It does not voice his charge as ours.

## Findings

None.

## For the project lead

- hal.quote.hindered-by-jerome: the bracket question from round 1 can now be settled further. The bracket opens before "[2] Among them was the Roman lady Paula" (line 475). It closes at the end of section [5], "leaving their life in good remembrance.]" (line 477). So the Paula passage lies inside it. Clarke's note 275 (line 1189) calls such passages "translations of Butler's Greek text, which is here a critical reconstruction." The record does not say so.
- The source record hal.source.attack-letters-416 still speaks of the women's "own letter" and "REPORT SENT BY" them. Ep. 137 names no letter. It is not a voiced field.

## What was searched

- `git diff 79918c49 78df7a85` and `git diff 3a71d46a 78df7a85` for all eight records; all eight records whole at HEAD.
- The "Round 1 review fixes" section of each notes file; every round 1 review file for the eight ids.
- npnf206 lines 5958-5970, 6012-6026, 20270-20280, 20718-20745, 21144-21156, 28454-28500, 28549-28605, 46900-46913.
- npnf102 lines 36713-36756. npnf203 lines 50557-50572. npnf101 lines 54140-54170.
- Palladius (Clarke) lines 435, 473-478, 1189-1191.
- Source records attack-letters-416, augustine-city-of-god, palladius-lausiac, rufinus-apology for scope.

## Disposition

Written by the build thread after the recheck, 2026-12-24. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the fifteen shared matters in the spoken fields of every record, changed or not. Across the 17 files it returned 13 pass (six of them with non-blocking findings) and 4 revise (parts 5, 10, 11 and 17), with 6 blocking and 10 non-blocking findings and no date missing. The build thread opened each cited passage and applied all 16, together with part 11's note that `hal.dw.hell` carried the same half sentence as `hal.demo.hell`: 25 wording and locus changes in 17 records. Four used other words than the reviewer's: the recorded telling of `hal.story.marcella-standing` took three added words and nothing else; `hal.story.rome-crisis` says "church document", Jerome's own word, because the horizon gate rejects "record"; `hal.term.propositum` leaves "Latin" out of one field for the readability floor; `hal.term.virginitas` names Rufinus with "took offense". Part 12's note on fuller line ranges for one `hal.limit.martyrdom` locus was left, since the reviewer found the present ranges not wrong. Each changed record's notes file ends with a section "Round 2 review fixes (applied by the build thread)".

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
