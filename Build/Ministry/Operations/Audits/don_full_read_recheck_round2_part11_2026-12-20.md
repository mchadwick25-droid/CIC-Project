# Recheck of the don full-read fix pass, round 2, part 11 (2026-12-20)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-don`, HEAD `5e6a07e4`. Round 1 saw `3fa0df13`; base `bf700a7e`.
Records: `don.figure.axido-and-fasir`, `don.figure.caecilian`, `don.figure.constantine`,
`don.figure.donatus`, `don.figure.emeritus`, `don.figure.felix-of-aptungi`,
`don.figure.isaac-and-maximianus`, `don.figure.isaac`.

VERDICT: PASS. Blocking 0, non-blocking 0. Round 1 items fixed 3 of 3; dates to restore 0 of 0.

## Round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| R1 finding 1 (blocking) | don.figure.constantine, `bridge_line` | yes | Optatus I.24-25, cic/texts/optatus_against-the-donatists.txt lines 279, 285; III.3 lines 1894, 1896, 1904; "Donatus, Bishop of Carthage" line 1938; 411 acts, pl11 lines 116293-116297 (as cited in round 1) |
| R1 finding 2 (non-blocking) | don.figure.isaac-and-maximianus, `sources[0].locus` | yes | monumenta-vetera-donatistarum_migne-pl8.txt line 1380 and lines 1930-1932 |
| R1 finding 3 (non-blocking) | don.figure.caecilian, `sources[2].locus` | yes | same file, lines 326-327 and 349-350 |
| Rulings that found a sentence faulty | none in round 1 (all rulings were fields left for the lead) | n/a | n/a |
| Dates to restore | none listed | n/a | `git diff bf700a7e 5e6a07e4` for all eight records: no AD year or span removed; "in 313" stands in the constantine `bridge_line` |

Other round 1 review files name none of these eight records (grep of
`don_full_read_review_round1_part*_2026-12-20.md` for each id finds only part 11).

## Check of each change this round

The round changed three records (`git diff --stat 3fa0df13 5e6a07e4`). The other five are
unchanged since round 1.

1. `don.figure.constantine`, `bridge_line`. New words: "When the bishops he named ruled against us,
   our side appealed to him again. Years later Donatus, our bishop at Carthage, asked what the
   emperor had to do with the church."
   - "our side appealed to him again" stands on Optatus I.25, "Yet Donatus thought well to appeal"
     (line 285), and the emperor's answer, "A Bishop has thought fit to appeal to us" (line 287). It is
     the exact shape of matter 19 and gives no count (matter 1).
   - "Donatus, our bishop at Carthage" stands on "Donatus of Carthage" (line 1896) and "Donatus, Bishop
     of Carthage" (line 1938). It matches the in-world name in `don.figure.donatus` ("Donatus, our
     bishop at Carthage"). The appellant at Rome is no longer made the same man.
   - "asked what the emperor had to do with the church" stands on line 1904, "'What has the Emperor to
     do with the Church?'", said to Paul and Macarius under Constans (line 1900). "Years later" is true.
   - No archivist wording, no "modern", no year after 439. The fault is fixed in every spoken field;
     the record's other spoken field (`names[0]`) never carried it.
2. `don.figure.isaac-and-maximianus`, `sources[0].locus` "lines 1380-1932". Line 1380 "Incipit Passio
   SS, Martyrum Isaac et Maximiani"; line 1932 ends "Deo gratias, amen." The inner ranges 1462-1472
   (crown in the cup, "pridie", line 1465) and 1586-1587 ("Laniabatur 1saac, nomen scilicet victimse")
   still hold their words. Range right.
3. `don.figure.caecilian`, `sources[2].locus` "lines 326-350". Line 326 "Res apud Carthaginem gesta
   est Czeciliano"; line 350 "popinam, ne turpius dicam, cunversa ost." Range right. The notes file's
   own wrong "344-347" is corrected in its "Round 1 review fixes" section.

No new `sources` entry, no duplicate entry, no license line on a wrong entry. No telling in this set.
No quote record and no suicide-question record in this set.

## Each changed record read whole

- constantine: `bridge_line`, `names`, `sources` and `divergence_note` agree with each other on the
  petition, the judges, the second appeal and the retort. Consistent.
- isaac-and-maximianus: `bridge_line` gives the crown to Maximianus at a meal before his trial and
  calls no one a bishop; consistent with the locus.
- caecilian: `bridge_line` puts the dispute on "who laid hands on him", which agrees with OG-72 (the
  charge falls on Felix). Consistent.

## Matters several records tell (all eight records, spoken fields)

- Matter 1 (appeals, no count): constantine says "appealed to him again". Agrees.
- Matter 3 (Macrobius's letter): isaac `bridge_line` "Flogged after Maximianus, before the same judge.
  Macrobius says he called out to the traditores" stands on lines 1546-1548 and 1636-1648 ("inter
  fraternos populos ... proclamabat : Traditores ... venite"). isaac-and-maximianus gives the crown to
  Maximianus. Neither calls Macrobius a bishop in a spoken field. Agrees.
- Matter 19 (the appellant after Rome): constantine now says "our side appealed to him again"; donatus
  `bridge_line` speaks only of the retort to "an emperor's commissioners". Agrees.
- Matter 20 (limits): donatus `bridge_line` "We can show not one page of his own" follows the set
  pattern. Agrees.
- axido-and-fasir `bridge_line` narrates no deed (OG-20) and keeps the title as reported ("called Axido
  and Fasir 'Captains of the Saints'", Optatus line 2002). caecilian, emeritus and felix-of-aptungi
  spoken fields touch none of the 20 matters in a way that differs from the set shapes.

## Findings

None.

## For the project lead

These are matters in fields that are not spoken or were left for the lead by rule. None is a finding.
- `don.figure.constantine` `divergence_note`: "Donatus appealed to him again" names the appellant
  without saying which Donatus (matter 19); it also says "no Donatist chronicle ... survives at all"
  (matter 20).
- `don.figure.isaac` `divergence_note`: "a named bishop writing to a named congregation" (matter 3;
  the letter's close says "beatissimi martyris Macrobi", line 1930). Its `dates.display` "flogged
  alongside Maximianus" and "dead of the beating" (the letter has Isaac die in prison, line 1628).
- `don.figure.isaac-and-maximianus` `dates.floruit`: "their bodies thrown into the sea" (Maximianus was
  sunk alive, lines 1742-1743).
- Matter 20 wording in `divergence_note` fields: caecilian ("reach us", "No text of his survives"),
  donatus ("no surviving text", "reaches us"), felix-of-aptungi ("survives", "a modern reader").
- `don.figure.axido-and-fasir` `dates.display`: "a Donatist petition" and "Clarius" (Optatus III.4 is
  his own narrative; the priest is "Clarus", line 2010), as round 1 said.

## What was searched

- `git diff 3fa0df13 5e6a07e4` and `git diff --stat bf700a7e 5e6a07e4` for all eight records; each
  of the eight read whole at `5e6a07e4`.
- The "Round 1 review fixes" sections of the notes files for caecilian, constantine and
  isaac-and-maximianus.
- cic/texts/optatus_against-the-donatists.txt: lines 255, 270-290, 1890-1906, 1938, 2002; grep for
  "Donatus of Carthage" and "Bishop of Carthage".
- cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt: lines 324-352, 1380, 1462-1472, 1586-1587,
  1636-1650, 1926-1936.
- grep of every round 1 review file for each of the eight ids.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the twenty shared matters in the spoken fields of every record, changed or not. Across the 20 files it returned 11 pass (parts 1, 3, 8, 9, 11 and 13 clean; parts 6, 12, 17, 18 and 19 with non-blocking findings) and 9 revise (parts 2, 4, 5, 7, 10, 14, 15, 16 and 20), with 15 blocking and 27 non-blocking findings. Every round 1 finding was found fixed or rightly declined, and no date was missing. Most of the blocking findings stood in sentences the fix round had not touched: a shared matter still told another way (the Maximianists, Marculus's vision, a limit said as a lack), four line ranges, and one false limit. The build thread opened each passage and applied all 42 (commit 4781c580, 33 records). Where its words differ from the reviewer's, the record's notes file gives OLD and NEW under "Round 2 review fixes (applied by the build thread)". The departures: `don.story.bagai-reconciliation` (telling, `tellable_as` and `use_note.means` brought to one shape for the reception of the two bishops); `don.dw.the-emperor-and-the-church` (the limit on Donatus's sentence, raised from outside its part); `don.story.tyconius-condemnation` (two telling sentences made true to the letter's words); `don.contested.bishop-count-411-conference` (`use_note.means`); `don.contested.rebaptism-boundary` (the limit kept in the record's own third person); `don.demo.did-the-empire-change-you` (the list opens "Among those times,"). The line range in the notes file of `don.figure.augustine` was corrected there. Items the reviewers listed for the project lead are in the tracker entry OG-74.

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
