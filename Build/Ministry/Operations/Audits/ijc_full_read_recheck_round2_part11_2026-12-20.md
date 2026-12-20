# ijc full-read fix pass: independent recheck, round 2, part 11

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-ijc`, HEAD `1c1f8d56`. Fix round checked: `2b2fa4e6..1c1f8d56`. Dates checked against `09aa8fc1`.
Set: the 8 records in `ijc_J11.txt`. The fix round changed 5 of them (constantine-conversion, damasine-decretals, homoian-content, office-holder-scope, core.imperial-juridical). It left 3 untouched (bishop-of-those-outside, canon-28-meaning, primacy-reception).

VERDICT: PASS WITH NON-BLOCKING. 0 blocking findings, 1 non-blocking finding. All 7 round 1 blocking findings and both non-blocking findings are fixed. 0 dates to restore, 0 dates missing.

## Round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| B1 | ijc.contested.damasine-decretals | yes | `sources[2]` (chalcedon-acts, Percival lines 890-905 and 2218-2232) is gone. `held_against[1]` now reads "The transmission channel (later compilers of canon collections) is itself an interested party." Scope: `records/ijc/source/ijc.source.chalcedon-acts.md` line 17. The passages are listed for the lead in the notes file. |
| B2 | ijc.contested.homoian-content | yes | `held_against[1]` now reads "The one substantial piece of Homoian self-testimony outside the creeds (Auxentius on Ulfila)". Socrates II.37 (npnf202 line 8549, "We believe in one only and true God") and II.41 (line 9537, "We believe in one God the Father Almighty, of whom are all things"); Hilary De Synodis 11 (npnf209 lines 7933-7990). |
| B3 | ijc.contested.office-holder-scope | yes | `concedes` now says "the record's near-silence about their interior lives". Confessions IX.7, npnf101 lines 13766-13772: "The pious people kept guard in the church, prepared to die with their bishop". |
| B4 | ijc.core.imperial-juridical | yes | Confessions locus is now "Confessions IX.7 (the Milan standoff; hymns and psalms sung lest the people pine away; npnf101 lines 13764-13775)". Chapter VII opens at npnf101 line 13741 and Chapter VIII at 13823, so the lines lie inside the licensed Book 9 ch. 7. IX.6, IX.9 and IX.11 are listed for the lead. |
| B5 | ijc.core.imperial-juridical | yes | `cautions` 6 matches the `09aa8fc1` words exactly: "One is what he saw in Ambrose's Milan, told in the Confessions. The others are short passages from the City of God and from his letter on the correction of the Donatists." |
| B6 | ijc.core.imperial-juridical | yes | "They are the authenticity of much Damasine decretal material." is gone from `cautions` 5. Item 5 now names the two conversion accounts and the bishop of those outside, as the fix asked. World file ruling on the Damasine doubt kept. |
| B7 | ijc.core.imperial-juridical | yes | `thin_topics[0].note` now reads "ordinary believers' lived experience is seldom told in what our office-holders wrote, and then through the office-holders' eyes". Confessions IX.7 (above); Ambrose Ep. XX.3-5, npnf210 line 41472 "the people clamoured against it", line 41499 "a certain Castulus ... had been seized by the people". Agrees with office-holder-scope `use_note.means` ("we wrote little of their own lives"). |
| N1 | ijc.contested.constantine-conversion | yes | `held_against[1]` now reads "the decree agreed at Milan in the names of Constantine and Licinius, as Lactantius gives it, still speaks broadly of \"the supreme Divinity\"". anf07 line 10680 (Licinius promulgates at Nicomedia after his victory) and line 10684 ("When we, Constantine and Licinius, emperors, had an interview at Milan"). |
| N2 | ijc.contested.office-holder-scope | yes | `held_against[2]` now ends "a bishop or a bishop's own circle tells it". Paulinus file lines 43, 95 and 2824: "A PAULINO EIUS NOTARIO". |
| Ruling (core `cautions` 5) | ijc.core.imperial-juridical | yes | Same as B6. |
| Dates to restore | none listed | n/a | Round 1 listed none. My own check of years taken out between `09aa8fc1` and `1c1f8d56` finds none in any spoken field. The only years gone (384, 386, 390) stood in the core record's free-text body, which the first pass emptied. Round 1 saw that and did not list it. |

## Other reviewers' items for this set

Only one other round 1 part names a record of mine for a change. Part 4 (line 106) and part 2 (line 125) flagged the core record's Confessions IX.6 locus. B4 covers it and it is fixed. Part 13 (line 29) and part 12 (line 51) name `ijc.contested.bishop-of-those-outside` and `ijc.contested.office-holder-scope` only as yardsticks for other records. They ask for no change here.

## New or changed sentences in the round

- constantine-conversion `held_against[1]`: true to anf07 line 10684 (above). It adds no ranking or link.
- damasine-decretals `held_against[1]`: a shorter sentence; nothing new. `concedes` "heroic meter" (the build thread's spelling change) stands unquoted. The quoted span "a fine talent for making verses" matches npnf203 lines 41380-41381 exactly. Jerome's notice is not used to ground a shrine or a claim of primacy. The primacy point rests on Theodoret V.10, as the shared Damasus shape requires.
- homoian-content `held_against[1]`: two words added. It agrees with the shared Homoian shape: the Auxentius letter is no longer "the one piece of Homoian self-testimony".
- office-holder-scope `concedes` and `held_against[2]`: checked above. `held_against[1]` names three tellers of the Milan standoff (Ambrose, Augustine, Paulinus). That agrees with the shared vigil shape.
- core `sources[4]` locus, `cautions` 5 and 6, `thin_topics[0].note`: checked above. License `public-domain` matches the other ijc entries for `ijc.source.augustine-confessions`. No duplicate entry and no entry missing `source_id` or `locus`.
- core `thinness`: "We hold" became "We tell of" in three sentences. "We also hold the century's contest over authority, told by the people in it" became "We also tell the century's contest over authority in the words of the people in it (Eusebius, Ambrose, Leo)". Eusebius, Ambrose and Leo are all vendored and in scope. No claim added or dropped. See finding 1 for what the sweep missed.

No new `sources` entry rests on a passage outside its source record's scope. No new sentence tells what Confessions Book 8 says. No `ijc.source.auxentius-letter-ulfila` entry was added. The homoian-content entry is the old one, left as it was. The 3 untouched records have no out-of-scope locus. Their Leo loci (Ep. XXVIII, CIV-CVI) fall within `ijc.source.leo-letters` line 17. primacy-reception's Apol. c. Ar. 21-35 falls within the Julius letter. No telling is in this set.

## Findings

### 1. ijc.core.imperial-juridical, `thinness`: archivist wording left in a field the round swept for it. NON-BLOCKING

- Words: "Fourth, tales of shared life or worship. We kept mostly arguments and legal acts, not memoirs."
- The fixer changed "We hold" to "We tell of" in this same field under the lead's ruling of 2026-12-16 (notes file, "World rule on archivist wording"). The world brief names "what we kept" as archivist wording. This sentence still speaks of the voice's own keeping. It stood the same at `09aa8fc1`, so the round did not add it. But it left it in the field it was sweeping.
- Nothing in it is untrue. Confessions IX.7 (npnf101 lines 13770-13772) tells worship only where it met the standoff, and the record's own `thin_topics[3].note` says "we wrote of worship mostly where it met the authority contest".
- Same kind, outside the diff: `cautions` 1, "Nearly every voice we have is a bishop, an emperor, or a court."
- Minimal fix: "We wrote mostly arguments and legal acts, not memoirs." If the lead wants `cautions` 1 changed too: "Nearly every voice in what we wrote is a bishop, an emperor, or a court."

## Checked and left as it is

- core `thinness`, "Justina and Pulcheria act as real political principals. But we know them only through others." The round did not touch this sentence. It is not contradicted. Leo's collection gives Pulcheria's Ep. LXXVII only as the editor's summary (npnf212 lines 7908-7920, "(In which she expresses her assurance that Anatolius is orthodox ...)"). No letter of Justina is vendored. Galla Placidia's own letter (Ep. LVI) stands in the core's own Leo locus. `thin_topics[1].note` says women speak "seldom in their own words", so no line says the empresses speak only through other men's accounts.
- primacy-reception `held_against[0]` ("Julius's letter already argues against parties who did not accept Rome's review") agrees with the Julius shape. It does not reverse the order of letter and answer.
- No `claim` in the seven contested records holds "modern", a modern scholar's name, or a year after 452. The core's spoken fields call our years neither a "window" nor a "boundary". `cautions` 7 tells nothing after Chalcedon's immediate aftermath.
- `dates`, `use_note.years`, `divergence_partners` and the `time_window` were left for the lead, and I do not raise them.

## What was searched

- `git diff 2b2fa4e6 1c1f8d56` and `git diff --name-only` for the 8 records; `git diff 09aa8fc1 1c1f8d56` for years taken out; the core's `cautions` 6 at `09aa8fc1` and at HEAD, compared word for word.
- Each record read whole at HEAD. Each notes file's "Round 1 review fixes" section in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/ijc/`.
- Every round 1 review part, searched for each of the 8 ids.
- Source passages opened at the lines given: anf07 lines 10680-10686; npnf101 lines 13741-13776 and the chapter heads at 13674 and 13823; npnf210 lines 41470-41500; npnf203 lines 41378-41384; npnf202 lines 8549-8551 and 9537-9539; npnf212 Pulcheria and Leo letter heads (lines 5725-7937); the Paulinus file for "NOTARIO".
- Scope lines of `ijc.source.chalcedon-acts`, `ijc.source.leo-letters` and `ijc.source.augustine-confessions`.
- The core's spoken fields searched for "window", "boundary", "modern", "scholar", "survive", "evidence", "we have", "we hold", "we kept" and "only".
- Not done: I did not reread the Hilary De Synodis 11 lines or the full Socrates creeds, because round 1 checked them. I read only the creed openings.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 16 files it returned 16 pass, 6 of them with one non-blocking finding each (parts 1, 2, 4, 9, 11 and 12), and no blocking finding; every round 1 blocking finding was found fixed. The build thread opened each passage and applied four of the six as the reviewer worded them and one in part (commit c0e2556d): `ijc.dw.baptism-threshold` `tensions[0]` (the children pointing Ambrose out is cut); `ijc.dw.women-authority-cost` `tensions[0]` and its locus words ("women", not "a woman"); `ijc.gravity.episcopal-independence` `description` ("Its sharpest form, an emperor kept from the offering, has a short span."); `ijc.demo.ordinary-day` (the younger Theodosius in the East); and `ijc.core.imperial-juridical` `thinness` ("We wrote mostly"). Not applied: the optional change to `cautions` 1 of the same core record, a field this pass did not otherwise touch; and part 12's finding on the `guard` of `ijc.voice.craft`, because "office-holder" is this world's own term for its central limit and the reviewer left the choice to the project lead. Both are carried in this world's Open Gaps entry for this read. Each changed record's notes file has a section "Round 2 recheck". Notes that were not findings are carried there too. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
