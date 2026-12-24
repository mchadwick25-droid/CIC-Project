# hal full-read fix pass: review round 1, part 11 (demonstration records)

Reviewer: independent Opus review, round 1

Repo branch `claude/records-full-read-hal`, HEAD `bbdb13a8`, base `3a71d46a`.
Set: changed `hal.demo.believe`, `hal.demo.born-again`, `hal.demo.hell`, `hal.demo.jesus`,
`hal.demo.someone-like-me`, `hal.demo.suffering`, `hal.demo.woman-authority`; unchanged
`hal.demo.marriage-ending`.

VERDICT: REVISE (1 blocking, 2 non-blocking; 0 dates to restore)

| Record | Sentences changed | Result |
|---|---|---|
| hal.demo.believe | 1 spoken (Fabiola's hospital) + 1 new source entry; body cut | Pass |
| hal.demo.born-again | 1 spoken sentence became 3 (Rufinus and the oath) + 2 new source entries; body cut | Pass with non-blocking finding 2 |
| hal.demo.hell | 4 spoken changes (mercy and penance), 2 claims held + 1 new source entry; body cut | Pass |
| hal.demo.jesus | 2 spoken ("in Bethlehem"; "deepest" dropped) + 1 new source entry; body cut | Pass |
| hal.demo.someone-like-me | 2 spoken (guest house; limit reworded) + 1 new source entry; body cut | Pass with non-blocking finding 3 |
| hal.demo.suffering | 2 spoken (our house attacked; tears rebuked) + 2 new source entries + 1 locus; body cut | REVISE: finding 1 |
| hal.demo.woman-authority | 1 spoken (stray "I" made "we"); body cut | Pass |

## Findings

1. BLOCKING. `hal.demo.suffering`, `exchange[1].text`, unchanged sentence in a changed record:
   "We answered all of this with our old answers: judgment on a proud city, reward stored up for
   the afflicted, the dead safe with Christ."
   Why: no registered passage reads Rome's fall as God's judgment on a proud city. Ep. 127 sec.
   12 (`cic/texts/npnf206_jerome-principal-works.xml`, lines 26314-26347) mourns it: "My voice
   sticks in my throat; and, as I dictate, sobs choke my utterance. The City which had taken the
   whole world was itself taken" and "In the night was Moab taken", then Psalm 79 and Virgil. The
   Ezekiel preface Book iii (lines 48009-48024) laments it and tells of the refugees. Neither
   says "judgment" or "proud". The record's own answer ground, `hal.dw.suffering`, was corrected
   in this pass for this very clause (its notes: "no registered passage reads Rome's fall as
   judgment"), and `hal.dw.practices` now carries the guard "a claim that this witness reads
   Rome's fall as God's judgment on the city". So the demo now tells matter 5 against its own
   source and against the pass's other changes. The judgment the community did voice is Ep. 39
   sec. 2, lines 7858-7859: "Truly the judgments of the Lord are a great deep ... How
   unsearchable are His judgments".
   Minimal fix: "We answered all of this with our old answers: the Lord's judgments, too deep to
   search out, reward stored up for the afflicted, the dead safe with Christ." (This matches
   `hal.dw.suffering` text word for word. `hal.source.jerome-ep39` is already a source entry; its
   locus may add "sec. 2, the judgments of the Lord are a great deep, lines 7858-7859".)

2. NON-BLOCKING. `hal.demo.born-again`, `sources`, the two new entries behind "Later Rufinus,
   once his friend, mocked that oath. ... Jerome owned that he still sometimes made mention of
   the old learning."
   The sentences are true, but the loci and notes point at the wrong lines for two words.
   (a) "Jerome owned": the cited lines (`cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`,
   52447-52453) are Jerome restating Rufinus's charge: "He brings against me the charge of perjury
   and sacrilege together, because ... I describe the promise ... and that nevertheless I have
   sometimes made mention of the learning which I then condemned." The owning is in his answer a
   few lines on, 52462-52464: "it was a promise for the future, not the abolition of my memory of
   the past", and 52492-52493: "Are you astonished that I have not forgotten my Latin books".
   (b) "once his friend": the notes rest it on line 52533, which is an NPNF chapter title (the
   editor's). Rufinus's own words, in the registered div vi.xi, lines 50495-50499, carry it: "who
   were my brother and my brother presbyter ... since friendship had been restored between us".
   Minimal fix: change the `hal.source.jerome-apology-rufinus` locus to "Book I sec. 30 (the charge,
   and his answer that the oath was a promise for the future, not the abolition of his memory of
   the past; ... lines 52447-52464)"; add to the `hal.source.rufinus-apology` locus "; the end of
   Book II (friendship restored between us; lines 50495-50499)". No spoken change.

3. NON-BLOCKING. `hal.demo.someone-like-me`, `sources`, unchanged loci (not spoken):
   `hal.figure.blaesilla` "the young woman whose death from fasting the crowd is reacting to" and
   `hal.dw.suffering` "the fasting-death claim this quote's crowd is reacting to". The first tells
   death by fasting as fact; Ep. 39 sec. 6 (lines 8109-8112) gives it as the crowd's whisper: "She
   weeps for her daughter, killed with fasting." The spoken text is right ("voices in the crowd
   said fasting had killed her"). Minimal fix: "the young woman whose death the crowd blamed on
   fasting".

No other finding. Every new `sources` entry in the set cites a division its source record
registers (Ep. 77 v.LXXVII, Ep. 108 v.CVIII, Ep. 39 v.XXXIX, Epp. 135-139, Against the Pelagians
vi.ix, Rufinus's Apology vi.xi, Jerome's Apology vi.xii); each carries `license: public-domain`,
which every other hal entry for those sources carries; no duplicate entry for one source in one
record; no entry lacks `source_id` or `locus`. Line ranges checked by print:
Ep. 77 17534-17551 (opens at "Restored to communion", inside sec. 6, which starts 17531);
Ep. 108 21406-21411 (inside sec. 14, which starts 21370; ends before sec. 15 at 21414);
Rufinus 49121-49130 (sec. 7 opens 49121, Book II starts 48730; "the work we are dealing with" is
the treatise on virginity, Ep. 22, per 49021-49032 and 49080); Against the Pelagians 43839-43851
(sec. 28 opens 43839, Book I) and 44053-44064 (inside sec. 33, opens 44045); Ep. 139 28596-28602;
Ep. 39 7819-7822 and 8125-8128. None begins in the letter or chapter before.

## Checks on the changed sentences

- believe: "She came in sackcloth and was received. Then she founded a hospital, and she carried
  the sick in from the streets with her own hands." Ep. 77 sec. 6, lines 17534-17551: "Restored to
  communion ... She was the first person to found a hospital, into which she might gather
  sufferers out of the streets ... Often did she carry on her own shoulders persons infected with
  jaundice ... She gave food to her patients with her own hand". Supported. Dropping "the rest of
  her life" was warranted (sec. 7 to 10 tell her voyage east and the Portus house).
- born-again: Rufinus, Apology II.7, lines 49121-49130: "tell me whether there is a single page of
  it in which he does not again declare himself a Ciceronian, or in which he does not speak of
  'our Tully' ...". "named Cicero on nearly every page" is a fair, softened telling, voiced as his
  ("He said"). "mocked that oath": fair for "how new and terrible a form of oath" set inside a
  charge of perjury (49076-49079). Dropping "fairly" (a later verdict as ours, OG-37) and "His
  enemies" (plural for one) was warranted.
- hell: "mercy is sometimes blended with God's threats" (43850-43851, "mercy is sometimes blended
  with the threatenings of God"); "a copy of the grace of baptism" (44061-44062, "penitence which
  is a copy of the grace of baptism"); "would not sit in judgment on the Judge's sentence before
  the day of judgment" (43842-43843, where Jerome rebukes the Pelagian who would "sit in judgment
  on the sentence of the Judge before the day of judgment"). Supported. No span of 8 or more words
  is copied (longest shared run is 7, "a copy of the grace of baptism"). Matches `hal.dw.hell`.
- Held in hell: "We did not draw up lists of the lost." and "The one certainty we allowed
  ourselves about any particular soul was hope." Searched npnf206 Against the Pelagians,
  Against Jovinianus, Epp. 39, 108, 127 and both Apologies for "lost", "damn", "hope", "census";
  nothing states the first. The second is contradicted by Ep. 39 sec. 6, line 8101, "Blæsilla, who
  now reigns with Christ" (a certainty, not hope). "would not have understood the question as an
  objection" speaks of a later hearer; no passage can carry it. Removals warranted; nothing rich
  and supported was lost, since the mercy and penance sentences now say the true part.
- jesus: "We built our home in Bethlehem, the town of the cave we held to be his birthplace."
  Ep. 108 sec. 14, lines 21406-21409: "making up her mind to dwell permanently in holy Bethlehem
  ... till she could build the requisite cells and monastic buildings". "within sight of" had no
  passage. Dropping "deepest" (a ranking) was right.
- someone-like-me: "At Bethlehem a guest house stood for passing travelers." Lines 21409-21410: "a
  guest house for passing travellers". "We tell of no test at the door." True of the registered
  texts: Ep. 77 sec. 10, lines 17713-17716, says the Portus house served "the destitute" and
  "those who have something already"; Ep. 108 sec. 14 names no condition. Not a false limit.
- suffering: "Years later our own house at Bethlehem was attacked." Ep. 139, lines 28596-28600:
  "As for our house, so far as fleshly wealth is concerned, it has been completely destroyed by
  the onslaughts of the heretics". "pillaged and partly burned by fellow Christians" rested on the
  Ep. 135 headnote (world shape (a)); removal right. "We did rebuke grief that knew no limit, and
  called it unbelieving tears. But our teacher also wrote that even Jesus wept for Lazarus, and he
  wept as he wrote." Ep. 39 sec. 6, lines 8126-8127: "unbelieving tears; for they know no limits";
  sec. 2, lines 7820-7821: "this entire letter is written in tears. Even Jesus wept for Lazarus".
  Supported; the old "We never called the weeping faithlessness" was a false limit (OG-30).
- woman-authority: "We cannot give you her own letters." True: no letter of Marcella's stands in
  the world's vendored files (npnf206 prints letters to her and Ep. 46, held to be Jerome's own).
  Wording matches matter 11. Rest checked at Ep. 127 sec. 7, lines 26157-26188 ("recourse was had
  to her to settle it"; "not as her own but as from me or some one else"; "I suffer not a woman to
  teach") and sec. 1, lines 25958-25959 ("two years").
- Front matter: no confidence mark changed in any record; demonstration records carry no
  `use_note`; every changed record's body is now empty; no record-talk word in any changed spoken
  sentence (searched the `exchange` blocks for source, record, surviv, reach us, evidence,
  attested, documented, preserved, modern, scholars, "we kept", "come down"). No "modern", scholar's
  name or year after 420 in a spoken field.

## Consistency (matters several records tell, as they touch this set)

- 2 Blaesilla: someone-like-me tells death by fasting as the crowd's charge (spoken), as Ep. 39
  sec. 6 has it. Only its non-spoken loci say otherwise (finding 3).
- 3 The attack: suffering now says "our own house", "the heretics", and the pope's "fires" from
  what the women reported (Ep. 137, lines 28468-28473, "have deplored to me"). This matches shape
  (a). "Our house" is Jerome's word in Ep. 139; "monastery" in that place is the editor's endnote
  (28596-28598). No record in the set says "Pelagians" or "fellow Christians".
- 5 The sack: suffering's "judgment on a proud city" is the one telling in the set that departs
  (finding 1). The passage bears out mourning in the prophets' and psalmist's words, not a verdict
  of judgment. The fixer who removed it from `hal.dw.suffering` and `hal.dw.practices` was right.
  "Marcella ... before she died" agrees with "After a few days" (Ep. 127 sec. 14, line 26376).
- 10 The dream: believe and born-again tell it as Jerome's own, "on his way to Jerusalem" (born-
  again), no year or town; one enemy, Rufinus, attacks the oath. Consistent with Ep. 22 sec. 30.
- 16 Fabiola: believe ("founded a hospital", "carried the sick ... with her own hands"),
  someone-like-me ("A hospital gathered the sick in from the streets") and marriage-ending ("a
  hospital for the poor") agree with Ep. 77 sec. 6.
- Within each record after the change: no sentence now contradicts another.

## Dates to restore

None. No AD year or span was removed or changed in the eight records of this part.

## Rulings on the fixers' unsettled items

- believe, dashes as sentence punctuation in unchanged wording: not a spoken-sentence fault; style
  policy, listed for the project lead.
- born-again, exchange[1] ends with the question "Would you like to hear what happened after the
  turning?": supported as a turn hand-off in a four-turn flow; it asserts nothing. Whether a demo
  turn may end on a question is policy, listed for the project lead.
- born-again, other sources name records, not source records: not a spoken-sentence fault; the
  unchanged sentences check out at Ep. 108 secs. 1, 5, 6, 15 and Ep. 22 sec. 30. Policy, listed.
- hell, dashes: as for believe.
- jesus, double space in "labor  to translate": no content fault; minimal fix is one space. The
  sentence itself is fair.
- suffering, "When Rome fell in our own lifetime" carries no year: supported. Ep. 127 sec. 12,
  lines 26314-26321, Jerome dictates as the news comes. Nothing to list.
- suffering, dashes: as for believe.
- woman-authority, dashes: as for believe.
- marriage-ending, dashes: as for believe.
- someone-like-me: none.

## Second read of unchanged records

Only one record in this part was left unchanged, so it was read whole: `hal.demo.marriage-ending`.
Each sentence was read against Ep. 77 (`cic/texts/npnf206_jerome-principal-works.xml`):
the separation and the husband's faults, which "the whole neighbourhood resounded" with and "the
wife alone refused to disclose" (sec. 3, lines 17396-17424); "they are quite right" (17420-17421)
for "we sided with her"; remarriage a fault and the same law for men and women, unlike "the laws
of Caesar" (17405-17445); sackcloth "in the presence of all Rome" among the penitents after the
second husband's death, having "confessed her penitence" (sec. 4, 17447-17464); "a woman of the
old Fabian family" (sec. 2, 17382-17386, OG-19 wording); restored to communion and the hospital
(sec. 6, 17534-17551); a funeral that "gathered the entire city" (sec. 11, 17731-17756). No
faulty sentence. "unforced, self-accused" is fair for "Fabiola came to herself" (17453). The
record keeps its old body text, which is allowed since it did not change.

## For the project lead

- Dashes used as sentence punctuation stand in unchanged spoken wording in five records here.
- Whether a demonstration turn may end with a question (born-again, first turn).
- Demonstration `sources` that name other records (`hal.dw.*`, `hal.story.*`) rather than
  source records.
- `hal.demo.woman-authority` keeps "The one account we have says" (unchanged). It is not on the
  banned list, but it leans toward an archivist's phrase; the lead may wish to rule on it.

## For the build thread: same fault elsewhere

- `hal.dw.hell` `positions[1]` "no one is judged before the day of judgment" is fair, but
  `positions[2]` keeps "no census of the lost", the same claim the hell demo's fixer held as
  unsupported ("We did not draw up lists of the lost"). Outside this set; flag for its reviewer.

## What was searched

- `git diff 3a71d46a bbdb13a8` for all eight records, and for `hal.dw.suffering`,
  `hal.dw.practices` and `hal.dw.hell` for consistency; the full-read notes for all eight.
- Source records `hal.source.jerome-ep77`, `-ep108`, `-ep39`, `-attack-letters-416`,
  `-jerome-against-pelagians`, `-rufinus-apology`, `-jerome-apology-rufinus` (work, edition,
  div); every hal `sources` entry for those seven sources, for license values.
- npnf206: Ep. 39 secs. 2, 3, 6; Ep. 77 secs. 2-4, 6, 10, 11; Ep. 108 sec. 14; Ep. 127 secs. 1, 7,
  12-14; Ep. 137; Ep. 139; Against the Pelagians Book I secs. 28, 33; Ezekiel preface Books i and
  iii (47990-48024). npnf203: Rufinus's Apology II.6-7 (49020-49135) and 50495-50499; Jerome's
  Apology I.30-31 (52421-52540); a search of both Apologies for "friend".
- All records under `records/hal` for "proud city", "judgment on" and "God's judgment".
- The changed `exchange` blocks for the record-talk words and for "modern" and "scholars".

## Disposition

Written by the build thread after the review, 2026-12-24. Round 1 returned 10 revise and 7 pass with non-blocking findings across the 17 files, with 18 blocking findings and three dates to restore. The fix round was run twice: the first set of editors was cut off partway on 2026-12-20, and a second set on 2026-12-24 checked every edit already in the tree against its passage and completed the rest. Every blocking finding, every non-blocking finding that named a concrete fix and every ruling that found a spoken sentence faulty was applied, applied in other words that are true to the passage, left for the project lead by rule (`name`, `names`, `dates`, `floruit`, `use_note.years`, `divergence_note`, `speaker_or_author`, `retrieval.retrieve_when`, `status`, `relations`, `formation_confidence`, and every "For the project lead" item), or declined with the lines that show why. The declines: part 8 findings 1 and 4 and part 14 findings 1 and 3 (the reviewer's line ranges were one line off, and the ranges in the records are exact), and part 12's item on the scholars named in an etic field of `hal.contested.ep46-authorship`. The three dates were put back as they stood ("for decades" in `hal.term.epistula`, "in 385" in `hal.gravity.marcella-authority`, "We were born after the great council" in `hal.dw.was-jesus-god`). Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/hal/` has a section "Round 1 review fixes".

Matters several records tell. Many findings were one fault in several records: the same matter told two ways. The fix round gave fifteen such matters one shape each, checked at the passage; the list is in this world's Open Gaps entry OG-42. One shape in the first reading notes was wrong and was the build thread's error: Jerome's own account of leaving Rome (Apology III.22) does name the month and the port, and the records now say so. Where reviewers disagreed on whether Jerome reads Rome's fall as God's sentence, the build thread opened Ep. 127 sec. 10 and found that he does; the reading was put back as his.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
