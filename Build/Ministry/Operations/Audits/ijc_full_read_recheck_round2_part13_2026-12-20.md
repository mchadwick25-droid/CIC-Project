# ijc full-read fix pass: independent review, round 2 (targeted recheck), part 13

Reviewer: independent Opus review, round 2 (targeted recheck)

Date: 2026-12-20. Repo `/home/claude/cic-project`, branch `claude/records-full-read-ijc`. Fix round diff `2b2fa4e6..1c1f8d56`; whole pass `09aa8fc1..1c1f8d56`.

VERDICT: PASS (0 blocking, 0 non-blocking; 2 of 2 round 1 findings fixed; 0 faulty rulings; 0 dates to restore)

## Round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| R1 finding 1 (non-blocking) | ijc.quote.happy-christian-emperors, `modern_lens_note` | yes | cic/texts/npnf102_augustine-city-of-god-christian-doctrine.xml, City of God V.24, lines 11060-11076 |
| R1 finding 2 (non-blocking) | ijc.quote.augustine-vigil-hymns, `modern_lens_note` and `use_note.not_for` line 3 | yes (other words) | cic/texts/npnf101_augustine-confessions-letters.xml, Confessions IX.7, lines 13764-13775 |
| Ruling 1 (supported) | ijc.quote.constantine-bishop-outside, `not_for` | not faulty; nothing to fix | round 1 ruling |
| Ruling 2 (policy) | ijc.quote.compelled-to-come-in, `speaker_or_author` | left for the lead by rule | not a finding |
| Ruling 3 (policy) | ijc.quote.happy-christian-emperors, `speaker_or_author`, `use_note.years` | left for the lead by rule | not a finding |
| Dates to restore | none listed | n/a | `git diff 09aa8fc1 1c1f8d56` on all eight records: no AD year or span removed |

Items raised about these records by other round 1 reviews: none. The only other mention (part 4, line 42) names `ijc.quote.eutropius-right-of-refuge` as a relation of another record and asks nothing of it.

## Checks on the fix round's changes

The fix round touched two records of this set.

1. ijc.quote.happy-christian-emperors, `modern_lens_note`. New words: "He grants that some pagan rulers got these same gifts of long rule and victory. So such gifts are not what makes an emperor happy." Applied as round 1 worded it. The passage, lines 11060-11068: "For neither do we say that certain Christian emperors were therefore happy because they ruled a long time ... These and other gifts or comforts of this sorrowful life even certain worshippers of demons have merited to receive". Both sentences are true to it. No ranking, universal or new link. In scope (V.24). The record reads whole without conflict: `use_note.means` and `not_for` line 2 say the same thing.

2. ijc.quote.augustine-vigil-hymns, `modern_lens_note`. New words: "'Thy' is the old English form of 'your', used here because the passage is a prayer to God. Calling Ambrose God's servant and his mother God's handmaid is how Augustine speaks to God. It is not a court title of this world." The passage, lines 13764-13767: "Thy servant Ambrose ... prepared to die with their bishop, Thy servant. There my mother, Thy handmaid". The bishop is named Ambrose in the same paragraph (line 13764). "his mother" in place of round 1's "Monica" is right: IX.7 says only "my mother". True to the passage.
   - `use_note.not_for` line 3 had the same fault and was fixed too: "a claim that calling Ambrose 'Thy servant' is a court title of this world rather than Augustine's way of speaking to God". Agrees with the lens note.
   - Body cut whole (it held build talk only). `use_note.status` moved to provisional. Not findings.
   - Read whole: `means` ("guarding the church with their bishop in 386, when Eastern-style hymn and psalm singing began") agrees with the text and the new lens note.

No new `sources` entry or locus in either record. No quoted span of 3 or more words added in a spoken field. No archivist wording, no "modern", no scholar's name, no dashes as punctuation in the new words. Neither record is a recorded telling.

## Source scope and license lines (all eight records)

Each record has one `sources` entry, with `source_id`, `locus` and `license: public-domain`, the value every other ijc entry for the same source carries.

- augustine-vigil-hymns: Confessions IX.7 (Book 9 ch. 7, in scope). No Book 8 use.
- happy-christian-emperors: City of God V.24 (in scope).
- canon28-equal-privileges: Chalcedon Canon XXVIII; chalcedon-definition: the Definition. Both in scope; neither cites Percival's preface.
- canon3-new-rome: Constantinople 381 Canon III (in scope of `ijc.source.canons-constantinople-381`).
- compelled-to-come-in: Correction of the Donatists chs. 6-7 (no narrower scope stated).
- constantine-bishop-outside: Life of Constantine IV.24.
- eutropius-right-of-refuge: Homily I on Eutropius (in scope).

No entry was added or removed in the fix round. Nothing in scope was taken out. No entry cites `ijc.source.auxentius-letter-ulfila`.

## Findings

None.

Outside the diff, for information only (not a finding): the body of `ijc.quote.chalcedon-definition` (line 59) says "The window's last". It is a build note in an unchanged body, not a spoken field.

## What was searched

- The round 1 review file for part 13; the brief and the world file.
- `git diff --name-only 2b2fa4e6 1c1f8d56 -- records/ijc` filtered to this set; `git diff 2b2fa4e6 1c1f8d56` on the two changed records; `git diff --stat 09aa8fc1 1c1f8d56` on all eight.
- Notes files `records_full_read_2026-12-20/ijc/ijc.quote.augustine-vigil-hymns.md` and `ijc.quote.happy-christian-emperors.md`, section "Round 1 review fixes".
- grep of every round 1 review file for each of the eight ids.
- npnf101 lines 13763-13776 (Confessions IX.7); npnf102 lines 11058-11078 (City of God V.24).
- `sources` blocks of all eight records; `work:` lines of the Chalcedon, Constantinople 381 and Eutropius source records; license values for each source across records/ijc.
- grep of the eight records for archivist wording, "window", "boundary", "modern", "scholar", "silence" and the one-shape phrases.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 16 files it returned 16 pass, 6 of them with one non-blocking finding each (parts 1, 2, 4, 9, 11 and 12), and no blocking finding; every round 1 blocking finding was found fixed. The build thread opened each passage and applied four of the six as the reviewer worded them and one in part (commit c0e2556d): `ijc.dw.baptism-threshold` `tensions[0]` (the children pointing Ambrose out is cut); `ijc.dw.women-authority-cost` `tensions[0]` and its locus words ("women", not "a woman"); `ijc.gravity.episcopal-independence` `description` ("Its sharpest form, an emperor kept from the offering, has a short span."); `ijc.demo.ordinary-day` (the younger Theodosius in the East); and `ijc.core.imperial-juridical` `thinness` ("We wrote mostly"). Not applied: the optional change to `cautions` 1 of the same core record, a field this pass did not otherwise touch; and part 12's finding on the `guard` of `ijc.voice.craft`, because "office-holder" is this world's own term for its central limit and the reviewer left the choice to the project lead. Both are carried in this world's Open Gaps entry for this read. Each changed record's notes file has a section "Round 2 recheck". Notes that were not findings are carried there too. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
