# ijc full-read fix pass: recheck, round 2, part 14

Reviewer: independent Opus review, round 2 (targeted recheck)

Date: 2026-12-20. Repo `/home/claude/cic-project`, branch `claude/records-full-read-ijc`, HEAD `1c1f8d56`. Fix round checked: `2b2fa4e6..1c1f8d56`. Dates checked against `09aa8fc1`.

VERDICT: PASS (0 blocking, 0 non-blocking; 4 round 1 items with a fix all fixed; 2 cross-set merges sound; 0 dates to restore, none missing)

## Records in this part

Assignment `ijc_J14.txt`: eight quote records. The fix round touched four: `ijc.quote.he-deferred-it-in-the-hope`, `ijc.quote.he-held-aloof-for-a-short-time`, `ijc.quote.hymns-and-psalms-should-be-sung`, `ijc.quote.jerome-damasus-verses`. The other four (`julius-custom`, `lactantius-dream`, `leo-rome-apostles`, `leo-sinner-be-glad`) show no change between `2b2fa4e6` and `1c1f8d56`.

## Round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| F1 (blocking) | hymns-and-psalms-should-be-sung, `modern_lens_note` | yes | Socrates HE VI.8, npnf202 lines 17764-17781; Augustine Conf. IX.7, npnf101 lines 13770-13775 |
| F2 (non-blocking, over-removal) | hymns-and-psalms-should-be-sung, `modern_lens_note` and `sources` | yes | Ambrose Ep. XX.11, npnf210 lines 41559-41560; Paulinus 13, lines 3612-3618 |
| F3 (non-blocking) | jerome-damasus-verses, `retrieval.retrieve_when` | yes | Jerome De Viris 103, npnf203 lines 41382-41385 |
| F4 (non-blocking, optional) | he-deferred-it-in-the-hope, `sources` | yes (added, Socrates kept) | Nicaea Canon XI, npnf214 lines 4122-4131 |
| F5 | julius-custom, body | not a finding (left for the lead by the build thread) | n/a |
| F6 | lactantius-dream, body | not a finding (left for the lead by the build thread) | n/a |
| F7 | leo-rome-apostles, body | not a finding (left for the lead by the build thread) | n/a |
| Ruling | lactantius-dream, `modern_lens_note` bracket "[Chi]" | ruled FAIR in round 1; no fix asked | line 10620 |
| Cross-set (part 10, line 115) | he-held-aloof-for-a-short-time, duplicate `socrates-he` entry | yes (merged into one locus, quoted lines first) | Socrates I.8, npnf202 lines 2970-2982 |
| Cross-set (part 10, line 115) | hymns-and-psalms-should-be-sung, duplicate `augustine-confessions` entry | yes (merged into one locus, quoted lines first) | Conf. IX.7, npnf101 lines 13741-13778 |
| Cross-set (part 3, line 32) | jerome-damasus-verses, `not_for` guard mentioned only | nothing to apply | n/a |
| Cross-set (part 8, line 121) | julius-custom, body | unvoiced body; record unchanged | n/a |
| Dates | all eight records | none to restore; none missing | `git diff 09aa8fc1 1c1f8d56` on each file |

## How each fix was checked

### F1. hymns-and-psalms-should-be-sung, `modern_lens_note`
New words: "A world asked where its practices came from can, in this case, say when one came to Milan. It began there in 386, after the Eastern manner, and almost all congregations later copied it."
The contrast with apostolic origin is gone. Augustine IX.7 (npnf101 lines 13770-13775): "At this time it was instituted that, after the manner of the Eastern Church, hymns and psalms should be sung ... which custom, retained from then till now, is imitated by many, yea, by almost all of Thy congregations throughout the rest of the world." The new sentences say no more than that. Nothing in Socrates VI.8 (lines 17764-17781, the custom "transmitted by tradition to all the other churches" from Ignatius) stands against "when one came to Milan". The world rule on Eastern singing is kept. "386" is a date left under the dates rule.

### F2. hymns-and-psalms-should-be-sung, "Soldiers surrounded the church."
Ep. XX.11 (npnf210 lines 41559-41560): "Before day when I left the house the basilica was surrounded by soldiers." The section number is right (the paragraph opens "11." at line 41559, inside Epistle XX, div at line 41434). The source record's scope lists "Ep. 20 (to Marcellina, the 386 basilica siege)". License `public-domain`, the value the other ijc entries for this source carry. The sentence follows "The faithful kept guard in their church", so it reads as the same church. Ep. XX alone names only "the basilica", but Paulinus 13 (lines 3612-3618) has the army "sent to guard the doors of the church" while it "did not at all prevent the Catholic people from entering the church". So the joined reading is fair synthesis with nothing against it. Not a finding.

The fixer also changed `use_note.not_for` line 2 from "a claim that the singing described was antiphonal in form" to "a claim that Augustine here says the singing was antiphonal in form". This follows the world rule (Paulinus 13, lines 3622-3623: "At this time antiphons, hymns, and vigils began first to be practiced in the church of Milan"). Augustine IX.7 does not name the form, so the new guard is true.

### F3. jerome-damasus-verses, `retrieve_when`
The tombs trigger is now "participant asks what Damasus of Rome was known for". Jerome 103 (lines 41382-41385) answers that directly. The other trigger, "participant asks how Rome advanced its own standing", stays; the fixer listed it for the project lead. Retrieval lines are not spoken, so it is not a finding.

### F4. he-deferred-it-in-the-hope, new `ijc.source.canons-nicaea` entry
Canon XI (npnf214, div at line 4122, lines 4124-4131): "As many as were communicants, if they heartily repent, shall pass three years among the hearers; for seven years they shall be prostrators; and for two years they shall communicate with the people in prayers, but without oblation." The locus words "twelve years of penance for communicants who fell without compulsion" add up right (3 + 7 + 2) and match "those who have fallen without compulsion" (line 4124). The source record's `work` is "The Creed and Canons of the First Ecumenical Council (esp. ...)", so Canon XI lies in scope. License `public-domain`, as on all 13 ijc entries for this source. No spoken field changed.

### Cross-set merges
- he-held-aloof: one `socrates-he` entry now, locus "lines 2972-2978); Eusebius's letter naming the great council convened at Nicaea (lines 2981-2982)". Line 2981-2982 reads "the transactions of the great council convened at Nicæa". Quoted lines stay first. Nothing dropped.
- hymns: one `augustine-confessions` entry now, quoted lines 13767-13775 first, then 13764-13766 ("The pious people kept guard in the church, prepared to die with their bishop"). Both inside Book IX ch. 7 (div at line 13741; section 16 starts at line 13777). Nothing dropped.

## Source scope (whole set)
Every `sources` entry in the eight records cites an in-scope passage: Eusebius VC IV.61; Socrates I.8 and V.22; Nicaea Canon XI; Confessions IX.7 only (no Book 8, no other book); Ambrose Ep. XX; Jerome De Viris 103; Athanasius Apol. 35 (the Julius letter the record licenses); Lactantius 44; Leo Sermons LXXXII and XXI. No new positive sentence rests on an out-of-scope passage. No limit line in the set was softened or restored against a vendored text. No entry cites `ijc.source.auxentius-letter-ulfila`. No duplicate or malformed entry; each has `source_id`, `locus` and a license value its source carries elsewhere.

## Read whole after the fixes
- he-deferred-it-in-the-hope: consistent. The kept `modern_lens_note` sentence now has two grounds (Socrates V.22, Canon XI).
- he-held-aloof-for-a-short-time: consistent. Only the `sources` block changed.
- hymns-and-psalms-should-be-sung: consistent. `means`, `not_for`, lens note and loci agree. No archivist words, no "window" or "boundary", no apostolic-origin contrast.
- jerome-damasus-verses: consistent. No tombs, inscriptions, secretary or primacy ground in any field.

## Shared matters in this set
- Eastern antiphonal singing (hymns record): no line now says the singing has an origin plainly not apostolic; the antiphonal guard no longer denies Paulinus 13.
- Damasus (jerome record): only Jerome's notice; no inscriptions, program, secretary, shrine or primacy ground.
- Julius (julius-custom, unchanged): `means` says Julius protests from custom; it puts no order of letters the wrong way round.
- Constantine "stopped hunting the church" (entry 52): not said in any record of this set.

## Findings

None.

## What was searched
- Brief `REVIEW_FULL_R2_IJC.md`, world file `WORLD_ijc.md`, assignment `ijc_J14.txt`, round 1 review part 14.
- `git diff --name-only 2b2fa4e6 1c1f8d56 -- records/ijc` (filtered to my eight ids); `git diff 2b2fa4e6 1c1f8d56` on the four changed files; `git diff --stat` on the four unchanged; `git diff 09aa8fc1 1c1f8d56` on all eight for years and spans.
- All eight records read whole; "Round 1 review fixes" sections of the four changed records' notes files.
- `grep -n "<id>"` for each of the eight ids across all round 1 review parts (hits: part 3 line 32, part 8 line 121, part 10 line 115).
- Source records' `work:` lines: canons-nicaea, ambrose-epistles, augustine-confessions, socrates-he, paulinus-vita-ambrosii, lactantius-de-mortibus, leo-sermons, athanasius-apologia-contra-arianos, jerome-de-viris, eusebius-vita-constantini. License values counted across ijc for canons-nicaea and ambrose-epistles.
- Passages opened: Nicaea Canon XI (npnf214 4118-4134); Ambrose Ep. XX (npnf210 41430-41436, 41545-41590); Paulinus 13 (3608-3626); Augustine Conf. IX.7 (npnf101 13741-13778); Socrates I.8 (npnf202 2970-2983), V.22 (16519-16524), VI.8 (17762-17782).
- Greps over the eight records: hunting, window, boundary, our record, surviv, evidence, we hold, we kept, scholar, secretary, inscription, tomb, only through, silence, auxentius, night. Hits only in unvoiced bodies (julius-custom, lactantius-dream) and one `not_for` guard (jerome), all known and not findings. Duplicate `source_id` count per record: 0.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 16 files it returned 16 pass, 6 of them with one non-blocking finding each (parts 1, 2, 4, 9, 11 and 12), and no blocking finding; every round 1 blocking finding was found fixed. The build thread opened each passage and applied four of the six as the reviewer worded them and one in part (commit c0e2556d): `ijc.dw.baptism-threshold` `tensions[0]` (the children pointing Ambrose out is cut); `ijc.dw.women-authority-cost` `tensions[0]` and its locus words ("women", not "a woman"); `ijc.gravity.episcopal-independence` `description` ("Its sharpest form, an emperor kept from the offering, has a short span."); `ijc.demo.ordinary-day` (the younger Theodosius in the East); and `ijc.core.imperial-juridical` `thinness` ("We wrote mostly"). Not applied: the optional change to `cautions` 1 of the same core record, a field this pass did not otherwise touch; and part 12's finding on the `guard` of `ijc.voice.craft`, because "office-holder" is this world's own term for its central limit and the reviewer left the choice to the project lead. Both are carried in this world's Open Gaps entry for this read. Each changed record's notes file has a section "Round 2 recheck". Notes that were not findings are carried there too. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
