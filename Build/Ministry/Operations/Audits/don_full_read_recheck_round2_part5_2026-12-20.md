# Recheck of the don full-read fix pass, round 2, part 5 (eight term records)

Reviewer: independent Opus review, round 2 (targeted recheck)

VERDICT: REVISE. 9 round 1 findings checked: 9 fixed. 0 dates to restore. New findings: 1 blocking, 2 non-blocking. The blocking finding is in a sentence this round did not touch. It is raised under the MATTERS SEVERAL RECORDS TELL test (matter 2).

Branch `claude/records-full-read-don`, HEAD `5e6a07e4`. Diffs read with `git diff 3fa0df13 5e6a07e4` for all eight records (all eight were touched this round). Every record was read whole in the working tree after the fixes. Every changed line range was printed and checked.

## Table of round 1 items

| # | Record | Item | Fixed? | Checked against |
|---|---|---|---|---|
| 1 | don.term.pars-donati | `sources` Passio Donati locus range "633-635" | yes | monumenta-vetera-donatistarum_migne-pl8.txt. Line 633 reads "Gaude et exulta pia mater Ecclesia, quz disciplinis"; lines 321-322 "pia / mater Ecclesia". New "320-322 and 631-635" holds both. (Round 1 placed the words at line 631; they stand at 633, so the old range already held them. The new range is still right.) |
| 2 | don.term.ecclesia | `senses.personal` over-removal; Optatus VII.1 | yes | optatus_against-the-donatists.txt line 4843: "she was sufficient for herself also in Africa, although here she is but in few places". New sentence and new locus clause match matter 15's set wording. |
| 3 | don.term.deo-laudes | Answer to Petilian locus order and reading | yes | npnf104 line 17467 opens ch. 85 (186); line 17474 "with your cry of "Praise to God;""; line 17124 ch. 65 (146) "the cry of "Praises be to God,""; endnote lines 17125-17127 on the Benedictine reading. Ranges right. |
| 4 | don.term.liber-regularum | `senses.personal` "the very church we stood against" | yes | npnf102 lines 53014-53045 (De Doctrina III.30.42). "Augustine, our rival's bishop, took up his book" stays inside the source record's scope (Tyconius's influence on Augustine). |
| 5 | don.term.liber-regularum | Monceaux named in `senses.informational` | for the lead | Round 1 put it to the project lead; not re-raised. See new finding 1 for a separate matter 2 fault in the same sentence. |
| 6 | don.term.martyr-martyrdom; don.term.persecutio | "Our writers set" | yes, in both | pl8 lines 886-893 (Passio Marculi). Both now read "The writer of Marculus's passion sets". |
| 7 | don.term.persecutio | `senses.translational` "our martyr accounts" | yes | Sermon: pl8 lines 326-328, 532-539 (Caecilian pressing; "persecutionis etiam Caecilianensis"). Macrobius's letter: pl8 lines 1428-1433 ("Proconsule ... feralis edictis proposito sacrilegae unitatis iterum foedus celebrari ... legem scilicet addens insuper traditorum"). Both tell imperial force at the rival's side. Passio Marculi: lines 886-893. True. |
| 8 | don.term.episcopus | `senses.informational` "his clergy" | yes | npnf104 lines 10826-10838 (On Baptism I.1.2): "those who return, having been ordained before their secession, are certainly not ordained again"; Felicianus received "in company with those very men whom he baptized while he was separated from them". The fix does not make ordaining again our rule. "Later" keeps the order (matter 8). |
| 9 | don.term.confessor | `senses.evidential` Acts read as ours | yes | Source record `don.source.acta-saturnini-abitinian-martyrs` ("whether the surviving text is a Donatist or a Catholic transmission is not settled"). New words carry matter 17's set hedge "though we cannot be sure their teller was one of us". "Which we read" is fair: the Acts set "Ecclesiam martyrum" against "conventicula traditorum" (monumenta-vetera-donatistarum-303-340_migne-pl8.txt line 2284) and attack Mensurius and Caecilian (lines 2157-2158). |
| other | don.term.episcopus | Part 18: "sat facing" and locus "seated" | yes | `plain_meaning` now "faced"; locus now "by one count, 279 Donatist against 286 Catholic bishops present and signed to the mandates (... lines 73346-73364)". Line 73346 "Recensiti deinde episcopi omncs qui"; line 73364 "licis 286, et ex Donalislarum parte 279". Range right. `divergence_note` still says "seated" (frozen; for the lead). |
| other | don.term.episcopus | Part 1: check "bishop of ours" for Macrobius | yes | The one "a bishop of ours" (`senses.personal`) is general, not Macrobius. |
| other | don.term.martyr-martyrdom | Part 4: Advocata unhedged in Monceaux locus | yes | Locus now "the bishop of Advocata (on one reading)", matching `senses.informational`. |
| other | don.term.deo-laudes | Part 2: "Deo gratias" as the rival's word | yes | No "gratias" or "Thanks be" anywhere in the record (grep). |
| dates | all eight | Dates to restore | none listed | No year or span was removed in this round (`git diff 3fa0df13 5e6a07e4`). |

## Findings

### Blocking

1. **don.term.liber-regularum, `senses.informational` (outside the diff; matter 2).** The record says: "Monceaux characterizes Tyconius as a layman writing theology where only the primate normally spoke in the party's name, a polemicist who pursued an argument even against his own side's interest, and the author of a system original enough to impose itself on both rival churches." The attribution is accurate. Monceaux tome 5, lines 8438-8445: "par là, il réussit à fonder un système original d'exégèse, qui mérita ce privilège unique, de s'imposer également aux deux Eglises rivales, et d'inspirer Augustin lui-même." But matter 2 bars "any praise or ranking of him or his argument in our voice", and this is praise spoken in an emic field. It also tells a following among us. That goes against the world decision "no following is attested" (OG-31) and against the record's own words: `plain_meaning` "no one is known to have followed him" and `senses.evidential` "We cannot show that others among us read by his rules." Monceaux's name itself stays with the project lead (round 1 finding 5). Minimal fix: end the sentence after "in the party's name." Cut ", a polemicist who pursued an argument even against his own side's interest, and the author of a system original enough to impose itself on both rival churches".

### Non-blocking

2. **don.term.martyr-martyrdom, `senses.informational` (outside the diff; matter 11).** The record says: "These deaths were told in texts read aloud again on the yearly feast." "These deaths" takes in the Carthage dead, so the sentence makes the sermon itself a text read each year. Ch. I says martyr acts are read on the yearly feast: "in honorem martyrum et aedificationem credentium anniversaria solemnitate leguntur" (monumenta-vetera-donatistarum_migne-pl8.txt, lines 246-249). Ch. IX says the day is kept each year: "anniversalis dies religiosa devotione non immerito celebratur" (lines 541-542). Neither says this sermon was read again each year. Round 1 judged the line fair, and ch. I does say the acts were read. The set shape is plainer. Minimal fix: "Our martyrs' acts were read aloud on their yearly day."

3. **don.term.liber-regularum, `senses.personal` (outside the diff; matter 2).** The record says: "A people shows what it is by how it treats a thinker it produced and did not accept." "Did not accept" states a rejection as fact. Matter 2 lets the condemnation be only "reported", and the next sentence says so ("a reported condemnation"). Minimal fix: "A people shows what it is by how it treats a thinker of its own."

## Matters several records tell (my set)

- 1, 3, 4, 6, 7, 13, 14, 16, 18, 19: not told in any spoken field of the eight.
- 2 (Tyconius): `don.term.liber-regularum`. "Reported" condemnation, "no one is known to have followed him", no "silenced" or "did not recant". Faults in findings 1 and 3.
- 5 (411 count): `don.term.episcopus`. "By one count, 279 of our bishops faced 286 of theirs"; no "seated" in a spoken field. Agrees.
- 8 (Maximianists): `don.term.episcopus`. Bagai condemned; "Later" some ordainers were taken back; not ordained again is told as fact, not as our rule. Agrees. "Cebarsussi", "Bagai", "393", "394" stood before the pass (left by decision).
- 9 (catholica pun): `don.term.ecclesia`. Told as the preacher's own; locus "chs. III and XI", no Mabillon. Agrees.
- 10 (Deo laudes): `don.term.deo-laudes`. No contrast with "Deo gratias" told. Agrees.
- 11 (Carthage sermon): `don.term.martyr-martyrdom`. Advocata "on one reading"; no kneeling; author unnamed ("We cannot be sure ... by whom"). Yearly reading: finding 2.
- 12 (persecutions): `don.term.martyr-martyrdom`, `don.term.persecutio`. No count of two in a spoken field; 347-348 is not "the second"; the Caecilian persecution is told. Agrees. `quick_meaning` "Two kinds" counts kinds, not persecutions.
- 15 (Optatus VII.1): `don.term.ecclesia`. Set wording used exactly.
- 17 (Acts of Saturninus): `don.term.confessor` hedged with the set words. `don.term.persecutio` cites the Acts in a locus only, and that locus says the transmission is unsettled.
- 20 (limits): no archivist wording in any new or changed spoken sentence.

## License lines and sources

No new `sources` entry this round. Only loci changed (deo-laudes, ecclesia, episcopus, martyr-martyrdom, pars-donati). No duplicate entry, no entry missing `source_id` or `locus`, and no license line moved. Every new locus clause rests on a vendored text with a source record in this world, inside its scope. No modern scholar named in a new spoken sentence; no year after 439.

## Recorded tellings

None of the eight records carries a `telling`.

## For the project lead

- `don.term.episcopus` `divergence_note`: "The 411 Conference seated 279 Donatist bishops" (matter 5; frozen field).
- `don.term.episcopus` `sources` locus: "the Cebarsussi (393) and Bagai (394) council sentences, quoted directly". Matter 8 says no text in scope quotes a Cebarsussi sentence. On Baptism I.5.7 gives one word of a council's language ("sacrilegiously ... baptized", npnf104 lines 10906-10910), and the endnote names it Bagai (line 10909). Locus label; frozen by rule.
- `don.term.persecutio` `retrieval.retrieve_when`: "the difference between the two persecutions" (matter 12; frozen field).
- `don.term.liber-regularum` `divergence_note`: "his own party condemned him c. 380" (matter 2; frozen field).
- `don.term.liber-regularum` `senses.informational`: Monceaux named in an emic spoken field (round 1 finding 5; still open).

## What was searched

- `git diff 3fa0df13 5e6a07e4` for all eight records; `git diff --name-only` for the round; `git diff bf700a7e` not needed (no dates listed).
- Every other round 1 review grepped for the eight ids (parts 1, 2, 4, 10, 18 name them).
- Line ranges printed: optatus_against-the-donatists.txt 4838-4846; npnf104 10826-10842, 10900-10912, 17120-17127, 17456-17475; pl11-zeno-optatus-collatio-carthaginiensis_migne.txt 73344-73366; monumenta-vetera-donatistarum_migne-pl8.txt 240-262, 318-323, 536-550, 628-636, 1416-1433; Monceaux tome 5 8420-8448.
- In the eight records: "gratias", "Thanks be", "seated", "sat", "silver", "only through", "night before", "bishop Macrobius", "modern", "survive", "our record", "come down", "evidence", "three times", "did not recant", "silenced", "two persecutions", "second persecution", "read aloud", "every year", "scholar".
- In monumenta-vetera-donatistarum-303-340_migne-pl8.txt: "Mensuri", "Caecilian", "traditor" (for the Acts' stance). In Monceaux tome 5: "deux Eglises", "s'imposer", "laïque".
- In npnf104: "Bagai", "sentence of the council".
- Source record `don.source.acta-saturnini-abitinian-martyrs`.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the twenty shared matters in the spoken fields of every record, changed or not. Across the 20 files it returned 11 pass (parts 1, 3, 8, 9, 11 and 13 clean; parts 6, 12, 17, 18 and 19 with non-blocking findings) and 9 revise (parts 2, 4, 5, 7, 10, 14, 15, 16 and 20), with 15 blocking and 27 non-blocking findings. Every round 1 finding was found fixed or rightly declined, and no date was missing. Most of the blocking findings stood in sentences the fix round had not touched: a shared matter still told another way (the Maximianists, Marculus's vision, a limit said as a lack), four line ranges, and one false limit. The build thread opened each passage and applied all 42 (commit 4781c580, 33 records). Where its words differ from the reviewer's, the record's notes file gives OLD and NEW under "Round 2 review fixes (applied by the build thread)". The departures: `don.story.bagai-reconciliation` (telling, `tellable_as` and `use_note.means` brought to one shape for the reception of the two bishops); `don.dw.the-emperor-and-the-church` (the limit on Donatus's sentence, raised from outside its part); `don.story.tyconius-condemnation` (two telling sentences made true to the letter's words); `don.contested.bishop-count-411-conference` (`use_note.means`); `don.contested.rebaptism-boundary` (the limit kept in the record's own third person); `don.demo.did-the-empire-change-you` (the list opens "Among those times,"). The line range in the notes file of `don.figure.augustine` was corrected there. Items the reviewers listed for the project lead are in the tracker entry OG-74.

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
