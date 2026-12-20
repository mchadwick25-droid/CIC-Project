# ijc full-read fix pass: independent review, round 1, part 3

Reviewer: independent Opus review, round 1

Repo `/home/claude/cic-project`, branch `claude/records-full-read-ijc`, diff `09aa8fc1..2b2fa4e6`. Set: 8 changed term records; the unchanged list for this part is empty.

VERDICT: REVISE (3 blocking, 4 non-blocking; 0 dates to restore)

## Table

| Record | Sentences changed or added | Result |
|---|---|---|
| ijc.term.homoios | informational (4 new sentences for 1), evidential (4 new for 3), 2 loci | Pass with non-blocking (finding 4) |
| ijc.term.homoousios | informational (4 for 1), evidential (4 for 1), translational (1 clause), 3 loci, 2 new entries | Pass with non-blocking (finding 5) |
| ijc.term.imperator-intra-ecclesiam | informational (3 for 2), evidential (5 for 2), 2 loci | Pass |
| ijc.term.martyrium | false_friend 1, informational (5 for 1), evidential (2 for 2), personal (2 for 1), translational (1), 1 new entry | REVISE (finding 1; finding 7 non-blocking) |
| ijc.term.nea-rhome | informational (5 for 1), evidential (2 for 1), 2 loci | Pass |
| ijc.term.presbeia | false_friend 1, informational (4 for 2), evidential (5 for 3), 2 loci | Pass |
| ijc.term.primatus | informational (2 for 1), evidential (5 for 2), translational (2 for 2), 3 loci | REVISE (finding 2; finding 6 non-blocking) |
| ijc.term.tomus | plain_meaning, quick_meaning, use_note.means (one word each), informational (4 for 2), evidential (2 for 2), 2 loci | REVISE (finding 3) |

Front matter in all eight: no confidence mark changed; `use_note.status` is `provisional`; body empty; `use_note.means` one sentence; `not_for` two lines or fewer. No new `sources` entry for `ijc.source.auxentius-letter-ulfila`; the waived homoios entry is unchanged. Every new entry has `source_id`, `locus` and `license: public-domain`, the value every other ijc entry for that source carries (counted: canons-constantinople-381 8, chalcedon-acts 25, augustine-confessions as before). No duplicate entries. No record-talk word in a changed spoken field. "modern" appears only in `false_friend` and `senses.translational` lines (imperator, presbeia, primatus, tomus), which are by design. No new quoted span of 8 or more words in a spoken field.

## Findings

### 1. BLOCKING. ijc.term.martyrium, senses.informational and senses.evidential: Damasus's verses set inside a martyr-shrine sense

Words: informational "At Rome, Jerome tells, Damasus the bishop had a fine talent for making verses. He published many short works in heroic metre." Evidential "Jerome, in his book of famous men, tells of Damasus's gift for verse."

Passage: `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml` lines 41382-41385, ch. CIII: "Damasus, ... bishop of Rome, had a fine talent for making verses and published many brief works in heroic metre. He died in the reign of the Emperor Theodosius at the age of almost eighty." The notice names no martyr, shrine, grave or inscription; the record's own locus says so ("the notice names no martyr, shrine, grave or inscription").

Why: the sentences are each true, but they now stand as the Rome half of what a martyrium is, right after the Milan shrine. Placed there, they tell the hearer that Damasus's verses belonged to the martyrs' shrines. That is the very claim the fixer held (the inscription program), brought back as an implied link. `retrieve_when` still routes "Damasus's building or inscription program" to this record, so the voice will meet these lines on exactly that question. `ijc.quote.jerome-damasus-verses` has `not_for` "a claim that this notice names any inscription, object, or method of proof".

Fix (either one): (a) take the two Damasus sentences out of informational and the Jerome sentence out of evidential, and list for the project lead whether the Jerome entry stays; or (b) keep them and add, right after "heroic metre": "Jerome does not say what the verses were about or where they stood." Also write "meter" for "metre" (finding 7).

### 2. BLOCKING. ijc.term.primatus, senses.evidential: Jerome's verse notice given as a ground of the primacy claim

Words: "Julius's letter is given by Athanasius. Leo's letters and sermons are his own. Jerome tells that Damasus had a fine talent for verse. Not every church took the claim as settled."

Passage: npnf203 lines 41382-41385 as above. Nothing in ch. CIII touches Rome's standing, Peter, or any claim of the see.

Why: the field lists the witnesses for Rome's claim. With "built in stone" and "records the verse inscriptions" rightly held, the Jerome sentence is left standing as if his notice of Damasus's verses bore on the primacy. It does not. That is an added link with no passage under it.

Fix: delete "Jerome tells that Damasus had a fine talent for verse." The `ijc.source.jerome-de-viris` entry then grounds no spoken sentence in this record; list it for the project lead rather than remove it.

### 3. BLOCKING. ijc.term.tomus, senses.evidential: new false limit

Words: "It is the one Tome we tell of, so this one letter shows what a Tome is."

Passages, both inside `ijc.source.canons-constantinople-381` (work: "The Canons of the Second Ecumenical Council ... and the associated creed tradition"), `cic/texts/npnf214_seven-ecumenical-councils.xml`:
- line 14689-14692, Canon V: "In regard to the tome of the Western [Bishops], we receive those in Antioch also who confess the unity of the Godhead of the Father, and of the Son, and of the Holy Ghost."
- lines 15264-15267, the Synodical Letter of 382 (the editor's heading places it in that year): "if you will deign to read the tome of the synod of Antioch, and also that tome issued last year by the Ecumenical Council held at Constantinople, in which we have set forth our confession of the faith at greater length".

Why: the community's own canon speaks of another tome, a statement of the faith sent by a church's bishops. "The one Tome we tell of" is a limit that a vendored text with an in-scope source record contradicts. The Canon V reference is squarely inside the source record's licensed canons; the Synodical Letter is at least "associated", so I rest the finding on Canon V.

Fix: "Leo's letter to Flavian is read among his own letters, and the council's acts tell how the bishops received it. It is the Tome we tell of most, and through it we see what a Tome is. Our canons also speak of a tome sent by the Western bishops." Add to the canons-constantinople-381 locus "Canon V (the tome of the Western bishops, npnf214 lines 14689-14692)" only if that last sentence is kept.

### 4. NON-BLOCKING. ijc.term.homoios, senses.informational: one creed's anathema made the rule for all

Words: "Its creeds set aside the word "substance," since scripture does not use it. ... They also condemned anyone who called the Son unlike the Father."

Passages: `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml` lines 9318-9328 (II.40, Acacius's creed at Seleucia): "a new term has recently been coined by some who assert the anomoion of the Son to the Father: we reject the first two, as expressions which are not found in the Scriptures; but we utterly anathematize the last". The creed read at Ariminum (II.37, lines 8550-8590) and the creed of Constantinople (II.41, lines 9563-9578) name no anomoion; II.41 only anathematizes "all heresies ... opposed to this exposition". The Sirmium creed in Hilary (npnf209 lines 7933-7990) names none either.

Why: "They also condemned" makes one creed's anathema a mark of all of them. The rest of the sentence pair is right and well supported (the substance clauses in II.37, II.40, II.41 and Hilary sec. 11).

Fix: "The creed brought to Seleucia also condemned anyone who called the Son unlike the Father."

The evidential rewrite stands: Hilary "subjoined in full this pestilent and godless blasphemy" (npnf209 line 7933), addressed to the bishops of the Gallic provinces "and to the bishops of the provinces of Britain" from "my place of exile" (lines 7745-7766); refusers "ejected from their sees" (npnf202 lines 8925-8936). Removing "one precious fragment of Homoian self-testimony" was right: Socrates gives the Homoian creeds in full.

### 5. NON-BLOCKING. ijc.term.homoousios, senses.informational: two AD years added

Words: "Constantinople in 381 ruled that the faith of Nicaea must not be set aside, and Chalcedon in 451 declared it pre-eminent."

Passages: Canon I, npnf214 lines 13969-13976 ("The Faith of the Three Hundred and Eighteen Fathers assembled at Nice in Bithynia shall not be set aside, but shall remain firm"); Definition, lines 20215-20222 ("the exposition of the right and blameless faith made by the Three Hundred and Eighteen ... shall be pre-eminent"). Both supported.

Why: the old field had no 381 or 451. Under this pass's rule, years that rest on the editor's or the standard dating stay as they were until the project lead rules; adding new ones runs ahead of that ruling. Nothing false.

Fix: "The council at Constantinople ruled that the faith of Nicaea must not be set aside, and Chalcedon declared it pre-eminent." Or keep the years if the lead rules them voiceable.

### 6. NON-BLOCKING. ijc.term.primatus, senses.translational: who still argues

Words: "Whether that is already "the papacy" in the later sense is a question later tellers still argue over."

Why: the old line said "what traditions still dispute today". The dispute is between churches, not between historians; "later tellers" is this project's name for later historians, so the line now names the wrong party. The field speaks to today's hearer by design, so this is not a horizon failure.

Fix: "Whether that is already "the papacy" in the later sense is a question the churches after us still argue over."

### 7. NON-BLOCKING. ijc.term.martyrium, senses.informational: spelling

Words: "heroic metre". American spelling is "meter". The other Milan sentences stand: Confessions IX.7.16, npnf101 lines 13778-13805, "by a vision make known to Thy renowned bishop the spot where lay the bodies of Gervasius and Protasius ... revealed and dug up and with due honour transferred to the Ambrosian Basilica ... touch with his handkerchief the bier ... they were forthwith opened"; personal sense: "the people's tumultuous joy ... thence was the mind of that enemy ... restrained from the fury of persecuting", the enemy being the "feminine but royal fury" (lines 13780-13808). IX.7 is inside the Augustine source record's license ("Book 9 ch. 7 and Book 8 ONLY").

## Checked and found sound (changed sentences not listed above)

- homoousios: "against those who said there was a time when the Son was not" (npnf214 lines 2418-2427); Eusebius "wrote home to his church to explain the care with which he signed", "Socrates gives his letter" (npnf202 lines 2971-3153, "acquaint you with the caution which has characterized both our examination of and concurrence"); "For two imperial reigns the empire set the word aside" (II.37 lines 8581-8590, 8925-8936; IV.2 lines 12300-12308); "much of the century's argument" is a fair softening (Canon I lists Pneumatomachi and Apollinarians, lines 13971-13976). The removed "every later council in this window defends" was a universal; removal right.
- imperator-intra-ecclesiam: "Tribute is due to Caesar, he said, but the church belongs to God and cannot be Caesar's by right" and "A good emperor seeks the Church's aid and does not refuse it" (Sermon against Auxentius 35-36, npnf210 lines 42645-42666). "The people kept watch in the church, ready to die with their bishop" (Confessions IX.7.15, npnf101 lines 13766-13767). Evidential sentences supported by the same passage plus "There my mother, Thy handmaid ... lived in prayer" (lines 13767-13769). The removed "The emperor may ask what any believer may ask..." is in neither the sermon nor Ep. XX (searched npnf210 for "command", "may ask", "any believer"); the removed "held the building under siege" inverts the sermon, where "The soldiers around, the clash of the arms wherewith the church is surrounded" (sermon 4, lines 42134-42136) and "Armed men surrounded the basilica" (line 42226-42227). Removals right.
- nea-rhome: Canon 3 (npnf214 lines 14398-14400) and Canon 28 (22215-22230: "granted privileges to the throne of old Rome, because it was the royal city ... the city which is honoured with the Sovereignty and the Senate ... rank next after her"). The old "different ground" was wrong; the canon says "actuated by the same consideration". Correct fix.
- presbeia: "It let that throne ordain the chief bishops of the Pontic, Asian and Thracian lands" (Canon 28, lines 22226-22232). "Rome's legates opposed it at the council itself" (Leo Ep. CIV, npnf212 lines 9123-9131, "the legates of the Apostolic See opposed him"). "Leo wrote that by Peter's authority he set it aside" (Ep. CV.3, lines 9258-9265, "by the blessed Apostle Peter's authority we absolutely dis-annul"). Removed etymology ("same root meaning elder"): no vendored passage gives it (searched npnf214 for πρεσβ, 26 hits, none on the root); line 22689 renders πρεσβεῖα "rank", which supports the kept line. Removal is within the pass's standard.
- primatus: "Julius asserted it in writing in 341" (npnf204 lines 23549-23587, "the custom has been for word to be written first to us ... what we have received from the blessed Apostle Peter"); "Leo set it out at length" (Sermon III, npnf212 lines 13440-13470); Canon 28 over the legates' objection (Ep. CIV as above). Holding "built in stone under Damasus" and "records the verse inscriptions" was right.
- tomus: "Leo told the council that his letter to Flavian had laid down the true faith. He asked them to put down every attempt to attack it" (Ep. XCIII.2, npnf212 lines 8538-8548); "judges it to agree with the confession of Peter" (Definition, npnf214 lines 20264-20268, "judging them to be agreeable to the confession of the great Peter"). "defines" for "settles" follows the world's entries 43-45. Ep. XCIII is inside the Leo source record's "surrounding Chalcedon-era correspondence".
- Source scope: every new locus or entry was tested against its source record's `work`. Augustine IX.7.15 and IX.7.16 are inside "Book 9 ch. 7". Hilary secs. 1-2 and 10-11 are inside De Synodis. Socrates I.8, II.37, II.40, II.41, IV.2 are inside the Historia. Julius's letter is inside Apol. c. Ar. 21-35. Leo Sermon III is named in the sermons record. Constantinople Canon I and the Chalcedon Definition are named in their records. No locus reaches outside its record's scope.

## Dates to restore

None. The diff removes or changes no AD year or span. Kept: homoios "for about two decades", "over half a century"; homoousios "in 325", "357 onward", "from 335"; imperator "386"; nea-rhome "330", "381", "451"; presbeia "381"; primatus "341". Added years: see finding 5.

## Rulings on the fixers' unsettled items

- homoios, dates ("for about two decades", "over half a century"): policy; for the project lead.
- homoios, Ulfilas's assent to the creed of Constantinople (Socrates II.41, npnf202 lines 9606-9612): not a spoken sentence now. If added, it is supported as written there ("To this creed Ulfilas bishop of the Goths gave his assent, although he had previously adhered to that of Nicæa"); for the project lead.
- homoousios, dates: policy; for the project lead.
- imperator-intra-ecclesiam, dates: policy; for the project lead.
- imperator-intra-ecclesiam, "modern" in false_friend line 1: by design for `false_friend`; not a finding; the lead's open question.
- martyrium, Rufinus's Apology as a possible source record (npnf203 around line 45585): policy; for the project lead.
- martyrium, the term's primacy scope now unvoiced: policy; for the project lead. Note finding 1 bears on it.
- martyrium, dates (years 312-451): policy; for the project lead.
- nea-rhome, dates ("in 330", "in 381", "of 451"): policy; for the project lead.
- presbeia, "prerogative of honor" in American spelling against "prerogative of honour" (npnf214 line 14399): fair. Only the spelling differs; the words are the canon's.
- presbeia, "modern" in translational: by design; not a finding.
- presbeia, dates: policy; for the project lead.
- primatus, dates: policy; for the project lead.
- tomus, dates: policy; for the project lead.

## Second read of unchanged records

None. The unchanged list for part 3 (`ijc_R3_unchanged.txt`) is empty.

## For the project lead

- Possible widening: none of the fixes in this set rests on an unlicensed passage, so no widening is needed for them.
- Jerome De Viris ch. CIII now grounds no claim about shrines or primacy. Decide whether `ijc.source.jerome-de-viris` stays cited in martyrium and primatus (findings 1 and 2).
- `ijc.term.martyrium` `retrieve_when` still names "Damasus's building or inscription program", which the record no longer speaks to.
- Constantinople Canon V and the Synodical Letter of 382 tell of other tomes (finding 3). The Synodical Letter's place under `ijc.source.canons-constantinople-381` ("the associated creed tradition") is worth a ruling.
- New years in homoousios (finding 5) belong to the open dates question.
- General-knowledge word history in `false_friend` (the presbeia etymology) was held for want of a vendored passage. Whether such linguistic lines need a source is a policy question.

## For the build thread: same fault elsewhere

No fixer's notes in this set name another record with the same fault. Observed while searching, outside the set: `ijc.figure.damasus` line 38 has "the martyr-epigram program" in `floruit`; this rests on the same held claim as martyrium and primatus.

## What was searched

- `git diff 09aa8fc1 2b2fa4e6` for each of the 8 records; each record read whole; each notes file read.
- Source records read for scope: hilary-de-synodis, socrates-he, canons-nicaea, canons-constantinople-381, chalcedon-acts, leo-letters, leo-sermons, augustine-confessions, ambrose-sermo-contra-auxentium, jerome-de-viris, athanasius-apologia-contra-arianos.
- Passages opened at the lines the notes give: npnf202 (2965-3156, 8525-8592, 8920-8940, 9310-9330, 9558-9580, 9600-9614, 12295-12310), npnf209 (7740-7770, 7910-7995), npnf214 (2394-2428, 13965-13978, 14394-14402, 20198-20225, 19992-20002, 20258-20270, 22210-22242), npnf210 (41670-41705, 42640-42668), npnf101 (13740-13810), npnf212 (8494-8560, 9118-9133, 9250-9267, 13436-13472), npnf204 (23545-23590), npnf203 (41376-41392).
- Chapter placement in npnf202 checked by element ids (ii.iv.viii = I.8; ii.v.xxxvii, ii.v.xl, ii.v.xli = II.37, II.40, II.41; ii.vii.ii = IV.2).
- npnf210 sermon range 42065-42700 for "command", "may ask", "any believer", "siege", "surround"; whole npnf210 for "may not command", "any believer", "imperial right".
- npnf214 for "πρεσβ" (26 hits), "tome" and "τόμ"; npnf203 for "tome".
- records/ijc for "inscription", "chancery", "built in stone", "epigram"; license values per source across records/ijc.
- Spoken fields of all 8 records for record-talk words, "modern", "scholar", "today".
- Not checked: no network, no model calls, the engine CLI not run.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 14 revise and 2 pass across the 16 files, with 44 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 1c1f8d56), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `verification_state`, `retrieve_when` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; findings on the unvoiced bodies of unchanged records are left for the project lead; optional points that would add a claim were not added; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/ijc/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Source-record scope. Most of the blocking findings were of one kind: the first pass had grounded a sentence in a passage of a vendored file that the world's own source record does not take in (Confessions outside Book 9 ch. 7 and Book 8; City of God XIII and XVI; Eusebius HE V.24; Leo Letter XVI; Ambrose Ep. LVII; Ammianus XIV and XXI; the editors' prefaces). In the fix round each such `sources` entry and each sentence that stood only on it was taken out; a limit the first pass had rightly softened stays softened; and the passage is listed in the record's notes under "Possible widening for the project lead". Whether any source record should be widened is the project lead's, and is carried in this world's Open Gaps entry for this read.

One thing the build thread did itself after the fix round and before the commit: the spelling gate flagged "metre" in an unquoted sentence of `ijc.contested.damasine-decretals`, and it now reads "meter"; the quoted Jerome text elsewhere keeps its own spelling. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
