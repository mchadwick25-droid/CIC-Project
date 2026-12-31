# hal full read: independent review, round 1, part 1

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, branch `claude/records-full-read-hal`, HEAD `bbdb13a8`, base `3a71d46a`.
Set: the eight records in `hal_R1_changed.txt`. The unchanged list for this part is empty.

VERDICT: REVISE (4 blocking, 6 non-blocking; 0 dates to restore)

Line numbers are in `cic/texts/npnf206_jerome-principal-works.xml` unless another file is named.
"npnf203" means `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`.

## Records reviewed

| Record | Sentences or fields changed | Result |
|---|---|---|
| hal.dw.apostolic | 5 (text x2, positions[0], tensions[0], means) + 2 new `sources` entries, 2 loci | Non-blocking findings 6, 7 |
| hal.dw.authority | 3 (text, positions[1], tensions[0]) + 1 locus | Non-blocking finding 9 |
| hal.dw.believe | 2 (tensions[1], not_for[1]) | Clean |
| hal.dw.church-failure | 4 (text, tensions[0], not_for[0], new `sources` entry) + 2 loci | Blocking findings 1, 2 |
| hal.dw.doubt | 2 (tensions[0], not_for[1]) | Clean in its changes; non-blocking finding 10 on an unchanged sentence |
| hal.dw.empire | 9 (text x6, positions[2], tensions[0], not_for[1]) + 1 new entry, 2 loci | Blocking finding 3; non-blocking finding 8 |
| hal.dw.hell | 4 (text, positions[1], tensions[0], means) + 1 locus | Blocking finding 4; non-blocking finding 5 |
| hal.dw.inner-life | 7 (text x2, positions[2], tensions[0], not_for[0], not_for[1]) + 2 new entries, 2 loci | Clean |

Front matter for all eight: no confidence field changed; `use_note.status` is `provisional` in each; every
body is empty; each `means` is one sentence; no `not_for` has more than three lines; no `sources` entry
is duplicated or lacks `source_id` or `locus`; every new entry carries `public-domain`, the value every
other hal entry for that source carries (vulgate-prefaces 21, rufinus-apology 13, jerome-marcella-letters
10, jerome-ep127 29, jerome-apology-rufinus 18). Every new locus that I could tie to lines sits inside a
registered division (checks below).

## Findings

1. **hal.dw.church-failure, `text`. BLOCKING.** Words: "He was driven out of Rome by slander, as he told
   it." The fixer split this out of the old sentence and kept it as supported by Ep. 45 sec. 2. But Jerome
   never tells his leaving as being driven out. Ep. 45 sec. 2, lines 8605-8607, gives the slander ("I am
   said to be an infamous turncoat, a slippery knave"); sec. 6, lines 8694-8696, says only "I write this in
   haste ... as I go on board, overwhelmed with grief and tears; yet I thank my God that I am counted worthy
   of the world's hatred." His Apology III.22 (npnf203, div vi.xii, registered as
   `hal.source.jerome-apology-rufinus`), lines 55425-55431: "In the month of August, when the etesian winds
   were blowing ... I went on board ship at the port of Rome, choosing my own time". "As he told it" makes
   this misattributed. Minimal fix: "He left Rome under slander, as he told it."

2. **hal.dw.church-failure, `tensions[0]`. BLOCKING.** Words: "His own faults are told mostly by his
   enemies, and we keep both". This replaces "the corpus keeps both" with the same archive claim in the
   community's mouth. The enemies who tell his faults are Rufinus (npnf203 div vi.xi) and Palladius; the
   community did not keep their books. It is untrue and is record-talk of the kind OG-41 bars ("what we
   kept"). Minimal fix: "His own faults are told mostly by his enemies."

3. **hal.dw.empire, `text`. BLOCKING.** Words: "Its writer had seen this in Rome, and he named men the
   city had groaned over." "This" is the curl-haired clergy of Ep. 22 sec. 28. The men Rome groaned over are
   a different kind. Lines 6355-6361: "Avoid men, also, when you see them loaded with chains and wearing
   their hair long like women ... beards like those of goats, black cloaks, and bare feet ... Such an one
   Rome groaned over some time back in Antimus; and Sophronius". These are sham ascetics; the clergy come
   after, at 6366 ("There are others, I speak of those of my own order"). The sentence ties the two
   together. "Had seen this in Rome" is also not in Ep. 22. What does place the letter at Rome is Rufinus's
   Apology II.5 (npnf203 49018-49022, registered `hal.source.rufinus-apology`): "When he was living at Rome
   he wrote a treatise on the preservation of virginity". That is hostile testimony and must be voiced as
   his. So the removal of "It was written from inside the capital" as resting only on the editor's headnote
   was also an over-removal. Minimal fix: "Rufinus said he wrote it while living at Rome. The same letter
   warns against men in chains and goat's hair, like one Rome had groaned over." If Rufinus is used, add
   a `hal.source.rufinus-apology` entry with locus "Book II sec. 5 (When he was living at Rome he wrote a
   treatise on the preservation of virginity)" and license `public-domain`.

4. **hal.dw.hell, `positions[1]`. BLOCKING.** Words: "stern in principle, yet penance and mercy stay open
   to those who fall, and no one is judged before the day of judgment". The same section the fixer cites
   says the opposite of the last clause. Against the Pelagians I.28, lines 43877-43878: "'The impious do not
   rise in the judgment,' for they are already sentenced to destruction"; and 43887-43888: "The man without
   law is the unbeliever who will perish for ever." What Jerome rebukes (43842-43844) is forbidding God's
   mercy: "to sit in judgment on the sentence of the Judge before the day of judgment". The universal is
   contradicted. Minimal fix: "stern in principle, yet penance and mercy stay open to sinners who believe,
   and no one may forbid God's mercy before the day of judgment".

5. **hal.dw.hell, `tensions[0]`. NON-BLOCKING.** Words: "Jerome turned from the teaching that all will be
   restored in the heat of the quarrel. How far he leaned toward it before is what the two Apologies fight
   about. We keep the fight, not an answer". "Turned from" and "how far he leaned" take Rufinus's side as
   fact. Jerome's Apology I.27 (npnf203 52278-52296) says the opposite: "I clearly shew that the things
   which I put forward for discussion are heretical ... it was not my own opinion which I was developing"
   (52294). "We keep the fight" is a near-form of record-talk. Minimal fix: "Jerome renounced the teaching
   that all will be restored in the heat of the quarrel. Whether he had leaned toward it before is what the
   two Apologies fight about. We give no answer to that".

6. **hal.dw.apostolic, `tensions[0]` and the kept text sentences on the friends. NON-BLOCKING.** New
   words: "some readers in the church took offense at the books that set virginity above marriage. Friends
   were among them." The fixer moved these, and the text's "Our own friends pushed back at the time. Some
   said we had set virginity too far above marriage. We answered them at length", onto Rufinus's Apology II
   secs. 38-39, 44. The passages are real and inside div vi.xi: sec. 38, npnf203 50530-50540 ("They were
   read by a great many people, and almost every one was offended by them, you yourself, as was believed,
   amongst them. Did you not on that occasion withdraw from circulation the copies"); sec. 44, 50742-50748
   ("he withdrew them from the hands of the readers ... he sent the books back to the author"). But sec. 38
   is a speech Rufinus puts in Jerome's mouth, and Rufinus is a hostile teller, so the offense is voiced as
   ours on his word. Jerome's own registered words carry the answer: Preface to the Commentary on Jeremiah
   (div vii.iv.ix, registered under `hal.source.vulgate-prefaces`), lines 47917-47924: "Let him read the
   Apology for the same work which was directed against his master, and was received by Rome with
   acclamation many years ago", and 47903-47905 ("my treatises against Jovinianus where ... he
   (Jovinianus) laments that virginity is preferred to marriage"). Minimal fix for `tensions[0]`: "Rufinus
   tells that many readers took offense at the books against Jovinian, and that a friend sent them back to
   Jerome. Jerome wrote a defense of them." Optionally add a `hal.source.vulgate-prefaces` entry, locus
   "Preface to the Commentary on Jeremiah (the Apology for the work against Jovinian)".

7. **hal.dw.apostolic, `text`. NON-BLOCKING.** New words: "We said that scripture had set the first
   examples of the life our monks lived." Ep. 22 sec. 36, lines 6723-6728, speaks of "the third class,
   called anchorites, who go from the monasteries into the deserts ... Paul introduced this way of life;
   Antony made it famous, and ... John the Baptist set the first example of it." Sec. 21, 6069-6070: "Elijah
   lived a virgin life, so also did Elisha". The examples are for virgins and hermits, not for monks living
   in community as at Bethlehem. Minimal fix: "We said that scripture had set the first examples of the
   virgin life and the hermit's life."

8. **hal.dw.empire, `text`. NON-BLOCKING.** Words: "Our own answer to that worldliness was to leave". The
   fixer changed "corruption" to "worldliness" but kept the tie to the clergy just described. Ep. 108 sec. 6
   (20949-20953) gives Paula's reason as "the visits and crowded receptions, which her high position in the
   world and her exalted family entailed upon her", her own world, not the clergy's. Minimal fix: "Our own
   answer to worldliness was to leave".

9. **hal.dw.authority, `positions[1]`. NON-BLOCKING.** The fixer dropped "Nicene" because neither Apology
   names the council. Jerome does name it in a registered work: De Viris Illustribus XCVII (npnf203 41269,
   div v.iii, `hal.source.jerome-de-viris`): Lucifer "would not condemn the Nicene faith as represented by
   Athanasius". The record still says "We were born after Nicaea" and its `means` names Nicaea, so nothing is
   misleading. Could be stronger: "the Nicene faith, a Trinity in one Godhead, was received as the church's
   settled confession", with a De Viris locus.

10. **hal.dw.doubt, `text` (unchanged sentence). NON-BLOCKING.** Words: "What we wrote were answers to
    questioners, and comfort to the grieving, and we kept both." "We kept" is a near-form of the
    archive wording the lead barred. Minimal fix: "and we gave both."

## Dates to restore

None. No AD year or span was removed or changed in these eight records. The only date-like sentence,
"We were born after Nicaea" (`hal.dw.authority`), was left as it was.

## Rulings on the fixers' unsettled items

- hal.dw.authority, "We were born after Nicaea." and `means` "Nicaea was received as settled faith":
  FAIR. Jerome names "the Nicene faith" (De Viris XCVII, npnf203 41269). The council's date rests on the
  standard chronology, which no vendored text contradicts. Keep under the dates rule.
- hal.dw.inner-life, the scorpion left unnamed ("one enemy") while hal.dw.church-failure says "seems to
  mock a former friend": both FAIR and consistent. Ezekiel preface (vii.iv.x) 47996-47999: "the scorpion
  lies beneath the ground with Enceladus and Porphyrion". Ep. 127 sec. 10, 26276-26279, ties the scorpion
  to the books On First Principles "'improved' by the hand of the scorpion". "After that man had died"
  reads "beneath the ground" fairly.
- hal.dw.church-failure, "hal.dw.suffering still says partly burned": no longer true at HEAD. A grep of
  `hal.dw.suffering.md` finds no "burn". Settled elsewhere.
- hal.dw.hell, "hal.demo.hell may still carry 'without softening'": it does, at line 26 ("Here is what we
  held, without softening."). Contradicted by Against the Pelagians I.28 (43850-43851). Listed for the
  build thread.
- hal.dw.apostolic, Ep. 48 for the friends' objection: a policy question; under "For the project lead".
- Readability notes (apostolic positions[1], authority positions[0], believe positions[2], inner-life
  positions[0]) and the status changes: not spoken-content questions; no ruling.

## Second read of unchanged records

None. `hal_R1_unchanged.txt` is empty.

## Matters several records tell (those this set touches)

1. Leaving Rome. The source record `hal.source.jerome-apology-rufinus` registers div vi.xii, which holds
   III.22 (npnf203 55425-55431): "In the month of August ... I went on board ship at the port of Rome,
   choosing my own time". So "August" and "the port of Rome" may be told as Jerome's own account; "Ostia"
   and 385 stay the editor's (endnote 3182 gives "a.d. 385"). World-file shape (c) is wrong as the brief
   says. In this set only hal.dw.church-failure tells the leaving, and it says "driven out" (finding 1).
2. Blaesilla. hal.dw.inner-life now says a Roman crowd blamed the discipline. Ep. 39 sec. 6, 8110-8114:
   "She weeps for her daughter, killed with fasting ... How long must we refrain from driving these
   detestable monks out of Rome?" Borne out.
3. The attack. Registered passages bear out: "ravages, murders, fires and outrages" told by Eustochium and
   Paula in "the district belonging to their church", with the agent's name left untold (Ep. 137, 28468-
   28474); "our house ... completely destroyed by the onslaughts of the heretics" (Ep. 139, 28596-28600);
   Jerome left "my pleasant home" rather than face "the sword" (Ep. 138, 28529-28533). "Pelagians",
   "monasteries", "pillaged and partially burned" and the year are in the italic headnotes (28391-28394,
   28459-28460, 28509-28511, 28556-28559) and endnotes. npnf101 Ep. 202 sec. 1 (54159-54166) names "the
   heresy of Celestius" whose adherents "hated us", but does not tie them to the attack. The ancient word
   is "our house" (Ep. 139), not "monastery". hal.dw.church-failure now tells it this way and is right.
5. The sack of Rome (no record in this set tells it). Ep. 127 sec. 10, 26263-26270, reads the fall as God's
   sentence in Jerome's own words: Anastasius was taken away "that he might not seek to turn away by his
   prayers the sentence of God passed once for all. For the words of the Lord to Jeremiah concerning Israel
   applied equally to Rome". A record that removed God's judgment on Rome as unsupported over-removed; the
   "Alaric" and "410" in that section are the editor's endnote 3566.
9. Rufinus. hal.dw.inner-life's "an old friend" stands: Rufinus's own Apology (npnf203 47293, "this old
   friendship") and Jerome's I.1 (51078-51080, "after our previous misunderstanding and our reconciliation").
10. The dream. hal.dw.believe tells it as Jerome's own dream and his oath. Borne out by Ep. 22 sec. 30.
12. Nicaea. A registered passage names it: De Viris XCVII (npnf203 41269, "the Nicene faith"). The
    Apologies do not. hal.dw.authority's "We were born after Nicaea" is true and a date-like claim to keep.
    hal.dw.was-jesus-god (outside this set) lost "We were born after the great council had settled that"
    for "In our day the whole world confessed it". Both tellings are true; the removed clause rests on the
    standard chronology and falls under the dates rule (see below).
13. "Pelagius" in Against the Pelagians: the name stands in passages I could not separate from the
    translator's abridged summary of Book II (44318, "as Pelagius says they are") and in endnotes. I could
    not confirm it in Jerome's running text.

## For the build thread: same fault elsewhere

- hal.demo.hell line 26: "Here is what we held, without softening." Same contradiction as the line removed
  from hal.dw.hell (Against the Pelagians I.28, 43850-43851).
- hal.dw.was-jesus-god `text`: "We were born after the great council had settled that" was removed. Under
  this pass's dates rule this is a span resting on the standard chronology and should go back, unless the
  lead rules otherwise; De Viris XCVII names "the Nicene faith".
- World file shape (c) ("no port ... no month") is contradicted by Apology III.22, as the brief says.

## For the project lead

- Ep. 48 as Jerome's own account of the friends' objection to the books against Jovinian (OG-20 waiting
  item). The registered Jeremiah preface (47917-47924) already gives his Apology for that work.
- Whether a hostile teller's plain narrative (Rufinus, Apology II.44, the copies withdrawn and sent back)
  may be told as our own fact where Jerome never disputes it, or must always be voiced as Rufinus's.
- hal.dw.hell `not_for[1]` ("a claim that Jerome never sympathized with universal restoration; he
  renounced it under controversy") guards against Jerome's own account in Apology I.27; it is a field left
  for the lead by rule.
- hal.dw.authority `means` names Nicaea while `positions[1]` no longer does (see finding 9).

## What was searched

- `git diff 3a71d46a bbdb13a8` for each of the eight records; each record read whole at HEAD; each notes
  file read whole.
- Source-record scope: `work:` and `edition:` lines of all 29 hal source records.
- Division maps built for npnf206 and npnf203 from their `<div>` lines, to place every cited line.
- Passages printed and read: npnf206 Ep. 22 secs. 21, 28, 35, 36 (6062-6082, 6340-6392, 6664-6735); Ep. 39
  sec. 6 (8105-8122); Ep. 41 sec. 3 (8310-8335); Ep. 42 headnote and note (8385-8398); Ep. 45 secs. 1-6
  (8595-8712); Ep. 108 secs. 6, 15, 19, 27 (20945-20956, 21455-21482, 21645-21656, 22010-22022); Ep. 127 secs.
  9-10 (26228-26290); Epp. 135-139 whole (28385-28610); Against Jovinianus II (37955-37964); Against the
  Pelagians I.28, I.33 (43830-43890, 44050-44064) and Book II summary (44270-44320); Prefaces to Judith
  (47400-47412), Jeremiah (47880-47944), Ezekiel (47985-48002). npnf203 De Viris XCVII (41265-41271);
  Rufinus's Apology II.5 (49013-49030), II.38-39 (50515-50575), II.44 (50725-50750); Jerome's Apology I.1
  (51018-51090), I.11 (51558-51570), I.27 (52278-52296), I.31 (52535-52574), II.4 (52860-52884), II.12
  (53373-53404), III.22 (55415-55435). npnf101 Ep. 202 (54140-54170). npnf211 Sulpitius Dialogue I.9
  (2925-2975).
- Greps: "apostolic tradition", "from the apostles" (npnf206); "Nic(a)ea", "Nicene" (npnf206, npnf203);
  "driven out", "expelled", "Pharisees" (npnf206, npnf203); "Eustochium" in both Apologies; "old friend",
  "friendship" in both Apologies; "Jovinian" (npnf206 and Jerome's Apology); "Pelagius" in Against the
  Pelagians; record-talk words, "modern", "scholars" and years over 420 in the eight records; "softening",
  "burn" in hal.demo.hell and hal.dw.suffering; license values for each new entry's source across all hal
  records.

## Disposition

Written by the build thread after the review, 2026-12-24. Round 1 returned 10 revise and 7 pass with non-blocking findings across the 17 files, with 18 blocking findings and three dates to restore. The fix round was run twice: the first set of editors was cut off partway on 2026-12-20, and a second set on 2026-12-24 checked every edit already in the tree against its passage and completed the rest. Every blocking finding, every non-blocking finding that named a concrete fix and every ruling that found a spoken sentence faulty was applied, applied in other words that are true to the passage, left for the project lead by rule (`name`, `names`, `dates`, `floruit`, `use_note.years`, `divergence_note`, `speaker_or_author`, `retrieval.retrieve_when`, `status`, `relations`, `formation_confidence`, and every "For the project lead" item), or declined with the lines that show why. The declines: part 8 findings 1 and 4 and part 14 findings 1 and 3 (the reviewer's line ranges were one line off, and the ranges in the records are exact), and part 12's item on the scholars named in an etic field of `hal.contested.ep46-authorship`. The three dates were put back as they stood ("for decades" in `hal.term.epistula`, "in 385" in `hal.gravity.marcella-authority`, "We were born after the great council" in `hal.dw.was-jesus-god`). Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/hal/` has a section "Round 1 review fixes".

Matters several records tell. Many findings were one fault in several records: the same matter told two ways. The fix round gave fifteen such matters one shape each, checked at the passage; the list is in this world's Open Gaps entry OG-42. One shape in the first reading notes was wrong and was the build thread's error: Jerome's own account of leaving Rome (Apology III.22) does name the month and the port, and the records now say so. Where reviewers disagreed on whether Jerome reads Rome's fall as God's sentence, the build thread opened Ep. 127 sec. 10 and found that he does; the reading was put back as his.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
