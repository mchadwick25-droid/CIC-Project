# don full-read fix pass: recheck, round 2, part 6

Reviewer: independent Opus review, round 2 (targeted recheck)

Scope: branch `claude/records-full-read-don`, HEAD `5e6a07e4`; round 1 saw `3fa0df13`; base of the pass `bf700a7e`.
Part 6 records (8): `don.term.primas`, `don.term.purity-ministerial`, `don.term.rebaptism`,
`don.term.reception-without-reordination`, `don.term.refusal-of-imperial-legitimacy`, `don.term.schisma`,
`don.term.traditor-traditio`, `don.gravity.church-of-the-martyrs`. The fix round changed six of them
(`git diff 3fa0df13 5e6a07e4`); primas and rebaptism are unchanged in this round and were read for the 20 matters.

VERDICT: PASS WITH NON-BLOCKING. 0 blocking findings, 1 non-blocking finding. All 4 round 1 blocking findings,
all 4 non-blocking findings and the one faulty ruling are fixed in every field where the fault stood. 0 dates to
restore were listed; no date is missing that round 1 listed.

## Round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| B1 | purity-ministerial, `senses.evidential` | yes | npnf104 line 15364 (Answer to Petilian I.1.1, "a letter, which they said that a bishop of the said schism had addressed to his presbyters"); Matter 18 shape |
| B2 | traditor-traditio, `senses.evidential` | yes | npnf104 line 15364; Matter 18 shape |
| B3 | reception-without-reordination, `senses.evidential` | yes (other order; see finding 1 on wording) | npnf104 lines 10909-10912 (On Baptism I.5.7) |
| B4 | refusal-of-imperial-legitimacy, `senses.informational` + locus | yes | npnf104 line 17873 ("you sought from the emperor that the basilicas should be restored to you"), line 17874 (Julian's words), line 17753 ("Julian, who gave you back the basilicas"); heading line 17862 (Chapter 98) |
| NB1 | schisma, sources locus (83 to 84) | yes | npnf104 line 16569 (section 83, Petilian); line 16572 (section 84, Augustine); line 16579 ("but you are heretics, who, on account of charges") |
| NB2 | traditor-traditio, `senses.evidential` + Optatus locus | yes | optatus_against-the-donatists.txt line 295 ("XXVII. The clearing of Felix, the Consecrator of Caecilian"), line 301 ("The Volume of Acts is in existence"); lines 181-183 (I.14 is Cirta) |
| NB3 | refusal-of-imperial-legitimacy, `senses.evidential` ("steady refusal") | yes | record's own informational and translational senses |
| NB4 | refusal-of-imperial-legitimacy, `senses.personal` ("our martyrs") | yes | monumenta pl8 lines 503, 519 ("militum manus", "cohors militum"); OG-32 (Isaac died in prison) |
| Ruling | church-of-the-martyrs, "cut in stone at Bagai" | yes, in `description`, `manifestations[3]` and the `deo-laudes-acclamation` locus | cil8-supplementum-numidiae file line 43 ("found on two pillars near Bagai itself") |
| Matter 1 (fixer, not named by round 1) | refusal-of-imperial-legitimacy, "Here are three of those times." | yes | FIX_FULL_DON.md Matter 1 shape; Optatus I.22, I.25-26, II.16 |
| Part 4 line 100 | refusal-of-imperial-legitimacy ("more than once") | yes, already so | record text, every field |
| Part 19 line 97 | reception-without-reordination ("most rigorously ... internal tension") | left (stands only in `divergence_note`) | not a finding by rule; see For the project lead |
| Part 5 line 59, part 7 lines 32, 40 | church-of-the-martyrs (persecution count; "these three among them"; "at the grave") | yes / no change needed | monumenta pl8 lines 532-539; record text |
| Dates | none listed by round 1 | n/a | `git diff bf700a7e 5e6a07e4` for all eight; see For the project lead on one body passage |

## Findings

### Blocking

None.

### Non-blocking

1. `don.term.reception-without-reordination`, `senses.evidential` (new in this round). Words: "Augustine says our
   bishops held that the baptism given in schism was real, but did them no good until they came back." The claim is
   true to the passage: npnf104 lines 10909-10912, On Baptism I.5.7, "they themselves are obliged to confess that
   those whom Felicianus baptized in schism received true baptism" and "what they themselves think that they
   conferred on those persons whom Felicianus baptized in schism, when they admitted them to reconcilation with
   themselves, viz., not that they should receive that which they did not as yet possess, but that what they had
   received to no advantage in schism, and were already in possession of, should be of profit to them". But in the
   sentence, "them" and "they" stand nearest to "our bishops", so a hearer can take it that the bishops came back.
   Minimal fix: "Augustine says our bishops held that the baptism given in schism was real. But it did those
   baptized no good until they came back to us."

## Checked and passed (new or changed sentences and loci)

- purity-ministerial `senses.evidential`: "He wrote it in a letter to his clergy, and Augustine answered that letter
  clause by clause." Matches the Matter 18 shape word for word. The "conscientia dantis" clause is from that same
  letter (Answer to Petilian II.3.6, locus unchanged). New locus clause "Book I, ch. 1 (1): the letter a bishop of
  the schism addressed to his presbyters": line 15364, inside Chapter 1 (heading line 15356).
- traditor-traditio `senses.evidential`: "Augustine answered his letter clause by clause." and "Optatus, who wrote
  against us, tells of Felix's hearing and says its acts were kept." Both true (lines 15364; optatus 295-301). The
  same new Book I.1 locus as above. The Optatus locus now reads "Book I, ch. 27: the clearing of Felix and the volume
  of acts": right chapter.
- reception-without-reordination: "The fact is plain." kept; "We tell little more of how they squared it with the
  rule they held against our rival." is a soft limit in the community's words and true beside the one reason
  Augustine reports. New On Baptism locus clause is true to lines 10909-10912 and inside the source record's scope
  (Book I chs. 1 and 5). No quoted span added.
- refusal-of-imperial-legitimacy: "Here are three of those times." follows Matter 1. "In 361 we asked Julian to let
  us return and to give back our churches." follows Matter 13. "That together they make one stance is our own way of
  reading them." and "on why martyrs of ours fell to the emperor's soldiers" are true. New locus clause "Book II,
  ch. 98 (224): the petition to Julian that the basilicas be restored" is right (lines 17862, 17873-17874).
- schisma: locus number only; section 84 is right.
- church-of-the-martyrs: "near Bagai" in three places; matches cil8 line 43. No Deo laudes against Deo gratias
  contrast is told (Matter 10).
- License lines: no entry added or removed in this round; every entry in the eight records has `source_id`, `locus`
  and `license: public-domain`; no duplicate entry for one source in any record.
- No line range was added or changed inside any record in this round (the changed loci give book, chapter and
  section only). The line numbers in the six notes files were checked and the cited words stand at them.
- No archivist wording ("our record", "survives", "has come down", "evidence") and no "modern" in any spoken
  sentence this round wrote. "survives" stands only in `divergence_note` fields; "modern" only in `false_friend`,
  `senses.translational` and a `divergence_note`.

## Matters several records tell (all eight records, spoken fields)

- 1 (appeals): refusal-of-imperial-legitimacy says "more than once" in plain_meaning, informational, translational
  and quick_meaning; the three cases are "three of those times". Agrees. No other record counts.
- 2 (Tyconius), 3 (Macrobius), 4 (money), 5 (411 count), 6 (agonistici), 7 (Cirta), 9 (catholica), 14, 15, 16, 17,
  19 (which Donatus): not told in any spoken field of this set, or told in agreement. church-of-the-martyrs calls him
  "Macrobius" with no title. refusal-of-imperial-legitimacy's plain_meaning names only "our primate" for the
  emperor question (Optatus III.3) and does not tie him to the appeal.
- 8 (Maximianists): primas, rebaptism, reception tell condemnation first and the taking back later ("Later we took
  some of them back"); none says the council took them back. reception's plain_meaning "We did not ordain them
  again. We hold to a hard rule against our rival" states the fact the texts bear and does not say ordaining again
  was our rule; round 1 ruled it fair on Optatus II.21 (optatus line 1185, "stripping Bishops of their dignity and
  submitting them to Penance"); I agree. "Cebarsussi", "Bagai", "Maximian, a deacon" stand as before the pass
  (build thread decision).
- 10 (Deo laudes): no contrast told. Agrees.
- 11 (Passio Donati): church-of-the-martyrs says "the account read aloud" at the yearly commemoration and "We
  preached on their anniversaries"; it does not say this sermon was itself read each year and names no preacher;
  "on one reading, a bishop of Advocata killed" follows OG-35. Agrees.
- 12 (persecutions): "New waves of persecution", "more than one persecution"; no count. Agrees.
- 13 (Julian): agrees (B4).
- 18 (Petilian): purity-ministerial and traditor-traditio now carry the set shape. rebaptism `senses.evidential`
  (unchanged) says "Augustine quotes him clause by clause in order to answer him"; it claims no lack and is true.
- 20 (limits): reception "We tell little more of how ..." and "We tell little of why it was set aside"; primas "We
  do not set out for you ..."; rebaptism "We do not tell you what it felt like ..."; refusal "We do not tell how our
  people took that." All in the community's own words.

## Self-consistency (changed records read whole)

- purity-ministerial, traditor-traditio: the two evidential senses now tell Petilian's letter the same way.
- reception-without-reordination: evidential and translational agree (one reported reason; little more told).
- refusal-of-imperial-legitimacy: "more than once", "one stance", "held on balance under repeated pressure" now
  agree across senses.
- church-of-the-martyrs: description, manifestations and locus say "near Bagai" alike.

## For the project lead

- `don.term.reception-without-reordination` `divergence_note`: "the most rigorously and repeatedly directly-quoted
  internal tension" (part 19) and "No Donatist statement of why the Bagai council decided as it did survives at all",
  now out of step with the corrected evidential sense (On Baptism I.5.7). Left by rule.
- `don.gravity.church-of-the-martyrs`: pass 1 (`bf700a7e` to `3fa0df13`) emptied the record body, which carried the
  disputed Passio Donati dates (base lines 116-118: "Mabillon dates the Passio Donati's persecution c. 340 while
  Monceaux dates it to 12 March 317 with composition c. 320"). Round 1 listed no dates to restore. The
  `divergence_note` still says the two authorities disagree and neither is adopted, without the years. Whether the
  body's build notes return is yours; not a finding here.
- Matter 8 names ("Cebarsussi", "Bagai", "the deacon Maximian") in primas and reception-without-reordination, and
  `use_note.years` 393-398 in reception: unchanged; your open question.

## What was searched

- Brief, world file, FIX_FULL_DON.md "Added for this world", round 1 part 6 review; `grep` of all round 1 part
  files for each of the eight ids (hits in parts 4, 5, 7, 19).
- `git diff 3fa0df13 5e6a07e4` and `git diff bf700a7e 5e6a07e4` for the eight records; year lists compared at
  `bf700a7e` and HEAD for each; each record read whole at HEAD; the "Round 1 review fixes" section of each notes file.
- Passages printed: npnf104 15356, 15360-15366, 10826-10840, 10903-10912, 16566-16582, 17753, 17862-17876;
  optatus_against-the-donatists 181-183, 299-302, 1183-1190, and its chapter headings 289-307; cil8 40-52;
  monumenta pl8 503, 519 (by search).
- Text searches across the eight records for: Tyconius, three times, silver, 279, agonist, Cirta, catholica, Deo
  gratias, second persecution, Julian, Silvanus, Purpurius, dominant, Marculus, Nova Petra, Saturninus, Abitin,
  only through, only as Augustine, survives, our record, has come down, evidence, modern, scholar, night before,
  kneel, seated, ordained again, reordain.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the twenty shared matters in the spoken fields of every record, changed or not. Across the 20 files it returned 11 pass (parts 1, 3, 8, 9, 11 and 13 clean; parts 6, 12, 17, 18 and 19 with non-blocking findings) and 9 revise (parts 2, 4, 5, 7, 10, 14, 15, 16 and 20), with 15 blocking and 27 non-blocking findings. Every round 1 finding was found fixed or rightly declined, and no date was missing. Most of the blocking findings stood in sentences the fix round had not touched: a shared matter still told another way (the Maximianists, Marculus's vision, a limit said as a lack), four line ranges, and one false limit. The build thread opened each passage and applied all 42 (commit 4781c580, 33 records). Where its words differ from the reviewer's, the record's notes file gives OLD and NEW under "Round 2 review fixes (applied by the build thread)". The departures: `don.story.bagai-reconciliation` (telling, `tellable_as` and `use_note.means` brought to one shape for the reception of the two bishops); `don.dw.the-emperor-and-the-church` (the limit on Donatus's sentence, raised from outside its part); `don.story.tyconius-condemnation` (two telling sentences made true to the letter's words); `don.contested.bishop-count-411-conference` (`use_note.means`); `don.contested.rebaptism-boundary` (the limit kept in the record's own third person); `don.demo.did-the-empire-change-you` (the list opens "Among those times,"). The line range in the notes file of `don.figure.augustine` was corrected there. Items the reviewers listed for the project lead are in the tracker entry OG-74.

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
