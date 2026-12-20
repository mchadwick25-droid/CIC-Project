# Review: lpc full-read fix pass, round 1, part 4 (term records)

Reviewer: independent Opus review, round 1

Repo: /home/claude/cic-project, branch claude/records-full-read-lpc, HEAD 81991cc6e1acc831fda00c280ae6e1fece18f4af, base ff184f9a2bf3c43d60c46791778be095ee7ca48b.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 5 non-blocking, 6 dates to restore)

Every changed or added sentence in the eight records was checked against the passage the notes give. All quoted spans of three or more words match the vendored text. No confidence mark was raised. Every record moved to `use_note.status: provisional` and its body is empty. Each `use_note.means` is one sentence and each `not_for` list has four lines or fewer. No new record-talk word was added to a spoken field (the hits in `senses.evidential` of catechesis and confessor are words already present at the base, re-wrapped).

| Record | Sentences changed | Result |
|---|---|---|
| lpc.term.bishop-of-bishops | 3 (means, informational x2) + source entry | Supported. One date to restore. |
| lpc.term.catechesis | 3 (informational x2, evidential) + loci | Supported. |
| lpc.term.confessor | 5 (not_for, informational x2, evidential x2) + loci | Supported. Non-blocking consistency finding (divergence_note). |
| lpc.term.grace | 9 (informational x4, evidential x2, translational, meant_here) + loci | Supported or fair. Two non-blocking findings. Three dates to restore. |
| lpc.term.heresy | 9 (plain_meaning, informational x3, translational x2, meant_here x2, quick_meaning, false_friend) + source entry | Supported. One non-blocking over-shrink. Two dates to restore. |
| lpc.term.libellatici-sacrificati | 1 (informational) | Supported. |
| lpc.term.libelli | 4 (not_for, informational, translational, meant_here) | Supported. |
| lpc.term.plenary-council | 5 (informational x3, evidential) + source entry | Supported. Non-blocking consistency finding (divergence_note). |

## Findings

1. NON-BLOCKING. lpc.term.heresy, senses.informational. Over-shrink. The fixer removed "it is not one convert at the door but an entire rival hierarchy holding the same towns" as "unsupported scale" and kept only "In Augustine's own town two congregations stand divided, and he hopes they may become one." The vendored letters the fixer added as a source show more than one town and a rival body of bishops. Letter XXXIV, cic/texts/npnf101_augustine-confessions-letters.xml lines 26274-26277: "that I should rather go to Constantina, because in that town his party was more numerous; or that I should go to Milevis, because there, as they say, they are soon to hold a council". The Correction of the Donatists 7 (source record lpc.source.augustine-correction-of-the-donatists), cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml line 19664: "the conference and disputation which took place between us and their bishops at Carthage". "Entire" and "holding the same towns" were rightly dropped, but the point that the other side had its own bishops in many towns is supported and the record still leans on it ("whether the rival's own bishops are bishops at all"). Minimal fix: after "two congregations stand divided, and he hopes they may become one." add "The other side has its own bishops and councils, in Hippo and in other towns." Add the Correction of the Donatists line to that record's sources if it is not already cited there.

2. NON-BLOCKING. lpc.term.grace, senses.informational. "His book takes grace to be the power our nature has, as God created it with a free will." Augustine reports this as his own reading of a book received as the opponent's, and hedges what the man meant. On the Proceedings of Pelagius 30, cic/texts/npnf105_augustine-anti-pelagian-writings.xml line 9996: "he perhaps meant by the term 'grace' the capability possessed by nature as created by God with a free will, as it is understood in that book which I received as his and to which I replied". The record's own guard reads "a claim that Pelagius himself held the position Augustine reports". The sentence is fair as the community's reading, but it states the reading flatly. Minimal fix: "As we read the book we received as his, it takes grace to be the power our nature has, as God created it with a free will."

3. NON-BLOCKING. lpc.term.grace, confidence.divergence_note (not spoken). Consistency. It still says "No Pelagian first-person answer survives in our own record." The fixer changed the same claim in senses.evidential because it is false: On the Proceedings of Pelagius 16, line 9740: "Pelagius answered: 'I anathematize them as fools, not as heretics, for there is no dogma.'" The record now says two opposite things. Minimal fix: "Pelagius's own words appear only where Augustine quotes them."

4. NON-BLOCKING. lpc.term.confessor, confidence.divergence_note (not spoken). Consistency. It still says the Augustine occurrences number twenty "against roughly 150 in Cyprian's one volume, and none carries this sense -- this term belongs to Cyprian's phase and does not cross into Augustine's." The fixer narrowed the not_for guard because Augustine does use the base sense: City of God XVIII.52, cic/texts/npnf102_augustine-city-of-god-christian-doctrine.xml lines 37383-37385: "the elder Valentinian ... stood forth as a confessor of the Christian faith, and was dismissed from his command in the army". The evidential also now says "well over a hundred", not 150 (my count of the Epistles with notes stripped: 120). Minimal fix: "Augustine uses the word for one who confessed and lived, but none of his uses shows a confessor claiming to grant peace. The claim to rival a bishop belongs to Cyprian's phase."

5. NON-BLOCKING. lpc.term.plenary-council, confidence.divergence_note (not spoken). Consistency. It still says "his institutional interest in the argument runs opposite to Cyprian's in the paired bishop-of-bishops entry". The fixer removed this imputed motive from senses.evidential because Augustine praises Cyprian's words in the same passage (On Baptism II.3, cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml line 11300: "against the holy humility of this address"). Minimal fix: replace that clause with "Augustine uses it against Cyprian's specific ruling, though he quotes Cyprian's formula with praise just before it, which is why this record does not treat the two formulas as restatements of one theory."

Checks that passed, with the lines read:
- bishop-of-bishops. "before each bishop gives his view": anf05 lines 56868-56870, "It remains, that upon this same matter each of us should bring forward what we think". "the council on the baptism of heretics": lines 56857-56858, "about baptizing heretics". Augustine's praise and the plenary rule: npnf104 lines 11292, 11300-11303. Removal of "the two are incompatible" is warranted by the same lines.
- catechesis. "It is handed over to those about to be baptized. They keep it in memory and give it back aloud.": On the Creed 1, npnf103 lines 30467-30478 ("Receive, my children ... let your memory be your record-roll ... give back with your tongue"), and later in the same sermon line 30971 ("ye receive Baptism"); Confessions VIII.2.5, npnf101 lines 12058-12061. Lord's Prayer addressed to "beloved brethren": anf05 line 44645.
- confessor. De Lapsis 2, anf05 lines 43650-43661. Epistle XIV 3 lines 30218-30222 and Epistle XXII lines 30812-30817 (epistle numbers confirmed by the div headings at lines 30162 and 30752). My count of the Epistles (anf05 lines 28308-42096, notes and markup stripped): confessor 120, communion 83, schism 65, lapsed 96, so "more often there than communion, schism, or the lapsed" holds.
- grace. On Nature and Grace 2 (npnf105 lines 6929-6932), 7 (line 6992), 50 (line 7677); Proceedings 16 (line 9740), 29 (line 9963), 30 (lines 9979, 9996); Predestination of the Saints 8 (line 20975). All quotes match.
- heresy. Letter XXXIII 4 (npnf101 lines 26105-26107), Letter XXXIV (lines 26277-26280), On Baptism V.17 (npnf104 line 12997, "confirmed by a plenary Council", "whose root he never left"), V.22 (line 13125, "by a plenary Council many years afterwards"). Removing "it gets harder" is warranted: Augustine says a plenary Council fixed the custom between the two answers.
- libellatici-sacrificati. Epistle LI 13 (anf05 lines 33676-33679), LI 17 (lines 33780-33782).
- libelli. De Lapsis 27 (anf05 lines 44357-44367), Epistle LI 13 (lines 33676-33679). The not_for rewrite is true: grep of anf05 for "libell" finds only line 64312, an editor's notice.
- plenary-council. On Baptism II.2-4 (npnf104 lines 11292-11314), including "would unquestionably have yielded" (II.4).

## Dates to restore

The fixer removed these solely because the interval or year rests on an editor's dating. Under the dates rule they stay as before until the project lead rules.

1. lpc.term.bishop-of-bishops, use_note.means. Old: "The term names the rule, stated at the council of 256, that no bishop stands over another and each answers to Christ." Note: no vendored text contradicts 256 with an ancient witness. The ANF editor's heading gives a.d. 258 (anf05 lines 56835-56839) and the fixer reports the NPNF heading gives 257; both are editors. Note also that senses.evidential still says "The 256 Council preface", so restoring keeps the record consistent.
2. lpc.term.grace, senses.evidential. Old: "but the controversy postdates Cyprian by over a century."
3. lpc.term.grace, senses.translational. Old: "argued against a named opponent over roughly a decade". The fixer also cited the source record's own work list (412 to 429) as showing "a decade" undercounts; that list is editor chronology, not a vendored ancient text. The change from one opponent to "named opponents" is a separate, supported fix (Caelestius, npnf105 line 9979) and should stay. Restore only the span, for example "argued against named opponents over many years" or the old "over roughly a decade", as the lead rules.
4. lpc.term.grace, senses.meant_here. Same old words and same note as item 3.
5. lpc.term.heresy, plain_meaning. Old: "We answer it twice, in two different ways, a century and a half apart."
6. lpc.term.heresy, senses.informational. Old: "The other answer came a century and a half later, from a man arguing against that very ruling."

## Rulings on the fixers' unsettled items

- bishop-of-bishops, `years` 256 to 256 and the source citation: not a spoken sentence; dates policy. For the project lead.
- bishop-of-bishops, senses.evidential "re-quoted across nine independent review rounds": unsupported as content. It is a claim about the project's process, and no text bears on it. It says nothing false about the past, so it does not mislead a participant about history. Minimal fix: delete "and re-quoted across nine independent review rounds".
- bishop-of-bishops, confidence.divergence_note: not spoken; no ruling needed. It is consistent with the changed record.
- catechesis, senses.evidential method sentence ("a manual written to instruct instructors is stronger evidence of centrality than word-frequency would be"): fair as a stated method judgment, not a claim about the past. Whether method sentences belong in a voiced field is a policy question. For the project lead.
- confessor, confidence.divergence_note: see finding 4.
- confessor, senses.evidential "The evidence base is essentially one Registry row read through one lexicon entry": stretch. The same field names De Lapsis in its own previous sentence, and the record cites De Lapsis as a second source. Minimal fix: "The evidence is mainly the Epistles, with De Lapsis beside them."
- grace, vendored Letter to Demetrias with no lpc source record: policy. For the project lead.
- grace, confidence.divergence_note: see finding 3.
- plenary-council, confidence.divergence_note: see finding 5.

## Second read of unchanged records

The unchanged list for this part (/home/claude/work/p2/assign/lpc_R4_unchanged.txt) is empty. No unchanged record was assigned, so none was read.

## For the project lead

- Dates policy: six date or span removals listed above wait on your ruling. Two editors disagree on the council year (ANF heading 258, NPNF heading 257, record 256). No vendored ancient text gives any of them.
- Whether non-spoken `confidence.divergence_note` fields should be brought into line with spoken fixes. Findings 3, 4 and 5 are such cases.
- Whether method or process sentences (catechesis evidential; bishop-of-bishops "nine independent review rounds"; confessor "one Registry row") belong in voiced fields.
- Pelagius's Letter to Demetrias (cic/texts/pelagius_epistula-ad-demetriadem-lat_migne.txt) is vendored but has no lpc source record.

## What was searched

- git diff base..HEAD for each of the eight records; each record read whole in the working tree; each fixer's notes file read.
- cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml: Seventh Council preface (lines 56830-56890); Epistles XIV, XVI, XXII, LI (lines 30162-30222, 30374-30392, 30752-30818, 33674-33790); De Lapsis 2 and 27 (lines 43648-43662, 44354-44370); On the Lord's Prayer 1 (line 44645); grep for "libell" (one hit, line 64312); term counts over the Epistles (lines 28308-42096) with notes stripped.
- cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml: On Baptism II.2-4 (lines 11280-11316); grep for "bishop of bishops" (lines 11292, 11626, 12207, 13405); V.17 (line 12997); V.22 (line 13125); grep for Donatist bishops ("their bishops", "Donatist bishops"), including Correction of the Donatists 7 (line 19664).
- cic/texts/npnf101_augustine-confessions-letters.xml: Confessions VIII.2.4-5 (lines 12050-12062); Letters XXXIII and XXXIV (lines 26002-26012, 26100-26108, 26248-26281); grep for "Proculeianus" and Donatist bishops.
- cic/texts/npnf103_augustine-holy-trinity-doctrinal-moral-treatises.xml: On the Creed heading and section 1 (lines 30450-30480); search of the sermon for baptism (line 30971); On Care for the Dead (line 43540).
- cic/texts/npnf102_augustine-city-of-god-christian-doctrine.xml: City of God XVIII.52 (lines 37382-37386).
- cic/texts/npnf105_augustine-anti-pelagian-writings.xml: lines 6929-6932, 6992, 7677, 9740, 9963, 9979, 9996, 10078, 10082, 20975.
- records/lpc/source: confirmed source records exist for On Baptism, Correction of the Donatists, Confessions, creedal works, Catechising, Enchiridion, and Cyprian's minor treatises.


## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 6e31db8d), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead. Each year or span under "Dates to restore" was put back as it stood before the pass; whether such dates may be voiced is the project lead's open question and is carried in the world's Open Gaps entry OG-181. Each record's notes file in `records_full_read_2026-12-20/lpc/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items under "For the project lead" were left as they are and are carried in OG-181. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
