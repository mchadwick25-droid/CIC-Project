# ijc full-read fix pass: review round 2 (targeted recheck), part 12

Reviewer: independent Opus review, round 2 (targeted recheck)

Range rechecked: `2b2fa4e6..1c1f8d56`, branch `claude/records-full-read-ijc`, with the whole pass `09aa8fc1..1c1f8d56` for dates. Round 1 file: `ijc_full_read_review_round1_part12_2026-12-20.md`.

VERDICT: PASS WITH NON-BLOCKING. 0 blocking findings, 1 non-blocking finding, 0 dates to restore.

## Records in this set

The set has eight records. The fix round changed three: `ijc.voice.craft`, `ijc.quote.a-fine-talent-for-making-verses` and `ijc.quote.ammianus-roman-luxury`. It left `ijc.quote.ammianus-sicininus-massacre` as it was, with a note saying why. The four Ambrose quotes (`ambrose-blessing-changes-nature`, `ambrose-cannot-surrender`, `ambrose-dare-not-offer`, `ambrose-emperor-in-church`) were changed in neither round. No other round 1 review file names a record of this set with a fix. Part 14 names the `divergence_note` of the Jerome quote, which is left for the project lead by rule. Part 9 names `ambrose-blessing-changes-nature` with no finding.

## Round 1 items and how they stand

| # | Round 1 item | Record | Fixed? | Checked against |
|---|---|---|---|---|
| F1 | BLOCKING: locus clause and lens sentence rest on XIV.9.7 and XXI.16.18, outside Book 27.3 | ammianus-roman-luxury | Yes | Source record `work` line 19 ("Res Gestae, Book 27.3") and `claim_guards`. New locus clause "XXVII.3.13, line 23185" lies in Book 27.3. New lens sentence checked against Ammianus file lines 23184-23185: "in the Basilica of Sicininus, which is a Christian church." The record now says "is a church of the Christians". Same meaning. Both outside passages are gone from every field. The notes list them under "Possible widening for the project lead". |
| F2 | NON-BLOCKING: "provincial clergy" wider than "some of the priests" | ammianus-roman-luxury | Yes | Lines 23200-23201: "live in imitation of some of the priests in the provinces". `means` now reads "some plainer, abstemious priests in the provinces". |
| F3 | NON-BLOCKING: "names" and "Yet" | a-fine-talent-for-making-verses | Yes | npnf203 lines 41382-41385. No work is named by title; the new "only works he speaks of" holds. "Yet" is gone. |
| F4 | NON-BLOCKING: "pagan" in frozen `speaker_or_author` | both Ammianus quotes | For the lead | `speaker_or_author` is frozen by rule. Not re-raised. |
| F5 | NON-BLOCKING: "Almost all ... office-holders" | voice.craft | Yes | npnf202 lines 870-871 and 884. The note now reads "Most of what we tell was written by bishops, emperors and courts, or by our historians after them." See finding 1 for one leftover strain. |
| R1 | Ruling: `characteristic_concerns[0]` "Never settled in all our years" | voice.craft | FAIR, unchanged | Round 1 ruling stands. |
| R2 | Ruling: `divergence_note` "secretary", "defining" | a-fine-talent-for-making-verses | For the lead | `divergence_note` is frozen by rule. Not re-raised. |
| R3 | Ruling: `retrieve_when[0]` | a-fine-talent-for-making-verses | No change needed | Not spoken; no fault forced a change. |
| R4 | Non-counted note: `retrieve_when[1]` "to an emperor's face" | ambrose-emperor-in-church | Not changed | Not spoken; not a finding by the brief. |
| W1 | World shape: Women ("Leo's collection prints Galla Placidia's own letter") | voice.craft | Yes | npnf212 lines 7200-7213, Letter LVI, "(From Galla Placidia Augusta to Theodosius)". `characteristic_concerns[3]` now reads "we mostly know them secondhand or not at all", not "all of them". No line says the empresses speak only through men. |
| W2 | World shape: Damasus (no shrine, no inscriptions) | a-fine-talent-for-making-verses | Yes | `not_for[0]` now reads "a claim that this notice names any shrine, tomb or inscription". The old line took the tomb inscriptions as given. The notice at lines 41382-41385 names none of the three. |
| D | Dates to restore | all | None listed | `git diff 09aa8fc1 1c1f8d56` on all eight records: no year or span was removed from a field. The one removed "366" was in body text, which round 1 already noted. "c. 312-451", "c. 393", years 392-393 and 378-391, and "366" all stand as they did at `09aa8fc1`. |

## Source scope, license lines and other checks

- `ijc.quote.ammianus-roman-luxury`: one `sources` entry, with `source_id`, `locus` and `license: public-domain`, as before. No second entry for Ammianus. The added locus clause cites XXVII.3.13 inside Book 27.3. Nothing in scope was taken out: the quoted lines 23191-23207 stay first in the locus.
- `ijc.quote.a-fine-talent-for-making-verses`: `sources` unchanged. De Viris CIII is in scope of `ijc.source.jerome-de-viris`.
- `ijc.voice.craft`: `sources: []` unchanged. The new words cite no passage in a spoken field.
- No record of this set cites Confessions, City of God, Leo, Ambrose's epistles, Eusebius, Chalcedon, Chrysostom or Theodoret in a new entry or locus. No new `ijc.source.auxentius-letter-ulfila` entry.
- No new "modern", scholar's name, post-452 year, "window", or archivist phrase in a spoken field of an emic record. "Christians" in the Ammianus lens note sits in an etic record.
- No new ranking, universal, causal link or staged scheme in the changed sentences. "Most" and "mostly" replace the old universals.
- No `telling` field in this set.
- The four untouched Ambrose quotes and the Sicininus quote were scanned for the world shapes (Callinicum, the vigil, the penance, Damasus, "only", "silence"). `ambrose-cannot-surrender` and `ambrose-emperor-in-church` relate to the vigil story but say nothing about the number of tellers. `ambrose-dare-not-offer` relates to the penance story and says only what Ep. LI says. Nothing disagrees with a shape.

## Findings

### 1. NON-BLOCKING (self-consistency, guard outside the diff). ijc.voice.craft, `guard`, against the changed `flavor_notes[office-holder-scope]`

- Guard words (unchanged): "Here, that means we keep to what office-holders wrote."
- Changed note words: "Most of what we tell was written by bishops, emperors and courts, or by our historians after them."
- Passage: `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml`, lines 870-871: "Socrates was trained as a pleader or advocate, and practiced this profession for a time." Line 884: "Valesius argues from internal grounds that Socrates was a layman and a lawyer."
- Why: the fix rightly widened the note to take in the church historians. The guard still says the voice keeps to what office-holders wrote. The two now pull a little apart. The guard is not a spoken sentence, and nothing it says is false about the voice's aim, so this is not blocking. The guard may carry a marker the build thread checks by tool, so the lead may prefer to leave it.
- Fix: "Here, that means we keep to what bishops, emperors, courts and our historians wrote."

## What was searched

- `git diff 2b2fa4e6 1c1f8d56` and `git diff --name-only` on `records/ijc`; the three changed records in this set read whole at `1c1f8d56`.
- `git diff 09aa8fc1 1c1f8d56` on all eight records, and a search of that diff for three-digit years.
- Each record's notes file, section "Round 1 review fixes", and the "Possible widening for the project lead" list.
- `grep -n` for each of the eight ids across all round 1 review files.
- `records/ijc/source/ijc.source.ammianus-marcellinus.md` (`work`, `claim_guards`) and `records/ijc/source/ijc.source.jerome-de-viris.md` (`work`).
- Ammianus file lines 23180-23225 (XXVII.3.12-15 and footnote 1).
- npnf203 lines 41376-41388 (De Viris CIII).
- npnf212 lines 7198-7216 (Leo, Letter LVI).
- npnf202 lines 868-886 (editor's introduction on Socrates).
- The four Ambrose quotes and the Sicininus quote, scanned for the world shapes and for archivist or "modern" wording.

I did not run the quote, readability or records gates, because the brief bars running the CLI.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 16 files it returned 16 pass, 6 of them with one non-blocking finding each (parts 1, 2, 4, 9, 11 and 12), and no blocking finding; every round 1 blocking finding was found fixed. The build thread opened each passage and applied four of the six as the reviewer worded them and one in part (commit c0e2556d): `ijc.dw.baptism-threshold` `tensions[0]` (the children pointing Ambrose out is cut); `ijc.dw.women-authority-cost` `tensions[0]` and its locus words ("women", not "a woman"); `ijc.gravity.episcopal-independence` `description` ("Its sharpest form, an emperor kept from the offering, has a short span."); `ijc.demo.ordinary-day` (the younger Theodosius in the East); and `ijc.core.imperial-juridical` `thinness` ("We wrote mostly"). Not applied: the optional change to `cautions` 1 of the same core record, a field this pass did not otherwise touch; and part 12's finding on the `guard` of `ijc.voice.craft`, because "office-holder" is this world's own term for its central limit and the reviewer left the choice to the project lead. Both are carried in this world's Open Gaps entry for this read. Each changed record's notes file has a section "Round 2 recheck". Notes that were not findings are carried there too. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
