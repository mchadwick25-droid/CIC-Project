# don full-read fix pass: review, round 1, part 6

Reviewer: independent Opus review, round 1

Scope: branch `claude/records-full-read-don`, base `bf700a7e`, head `3fa0df13`. Part 6 changed records (8):
`don.term.primas`, `don.term.purity-ministerial`, `don.term.rebaptism`, `don.term.reception-without-reordination`,
`don.term.refusal-of-imperial-legitimacy`, `don.term.schisma`, `don.term.traditor-traditio`,
`don.gravity.church-of-the-martyrs`. Unchanged list for part 6: empty.

VERDICT: REVISE. 8 changed records read; 4 blocking findings, 4 non-blocking findings; 0 dates to restore;
0 unchanged records (the list was empty).

## Records

| Record | Sentences changed (fields) | Result |
|---|---|---|
| don.term.primas | 2 (plain_meaning, senses.evidential) + 2 new sources entries | Pass |
| don.term.purity-ministerial | 3 fields (informational, evidential, translational) + 3 loci | Revise (finding 1) |
| don.term.rebaptism | 4 fields (plain_meaning, informational, evidential, personal) + 3 loci | Pass |
| don.term.reception-without-reordination | 7 fields + 2 loci | Revise (finding 3) |
| don.term.refusal-of-imperial-legitimacy | 9 fields + 2 loci + 1 new entry | Revise (finding 4); non-blocking 3, 4 |
| don.term.schisma | 3 fields + 1 locus + 1 new entry | Pass with non-blocking 1 |
| don.term.traditor-traditio | 2 fields + 2 loci | Revise (finding 2); non-blocking 2 |
| don.gravity.church-of-the-martyrs | 10 places + 2 loci | Pass |

Front matter, all eight: no confidence field changed (the diff touches none); `use_note.status` is provisional in
each; the body is empty in each; each `use_note.means` is one sentence; `not_for` has three or four lines; no
duplicate source entry in any record; each new entry has `source_id`, `locus` and a `license` value
(public-domain) that other don entries for the same source carry. No record-talk word stands in a changed emic
spoken field (searched for survives, reach us, evidence, attested, documented, preserved, record, source, modern,
scholar). "modern" stands only in `false_friend` lines and in the unchanged `senses.translational` of
`don.term.traditor-traditio` ("A modern hearer asks"); per the brief that is the project lead's open question,
not a finding.

## Findings

### Blocking

1. `don.term.purity-ministerial`, `senses.evidential`. Words: "We hear most of his letter as Augustine quotes it,
   clause by clause, in order to answer it." This is the voice saying it lacks what it held. Petilian's letter
   went round among our own clergy: npnf104 line 15364 (Answer to Petilian I.1.1), "a letter, which they said
   that a bishop of the said schism had addressed to his presbyters". The world decision (OG-65, OG-73) is that
   the world never says it lacked what it held and that a Library gap is never voiced as the tradition's own.
   From the voice's own time the line is untrue. Minimal fix: "Petilian, bishop of Constantina, teaches it in
   his own words. He wrote it in a letter to his clergy, and Augustine answered that letter clause by clause."

2. `don.term.traditor-traditio`, `senses.evidential`. Words: "We hear his letter mostly as Augustine quotes it in
   order to answer it." Same fault and same passage as finding 1 (npnf104 line 15364). Minimal fix: "Augustine
   answered his letter clause by clause."

3. `don.term.reception-without-reordination`, `senses.evidential`. Words: "The reasoning behind it we cannot give
   you." False limit, contradicted by an in-scope passage. On Baptism I.5.7 (inside the source record's scope,
   Book I chs. 1 and 5), npnf104 lines 10909-10910: "And what they themselves think that they conferred on those
   persons whom Felicianus baptized in schism, when they admitted them to reconcilation with themselves, viz.,
   not that they should receive that which they did not as yet possess, but that what they had received to no
   advantage in schism, and were already in possession of, should be of profit to them". Augustine reports a
   reason our bishops held. The fixer's softening "We tell little of how ..." in the sentence before is true;
   "cannot give you" is not. Minimal fix: "Augustine says our bishops held that the baptism given in schism was
   real, but did them no good until they came back. We tell little more of how they squared it with the rule."
   (Positive sentence voiced as Augustine's report; On Baptism I.5 is in scope.)

4. `don.term.refusal-of-imperial-legitimacy`, `senses.informational`. Words: "In 361 we asked Julian to let us
   return." Over-removal. The old words "the 361 petition to Julian for the return of confiscated basilicas"
   were removed as an unsupported specific, but an in-scope text supports them. Answer to Petilian (whole work
   in the source record), Book II, ch. 98 (224), npnf104 line 17873: "you sought from the emperor that the
   basilicas should be restored to you", and line 17874, Julian's own words "on the petition of Rogatianus,
   Pontius, Cassianus, and other bishops ... everything should be restored to its former position"; also Book
   II, ch. 93, line 17753: "Julian, who gave you back the basilicas". Optatus II.16 (optatus file line 1065)
   carries the return. Minimal fix: "In 361 we asked Julian to let us return and to give back our churches."
   Add to the `don.source.augustine-answer-to-petilian` locus: "Book II, ch. 98 (224): the petition to Julian
   that the basilicas be restored".

### Non-blocking

1. `don.term.schisma`, sources, new `augustine-answer-to-petilian` locus "Book II, ch. 36 (83): you are heretics
   ...". Section 83 is Petilian's statement (npnf104 line 16569); the cited words "but you are heretics, who, on
   account of charges ... are unwilling to maintain Christian charity" stand in section 84, Augustine's answer
   (lines 16572-16578). Fix: "Book II, ch. 36 (84)".

2. `don.term.traditor-traditio`, `senses.evidential`, "The papers on Felix are the ones Optatus set in the appendix
   to his books", with the new locus "Book I, ch. 14: the documents set in the Appendix". Optatus I.14 (optatus
   file line 183) speaks of the Cirta papers. Of Felix he says only (I.27, line 301) "The Volume of Acts is in
   existence". The sentence also leans toward source talk. Fix: "Optatus, who wrote against us, tells of Felix's
   hearing and says its acts were kept." Locus: "Book I, ch. 27: the clearing of Felix and the volume of acts".

3. `don.term.refusal-of-imperial-legitimacy`, `senses.evidential`, "That together they make one steady refusal is
   our own way of reading them." "steady refusal" sits badly with the same record's informational ("Yet we
   turned to the emperor's power more than once") and translational ("A stance held on balance under repeated
   pressure"). Fix: "That together they make one stance is our own way of reading them."

4. `don.term.refusal-of-imperial-legitimacy`, `senses.personal`, "on why our martyrs fell to the emperor's
   soldiers". The Passio Donati has soldiers (monumenta file lines 500-522, "militum manus", "cohors militum"),
   but not all our martyrs fell to soldiers; Isaac died in prison (OG-32). Fix: "on why martyrs of ours fell to
   the emperor's soldiers".

### Checked and passed (changed sentences)

- primas: "two bishops in many towns" on Letter 43.16 (npnf101 lines 28022-28024, "wherever there were two
  bishops"); "Primian of Carthage heard the case of a bishop of Thubursicubur and condemned him" on Answer to
  Petilian III.34.40 (npnf104 lines 18777-18778, "a colleague of his from Thubursicubur ... was brought before
  Primianus of Carthage, and condemned"); the succession on Optatus I.10 (line 153), III.3 (line 1938).
- purity-ministerial: "those who held it leaned on Cyprian's authority" on On Baptism I.1.1 (npnf104 line 10820,
  "the authority of the blessed martyr Cyprian, which they endeavor to use as a prop"); Cyprian loci checked
  (anf05 lines 37509-37513, Ep. 67.3; 38053-38054, Ep. 69); translational on Answer to Petilian III.34.39 (line
  18775).
- rebaptism: "Nothing was given the first time" on Answer to Petilian I.1.2 (line 15366, "confer what hitherto
  was wanting"); "some Maximianist clergy ... taken back without repeating either rite" on On Baptism I.1.2
  (lines 10831-10838) and Answer to Petilian I.11.12 (line 15521); "Imperial laws, one after another, named the
  practice" on CTh XVI.6 heading "NE SANCTVM BAPTISMA ITERETVR" (Mommsen-Meyer line 88761); the source record
  `codex-theodosianus-book-16` licenses "Book XVI's heading structure", so the new locus is in scope. The held
  causal clause ("the plainest public refusal of the settlement") has no in-scope support; removal warranted.
- reception-without-reordination: "condemned ... Later we took some of them back" on Answer to Petilian III.39.45
  (lines 18842-18844, "condemned by the sentence of a Council of 310 bishops ... were yet again received with all
  honor") and I.10.11 (lines 15514-15516); "Maximian, a deacon" was already there (see For the project lead).
- refusal: "more than once" on Optatus I.22 (lines 255-265, the petition of "the Bishops who adhere to Donatus"
  for judges), I.25 (line 287, the appeal), I.26 (line 291), II.16 (line 1065); "the proconsuls' courts" on
  Answer to Petilian III.39.45 ("quoted in the records of so many proconsuls", "by the order of the judges");
  translational on Optatus I.22-25. Held clause ("not because a council cannot rule ...") has no support;
  Optatus I.22 shows the Roman hearing was asked for by our own side; removal warranted.
- schisma: Optatus I.10 (line 143, "the Sacraments which you and we alike possess"; line 149, "schismatics have
  been cut off, like branches, from the Vine ... like dried wood"; line 153, "you are yourself a schismatic");
  "By about 400 Augustine was calling us heretics too, but for our separation" on Answer to Petilian II.36.84
  and the set wording of OG-25.
- traditor-traditio: Petilian II.8.17 (line 15881, "accounted dead while yet in life"), II.36.83 (line 16569,
  "does but work pollution"); Felix's clearing at Optatus I.27 (line 301).
- church-of-the-martyrs: "Texts of ours carry it, these three among them" (Petilian, Answer to Petilian
  II.90.196, line 17569); "Our worship kept our martyrs' days" on the Passio Donati ch. I (monumenta lines
  247-248, the acts "anniversaria solemnitate leguntur", the sermon's own words, not Mabillon's) and ch. IX
  (line 541, "anniversalis dies religiosa devotione ... celebratur"); Passio Marculi prologue (lines 878-881,
  "semper auribus recitantur"); "on one reading, a bishop of Advocata killed" follows OG-35; Honoratus wounded
  (lines 526-528). Held "It explains the words we used in worship, such as Deo laudes": only the CIL editors'
  note ties the cry to the party (cil8 file lines 43-51), and nothing ties it to the martyrs; removal warranted.

### Consistency

- The Maximianist reception is told one way across rebaptism, reception-without-reordination and primas:
  condemned first, some taken back later, neither rite repeated. Consistent.
- Appeals to the emperor: only refusal-of-imperial-legitimacy in this set counts them; "more than once" is what
  Optatus bears out.

## Matters several records tell (those this set touches)

1. Appeals to imperial power. Optatus I.22 (petition for judges), I.25 (Donatus's appeal; Constantine: "A Bishop
   has thought fit to appeal to us"), I.26 (Donatus asks to return), II.16 (entreaty to Julian); Answer to
   Petilian III.39.45 (the Maximianists before the judges). "three times" is too few; "more than once" is true.
   refusal-of-imperial-legitimacy now says "more than once" in every field. No other record in this set counts.
8. The Maximianists. Bagai's condemnation came first and the reception later (Answer to Petilian III.39.45;
   I.10.11; On Baptism I.5.7). Our rule was to baptize again; no in-scope text says our rule was to ordain again,
   but Optatus II.21 (heading at line 1185, "stripping Bishops of their dignity and submitting them to Penance")
   shows we did not accept the rival's orders, so "We did not ordain them again" against "a hard rule" is fair.
   "310 bishops" stands in Augustine's own text (Answer to Petilian III.39.45, line 18842). "Bagai" as the
   council's place stands, in scope, only in NPNF editors' notes (npnf104 lines 10909, 15507, 18844) and an
   editor's bracket in Letter 173 (npnf101 line 53075; that letter is not among the two read); Optatus III.4
   (line 1838) names the town ("Donatus of Bagaia") but not the council. "Cebarsussi" stands in no in-scope
   ancient text (NPNF note at npnf104 line 10836; out-of-scope Latin in Contra Parmenianum and Contra
   Cresconium). The Bagai decree is quoted in scope (Answer to Petilian I.10.11, lines 15514-15516); the
   Cebarsussi sentence is not. Maximian "the deacon": Letter 185.17 (npnf104 line 19493, outside that record's
   licensed use) and NPNF notes (npnf101 line 28362; npnf104 line 10836). Records here that use the names:
   primas `senses.informational`, reception-without-reordination plain_meaning, informational, quick_meaning.
   Left for the project lead (see Rulings).
10. Deo laudes against Deo gratias: only the CIL editors' note (cil8 file lines 45-51) carries the contrast.
    church-of-the-martyrs now says nothing of the contrast. Agreed.
11. Passio Donati. Ch. I (lines 247-248): the martyrs' acts are read at the yearly feast; ch. IX (line 541): the
    day is kept with devotion; ch. VIII (lines 533-537): the dead were killed and buried inside the basilica and
    their memory is kept there. church-of-the-martyrs ("the annual commemoration at the grave on the appointed day,
    the account read aloud") is borne out. Hands stretched out, eyes closed: line 521 ("ad Dominum extensas") and
    line 533 ("clausis admodum oculis"); no record here says kneeling.
12. Persecutions: church-of-the-martyrs says "New waves" and "more than one persecution"; the sermon names an
    earlier persecution "Caecilianensis" (lines 536-537). No count is given here; consistent.
13. Julian: see blocking finding 4. Answer to Petilian II.98.224 supports the basilicas; Optatus II.16 supports
    the return. Both are true.
18. Petilian's words: the 411 acts have him speak, so his words are not known only inside Augustine. No record
    here says "only". purity-ministerial and traditor-traditio say his letter is heard "mostly"/"most" through
    Augustine (findings 1 and 2: wrong on OG-73 grounds, not on the count).

## New citation of an opponents' text in an emic record (this set)

- `don.term.primas`, new `don.source.augustine-donatist-correspondence` entry (Letter 43.16 and 43.26). Inside
  scope: the source record covers Letters XLIII and LXXXVII as read, licensed "for the broader Donatist-Caecilianist
  exchange". The sentences resting on it ("two bishops in many towns"; Maximian ordained against Primian, and
  Primian cleared by our bishops) are plain facts our side would tell first-hand, not Augustine's judgments voiced
  as ours. The entry is useful: it is the only in-scope basis given for the "many towns" change and for the
  informational sense's rival ordination. Not needed for any judgment.

## Dates to restore

None. No AD year or span was removed or changed in this set's diffs. (`don.term.schisma` added "By about 400",
which follows the set wording of OG-25.)

## Rulings on the fixers' unsettled items

- primas, "We do not set out for you the rules of the office or the full reach of its powers.": fair. It names
  its question and claims no lack; Optatus I.18-19 tells consecrations, not rules of the primacy.
- primas and reception-without-reordination, place names "Cebarsussi" and "Bagai" (council): unsupported within
  scope as names (see Matter 8); the events are supported. Minimal true wording if the lead keeps the scope:
  "Maximian was set up as a rival primate against Primian, and a council of 310 of our bishops condemned him."
  Many don records use the names, so this is a policy question; listed for the project lead.
- primas, purity-ministerial, rebaptism, reception, refusal, traditor-traditio, church-of-the-martyrs: dates
  (393, 394, 311/312, 303, 314, 313, 361, 390s, 439, 347-348, use_note.years): stay under the dates rule.
- purity-ministerial, "modern" in `false_friend`; traditor-traditio "A modern hearer asks" in translational:
  project lead's open question; not ruled.
- rebaptism, the `cyprian-de-unitate` locus not re-read: the `prior_sense` claims stand on the Cyprian Epistles
  (anf05 lines 38183-38184, "not re-baptized among us, but are baptized") and the Seventh Council (lines
  57260-57263, Adelphius of Thasvalte). Supported.
- church-of-the-martyrs, "Words cut in stone at Bagai": stretch, small. The only carrier is the vendored file's
  provenance header (cil8 file line 43, "found on two pillars near Bagai itself"). Minimal fix: "Words cut in
  stone near Bagai and elsewhere carry the Deo laudes acclamation" (description and manifestation).
- schisma "By about 400": fair; OG-25 set wording; Answer to Petilian II.36.84.
- Build fields (primas, schisma, reception, church-of-the-martyrs `divergence_note`): see For the project lead.
- Widenings (rebaptism CTh XVI.6 law texts and Boyd; reception Contra Cresconium on Cresconius's account and
  Letter 185.17; refusal Contra Cresconium III-IV): policy; for the project lead.

## Second read of unchanged records

None: the part 6 unchanged list is empty.

## For the project lead

- Scope of the council place names "Bagai" and "Cebarsussi" and of Maximian "the deacon" (Matter 8). They rest
  in scope only on NPNF editors' notes and brackets; the Latin that names them lies in Contra Parmenianum and
  Contra Cresconium, licensed for presence only.
- Possible widenings named by the fixers: CTh XVI.6 law texts (theodosianus-16 file from line 88761; the
  latinlibrary file has no source record); Boyd on the rebaptism edicts (boyd file lines 7000-7027); Contra
  Cresconium on Cresconius's account of the Maximianist reception (pointed to by npnf104 line 10353); Letter
  185.17 (npnf104 lines 19493-19496) on the Maximianist case.
- Build fields now out of step with corrected spoken fields (left by rule): `don.term.reception-without-reordination`
  divergence_note ("No Donatist statement of why the Bagai council decided as it did survives at all"; On Baptism
  I.5.7 reports one); `don.term.schisma` divergence_note (says no vendored passage is cited; one now is);
  `don.term.primas` divergence_note (Monceaux remark); `don.gravity.church-of-the-martyrs` divergence_note
  (ranking "escapes the hostile-mediation problem"); `don.term.reception-without-reordination` use_note.years
  393-398.

## For the build thread: same fault elsewhere

- `don.gravity.rebaptism-boundary-marking`, spoken description: "We have his letters only inside a hostile text."
  Same fault as findings 1 and 2 (OG-73), and "only" is contradicted by the 411 acts (Matter 18).
- `don.contested.rigor-against-reception`, `concedes`: "No account of the Bagai council from this communion's
  own side survives beyond the decree Augustine quotes". Contradicted in part by On Baptism I.5.7 (npnf104
  lines 10909-10910), as in finding 3; also record talk ("survives").

## What was searched

- Diffs `git diff bf700a7e 3fa0df13` for all eight records; each record read whole; each notes file read.
- Source records read for scope: augustine-donatist-correspondence, augustine-answer-to-petilian,
  augustine-on-baptism-against-the-donatists (and twin), cyprian-epistles, codex-theodosianus-book-16,
  mommsen-meyer-theodosiani-libri-xvi, boyd-ecclesiastical-edicts-theodosian-code, both Letter 185 records,
  passio-donati-sermon, passio-marculi, passio-isaac-et-maximiani, both Optatus records,
  optatus-appendix-of-documents.
- Passages printed: npnf101 28000-28040, 28355-28372, 53050-53080; npnf104 10808-10840, 10900-10912,
  15362-15369, 15500-15523, 15749-15752, 15786-15789, 15880-15884, 16566-16580, 17750-17754, 17862-17876,
  18535-18538, 18765-18782, 18842-18846; optatus 141-155, 169-171, 179-184, 231-237, 255-265, 277-301,
  1063-1077, 1836-1839, 1898-1905, 1935-1944; anf05 37505-37514, 38050-38055, 38182-38185, 57259-57264;
  monumenta-vetera 1-30, 120-135, 225-262, 495-560, 875-886; theodosianus-16 88755-88770; cil8 40-52.
- Text searches across cic/texts: "Bagai/Bagaï/Cebarsussi/Cabarsussi/310 bishops" (all files; npnf, optatus
  in detail); "reordain/ordained again/re-ordain" (npnf104, npnf101, optatus); "shav/degrad/penance" (optatus);
  "Julian" (npnf104); "Constantina/Cirta" (npnf104). Across records/don: "Augustine quotes", "we hear ...
  letter", "cannot give you" (for same fault elsewhere).
- Not checked: Contra Cresconium Latin for Cresconius's account (outside scope; no lines pinned); the
  cyprian-de-unitate passage (not needed: other passages carry the claim).

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 19 revise and 1 pass (part 8) across the 20 files, with 79 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 5e6a07e4), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `retrieve_when`, `narrative_tier_justification` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left, because those fields speak to today's hearer by design; optional points that would add a claim were not added; and the names "Cebarsussi", "Bagai", "310" and "the deacon Maximian" stay wherever they stood before this pass, because they rest on editors' notes or on texts this world's source records do not take in, and whether they may be voiced is the project lead's question. Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/don/` says, under "Round 1 review fixes", what was applied as worded, applied in other words, or declined, and why.

Matters several records tell. Many of the findings were one fault in several records: the same matter told two ways. The fix round gave twenty such matters one shape each, checked at the passage (appeals to the emperors, Tyconius, Macrobius's letter, the Gesta apud Zenophilum, the count at the meeting of 411, the name agonistici, Cirta, the Maximianists, the sermon on the Carthage dead, Marculus, the Acts of Saturninus, Petilian, Donatus, and how a limit is said). The list is in the tracker entry OG-74.

Source-record scope. The source record itself decides what a world may use from a vendored file. `don.source.augustine-contra-epistulam-parmeniani` is licensed for the Maximianist schism's conciliar sentences as Augustine quotes them and for Parmenian's own position; Augustine's praise of Tyconius's argument is not voiced as ours. A new sentence or `sources` entry that stood only on an out-of-scope passage was taken out; a limit the first pass had rightly softened stays softened; the passage is listed in the record's notes as a possible widening for the project lead.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
