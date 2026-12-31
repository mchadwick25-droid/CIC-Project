# ijc full read, independent recheck, round 2, part 9 (demonstrations)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-ijc`, HEAD `1c1f8d56`; round 1 saw `2b2fa4e6`; base `09aa8fc1`. Repo read only; this file is the one write.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 1 non-blocking; 9 of 9 round 1 findings fixed; 0 dates to restore)

## Round 1 findings, faulty rulings and dates

| # | Record | Round 1 item | Fixed? | Checked against |
|---|---|---|---|---|
| 1 | ijc.demo.ordinary-day | out-of-scope Confessions IX.9, IX.11 entry | yes (entry removed; softened limit kept) | `ijc.source.augustine-confessions` work line; diff 2b2fa4e6..1c1f8d56 |
| 2 | ijc.demo.reading-confusion | out-of-scope Confessions IX.6 entry | yes (entry removed; softened limits kept) | same |
| 3 | ijc.demo.ordinary-day | "two empresses ... speak only through other men's accounts"; "Our writing comes from" | yes, both parts | npnf212 lines 7200-7210 (Ep. LVI); `ijc.limit.f5-ordinary-day` lines 27-31 |
| 4 | ijc.demo.hypocrisy | "He judged it worse" | yes ("He judged it wrong too") | npnf210 lines 43306-43308 (Ep. XL.16) |
| 5 | ijc.demo.hypocrisy | "on the eastern frontier" | yes, in other words ("a town in the East"), which is the brief's one shape | Paulinus lines 4158-4159; npnf210 line 43256 |
| 6 | ijc.demo.reading-confusion | "We tell of two ways" | yes ("We tell of two ways here") | npnf210 lines 41476-41478 |
| 7 | ijc.demo.who-was-jesus | "We left no devotional memoirs" | yes ("Our councils left ... They left definitions") | npnf101 lines 13128-13134; `ijc.dw.jesus` line 37 |
| 8 | ijc.demo.someone-like-me | closed list of two tellers of the vigil | yes (Paulinus added as third) | Paulinus lines 3611-3623 (Life 13); world file entries 57-59 |
| 9 | ijc.demo.someone-like-me | "We did not set such words down, for you or for anyone." | yes (deleted) | ruling of 2026-12-16 |
| cross | ijc.demo.hypocrisy | part 7: "It left a burned community with no recourse" | yes (deleted) | brief's Callinicum shape; npnf210 Ep. XL, XLI |
| ruling | who-was-jesus | "We left no devotional memoirs" ruled FALSE LIMIT | yes (= finding 7) | as above |
| dates | none listed | | n/a | `git diff 09aa8fc1 1c1f8d56` on all eight records: "325", "Two years later", "years later", "A century" stand both sides; no year added or lost |

## Findings

1. **ijc.demo.ordinary-day, exchange[1].text, NON-BLOCKING (consistency).** New words: "One of them, Galla Placidia, speaks in a letter of her own to the emperor Theodosius." The letter is to the younger Theodosius in the East: `cic/texts/npnf212_leo-great-gregory-great.xml` lines 7200-7210, "Letter LVI. (From Galla Placidia Augusta to Theodosius). To the Lord Theodosius, Conqueror and Emperor, her ever august son". The limit this demo uses directly, `ijc.limit.f5-ordinary-day` lines 30-31, reads "to the emperor Theodosius in the East, the younger one", and the brief's shared shape is "to the younger Theodosius in the East". The demo's line is not false, but a hearer may take it for the elder Theodosius, who is named in other records of this set (hypocrisy). Fix: "One of them, Galla Placidia, speaks in a letter of her own to the emperor Theodosius in the East, the younger one."

No blocking finding.

## Other checks on the round's diff

- Source scope: no record in this set now cites `ijc.source.augustine-confessions`. No in-scope entry was removed. The only remaining source entries with loci point inside scope: Ambrose Ep. XL.13 and XLI (in the work line "Ep. 40-41 (the Callinicum affair)"); Leo Ep. XXVIII (the Tome, named in the work line). Ep. LVI, which grounds the new Galla Placidia sentence through `ijc.limit.f5-ordinary-day`, is "surrounding Chalcedon-era correspondence".
- Confessions Book 8: who-was-jesus uses it only to ground the corrected limit; no sentence tells what Book 8 says, and no entry was added.
- No new `sources` entry anywhere in the set; no duplicate or malformed entry; no `ijc.source.auxentius-letter-ulfila` entry.
- Shared shapes: hypocrisy now matches the Callinicum shape on every point (a town in the East; "wrong too"; no "usual remedy"; no "no recourse"; Paulinus tells it too). Someone-like-me names three tellers of the vigil. Who-was-jesus and never-settled say the Tome "defined". Reading-confusion's "one standoff" now agrees with `ijc.limit.reading-alone` ("a moment"). No spoken sentence in the set tells events after 452, or says "window" or "boundary".
- Record-talk: no archivist word was added in any changed spoken sentence. "modern" appears only in the unspoken body of bread-and-cup.
- Bodies of someone-like-me and who-was-jesus were cut, and the notes keep them verbatim. Not a finding.
- Each changed record read once whole: self-consistent. Who-was-jesus's Leo lines still match npnf212 lines 5487-5491 ("equally perilous") and the Tome quote; never-settled's "things secular stand on a different basis" is npnf212 line 9081; "Peter has spoken thus through Leo" is npnf214 line 20000.
- Unchanged records (bread-and-cup, never-settled, want-to-believe): not edited in either round; no sentence plainly contradicted by a passage opened here.

## What was searched

- `git diff 2b2fa4e6 1c1f8d56` and `git diff 09aa8fc1 1c1f8d56` on all eight records; `git diff --name-only` on `records/ijc` for demonstrations.
- Notes files' "Round 1 review fixes" for all eight records.
- `grep` of all round 1 part files for these eight ids (parts 2, 7 and 11 name hypocrisy, ordinary-day and reading-confusion; all those items are covered above).
- Source records' work lines: `ijc.source.leo-letters`, `ijc.source.ambrose-epistles`, `ijc.source.paulinus*`.
- Current text of `ijc.limit.f5-ordinary-day`, `ijc.limit.reading-alone`, `ijc.dw.jesus`, `ijc.story.vigil-in-basilica` (absent_detail).
- Passages opened: npnf212 lines 7198-7212, 5485-5492, 9081; npnf210 lines 43253-43258, 43300-43310; Paulinus lines 3608-3625, 4155-4162; npnf214 line 20000.
- All eight records searched for "modern", "our record", "what survives", "evidence", "window", "boundary", "devotional memoir".

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 16 files it returned 16 pass, 6 of them with one non-blocking finding each (parts 1, 2, 4, 9, 11 and 12), and no blocking finding; every round 1 blocking finding was found fixed. The build thread opened each passage and applied four of the six as the reviewer worded them and one in part (commit c0e2556d): `ijc.dw.baptism-threshold` `tensions[0]` (the children pointing Ambrose out is cut); `ijc.dw.women-authority-cost` `tensions[0]` and its locus words ("women", not "a woman"); `ijc.gravity.episcopal-independence` `description` ("Its sharpest form, an emperor kept from the offering, has a short span."); `ijc.demo.ordinary-day` (the younger Theodosius in the East); and `ijc.core.imperial-juridical` `thinness` ("We wrote mostly"). Not applied: the optional change to `cautions` 1 of the same core record, a field this pass did not otherwise touch; and part 12's finding on the `guard` of `ijc.voice.craft`, because "office-holder" is this world's own term for its central limit and the reviewer left the choice to the project lead. Both are carried in this world's Open Gaps entry for this read. Each changed record's notes file has a section "Round 2 recheck". Notes that were not findings are carried there too. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
