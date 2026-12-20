# ijc full-read fix pass: independent review, round 2 (targeted recheck), part 7

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo branch `claude/records-full-read-ijc`, HEAD `1c1f8d56`. Round 1 saw `2b2fa4e6`. Base `09aa8fc1`.

VERDICT: PASS (0 blocking, 0 non-blocking; 4 of 4 round 1 findings fixed; 0 dates to restore, none missing)

## Records in this set

ijc.figure.marcian, ijc.figure.pulcheria, ijc.figure.theodosius, ijc.figure.valens,
ijc.story.altar-of-victory, ijc.story.bees-of-milan, ijc.story.callinicum-synagogue,
ijc.story.dream-before-battle.

The fix round changed four of them (`git diff --name-only 2b2fa4e6 1c1f8d56 -- records/ijc`):
pulcheria, theodosius, altar-of-victory, callinicum-synagogue. The other four were read again by the
fixer against the source-scope rule and the shared shapes and left as they were (each notes file says
so). No other round 1 review (parts 1-16) names a record of this set, except part 9, which names
`ijc.story.callinicum-synagogue` only as already fixed.

## Table of round 1 items

| # | Round 1 item | Record | Fixed? | Checked against |
|---|---|---|---|---|
| 1 | Finding 1, blocking: `absent_detail` positive sentence on Ep. LVII, out of scope | ijc.story.altar-of-victory | yes | npnf210 lines 40926-40933 (Ep. XVIII.1); `ijc.source.ambrose-epistles` `work` line 17 |
| 2 | Finding 2, blocking: "a small town in the East" in `text` and `telling` | ijc.story.callinicum-synagogue | yes | npnf210 lines 43255-43256; Paulinus lines 4159-4160 |
| 3 | Finding 3, blocking: "the two women we tell of" in `bridge_line` | ijc.figure.pulcheria | yes | npnf212 lines 7189-7240 (Ep. LVI) |
| 4 | Finding 4, non-blocking: penance told by "Two church historians" only | ijc.figure.theodosius | yes (other words) | npnf102 lines 11211-11220; Paulinus lines 4361-4371, 4306-4315, 5446-5447 |
| - | Faulty rulings | none | n/a | Round 1 ruled no sentence faulty beyond the four findings |
| - | Dates to restore | none listed | n/a | `git diff 09aa8fc1 1c1f8d56` on all eight records: no year or span lost |

## Checks, item by item

### 1. ijc.story.altar-of-victory, `absent_detail` and `sources`

- Now reads: "Of the emperor's own deliberation we tell little beyond its outcome." The positive
  sentence "His letters were read before the council, and the emperor heeded them." is gone.
- The softened limit stays, as rule (a) asks. In scope, Ep. XVIII.1 gives the outcome:
  npnf210 lines 40929-40930, "did not approve the prayer of the heathen". True.
- The locus clause "Ep. LVII.2-3 (...lines 44272-44302)" is out of the `ijc.source.ambrose-epistles`
  entry. In its place: "Ep. XVIII.1 (the emperor did not approve the prayer of the heathen, lines
  40926-40933)". Lines exist; Ep. XVIII is in the `work` line ("Ep. 17-18"). Put in the one existing
  entry, not a second entry. License line unchanged.
- The fixer listed Ep. LVII.2-3 under "Possible widening for the project lead". Done.
- `telling` not changed in this round. Record read whole: consistent.

### 2. ijc.story.callinicum-synagogue, `text` and `telling`

- Both fields now read "At Callinicum, a town in the East,". This is the brief's shared shape and the
  reviewer's second option. One word dropped from the recorded telling; nothing else in the telling
  changed (diff read). That is the fewest words the blocking finding required.
- The other Callinicum shapes stand in every spoken field: "judged it wrong too" (no ranking); "a
  remedy" (no "usual"); no "burned community with no recourse"; `absent_detail` says "Paulinus, his
  secretary, tells it again later" (Paulinus lines 4272-4274, "These things, however, were written in a
  letter which he sent to his sister").
- The Paulinus locus says "a fortified town of the East". That is a locus, not a spoken line, and it
  matches Paulinus lines 4159-4160.
- `ijc.demo.hypocrisy` (outside this set), line 25, now also says "a town in the East", "judged it
  wrong too" and has no "worse" or "recourse". The two records now agree.

### 3. ijc.figure.pulcheria, `bridge_line`

- Now reads: "She and Justina are among the women we tell of with real power in the church's
  affairs." Matches the brief's women shape. Galla Placidia's own letter stands in Leo's collection
  (npnf212, Ep. LVI from line 7199), within `ijc.source.leo-letters`.
- The old body was cut. It said "nothing approaching her own testimony survives", which the women
  shape no longer allows. No `sources` entry changed. No other field touched.

### 4. ijc.figure.theodosius, `bridge_line` and `sources`

- Now reads: "Later tellers say the emperor did public penance. Augustine tells it, and so does
  Ambrose's secretary Paulinus. So do two church historians."
- Augustine: City of God V.26, npnf102 lines 11214-11217, "being laid hold of by the discipline of the
  church, did penance in such a way that the sight of his imperial loftiness prostrated made the
  people who were interceding for him weep". Public in substance. He writes after Theodosius has gone
  "from this world of time" (line 11220), so "later" is true. In scope (`work`: "Book V.24-26").
- Paulinus: Life sec. 24, lines 4362-4370, "before he should do public penance ... he did not scorn
  public penance"; Latin lines 4306-4315, "publicam ageret paenitentiam ... publicam paenitentiam non
  abhorreret". "secretary": sec. 42, lines 5446-5447, "while he was dictating the 43rd Psalm and I was
  taking it down". The same word stands in the bees and Callinicum records.
- Two church historians: Sozomen VII.25 and Theodoret V.17, already cited in this record.
- Matches the brief's penance shape (Theodoret, Sozomen, Paulinus 24, Augustine City of God V.26).
- New `sources` entries: `ijc.source.augustine-city-of-god` (license public-domain, the value the one
  other ijc entry for that source carries, `ijc.quote.happy-christian-emperors`) and
  `ijc.source.paulinus-vita-ambrosii` (license referenced-only, the value all six other ijc entries
  carry). Neither source was cited before in this record, so no duplicate. Loci name real lines in the
  right sections: English 4358-4370 (page head at 4358, sec. 24 text 4361-4370), Latin 4296-4315
  (sec. 24 Latin at 4306-4315). Both sources are vendored and not on the world's forbidden list.
- The old body was cut. Record read whole: consistent. Ambrose's Ep. LI line ("dared not offer the
  sacrifice") still comes first, and "Later tellers" sets the others after it, which is true.

## Source scope, every record in the set

Every `sources` entry and locus of the eight records was listed and checked against its source
record's `work` line. Ambrose's letters cited: XVII-XVIII, XL-XLI, LI, LXI-LXII (all in the `work`
line); no Ep. LVII or XVI. City of God: V.26 only. No Confessions, Eusebius, Ammianus, Chrysostom or
Theodoret letters cited. No entry cites `ijc.source.auxentius-letter-ulfila`. Nothing in scope was
taken out: the only clause removed was the out-of-scope Ep. LVII clause.

## Shared shapes and other rules

- No spoken field in the set says "window" or "boundary", tells anything after 452, or uses archivist
  wording ("our record", "survives", "evidence", "what we hold"). The "boundary" and "window" hits in
  `ijc.figure.valens` (body) and the Callinicum `retrieve_when` are not spoken.
- No new "modern", scholar's name or late year in an emic spoken field.
- `ijc.story.dream-before-battle` makes no claim that Constantine had hunted the church (entry 52).
- Dates: no year or span in the eight records was lost between `09aa8fc1` and `1c1f8d56`. The only
  years on removed lines (Marcian "451", altar "384", Callinicum "386") were in a cut body or stand
  again on the new line.

## Findings

None.

## What was searched

- The round 1 review for part 7, read whole; `grep` of review parts 1-16 for each record id.
- `git diff 2b2fa4e6 1c1f8d56` and `git diff 09aa8fc1 1c1f8d56` for all eight records; each changed
  record read whole at HEAD; the "Round 1 review fixes" section of all eight notes files.
- `work` lines of `ijc.source.ambrose-epistles`, `ijc.source.augustine-city-of-god`,
  `ijc.source.paulinus-vita-ambrosii`.
- License values of every ijc entry for `ijc.source.augustine-city-of-god` and
  `ijc.source.paulinus-vita-ambrosii`.
- Passages opened: npnf210 lines 40920-40935; npnf102 lines 11200-11222; Paulinus file lines
  4270-4371 and 5440-5450.
- `ijc.demo.hypocrisy` line 25 for Callinicum agreement.
- The four unchanged records for "window", "boundary", "hunt", "persecut", archivist wording,
  "scholar" and "modern".

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 16 files it returned 16 pass, 6 of them with one non-blocking finding each (parts 1, 2, 4, 9, 11 and 12), and no blocking finding; every round 1 blocking finding was found fixed. The build thread opened each passage and applied four of the six as the reviewer worded them and one in part (commit c0e2556d): `ijc.dw.baptism-threshold` `tensions[0]` (the children pointing Ambrose out is cut); `ijc.dw.women-authority-cost` `tensions[0]` and its locus words ("women", not "a woman"); `ijc.gravity.episcopal-independence` `description` ("Its sharpest form, an emperor kept from the offering, has a short span."); `ijc.demo.ordinary-day` (the younger Theodosius in the East); and `ijc.core.imperial-juridical` `thinness` ("We wrote mostly"). Not applied: the optional change to `cautions` 1 of the same core record, a field this pass did not otherwise touch; and part 12's finding on the `guard` of `ijc.voice.craft`, because "office-holder" is this world's own term for its central limit and the reviewer left the choice to the project lead. Both are carried in this world's Open Gaps entry for this read. Each changed record's notes file has a section "Round 2 recheck". Notes that were not findings are carried there too. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
