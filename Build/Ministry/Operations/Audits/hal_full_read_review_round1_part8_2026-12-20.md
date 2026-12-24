# hal full-read fix pass: independent review, round 1, part 8

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, branch `claude/records-full-read-hal`, HEAD `bbdb13a8`, base `3a71d46a`.
Line numbers are in `cic/texts/npnf206_jerome-principal-works.xml` unless a file is named.

VERDICT: REVISE (1 blocking, 4 non-blocking; 0 dates to restore)

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| hal.force.transmission-ongoing | 3 (description s2, s3; manifestations[1]); locus widened | Pass with one non-blocking (finding 2) |
| hal.figure.augustine | 1 (bridge_line s2); locus widened | Pass with one non-blocking (finding 3) |
| hal.figure.blaesilla | 1 (bridge_line s2, now two sentences); locus widened; new ep45 entry | Pass |
| hal.figure.damasus | 2 (bridge_line, both sentences); new ep45 entry | Pass |
| hal.figure.fabiola | 1 (bridge_line s2, now two sentences); locus widened | Pass with one non-blocking (finding 4) |
| hal.figure.marcella | 1 (bridge_line s1); locus widened | REVISE (finding 1, locus range) |

All six bodies are now empty. No confidence mark moved (the diffs touch no `confidence` line). None of
the six carries `use_note` or `not_for`. No record-talk word, "modern", scholar's name or post-420 year
appears in any changed spoken sentence. Both new `sources` entries (`hal.source.jerome-ep45` in
blaesilla and damasus) carry `license: public-domain`, the value all nine hal ep45 entries carry; no
duplicate entry, none missing `source_id` or `locus`. No new entry cites an unregistered passage.

## Findings

1. BLOCKING. hal.figure.marcella, `sources[0].locus` (hal.source.jerome-ep127). The new clause reads
   "sec. 7, after Jerome left, disputes on scripture were brought to her, sometimes by priests (...
   lines 26177-26188)". The words that carry "after Jerome left" stand on line 26176, outside the
   range: 26176 "Consequently after my departure from Rome, in case of a dispute arising". Line 26188
   is the start of sec. 8: "8. I am told that my place with her was immediately taken by you". So the
   range drops the key words and runs into the next section. The fixer's own notes quote "after my
   departure from Rome" for this range. Fix: change "lines 26177-26188" to "lines 26176-26187".

2. NON-BLOCKING. hal.force.transmission-ongoing, `description` s3 (new): "Jerome called this his
   customary word of warning by way of preface." "This" points back to "a preface that defended it".
   The passage (Preface to the Psalms, lines 47370-47375) gives the admonition as a warning to copyists:
   "And so I issue my customary admonition by way of preface both to you ... and to those persons who
   desire to have copies such as I describe. Pray see that what I have carefully revised be transcribed
   with similar painstaking care." The admonition is about careful copying, not the defense. Nothing
   false, but the two are joined more tightly than the text joins them. Fix: "Jerome spoke of giving his
   customary word of warning by way of preface."

3. NON-BLOCKING. hal.figure.augustine, `sources[0].locus` gloss "Letter LXXXII, sec. 35 (his
   objection to reading the Hebrew translation in church, kept to the end)". Letter LXXXII is not the
   end of the exchange (the source record lists 166-167, 172, 195, 202 after it), and no registered
   passage shows his view at the end. The bridge_line's unchanged "who would not give way on the old
   Greek text" is true of sec. 35 (npnf101, lines 35730-35751: "my only reason for objecting to the
   public reading of your translation from the Hebrew in our churches"; "I would prefer to call it
   'gourd' in all our Latin versions"), but sec. 34 (npnf101, lines 35698-35700, Augustine speaking)
   grants the Hebrew work its worth: "As to your translation, you have now convinced me of the benefits
   to be secured by your proposal to translate the Scriptures from the original Hebrew". Fix: locus gloss
   "still kept in this letter" in place of "kept to the end". Optional, for the bridge_line: "He came to
   grant the worth of a translation from the Hebrew. But he would not have it read in church."

4. NON-BLOCKING. hal.figure.fabiola, `sources[0].locus`, "sec. 6, she sold her property ... (lines
   17539-17544)". "sold" stands on 17538: "and sold all that she could lay hands on". Line 17539 has
   "of her property ... and turning it into money", which carries the sense, so the range is not wrong
   in substance. Fix: "lines 17537-17544".

5. NON-BLOCKING (second read, unchanged record). hal.figure.jerome, `bridge_line` s2: "His authority
   rested on learning and patronage, never on a bishop's seat." "Never on a bishop's seat" is true
   (Ep. 45 sec. 3, lines 8637-8638, judged "worthy of the episcopate" only). But Sulpitius, Dialogue
   I.8 (registered, `npnf211_sulpitius-severus-vincent-lerins-cassian.xml` lines 2889-2891): "The
   presbyter Jerome rules the church of this place; for it is a parish of the bishop who has
   possession of Jerusalem." He held a presbyter's charge, which the sentence leaves out. Fix: "His
   authority rested on learning and patronage, never on a bishop's seat. A visitor said that as a
   priest he ruled the church at Bethlehem."

### Checked and found true (changed sentences)

- transmission-ongoing description s2 "A finished translation came with a preface that defended it."
  Fair: many prefaces defend the work (e.g. Proverbs preface, lines 47139-47147, "If any one is better
  pleased with the edition of the Seventy, there it is"). s4 "It went first to the friends whose
  requests and gifts had brought the work about." Lines 47361-47366 ("you therefore urge me", Paula and
  Eustochium) and 47119-47125 ("which you ask of me ... You give me comfort by the supplies you send me;
  you support my secretaries and copyists"); "first ... then" was in the old sentence, not added. s5
  "Then it went out to all who wanted copies": lines 47371-47373. manifestations[1]: Jerome's own words
  address Paula and Eustochium in many prefaces (e.g. lines 47267 "I beseech you, Paula and
  Eustochium"; Galatians 47605-47607); Marcella "in view" is the Galatians preface (47601-47611). The
  three new line ranges begin inside their divisions (vii.iii.xviii at 47341, vii.iii.x at 47111,
  vii.iv.iv at 47587) and hold the cited words. All three divisions are inside vii.ii-vii.iv, the
  scope of `hal.source.vulgate-prefaces`.
- augustine "He was a serious outsider": ranking removed, nothing added. Letter LXXI sec. 4 range
  32516-32530 begins at "4. For my part" inside vii.1.LXXI (div at 32438); LXXXII sec. 35 range
  35730-35751 begins at "35. I desire" inside vii.1.LXXXII (34682). Both letters are on the
  `hal.source.augustine-letters` list.
- blaesilla "At her funeral, voices in the crowd turned in anger on the monks." Ep. 39 sec. 6, lines
  8109-8114: "whispers such as these were audible in the crowd ... How long must we refrain from
  driving these detestable monks out of Rome?" Fasting is not voiced as fact. "Jerome left Rome in
  385": Ep. 45 sec. 6, lines 8695-8696 "as I go on board"; the year is kept under the dates rule. The
  removed "turned Rome against the circle and set Jerome's departure ... in motion" was rightly
  removed: Ep. 45 secs. 2-3 (lines 8623-8641) name the talk about Paula ("save when there is a talk of
  Paula going to Jerusalem"), not Blaesilla's death. Ep. 39 ranges 7781-7783 ("a girl of twenty",
  7782), 7919-7921 ("four months ago"), 8109-8117 hold their words.
- damasus "whose favor Jerome enjoyed in Rome ... that favor ended with him". Ep. 45 sec. 3, lines
  8636-8640: "all Rome resounded with my praises ... Damasus, of blessed memory, spoke no words but
  mine." Range 8636-8641 begins at "3. Before I became acquainted" and holds the words. The commission
  stands in Jerome's own words in the Gospels preface (line 46646, "the command is given by you who are
  the supreme bishop"; vii.ii.viii, registered). "Protection let Jerome stay" was rightly removed: I
  searched every registered npnf206 division for "Damasus" and found only lines 8638, 39541, 46343,
  46646, the editor's matter at 46605 and 46627-46629, and unregistered Ep. 123 at 24189.
- fabiola "She stayed with us only a short time, then went home to Rome." Ep. 77 sec. 7, lines
  17586-17588: "come to Jerusalem. Here she was welcomed by a large concourse of people and for a short
  time took advantage of my hospitality"; sec. 8, lines 17663-17668: "returned to her native land ...
  before the eyes of Rome". The old "never lived at Bethlehem" was a false limit; the fix is right.
- marcella "the Roman widow". Ep. 127 sec. 1, line 25964 "Marcella the glory of her native Rome";
  sec. 2, lines 25970-25972 widowed "less than seven months" after marriage. "Aventine" was rightly
  held (below).

### Consistency

- Damasus as "favor" agrees with `hal.force.clerical-precarity` description ("That favor was a
  different kind of support from Paula's money"). No record in my set calls him Jerome's "protection" or
  "shelter" in a spoken field now; `hal.figure.damasus` `dates.floruit` still does (for the lead).
- Blaesilla agrees with `hal.force.pagan-backlash` manifestation ("the crowd's anger at Blaesilla's
  funeral, turned on the monks") and with `hal.quote.detestable-monks`.
- Fabiola: no other hal record says she never lived at Bethlehem.
- Marcella: no spoken field in my set says "Aventine" now; only `dates` fields of marcella and jerome
  (left by rule) and `hal.contested.chronology` (outside my set).

## Matters several records tell (those my set touches)

1. Leaving Rome. Jerome's Apology III.22 (npnf203, div vi.xii.iii.xxiii at 55425, inside
   `hal.source.jerome-apology-rufinus`'s registered div vi.xii) lines 55426-55428: "In the month of
   August, when the etesian winds were blowing". No record in my set removed August or the port.
   Blaesilla says only "Jerome left Rome in 385", which fits both Ep. 45 sec. 6 and "choosing my own
   time". Damasus as "favor" is what Ep. 45 sec. 3 bears out. "Secretary" stands only in the editor's
   endnote (lines 46627-46629, "Jerome had been his secretary at the Council held at Rome in 382") and
   unregistered Ep. 123 (24189); it remains in damasus and jerome `dates.floruit` (lead).
2. Blaesilla. The passage bears out the crowd's charge and its call to drive out the monks; no
   registered passage ties her death to Jerome's going. Blaesilla now tells it that way.
4. Marcella. Ep. 127 sec. 7 (26176-26187) bears out "sometimes priests" and her answers "as from me or
   some one else" (26181-26182). The bridge_line says "priests sometimes among them": true.
   `dates.floruit` still says "Roman clergy" (lead). "Aventine": npnf206 has it only at line 1170
   (prolegomena), 7079 (Ep. 24 headnote) and 9224 (unregistered Ep. 47).
8. Oea. Augustine `dates.floruit` "revolt" against Ep. 71 sec. 5 (npnf101 lines 32547-32548, "arose
   such a tumult in the congregation"): for the lead (dates field). On who gave way: in Ep. 82 sec. 34
   it is Augustine who says "you have now convinced me", about the worth of translating from the
   Hebrew; in sec. 35 he still objects to its public reading and keeps "gourd".
16. Fabiola. Ep. 77 sec. 7 bears out a short stay; the record now says so.

## Dates to restore

None. No AD year or span was removed or changed in my six records (blaesilla keeps 385, damasus keeps
December 384; the rest touch no year).

## Rulings on the fixers' unsettled items

- transmission-ongoing, manifestations[2] reading grade: the sentence is fair in content (Epp. 59 and
  97 are from Bethlehem). Readability is a gate matter, not a truth matter; no ruling on truth needed.
- transmission-ongoing, marcella-letters locus "the Bethlehem-to-Rome series": a locus, not spoken;
  for the build thread (should name Epp. 59 and 97).
- augustine `dates.floruit` "the Oea congregation's revolt": STRETCH. Ep. 71 sec. 5 (npnf101 32547)
  says "tumult". Rewording: "reporting the tumult in the Oea congregation over one changed word in
  Jonah". Field left for the lead by rule.
- augustine `dates.floruit` "roughly twenty-five years", "from 395/396": dates rule; for the lead.
- augustine locus "Ep. 112 and the exchange": the npnf206 Ep. 112 division (22428-22445) is an editor's
  headnote only. Jerome's reply stands in npnf101 as Letter LXXV (div at 33138), on the
  `hal.source.augustine-letters` list. Not spoken; for the build thread.
- blaesilla "385" and `dates.died` "384": dates rule; kept.
- blaesilla `dates.born` "modern reconstruction": a horizon word in a `dates` field. Rewording:
  "c. 364 (she was about twenty at her death)". For the lead.
- damasus `dates.floruit` "employed him as secretary ... from 382": UNSUPPORTED in registered texts
  (editor's endnote 46627-46629; unregistered Ep. 123, 24189). "his death removed the clerical
  protection that had made Jerome's Roman position tenable": STRETCH (added causal link; Ep. 45 sec. 3
  gives favor only). Rewording: "commissioned Jerome's revision of the Latin Gospels; Jerome says he
  spoke no words but his". For the lead.
- damasus "December 384", "in the same season as Blaesilla": dates rule; kept.
- damasus marcella-letters locus naming Epp. 15-36: unregistered; already waiting on the lead.
- fabiola `dates.died` "this record does not pick": record-talk. Rewording: "399 or 400; we cannot be
  sure which". `floruit` "visited Bethlehem in 395": year is the editor's (dates rule); "the stay cut
  short amid fear of a Hunnic invasion" is SUPPORTED (Ep. 77 sec. 8, 17624-17662). For the lead.
- marcella Ep. 47 sec. 3 (9222-9224) for "Aventine": possible widening; for the lead.
- marcella `dates.floruit` "the Aventine household", "modern reconstruction", "Roman clergy": Aventine
  waits on Ep. 47; "modern" is a horizon word; "Roman clergy" is a STRETCH against sec. 7 ("many of
  whom (including sometimes priests)", 26185-26186). Rewording: "a standing point of reference on
  scripture, sometimes for priests". `dates.born` "no source gives a year" and `dates.died` "no
  independent corroboration": record-talk. For the lead.
- eustochium (unchanged) `dates` fields: dates rule and record-talk ("depending on the reference
  consulted"); for the lead. Attack-letters locus "her lost report to Innocent": Ep. 137 has "have
  deplored to me" and "These ladies tell me" (28470, 28490); a written report is not stated, so "lost
  report" says more than the passage. Not spoken; for the lead with shape (a).
- jerome (unchanged) `dates.born` "(Kelly) or ... (Rebenich) ... modern reconstructions": modern
  scholars' names and "modern" in a `dates` field; `dates.died` "Inferential-Thin", "Prosper's
  chronicle"; `floruit` "secretary ... Damasus", "the Aventine circle": for the lead.

## Second read of unchanged records

Both unchanged records were read (only two in this part).

- hal.figure.eustochium, bridge_line. "Paula's daughter, vowed to virginity from her youth": Ep. 108
  sec. 30, line 22136 "Paula's daughter, the revered virgin Eustochium"; Ep. 22 addressed to her
  (div v.XXII, 5417). SUPPORTED. "Jerome wrote his long letter on virginity to her": Ep. 22. SUPPORTED.
  "After her mother died, she led the women of Bethlehem until her own death": Palladius ch. 41
  (`palladius_lausiac-history_clarke1918.txt` line 475, "She has a daughter now living an ascetic life
  at Bethlehem, Eustochium by name ... she has a convent of fifty virgins"; a later, hostile teller),
  Innocent's Ep. 137 naming "The holy virgins Eustochium and Paula" (28468), and the Ezekiel prefaces
  to her after Paula's death (47968-47971). FAIR. The unvoiced body still says her report was
  "written, received, lost", against shape (a); unchanged record, so left (for the lead).
- hal.figure.jerome, bridge_line. s1 SUPPORTED. s2: finding 5. s3 "Nearly everything we can tell you
  of the circle comes from his hand": true of the source records (most are Jerome's own texts). FAIR.
  The unvoiced body names "Williams" and "John of Jerusalem"; unchanged, unvoiced; not a finding.

## For the project lead

- Ep. 47 sec. 3 (9222-9224) as a possible widening for "Aventine" (marcella; also jerome and marcella
  `dates.floruit`, `hal.contested.chronology`).
- `dates` fields that now disagree with corrected spoken fields: damasus floruit ("secretary",
  "protection ... tenable") against the new bridge_line's "favor"; augustine floruit "revolt" against
  shape (f); marcella floruit "Roman clergy" against the bridge_line's "priests sometimes among them";
  blaesilla, marcella, eustochium, jerome `dates.born` with "modern"; jerome `dates.born` with modern
  scholars' names; fabiola, marcella, eustochium `dates` record-talk.
- eustochium attack-letters locus "her lost report" and her body's "written, received, lost", against
  shape (a).

## For the build thread: same fault elsewhere

- `hal.dw.church-failure` (line 46): "He was driven out of Rome by slander, as he told it." Jerome's
  own telling is "choosing my own time" (Apology III.22). Same fault as the removed Blaesilla link.
- `hal.story.rome-crisis` `tellable_as` "the crisis that drove the circle from Rome" and
  `use_note.means` "The crisis that drove Jerome from Rome in 385": same test.
- `hal.contested.chronology` (lines 31, 47): "the Aventine household" (same ruling as marcella).
- `hal.figure.jerome` and `hal.figure.marcella` `dates.floruit` "Aventine"; `hal.figure.jerome`
  floruit "secretary" (same as damasus).

## What was searched

- `git diff 3a71d46a bbdb13a8` for all six changed records; each record read whole at HEAD; the six
  fixers' notes and the two unchanged records' notes.
- Source records `vulgate-prefaces`, `jerome-ep39`, `jerome-ep45`, `jerome-ep77`, `jerome-ep127`,
  `augustine-letters`, `jerome-augustine-letters`, `jerome-marcella-letters`, `jerome-apology-rufinus`,
  `palladius-lausiac`, `sulpitius-dialogues` for `work:`, `edition:` and scope words.
- Every new or changed locus range printed and checked against its division boundaries (npnf206 div
  headers 46500-48200; Ep. 39 at 7761, Ep. 45 at 8584, Ep. 77, Ep. 127; npnf101 div3 headers
  32300-36000).
- "Aventine" across all `cic/texts` files; "Damasus" across npnf206; "secretary", "protection",
  "shelter", "drove", "driven", "Fabiola", "Blaesilla" across `records/hal`; licenses of every hal
  `jerome-ep45` entry; "convinced me" in npnf101; "rules the church" in npnf211; Eustochium mentions
  in Ep. 108 (20791-22241).
- Not checked: whether the gates pass (no `engine.m9.cli` run, by rule); FK readability of the new
  sentences.

## Disposition

Written by the build thread after the review, 2026-12-24. Round 1 returned 10 revise and 7 pass with non-blocking findings across the 17 files, with 18 blocking findings and three dates to restore. The fix round was run twice: the first set of editors was cut off partway on 2026-12-20, and a second set on 2026-12-24 checked every edit already in the tree against its passage and completed the rest. Every blocking finding, every non-blocking finding that named a concrete fix and every ruling that found a spoken sentence faulty was applied, applied in other words that are true to the passage, left for the project lead by rule (`name`, `names`, `dates`, `floruit`, `use_note.years`, `divergence_note`, `speaker_or_author`, `retrieval.retrieve_when`, `status`, `relations`, `formation_confidence`, and every "For the project lead" item), or declined with the lines that show why. The declines: part 8 findings 1 and 4 and part 14 findings 1 and 3 (the reviewer's line ranges were one line off, and the ranges in the records are exact), and part 12's item on the scholars named in an etic field of `hal.contested.ep46-authorship`. The three dates were put back as they stood ("for decades" in `hal.term.epistula`, "in 385" in `hal.gravity.marcella-authority`, "We were born after the great council" in `hal.dw.was-jesus-god`). Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/hal/` has a section "Round 1 review fixes".

Matters several records tell. Many findings were one fault in several records: the same matter told two ways. The fix round gave fifteen such matters one shape each, checked at the passage; the list is in this world's Open Gaps entry OG-42. One shape in the first reading notes was wrong and was the build thread's error: Jerome's own account of leaving Rome (Apology III.22) does name the month and the port, and the records now say so. Where reviewers disagreed on whether Jerome reads Rome's fall as God's sentence, the build thread opened Ep. 127 sec. 10 and found that he does; the reading was put back as his.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
