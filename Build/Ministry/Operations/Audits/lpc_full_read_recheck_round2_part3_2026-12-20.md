# lpc full-read fix pass: recheck round 2, part 3 (gravity, story and figure records)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-lpc`, HEAD `6e31db8d`. Round 1 saw `81991cc6`. Base of the pass `ff184f9a`. Read-only. The only file written is this one.

VERDICT: PASS (0 blocking, 0 non-blocking; 4 round 1 findings fixed, 2 left for the lead by rule; 21 of 21 dates restored; 13 rulings accounted for)

## Table of round 1 items

| Item | Record | Fixed? | Checked against |
|---|---|---|---|
| B1 (`name` "Primary Mode") | lpc.gravity.preaching-and-catechesis | Left for the lead by rule (a `name` field). Not a finding. | Task message; brief step 7 |
| B2 (description paragraph 2) | lpc.gravity.preaching-and-catechesis | Yes, as worded by round 1 | Record's own `not_for[1]`, paragraph 3 and `relations` |
| N1 ("every outside pressure") | lpc.gravity.preaching-and-catechesis | Yes, as worded | records/lpc/force decian and vandal force records exist |
| N2 (four loci pointing to the empty body) | lpc.gravity.preaching-and-catechesis | Yes, in other words (exact work and line span) | npnf103, npnf106, npnf107 division bounds (see below) |
| N3 ("quoting texts to one another") | lpc.gravity.conciliar-authority-theory | Yes, as worded | npnf101 Letter XLIII and LIV headings, per round 1 |
| N4 ("hold the tension in place") | lpc.gravity.confessor-authority-vs-episcopal-peace | Yes, as worded | Same paragraph, Valerian sentence |
| N5 (bridge line, flat "had sacrificed") | lpc.figure.celerinus | Yes, as worded | anf05 lines 30573-30575 |
| N6 (`names[1].name` "Augustinius") | lpc.figure.augustine | Left for the lead by rule (a `names` field). Not a finding. | Brief step 7 |
| Ruling 1 | preaching-and-catechesis `name` | Same as B1, left for lead | |
| Ruling 2 | preaching-and-catechesis loci | Yes (N2) | |
| Ruling 3 (FAIR) | confessor-authority | No change needed | |
| Ruling 4 (FAIR) | penitential-discipline | No change needed; record untouched this round | |
| Rulings 5-10 | policy, divergence_note, years | For the lead | |
| Ruling 11 | three stories, nothing listed | Nothing to fix | |
| Ruling 12 | figure.celerinus `dates.display` | Unspoken, for the lead | |
| Ruling 13 | figure.pontius `dates.display` "first Christian biography" | Unspoken `dates` field, for the lead | |
| Dates 1-14 | lpc.story.election-of-cyprian | Yes, all 14 | `git diff ff184f9a 6e31db8d`; year counts at base and HEAD both 248 x8, 251 x6, 257 x7 |
| Dates 15-19 | lpc.story.the-death-of-cyprian | Yes, all 5 | Same; 258 x9 at base and HEAD |
| Date 20 | lpc.gravity.preaching-and-catechesis `manifestations[2]` | Yes ("plague of c. 249-262"), with the pass's "shared care" words kept | Same |
| Date 21 | lpc.story.the-plague-and-the-enemies `modern_contrast` | Yes ("banished, and executed a few years later") | Same; "banished" stands on anf05 line 28000, "Banishment followed these actions" |

## Findings

None.

## Notes on what was checked

- B2 new words: "Other concerns do not lean on it the way they lean on three others: the pastor's office, the discipline of penance, and keeping communion. It is one channel through which the pastor's office and penance are taught." Keeping communion no longer leans on preaching. "and enforced" was dropped. The paragraph now agrees with `not_for[1]` ("a claim that other concerns lean on it as they lean on the office, penance and communion") and with paragraph 3 ("It supports three concerns: the pastor's office, the discipline of penance, and grace and human incapacity. No link has been shown with four others: keeping communion, ..."). No new ranking or link.
- N2 new loci, each opened at its bounds:
  - npnf103 line 23940: `<div2 title="On the Catechising of the Uninstructed."`; the next work begins at line 26842. "written to the deacon Deogratias" stands on Augustine's own chapter 1: "You have requested me, brother Deogratias ... in Carthage, where you hold the position of a deacon".
  - npnf103 lines 26842 ("A Treatise on Faith and the Creed."), 28132 ("Concerning Faith of Things Not Seen."), 30450 ("On the Creed."; title page "On the Creed: A Sermon to the Catechumens."). Each ends where the next div begins (28131, 28695 before "On the Profit of Believing.", 31037 before "Moral Treatises").
  - npnf106 line 9332: div1 "Sermons on Selected Lessons of the New Testament."; 21762 ends before "Indexes of Subjects".
  - npnf107 line 455: div1 "Lectures or Tractates on the Gospel According to St. John."; 13625 ends before "Ten Homilies on the First Epistle of John."
  No modern editor is voiced. The loci are front matter.
- N3 new words "mostly through what bishops wrote": true of the letters named, all by bishops (Augustine, Cyprian), whatever their addressees.
- N5 new words "who he believed had sacrificed": anf05 lines 30573-30575, "for she has sacrificed and provoked our Lord, as seems manifest to us." Now agrees with the story's "It seemed plain to him".
- lpc.figure.celerinus also lost its body this round. The notes file keeps it verbatim and gives the body rule as the reason. The body is not a spoken field. Not a finding.
- Restored dates against ancient texts: I searched anf05 for consular or month dating of Cyprian's death ("Tuscus", "Bassus", "Paternus", "Kalends of October", "September") and found only editor notes (for example line 27583), no ancient words against 258. No two restored dates contradict each other ("Three years later, in 251" after "In 248" agrees).
- Each changed record read whole after the fixes: lpc.gravity.preaching-and-catechesis, lpc.gravity.conciliar-authority-theory, lpc.gravity.confessor-authority-vs-episcopal-peace, lpc.story.election-of-cyprian, lpc.story.the-death-of-cyprian, lpc.story.the-plague-and-the-enemies, lpc.figure.celerinus. Self-consistent.
- Unchanged this round, confirmed by `git diff --name-only 81991cc6 6e31db8d -- records/lpc`: lpc.gravity.penitential-discipline, lpc.story.celerinus-writes-to-lucian, lpc.story.numidicus, and all records on the unchanged list except lpc.figure.celerinus (changed for N5, as above).

## What was searched

- Round 1 review file read whole. Fixer notes "Round 1 review fixes" read for all eighteen assigned records.
- `git diff 81991cc6 6e31db8d` (word diff) for the seven records touched; `git diff ff184f9a 6e31db8d` for the four records holding dates, with year counts at base and HEAD.
- Passages opened: anf05 lines 28000, 30570-30577, 37424-37436; npnf103 lines 23938-24040 and the bounds named above; npnf106 and npnf107 bounds.
- Searches in anf05: "Tuscus", "Tusco", "Bassus", "Paternus", "Kalends of October", "september", "consul".
- Gate: `python -m engine.m10.cli records lpc` reports PASS. `git status` clean apart from this file.


## Disposition

Written by the build thread after the recheck, 2026-12-20. No finding. Nothing to apply. The records in this part stand at Cleared review.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
