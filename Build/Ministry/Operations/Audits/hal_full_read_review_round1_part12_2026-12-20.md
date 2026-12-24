# hal full-read fix pass: independent review, round 1, part 12

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-hal`, HEAD `bbdb13a8`, base `3a71d46a`. Line numbers are in
`cic/texts/npnf206_jerome-principal-works.xml` unless another file is named.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 4 non-blocking; 0 dates to restore; 8 changed records, 0 unchanged records in this part)

## Changed records

| Record | Sentences or items changed | Result |
|---|---|---|
| hal.demo.women-own-words | exchange[1] 3 sentences rewritten, 1 split; 1 locus changed; 4 sources added; body emptied | Pass with non-blocking findings 1 and 2 |
| hal.limit.f5-enslaved | statement 1; why_sources_cannot_answer 1 passage; 1 locus; status | Pass; non-blocking finding 4 (review field) |
| hal.limit.f5-material-remains | statement 1 added; means; not_for 1; why_sources_cannot_answer 1 clause; 1 locus; status | Pass |
| hal.limit.f5-women-own-words | statement 2; why_sources_cannot_answer 3; means; 2 loci; 1 source added; status | Pass with non-blocking finding 1 |
| hal.limit.martyrdom | statement 3; means; not_for 1; why_sources_cannot_answer 2; 1 locus; 1 source added; status | Pass |
| hal.contested.chronology | claim 1 word; held_against[4]; not_for 1; 1 source added; status | Pass with non-blocking finding 3 |
| hal.contested.ep46-authorship | means 1 clause; status | Pass |
| hal.contested.hebrew-fluency | concedes 1; 1 locus; 1 source added; status | Pass |

All eight bodies are empty. No confidence mark moved. Every record with a `use_note` now reads
`status: provisional`. Each changed `means` is one sentence. No `not_for` has more than four lines.
No record has two entries for one source, every entry has `source_id` and `locus`, and every license
line reads `public-domain`, which is what every other hal entry for these sources carries.

## Findings

1. NON-BLOCKING. hal.demo.women-own-words, exchange[1].text, and hal.limit.f5-women-own-words,
   statement: "Eustochium and the younger Paula told the pope what they had suffered". Ep. 137,
   lines 28470-28472: "have deplored to me the ravages, murders, fires and outrages of all kinds,
   which they say that the devil has perpetrated in the district belonging to their church".
   Lines 28490-28494: "These ladies tell me that up to the present they have been in a state of
   too great apprehension to complain of what they have already suffered. I should judge more
   gravely of the matter had they spoken to me concerning it more freely than they have." "Told
   the pope what they had suffered" reads as a full account. Innocent says they held back from
   complaining of what they suffered. Minimal fix in both records: "Eustochium and the younger
   Paula told the pope of the ravages in their district."

2. NON-BLOCKING. hal.demo.women-own-words, exchange[1].text (the split sentence): "She did it not
   for argument's sake, he said, but to learn what could be said against every answer." Ep. 127
   sec. 7, lines 26168-26170: "not, however, for argument's sake but to learn the answers to those
   objections which might, as she saw, be made to my statements." She sought the answers to
   possible objections, not what could be said against "every" answer. The words came over from
   the old sentence; the fixer split it without testing them. Minimal fix: "She did it not for
   argument's sake, he said, but to learn how to answer the objections that might be raised
   against what he said."

3. NON-BLOCKING. hal.contested.chronology, held_against[4] (new words) and the new
   hal.source.jerome-ep127 locus: "Marcella learned of Antony, then still alive, from
   Athanasius's priests and later from Peter". Ep. 127 sec. 5, lines 26087-26092: "It was from some
   priests of Alexandria, and from pope Athanasius, and subsequently from Peter ... it was from
   these that Marcella heard of the life of the blessed Antony, then still alive". The rewrite
   drops Athanasius himself as one who told her and turns "priests of Alexandria" into his
   priests. Minimal fix: "from priests of Alexandria, from Athanasius himself, and later from
   Peter". Line range 26084-26097 is right (sec. 5 begins at 26084).

4. NON-BLOCKING. hal.limit.f5-enslaved, why_sources_cannot_answer (a review field, not voiced).
   (a) "The senatorial households" was kept. "Senator" in npnf206 stands only in the editor's
   prolegomena and headnotes or in unregistered letters (lines 1163, 1291, 15222, 16651, 17457);
   no registered passage calls Paula's or Marcella's family senatorial. Ep. 108 sec. 1 and Ep. 127
   speak of noble birth. (b) "Ep. 127 sec. 3, the maids of Marcella's large house": lines
   26040-26043 say "such monks and clergy as the needs of a large house required her to interview
   ... the levity of the maids speaks ill for the mistress", a maxim about her train, not a line
   about her household's maids. (c) "Ep. 107 sec. 11, the slaves of Laeta's household" is listed as
   if Laeta's were Paula's or Marcella's household. Minimal fix: "The noble households at the
   center of this world, Paula's and Marcella's, included enslaved and dependent people (Ep. 108
   secs. 2 and 6). Laeta's household had slaves too (Ep. 107 sec. 11)." Drop the Ep. 127 sec. 3
   clause or call it a maxim.

No other faults. Every new or changed sentence below was opened at its passage:
- demo and f5-women-own-words: "Marcella wrote Jerome her questions" stands on Ep. 41 sec. 4
  (div v.XLI; sec. 4 begins at line 8355), lines 8377-8380, "you have written, not because you
  have been disturbed by their cavils, but only to learn my opinion about them". Ep. 41 is
  registered by hal.source.jerome-marcella-letters (v.XXIII-v.XLIV). "It is his letter that tells
  it" is true of Ep. 137. "After the attack on our house": Ep. 139, lines 28596-28600, "As for our
  house ... completely destroyed by the onslaughts of the heretics". "A memorial, written in her
  praise and for her daughter's comfort": Ep. 108 sec. 2, lines 20865-20866, "for whose comfort
  this sketch is made"; sec. 34, lines 22190-22192.
- f5-enslaved statement: Ep. 108 sec. 2, lines 20861-20864, and sec. 6 (begins 20949), line
  20963, "her servants". The scoping to "our own households" is right: Life of Malchus (div
  vi.iii, registered by hal.source.jerome-vita-malchi), lines 31226 and 31249, tells a monk's
  slavery as from his own mouth. Searched Ep. 108 (20791-22300) for servant, maid, slave,
  eunuch, attendant, freedman: none named or given speech.
- f5-material-remains statement and means: Ep. 108 sec. 14 (begins 21370), lines 21407-21410,
  "build the requisite cells and monastic buildings, to say nothing of a guest house"; sec. 30
  (begins 22112), lines 22131-22133, "buried beneath the church and close to the cave of the
  Lord"; sec. 34 (begins 22187), lines 22193-22195, "I have cut an inscription on your tomb".
  The second inscription "In front of the cavern" stands at lines 22216-22231.
- martyrdom statement: Ep. 108 sec. 32 (begins 22159), lines 22160-22163, "your mother has now
  after a long martyrdom won her crown. It is not only the shedding of blood that is accounted a
  confession: the spotless service of a devout mind is itself a daily martyrdom." "Whom Jerome
  called heretics": Ep. 139, line 28600. The dead: Ep. 137, lines 28470-28471 ("murders") and
  28481-28482 ("their relations murdered and dead"); 28473 "they have left untold the name".
  Why field: Ep. 139, lines 28570-28572 ("we shall be glad freely to shed our blood"); Ep. 127
  sec. 13, lines 26353-26358 ("When the soldiers entered she is said to ... scourged her and beat
  her with cudgels"); sec. 14, line 26376 ("After a few days she fell asleep"). The limit "we
  tell no martyr's death of our own" is true: Ep. 127 (25931-26390) and Ep. 39 use "martyr" of
  no member of the circle.
- hebrew-fluency: Ep. 108 sec. 27 (begins 21997), lines 22017-22018, "beginning as a young man
  have with much toil and effort partially acquired the Hebrew tongue". De viris 135
  (npnf203, div v.iii.cxxxvii, chapter heading at 41784, text begins 41786), lines 41809-41810,
  "I translated the New Testament from the Greek, and the Old Testament from the Hebrew". The
  locus no longer claims an "account of his formation", which the works-list does not give.
- ep46-authorship means: "held to be Jerome's own" matches decision OG-30 and the record's own
  `not_for`.
- chronology claim: "handed down" became "given", which closes the OG-41 near-form.

Removals. None warranted a finding. "They wrote - questions, letters, a report of the attack"
(demo, f5-women-own-words) is contradicted by Ep. 137 as above. "For years" (demo) has no passage.
"Belongs to an earlier age of the church" (martyrdom) has no vendored passage on Pliny. "Our only
violent deaths" (martyrdom means) is contradicted by Ep. 127 sec. 13. "Fabiola's" household
(f5-enslaved) is shown by no passage. "Letters and prefaces alone" (f5-material-remains) was
too narrow. No supported, rich statement was thinned.

## Consistency

- Within the set: demo.women-own-words and limit.f5-women-own-words tell Marcella's writing and
  the women's word to Innocent the same way (finding 1 applies to both). martyrdom and the two
  women records all say "our house", not "monasteries", and none says "burned", "wrote" or
  "their letter".
- Matter 3 (the attack): registered passages bear out "our house" (Ep. 139, line 28596) and
  "heretics" (line 28600). "Monasteries", "pillaged and partially burned" and "the Pelagians"
  stand only in the Ep. 135 headnote (lines 28391-28394) and the Ep. 137 endnote 3888 (line
  28476, "supposed to have been instigated by Pelagius"). Jerome's last letter (npnf101 Ep. 202,
  registered by hal.source.augustine-letters, lines 54160-54166) speaks of "the heresy of
  Celestius" and that its holders "hated us", but it does not tie them to the attack. "Fellow
  Christians" (martyrdom) is fair: Innocent places the crime "in the pale of your church" (line
  28488). No record in this set says "Pelagian".
- Matter 4 (Marcella): no record in the set names a house of hers as the place of study. demo now
  says "disputes on scripture brought to her". "Aventine" stays in hal.contested.chronology
  held_against[4] and not_for (etic, not voiced). It stands in npnf206 only in the editor's
  prolegomena (line 1170), the Ep. 23 headnote (line 7079) and unregistered Ep. 47 (line 9224).
  Listed for the project lead.
- Matter 5 (the sack): martyrdom's why field says "a few days after" and "said to", as Ep. 127
  secs. 13-14 say. No "Goths", "Alaric" or "judgment" in this set.
- Matter 11 (the women's words): Ep. 137 bears out "told", never "wrote". Ep. 41 sec. 4 bears
  out that Marcella wrote to Jerome to learn his opinion. hal.limit.f5-women-own-words keeps "The
  one letter sent in their names reads in Jerome's own style", which says a little more than the
  decided wording "is held to be Jerome's own work" (OG-30). It was not changed in this pass and
  rests on the editor's headnote (lines 8735-8736, "Jerome writes to Marcella in the name of Paula
  and Eustochium"). Listed for the project lead, not as a finding.
- Matter 13 (names): "senatorial" (finding 4). "Baranina": see the ruling on hebrew-fluency.
- Matter 14 (Hebrew): hebrew-fluency now says "partially acquired" from Ep. 108 sec. 27, in line
  with OG-17 and OG-18. Its held_against names Megan Hale Williams and a year 2006 in an etic
  field; the claim itself carries no scholar, no "modern" and no year after 420.

## Dates to restore

None. The diffs remove or change no AD year or span. In hal.contested.chronology the `not_for`
line "the 360s-370s Aventine household dating" became "any decade for the Aventine household's
start"; that change matches the claim's own "from the 340s" (OG-12) and was not made because the
decade rests on an editor. held_against[4] still names both decades. "416" stays in martyrdom.

## Rulings on the fixers' unsettled items

- demo.women-own-words, participant turn "where your record has them": visitor speech, not the
  voice. Left as it is.
- f5-enslaved, Ep. 107 and Ep. 127 named in a review field without `sources` entries: no voiced
  sentence rests on them. Policy only (see finding 4 for the wording).
- f5-enslaved, desert-romances in nearest_material: policy; for the project lead.
- f5-material-remains, archaeology wording in why_sources_cannot_answer: review field, no passage
  either way; for the project lead.
- f5-material-remains, hal.core.hieronymian "Beyond the texts, I cannot point you to anything we
  built or made that can be tied to these communities" (its present wording): FAIR. The tomb
  inscription and the buildings are known from Ep. 108 secs. 14, 30 and 34, which are texts.
- f5-women-own-words, archive words in why_sources_cannot_answer: review field; policy.
- martyrdom, "416" against the editor's 417 (headnotes, lines 28394, 28415, 28462): dates rule;
  stays. For the project lead.
- chronology, the claim's years and held_against[0] (Kelly, Rebenich): rest on no ancient vendored
  text; dates rule; for the project lead.
- chronology, held_against[3] "Jerome's death DAY (30 September) descends from liturgical feast
  tradition and Prosper's chronicle": UNSUPPORTED in the vendored files and against the vendored
  editor, whose prolegomena (lines 1769-1770) say "The Chronicle of Prosper of Aquitaine gives
  September 20, 420, as the day of his death". The prolegomena are the editor's and registered by
  no source record, so this is for the project lead with the dates question. A true wording if he
  wants one: "Jerome's death day comes from later tradition, not from a letter of his time; the
  vendored edition's editor reads Prosper's chronicle as giving September 20."
- chronology, concedes years (Blaesilla 384 and the rest): editor's years; dates rule; stays.
- ep46-authorship, years 386 to 404: editor's headnote date (line 8740); dates rule; stays.
- hebrew-fluency, "Baranina": the fixer's account is WRONG. The name is not only the editor's and
  unregistered Ep. 84. Jerome's own Apology I.13 (npnf203, div vi.xii.i.xiv, registered by
  hal.source.jerome-apology-rufinus, div vi.xii), lines 51609-51611: "for having said that I had a
  Jew named Barabbas for my teacher. I do not wonder at your writing Barabbas for Baranina". So
  "Baranina" may be told as the name Jerome gives his teacher, and "Barabbas" as Rufinus's form of
  it. No record in this set uses either name, so there is nothing to change here. The claim's
  "named Jewish teachers" is SUPPORTED by this passage and Rufinus's Apology (npnf203, div
  vi.xi.iii.xvi, line 49454).

## Second read of unchanged records

The unchanged list for this part (`hal_R12_unchanged.txt`) is empty. No record was second-read.

## For the project lead

- Dates (all kept): chronology claim and held_against (c. 347, 30 September 420, Eustochium 419,
  Fabiola 399, "from the 340s", c. 331 Kelly); chronology concedes sequence years; martyrdom
  "416" against the editor's 417; ep46 years 386 to 404. The vendored editor gives Jerome's birth
  as 345 (lines 974, 2549), Eustochium's death as 418 (lines 1762-1763) and Prosper's day as
  September 20 (lines 1769-1770).
- "Aventine" in hal.contested.chronology held_against[4] and not_for, and in the `work` line of
  hal.source.jerome-ep127: editor and unregistered Ep. 47 only.
- "Reads in Jerome's own style" (hal.limit.f5-women-own-words statement) against OG-30's "is held
  to be Jerome's own work".
- Etic contested fields name scholars ("Nautin", "Cain", "the scholarly consensus" in
  ep46-authorship; "Megan Hale Williams" in hebrew-fluency; "Kelly", "Rebenich" in chronology) and
  "modern reconstruction". By design these are etic; whether the voice may ever read them out is
  a policy question.
- ep46-authorship concedes keeps "the women's own surviving voice" in an etic field.
- Possible widening: none from this set. No new sentence or `sources` entry rests on an
  unregistered passage.

## For the build thread: same fault elsewhere

- hal.story.attack-416 `text` (line 42): "We tell the women's report only as the pope gave it."
  The telling now says "told"; "report" is weaker than "letter" but still reads as a written
  account. Suggest "We tell what the women said only as the pope gave it."
- hal.core.hieronymian `thinness`: "I can give you their report only as he tells it." Same
  suggestion.
- The phrasing in finding 2 likely also stands in hal.quote.dispute-to-learn and
  hal.story.marcella-standing (both cited as its nearest material); check them against Ep. 127
  sec. 7, lines 26168-26170.

## What was searched

- `git diff 3a71d46a bbdb13a8` for all eight records; each record read whole in the working tree;
  each notes file in `records_full_read_2026-12-20/hal/`.
- Source records' `work` and `edition` lines for jerome-marcella-letters, jerome-ep127,
  attack-letters-416, jerome-ep108, jerome-vita-malchi, jerome-de-viris, jerome-apology-rufinus,
  augustine-letters, jerome-augustine-letters.
- Every new or changed locus printed and its division start checked: Ep. 41 (v.XLI, line 8270;
  sec. 4 at 8355), Ep. 108 section starts (20809 to 22233), Ep. 127 section starts (25946 to
  26376), Ep. 135-139 (28385-28600), De viris 135 (npnf203 41782-41812).
- License values for every hal `sources` entry naming these source ids, at HEAD and at base
  (all `public-domain`).
- npnf206 searched for "senator"; all vendored texts for "Aventine"; npnf203 for "Barabbas" and
  "Baranina"; Ep. 127 and Ep. 39 for "martyr" and "confess"; Ep. 108 for servant, maid, slave,
  eunuch, attendant, freedman; Marcella letters 23-44 for "you have written", "you ask", "your
  letter"; Ep. 59 opening (its "letter not preserved" is the editor's headnote); hal records for
  "report", "wrote to Innocent", "their letter", "only violent", "no martyr", "never
  individuated".
- npnf101 Ep. 202, lines 54150-54167; npnf206 prolegomena lines 972-976, 1758-1772, 2547-2551.

## Disposition

Written by the build thread after the review, 2026-12-24. Round 1 returned 10 revise and 7 pass with non-blocking findings across the 17 files, with 18 blocking findings and three dates to restore. The fix round was run twice: the first set of editors was cut off partway on 2026-12-20, and a second set on 2026-12-24 checked every edit already in the tree against its passage and completed the rest. Every blocking finding, every non-blocking finding that named a concrete fix and every ruling that found a spoken sentence faulty was applied, applied in other words that are true to the passage, left for the project lead by rule (`name`, `names`, `dates`, `floruit`, `use_note.years`, `divergence_note`, `speaker_or_author`, `retrieval.retrieve_when`, `status`, `relations`, `formation_confidence`, and every "For the project lead" item), or declined with the lines that show why. The declines: part 8 findings 1 and 4 and part 14 findings 1 and 3 (the reviewer's line ranges were one line off, and the ranges in the records are exact), and part 12's item on the scholars named in an etic field of `hal.contested.ep46-authorship`. The three dates were put back as they stood ("for decades" in `hal.term.epistula`, "in 385" in `hal.gravity.marcella-authority`, "We were born after the great council" in `hal.dw.was-jesus-god`). Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/hal/` has a section "Round 1 review fixes".

Matters several records tell. Many findings were one fault in several records: the same matter told two ways. The fix round gave fifteen such matters one shape each, checked at the passage; the list is in this world's Open Gaps entry OG-42. One shape in the first reading notes was wrong and was the build thread's error: Jerome's own account of leaving Rome (Apology III.22) does name the month and the port, and the records now say so. Where reviewers disagreed on whether Jerome reads Rome's fall as God's sentence, the build thread opened Ep. 127 sec. 10 and found that he does; the reading was put back as his.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
