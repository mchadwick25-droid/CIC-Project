# hal full-read fix pass: independent review, round 2, part 16

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-hal`, HEAD `78df7a85`. Round 1 state `79918c49`, base `3a71d46a`.

VERDICT: PASS (0 blocking, 0 non-blocking; 0 dates missing)

## Round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking), `modern_lens_note` | hal.quote.paula-escaped-his-envy | Yes, as worded. NEW: "In the Greek, Paula is freed from his bad temper; here she escapes his envy." The false contrast of temper against envy is gone. | Clarke, line 435: "will die first and be freed from his bad temper, so I think. [7] ... his envy will include even his own brother"; Syriac Paradise, line 1233: "departed from this world before her time in order that she might escape from his envy" |
| Finding 2 (non-blocking), `use_note.means` | hal.quote.rome-resounded | Yes, as worded. "leaving Rome in August 385" stands again, word for word as at `3a71d46a`. | npnf203 lines 55428-55431: "the arrangements for my journey from Rome, they were these. In the month of August, when the etesian winds were blowing"; npnf206 lines 8695-8696: "as I go on board" |
| Optional Apology III.22 `sources` entry | hal.quote.rome-resounded | Not added; left for the project lead. Not a finding. | Round 1 made it depend on the lead |
| Ruling, year 403 | hal.quote.oea-tumult | Kept by rule | Diff from base |
| Ruling, Tertullian widening | hal.quote.paula-escaped-his-envy | Not voiced; right | Record read whole |
| Ruling, years 404-420 | hal.quote.paula-escaped-his-envy | Kept by rule | Diff from base |
| Ruling, `retrieve_when[0]` "pilgrims"; years 395-400 | hal.quote.portus-strangers | Left and kept by rule | Diff from base |
| Ruling, 385 and years 382-385 | hal.quote.rome-resounded | Kept by rule | Diff from base |
| Ruling, reasons in the lens note | hal.quote.rufinus-writes-because-rome-is-where-the-news-is | Supported; no change needed | npnf203 lines 45949-45958: "impossible for me to do this in person ... absence of nearly 30 years ... has left me too weak to begin the journey again" |
| Ruling, "around 400" and years 400-401 | hal.quote.rufinus-writes-because-rome-is-where-the-news-is | Kept by rule | Diff from base |
| Dates to restore | none listed | Nothing missing | `git diff 3a71d46a 78df7a85` for all eight records |
| Other reviewers' items | hal.quote.oea-tumult (part 3, line 135) | It says only that the record agrees on "tumult"; true | npnf101 lines 32546-32550 |

The fix round changed two records of the eight, one sentence in each. No `sources` entry, locus or license line changed.

## Findings

None.

## Shared matters in spoken fields

- Matter 1 (leaving Rome). rome-resounded now has the month from Jerome's own account, and the year where it stood. It names no port and does not say he was driven out. It says Damasus "spoke no words but mine" (npnf206 8638-8639), and never "protection" or "secretary". recourse-to-marcella says only "after he left Rome" (26177). Agree.
- Matter 4 (Marcella). recourse-to-marcella names no house, no Aventine and no clergy. `not_for[1]`, "she gave her opinions as from him or others", fits 26182-26183, "not as her own but as from me or some one else". Its locus, 26177-26179, is right. Agree.
- Matter 6 (Paula). paula-hebrew-psalms and paula-escaped-his-envy tell no span of years, debt or teacher. Agree.
- Hebrew (world-file shape g). partially-acquired-hebrew keeps "as a young man" and "partially acquired" (22017-22018). Agree.
- Matter 8 (Oea). oea-tumult says "tumult" and "uproar", never "riot" or "revolt". It says nothing of who gave way. Agree.
- Matter 9 (Rufinus). His record does not touch the friendship, Origen or the resurrection. The lens note gives his reasons as his own word ("He says"). Agree.
- Hostile teller. paula-escaped-his-envy is an etic record. It gives the charge as Palladius reporting Possidonius, and `not_for[2]` marks the hostility. Agree.
- Matters 2, 3, 5, 7 and 10 to 15 are not told in these eight records' spoken fields.

Each of the eight was read whole and agrees with itself.

## For the project lead

- hal.quote.paula-escaped-his-envy, `divergence_note`: "names the fault as temper" is still narrower than the Greek, which also charges envy (Clarke line 435). The pass did not edit those words. "names her escape as from his temper" would be exact.
- hal.quote.rome-resounded: whether to cite Apology III.22 for the month (npnf203 55425-55431).

## What was searched

- `git diff 79918c49 78df7a85` and `git diff 3a71d46a 79918c49` for the records; the "Round 1 review fixes" section of the five changed records' notes; grep of all round 1 review files for the eight ids.
- npnf206 8586-8594, 8630-8642, 8690-8700, 17688-17720, 22010-22026, 26155-26192.
- npnf203 45936-45962, 55424-55432; npnf101 32538-32560.
- Clarke lines 433-437; Syriac Paradise line 1233.
- A script read-back of all eight: front matter loads, each record has one `sources` entry, and each `text` matches the words inside its cited lines (tags, notes, case and punctuation set aside).
- Not run: the project's tests and gates.

## Disposition

Written by the build thread after the recheck, 2026-12-24. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the fifteen shared matters in the spoken fields of every record, changed or not. Across the 17 files it returned 13 pass (six of them with non-blocking findings) and 4 revise (parts 5, 10, 11 and 17), with 6 blocking and 10 non-blocking findings and no date missing. The build thread opened each cited passage and applied all 16, together with part 11's note that `hal.dw.hell` carried the same half sentence as `hal.demo.hell`: 25 wording and locus changes in 17 records. Four used other words than the reviewer's: the recorded telling of `hal.story.marcella-standing` took three added words and nothing else; `hal.story.rome-crisis` says "church document", Jerome's own word, because the horizon gate rejects "record"; `hal.term.propositum` leaves "Latin" out of one field for the readability floor; `hal.term.virginitas` names Rufinus with "took offense". Part 12's note on fuller line ranges for one `hal.limit.martyrdom` locus was left, since the reviewer found the present ranges not wrong. Each changed record's notes file ends with a section "Round 2 review fixes (applied by the build thread)".

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
