# Recheck: lpc full-read fix pass, round 2, part 4 (term records)

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo: /home/claude/cic-project, branch claude/records-full-read-lpc, HEAD 6e31db8d. Round 1 state 81991cc6. Base ff184f9a.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 2 non-blocking)

Records in this part: lpc.term.bishop-of-bishops, lpc.term.catechesis, lpc.term.confessor, lpc.term.grace, lpc.term.heresy, lpc.term.libellatici-sacrificati, lpc.term.libelli, lpc.term.plenary-council. The unchanged list is empty. The fix round touched four of the eight: bishop-of-bishops, confessor, grace, heresy. Catechesis, libelli, libellatici-sacrificati and plenary-council have no diff, and round 1 asked for no spoken change in them. All four changed records still parse as YAML front matter.

## Table of round 1 items

| Id | Record | Item | Fixed? | Checked against |
|---|---|---|---|---|
| F1 | heresy | senses.informational over-shrink | yes (see finding 1) | npnf101 Letter XXXIV lines 26253, 26275-26277, 26288-26289; npnf104 Correction of the Donatists ch. 7, sec. 30, line 19664 |
| F2 | grace | senses.informational, flat statement of Augustine's reading | yes | npnf105 Proceedings of Pelagius 30, line 9996 |
| F3 | grace | confidence.divergence_note | not applied; divergence_note change, left for the lead (brief rule 7) | notes file |
| F4 | confessor | confidence.divergence_note | not applied; divergence_note change, left for the lead (brief rule 7) | notes file |
| F5 | plenary-council | confidence.divergence_note | not applied; divergence_note change, left for the lead (brief rule 7) | notes file |
| R1 | bishop-of-bishops | ruling: "re-quoted across nine independent review rounds" | yes, deleted | diff 81991cc6..6e31db8d |
| R2 | confessor | ruling: "one Registry row read through one lexicon entry" | yes, replaced as worded | anf05 De Lapsis 2, lines 43650-43661; same field |
| D1 | bishop-of-bishops | use_note.means "council of 256" | yes, matches ff184f9a | git show ff184f9a; diff ff184f9a..6e31db8d |
| D2 | grace | senses.evidential "postdates Cyprian by over a century" | yes, matches ff184f9a | same |
| D3 | grace | senses.translational "over roughly a decade" | yes; "named opponents" kept | same; npnf105 line 9979 |
| D4 | grace | senses.meant_here "over roughly a decade" | yes; "named opponents" kept | same |
| D5 | heresy | plain_meaning "a century and a half apart" | yes, matches ff184f9a | same |
| D6 | heresy | senses.informational "a century and a half later" | yes, matches ff184f9a | same |

Rulings that round 1 put to the project lead (bishop-of-bishops `years`; catechesis method sentence; the Letter to Demetrias) are not rechecked here.

Dates: the restored spans agree with each other. "A century and a half" (heresy) and "over a century" (grace) both run from Cyprian to Augustine. The bishop-of-bishops record now says 256 in use_note.means, senses.evidential and the source locus, so it is consistent. No vendored ancient text I read gives a year that contradicts them.

## New or changed sentences checked

- bishop-of-bishops, senses.evidential: "The 256 Council preface is directly quoted and re-verified at source." Only the process clause was cut. Nothing new is claimed.
- confessor, senses.evidential: "The evidence is mainly the Epistles, with De Lapsis beside them." True to the same field, which names the Epistles as "our primary evidence" and quotes De Lapsis 2 (anf05 lines 43650-43661). It repeats the field's opening a little, but nothing is wrong.
- grace, senses.informational: "As we read the book we received as his, it takes grace to be the power our nature has, as God created it with a free will." npnf105 line 9996: "he perhaps meant by the term “grace” the capability possessed by nature as created by God with a free will, as it is understood in that book which I received as his and to which I replied". Fair, and now framed as the community's reading. Consistent with the record's guard and with "We argue this against a real opponent" before it.
- grace, translational and meant_here: "argued against named opponents over roughly a decade". Date restored; "named opponents" supported by Caelestius beside Pelagius (npnf105 line 9979, per round 1).
- heresy, senses.informational: "The other side has its own bishops and councils, in Hippo and in other towns." See finding 1.
- heresy, new source loci: Letter XXXIV lines 26275-26277 checked: "that I should rather go to Constantina, ... because in that town his party was more numerous; or that I should go to Milevis, because there, as they say, they are soon to hold a council". Quoted span "soon to hold a council" matches (line 26277). Letter XXXIV 6 locus: see finding 2. New source entry lpc.source.augustine-correction-of-the-donatists: the source record exists; line 19664 reads "especially after the conference and disputation which took place between us and their bishops at Carthage", inside the div headed "Chapter 7" and paragraph "30.", so "7 (30)" is right.

## Findings

1. NON-BLOCKING. lpc.term.heresy, senses.informational. Words: "The other side has its own bishops and councils, in Hippo and in other towns." The passages show a rival bishop in Hippo, a council at Milevis, and rival bishops at Carthage. They do not show a rival council in Hippo. npnf101 line 26253: "in Hippo itself it is already affirmed that Proculeianus did not issue the order"; lines 26288-26289: "him, who calls himself a bishop of so many years’ standing"; lines 26275-26277: "go to Milevis, because there, as they say, they are soon to hold a council"; npnf104 line 19664: "their bishops at Carthage". The sentence can be read as "councils in Hippo". This is the round 1 reviewer's own wording, applied as given, so the fixer is not at fault. Minimal fix: "The other side has its own bishop in Hippo. It has its own bishops and councils in other towns too."

2. NON-BLOCKING. lpc.term.heresy, sources, lpc.source.augustine-general-correspondence locus. Words: "Letter XXXIV 6 -- Proculeianus 'calls himself a bishop of so many years’ standing', lines 26287-26288". The quote runs over two lines that end at 26289. npnf101 line 26288: "in me, a novice, that should make him, who calls himself a bishop"; line 26289: "of so many years’ standing, unwilling and afraid to enter into". The quoted words match exactly; only the line range is short by one. Minimal fix: change "lines 26287-26288" to "lines 26287-26289". The notes file gives the same range and could take the same fix.

## What was searched

- The brief; the round 1 review file; the two assignment lists (unchanged list empty).
- git diff --name-only and git diff 81991cc6..6e31db8d for the eight records (four changed); git diff ff184f9a..6e31db8d and git show ff184f9a for bishop-of-bishops, grace and heresy, to compare the six dates.
- Notes files, section "Round 1 review fixes", for all eight records in Build/Ministry/Operations/Audits/records_full_read_2026-12-20/lpc/.
- Each changed record's spoken fields read whole (confessor senses; grace plain_meaning through quick_meaning; heresy sources through senses.evidential; bishop-of-bishops means and the 256 mentions). YAML front matter of all four parsed.
- cic/texts/npnf101_augustine-confessions-letters.xml lines 26240-26292, with grep for "Constantina,", "soon to hold a council", "calls himself a bishop", "Hippo", "Proculeianus".
- cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml lines 19660-19666 and the chapter headings above line 19664.
- cic/texts/npnf105_augustine-anti-pelagian-writings.xml line 9996.
- records/lpc/source: confirmed lpc.source.augustine-correction-of-the-donatists exists.


## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix or in closer words (commit e6c9df51); each record's notes file has a section "Round 2 recheck fixes". Parts 2 and 9 held one blocking finding each, so the round 2 fixes across all nine parts went to one round 3 recheck, the last the three-round cap allows: `lpc_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
