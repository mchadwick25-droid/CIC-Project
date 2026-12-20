# Review: ijc full-read fix pass, round 2 (targeted recheck), part 16

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo: `/home/claude/cic-project`, branch `claude/records-full-read-ijc`, HEAD `1c1f8d56`. Round 1 state `2b2fa4e6`, base `09aa8fc1`.
Set (8 quote records): ijc.quote.secular-ruler-ecclesiastical-cause, ijc.quote.sin-is-not-done-away-but-by-tears, ijc.quote.socrates-damasus-election, ijc.quote.sozomen-thessalonica-law, ijc.quote.the-reading-of-all-the-documents, ijc.quote.the-rewards-of-virginity-the-merits-of-widowhood, ijc.quote.the-rudiments-of-the-creed, ijc.quote.vc-conquer-by-this.

VERDICT: PASS (0 blocking, 0 non-blocking; 5 of 5 round 1 findings closed; 3 duplicate-entry items from part 10 closed; 0 dates to restore)

## Round 1 items and how they stand

| Id | Record | Item | Fixed? | Checked against |
|---|---|---|---|---|
| P16-1 (blocking) | the-rudiments-of-the-creed | `sources`: Letter XVI clause out of scope | yes | `records/ijc/source/ijc.source.leo-letters.md` line 17 (`work:`); clause gone from the one remaining entry |
| P16-2 (non-blocking, no fix asked) | the-reading-of-all-the-documents | second `ijc.source.theodoret-he` entry citing the prolegomena, lines 3231-3300 | yes (entry removed) | `ijc.source.theodoret-he` line 17 (`work:` the Historia); base entry, lines 3288-3292, kept unchanged |
| P16-3 | the-reading-of-all-the-documents | `modern_lens_note` "look worst" | yes | npnf203 lines 3271-3280 |
| P16-4 | the-rudiments-of-the-creed | `modern_lens_note` "Leo calls it the rudiments" | yes | npnf212 lines 5141-5142 |
| P16-5 | sin-is-not-done-away-but-by-tears | `modern_lens_note` "bore much" | yes | npnf210 lines 44193-44195 |
| P10 build note | sin-is-not-done-away-but-by-tears | duplicate `ijc.source.ambrose-epistles` entry | yes (folded into one locus) | diff 2b2fa4e6..1c1f8d56 |
| P10 build note | the-reading-of-all-the-documents | duplicate `ijc.source.theodoret-he` entry | yes (removed, see P16-2) | diff 2b2fa4e6..1c1f8d56 |
| P10 build note | the-rudiments-of-the-creed | duplicate `ijc.source.leo-letters` entry | yes (folded into one locus) | diff 2b2fa4e6..1c1f8d56 |
| Ruling | the-reading-of-all-the-documents | `divergence_note` "a notary was writing it down" | left for the lead by rule; not a finding | brief, item 8 |
| Dates | all 8 | none listed by round 1 | n/a | `git diff 09aa8fc1 1c1f8d56`: no year changed; `use_note.years` 390, 451, 396, 449 as at base; the other four records untouched since base |

## Checks on each change

### ijc.quote.sin-is-not-done-away-but-by-tears
- `modern_lens_note`, new words "and that he bore other things for love of him." Passage: `cic/texts/npnf210_ambrose-select-works-letters.xml` lines 44193-44195, "I pass over other things, which I could have avoided, but I bore them for love of you, as I believe." True; the measure ("much") is gone. Pass.
- `sources`: the two `ijc.source.ambrose-epistles` entries are now one. Locus opens with the quoted lines (sec. 11, lines 44159-44166), then "secs. 6 and 12-14 ... lines 44074-44080 and 44168-44196". Checked: sec. 6 begins at line 44075 ("There was that done in the city of the Thessalonians"); sec. 12 at 44168 ("should not mourn that so many have perished", 44170-44171); sec. 13 at 44178 ("though a debtor to your kindness ... I dare not offer the sacrifice if you intend to be present", 44179-44183); sec. 14 ends the cited span with "I bore them for love of you" (44194-44195). Letter 51 is in the source record's `work:` list. One `source_id`, one `locus`, `license: public-domain` as before. Pass.
- Read whole: consistent. The limit "This letter does not say what the wronged person should do while waiting" stays (rule (a)); no entry or sentence cites Chrysostom's Homily XXII.

### ijc.quote.the-reading-of-all-the-documents
- `modern_lens_note`, new words "even the cries that make the church look bad." npnf203 lines 3270-3280 set down "Cast out the fighter against God! Cast out the Jew!" and "Cast out the murderer Dioscorus!"; "bad" claims no rank. Pass.
- `sources`: the second entry (prolegomena lines 3231-3300) is removed under rule (b) and the one-entry rule. The base entry (lines 3288-3292) stands exactly as at base. No spoken sentence was removed. The note's quoted cries ('Cast out the murderer Dioscorus', 'Cast out the Jew') and "Their way here was to read the documents" stood at base on the same scene; they still match lines 3272, 3280 and 3295-3300 verbatim. The fixer listed lines 3231-3300 under "Possible widening for the project lead". Nothing in scope was taken out: the removed span lies in the editor's prolegomena, as does the kept one, and the scope question is with the lead.
- Read whole: consistent.

### ijc.quote.the-rudiments-of-the-creed
- `sources`: one `ijc.source.leo-letters` entry. The "Letter XVI (... lines 4136-4141)" clause is gone. The locus opens with the quoted lines (sec. 1, 5140-5151), then "secs. 1-2 ... lines 5135-5165". Checked npnf212 lines 5135-5165: "have recourse not to the prophets' utterances, not to the Apostles' letters, nor to the injunctions of the Gospel" (5136-5138); sec. II heading at 5155; "the length and breadth of the Holy Scriptures" (5160-5162); "the whole body of the faithful confess" (5163). Letter XVI is listed by the fixer under "Possible widening". Pass.
- `modern_lens_note`, new words "so it comes before the new birth. Leo speaks of the rudiments of the Creed." Line 5141-5142: "who has not even grasped the rudiments of the Creed?" Exact. Pass.
- Read whole: consistent. The two 8-word quoted spans stood at base; no new span of 8 or more words.

### ijc.quote.the-rewards-of-virginity-the-merits-of-widowhood
- Not changed by the fix round (no round 1 finding). One `sources` entry, Letter LXIII sec. 40, which the source record's `work:` names. Years 396 as at base. Pass.

### The four records unchanged since base
secular-ruler-ecclesiastical-cause (Sulpicius II.50), socrates-damasus-election (Socrates IV.29), sozomen-thessalonica-law (Sozomen VII.4), vc-conquer-by-this (Vita Constantini I.28): each has one `sources` entry, inside its source record's `work:`. No date changed. Nothing to recheck.

## Source scope, whole set
Every `sources` entry in the 8 records cites a passage inside its source record's scope, except the one kept base entry of the-reading-of-all-the-documents (npnf203 prolegomena, lines 3288-3292), which stood at base and is with the lead. No entry cites Confessions, `ijc.source.auxentius-letter-ulfila`, Leo Letter XVI, Ambrose Ep. LVII, or Chrysostom outside Homilies V and XXIII. No duplicate or malformed entry. No new positive sentence rests on an out-of-scope passage.

## Shared shapes
Of the matters given one shape, these records touch only the penance of Theodosius (sin-is-not-done-away) and Damasus (socrates-damasus-election, sozomen-thessalonica-law). The penance note claims no single teller and ranks nothing. No spoken field in the set names an inscription, an epigraphic program, a secretary or a shrine for Damasus.

## Findings

None.

## Observations, not findings

- ijc.quote.socrates-damasus-election, body (not spoken), line 57: "the one that built the martyr-verse program". Round 1 part 4 noted it as body text. It does not fit the Damasus shape ("No inscriptions, no 'epigraphic program'"); Jerome's De Viris 103 tells only that he wrote verse. Not spoken and not touched this round, so not a finding. If the build thread cleans bodies, "the one that built the martyr-verse program" can come out.
- ijc.quote.the-reading-of-all-the-documents: with the second entry gone, the cries quoted in `modern_lens_note` (npnf203 lines 3272, 3280) and the reading of the documents (3295-3300) lie outside the cited lines 3288-3292, as they did at base. If the lead rules the prolegomena's acts in scope, the locus can widen to "lines 3266-3300" inside the one existing entry.

## What was searched

- The brief, the world file, the round 1 part 16 review; `grep` of all round 1 review parts for each of the 8 ids (part 10 duplicate-entry note; part 4 body note on socrates-damasus-election).
- `git diff 2b2fa4e6 1c1f8d56` and `git diff 09aa8fc1 1c1f8d56` for all 8 records; each changed record read whole at HEAD; the 8 notes files' "Round 1 review fixes" sections.
- Passages opened: npnf210 lines 44070-44080 and 44159-44200 (Ep. LI secs. 6, 11-14); npnf212 lines 5133-5165 (the Tome, secs. 1-2); npnf203 lines 3266-3300 (acts in the prolegomena).
- Source record `work:` lines: ambrose-epistles, leo-letters, sulpicius-chronica, socrates-he, sozomen-he, eusebius-vita-constantini, theodoret-he.
- `grep -rn "martyr-verse\|epigra" records/ijc`.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 16 files it returned 16 pass, 6 of them with one non-blocking finding each (parts 1, 2, 4, 9, 11 and 12), and no blocking finding; every round 1 blocking finding was found fixed. The build thread opened each passage and applied four of the six as the reviewer worded them and one in part (commit c0e2556d): `ijc.dw.baptism-threshold` `tensions[0]` (the children pointing Ambrose out is cut); `ijc.dw.women-authority-cost` `tensions[0]` and its locus words ("women", not "a woman"); `ijc.gravity.episcopal-independence` `description` ("Its sharpest form, an emperor kept from the offering, has a short span."); `ijc.demo.ordinary-day` (the younger Theodosius in the East); and `ijc.core.imperial-juridical` `thinness` ("We wrote mostly"). Not applied: the optional change to `cautions` 1 of the same core record, a field this pass did not otherwise touch; and part 12's finding on the `guard` of `ijc.voice.craft`, because "office-holder" is this world's own term for its central limit and the reviewer left the choice to the project lead. Both are carried in this world's Open Gaps entry for this read. Each changed record's notes file has a section "Round 2 recheck". Notes that were not findings are carried there too. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
