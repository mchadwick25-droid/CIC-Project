# Review of the don full-read fix pass, round 1, part 11 (2026-12-20)

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-don`, HEAD `3fa0df13`, base `bf700a7e`. Changed set:
`don.figure.axido-and-fasir`, `don.figure.caecilian`, `don.figure.constantine`,
`don.figure.isaac-and-maximianus`, `don.figure.isaac`. Unchanged set: `don.figure.donatus`,
`don.figure.emeritus`, `don.figure.felix-of-aptungi`.

VERDICT: REVISE. Blocking 1, non-blocking 2, dates to restore 0.

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| don.figure.axido-and-fasir | divergence_note (2 sentences, one removed), sources[0].locus; body emptied | Pass |
| don.figure.caecilian | divergence_note (1 sentence split and corrected), sources[2].locus; body emptied | Pass, 1 non-blocking |
| don.figure.constantine | bridge_line (2 new sentences), divergence_note (2 new sentences), new Optatus sources entry; body emptied | Revise, 1 blocking |
| don.figure.isaac-and-maximianus | bridge_line (2 new sentences), divergence_note (one phrase), sources[0].locus; body emptied | Pass, 1 non-blocking |
| don.figure.isaac | bridge_line s1, divergence_note (one phrase), sources[0].locus; body emptied | Pass |

## Findings

1. BLOCKING. `don.figure.constantine`, `bridge_line`, new words: "When the bishops he named ruled
   against us, Donatus appealed to him again. Years later he asked what the emperor had to do with the
   church."
   - Passages. Optatus I.24-25 (cic/texts/optatus_against-the-donatists.txt, lines 279-287) names the
     man condemned at Rome only as "Donatus": "the case of Donatus and that of Caecilian were brought
     forward" (line 279); "Yet Donatus thought well to appeal" (line 285). The retort is Optatus III.3,
     "Donatus of Carthage" (line 1896): "'What has the Emperor to do with the Church?'" (line 1904).
   - Why. The pronoun "he" makes the appellant at Rome and Donatus of Carthage one man. That is a new
     identity link. Optatus assumes it, but our own bishops denied it at the Conference of 411. The
     vendored acts (cic/texts/pl11-zeno-optatus-collatio-carthaginiensis_migne.txt, lines 116293-116297)
     read: "Prosecutio Donatistarum, qua dicunt alium ... fuisse Donatum" and "Catholicorum ad ista
     responsio, quod in actis Miltiadis Donatus Casensis evidenter expressus sit." The record speaks as
     "our side", so it now voices as ours an identification our side disputed. The divergence_note's new
     words ("Donatus appealed to him again") make no such link and stand. The sibling record
     `don.dw.the-emperor-and-the-church` tells the same facts without the link ("We asked Constantine for
     judges, and we appealed to him again", lines 85-86).
   - Minimal fix: "The emperor our side petitioned in 313. When the bishops he named ruled against us,
     our side appealed to him again. Years later Donatus, our bishop at Carthage, asked what the emperor
     had to do with the church."

2. NON-BLOCKING. `don.figure.isaac-and-maximianus`, `sources[0].locus`, new words "lines 1380-1935".
   - Passage. cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, line 1380 "Incipit Passio SS,
     Martyrum Isaac et Maximiani"; lines 1930-1932 "Explicit (8) epistola beatissimi martyris Macrobi ad
     plebem. Karthaginis de passione martyrum Isaac. et Mazimiani. Deo gratias, amen."; line 1935 "ANNO
     DOMINI 348 aut 249." opens the next item ("EX CONCILIO CARTHAGINENSI", line 1936).
   - Why. The range starts right and holds every cited word (crown in the cup, lines 1462-1472, and the
     name read as a victim's, lines 1586-1587, both checked), but its end runs three lines into the next
     document's heading.
   - Minimal fix: "lines 1380-1932".

3. NON-BLOCKING. `don.figure.caecilian`, `sources[2].locus`, new words "lines 326-349".
   - Passage. Same file, line 326 "Il. Res apud Carthaginem gesta est Czeciliano Eu-" (the naming);
     lines 341-344 houses surrounded, sacraments profaned, "conventicula sacra fiunt, luculenta convivia";
     lines 349-350 "Basilica in / popinam, ne turpius dicam, cunversa ost."
   - Why. The naming of Caecilian and the seizure stand inside the range, so the locus is usable. The
     basilica turned into an eating house ends one line past it (line 350). The fixer's notes give the
     same words as "lines 344-347", which is wrong; they are at 349-350.
   - Minimal fix: "lines 326-350".

Checked and sound in the changed records (no finding):
- `don.figure.axido-and-fasir` divergence_note: "no Donatist petition text stands at that locus" is
  true. Optatus III.4 (lines 1996-2016) is his own chapter, "IV. An account of violent deeds done by
  Donatists against Donatists" (line 1996); "called Axido and Fasir 'Captains of the Saints'" (line 2002);
  "the priest Clarus" (line 2010). Locus range 1996-2016 begins on the chapter heading and holds the
  cited words. The removed sentence ("The passage has not been read directly ...") was build talk and
  is now untrue. Body emptied as required.
- `don.figure.caecilian` divergence_note: the sermon names him as pressing on the deed, "Caeciliano ...
  tunc instante" (lines 326-327). The old "only inside those same writers' refutations" was a false limit
  against a source the record already cited. Fixed correctly.
- `don.figure.constantine` divergence_note new words and the new Optatus entry: lines 255 (ch. XXII
  heading) to 287 (the emperor's reply to the appeal) and 1894 (ch. III heading) to 1904 (the retort)
  print as cited. License "public-domain" matches the other don entries for that source. The record is
  etic, so the new entry raises no emic gate question. "The bishops he named" is fair: "he granted them
  judges----Maternus ... Reticius ... Marinus" (line 273), joined by Miltiades and the Italians.
- `don.figure.isaac-and-maximianus` bridge_line: "Macrobius reads Isaac's name as a victim's name"
  stands on "Laniabatur 1saac, nomen scilicet victimse" (line 1586). "Maximianus saw a crown fall into his
  cup at a meal before his trial" stands on "fuerat ei pridie ... conviviui ... ecce protinus se corona
  descendens intra calicis oras infudit" (lines 1465-1469) and "Hoc illi miraculum gaudebundus cunctis
  praesentibus demonstrabat" (lines 1473-1474); the next day he tore down the edict and was "raptus ad
  tribunal" (line 1538). The old line gave the combat dream to Maximianus; the letter gives it to
  Isaac ("ne in aliquo visionis ejus revelatio falleretur", lines 1630-1633, right after Isaac's death in
  prison, line 1628; "videbatur sibimet cum ministris Imperatoris habere certamen", the dream that
  follows). The fix is right.
- `don.figure.isaac` bridge_line s1 "Flogged after Maximianus, before the same judge": Isaac cried out
  "inter fraternos populos" (line 1638), was handed over ("alterum tradiderunt", lines 1647-1648), and
  "Continuo judex ... remoto illo, quem paulo ante torquebat, in hunc contorsit acrius" (lines 1546-1548).
  Supported. "his cry to the traditores" in both divergence_notes matches "proclamabat : Traditores ...
  venite" (lines 1640-1641), said before he was seized.
- Front matter: no confidence mark raised in any record; none of the five carries `use_note`; every
  changed record's body is now empty; no quote record in the set. No telling in the set. No emic record
  in the set newly cites an unvendored source or an opponents' context row. No archivist wording, no
  "modern", no year after 439 in any changed spoken field.

## Dates to restore

None. The diff removes or changes no AD year or span. "in 313" stays in the constantine bridge_line.

## Rulings on the fixers' unsettled items

- axido-and-fasir, `dates.display` "named in a Donatist petition reproduced in Optatus's appendix ...
  a priest named Clarius": not a spoken sentence and a field left for the lead. The passage (lines
  1996-2016) shows it is Optatus's own III.4 narrative and the priest is "Clarus". Listed for the lead.
- axido-and-fasir, `names[1]` "(fl. c. 340s, Numidia)": dates rule, stays.
- caecilian, `names[1]` and `dates.display` years: dates rule, stays.
- caecilian, the Acta Saturnini appendix charge against Caecilian: policy (source record contested).
  For the lead; nothing was added.
- constantine, bridge_line "in 313" (spoken): the ancient text gives only the consuls, "in the year when
  Constantine for the fourth, and Licinius for the third time, were Consuls" (line 273). Dates rule: it
  stays until the lead rules.
- constantine, divergence_note "no Donatist chronicle ... survives at all": not spoken. For the lead.
- isaac-and-maximianus, `dates.floruit` "their bodies thrown into the sea": the letter says Maximianus
  was sunk alive, "vivum pariter cum defuncto, marinis fluctibus mergi" (lines 1742-1743). Field left
  for the lead.
- isaac-and-maximianus, retiring the duplicate: the lead's (OG-33).
- isaac, `dates.display` "flogged alongside Maximianus" and "dead of the beating": the letter has them
  flogged in turn (lines 1546-1548, 1636-1649) and Isaac dying in prison after sentence, "quibus in
  carcerem trusis, Isaac statim martyrii consummavit effectum" (lines 1627-1628). "a layman" rests on
  Monceaux tome 5, which the record does not cite. Field left for the lead.

## Second read of unchanged records

All three unchanged records were read sentence by sentence: `don.figure.donatus`,
`don.figure.emeritus`, `don.figure.felix-of-aptungi`. No faulty spoken sentence.
- donatus, bridge_line: "named after" (pars Donati, Optatus line 1954); "asking an emperor's
  commissioners" (lines 1900-1904; "the above-mentioned legates of the Emperor", line 2000); "We can show
  not one page of his own" is true of every vendored text. Optatus says copies of his letters to the
  prefect Gregory circulated ("Copies of these letters exist", line 1906) and quotes a few words, but no
  page is held. The wording follows the set "We cannot show you" pattern (OG-66) and does not say we
  lacked what we held.
- emeritus, bridge_line: three sessions in the 411 acts with Emeritus speaking (lines 118234,
  125890, 126854, 127838); signatures "Emeritus episcopus recognovi" (line 118238) and "Emeritus
  episcopus salva appellatione recognovi" (line 126854), "salvo effectu appellationis nostrae" (line
  127838). Supported.
- felix-of-aptungi, bridge_line: "accused of handing over the scriptures - and so of being unable to make
  anyone a bishop" stands on Optatus I.19, "his Consecrator being falsely alleged to have been a
  Betrayer ... Felix had bestowed nothing upon him" (lines 215-219). "The whole dispute begins with his
  hands" is fair in our voice: the consecration is the point the dispute starts from (line 207). It does
  not deny Optatus's other causes (line 211).

## Matters several records tell (touched by this set)

- Matter 1, appeals to imperial power. Optatus bears out more than three: the petition (I.22, lines
  263-265), Donatus's appeal (I.25, lines 285-287), the entreaty to Julian "to be allowed to return"
  (II.16, line 1064), and bishops who "are said to have written to Taurinus" asking that the
  Circumcellions be punished (III.4, line 2006). "More than once" is the true wording. In this set only
  `don.figure.constantine` touches it, and it now tells it truly apart from Finding 1.
- Matter 3, Macrobius's letter. The passage supports the fixers on each point checked: the dream of
  fighting the emperor's men is Isaac's (lines 1628-1633 and the dream after); the crown in the cup is
  Maximianus's, "pridie", the day before (lines 1464-1469); Isaac died in prison (line 1628); Maximianus
  was sunk alive (lines 1742-1743); Isaac's cry came before he was seized (lines 1636-1648). The letter's
  own close calls him "beatissimi martyris Macrobi" (line 1930); only the editors' note calls him
  "Episcopus" (line 1497). Both records in this set agree with the passage in their spoken fields.

## For the project lead

- `don.figure.isaac` divergence_note (unchanged, not spoken) says "a named bishop writing to a named
  congregation". The letter does not call Macrobius a bishop; only the editors' note does (line 1497).
- `don.figure.constantine` divergence_note says "Donatus appealed to him again" without saying which
  Donatus. Whether the world should voice the 411 position that the Donatus at Rome was another man is a
  policy choice, not a sentence fix.
- `don.figure.donatus` body (record unchanged, so the body stays) still speaks of "the Circumcellion
  petition material"; Optatus III.4 is his own narrative (lines 1996-2016).
- Outside this set, observed while checking matter 3 (not in a fixer's notes):
  `don.story.macrobius-letter` telling says "The night before, at a shared meal" (the letter says
  "pridie", the day before) and "Our bishop Macrobius" (the letter does not call him bishop). It is a
  recorded telling outside my set; I make no ruling on it here.
- Outside this set, matter 1: `don.witness.refusal-and-recourse`, `don.witness.one-formation-aim` and
  `don.contested.refusal-of-imperial-legitimacy` still say "three times". Matter 13:
  `don.dw.the-emperor-and-the-church` line 86 says "asked a later emperor for our confiscated basilicas
  back", where Optatus II.16 says "entreated to be allowed to return" (line 1064).

## For the build thread: same fault elsewhere

- From the axido-and-fasir notes: `don.contested.circumcellion-character` (line 54, "the movement's own
  petition material naming them") repeats the petition error.

## What was searched

- `git diff bf700a7e 3fa0df13` for each of the five changed records; each record read whole at HEAD.
- cic/texts/optatus_against-the-donatists.txt: lines 195-290, 1060-1066, 1890-1906, 1985-2025;
  grep for "Casae", "Black Huts", "Casis", "Bagaia", "said to have written".
- cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt: lines 315-352, 1380, 1415-1660, 1738-1745,
  1930-1936; grep for "occultus Episcopus" and "Macrobi".
- cic/texts/pl11-zeno-optatus-collatio-carthaginiensis_migne.txt: grep "Casis|Casensis"; lines 70300-70310,
  116285-116306, and the Emeritus lines 118238, 125890, 126235, 126854, 127838.
- cic/texts for any vendored file of the 411 acts or naming Donatus of Casae Nigrae (grep across files).
- records/don/source: the source list; scope lines of passio-donati-sermon,
  gesta-collationis-carthaginiensis-411 and migne-pl11-collatio-carthaginiensis.
- records/don: grep for "three times", "appealed to him again", "beside Maximianus", "night before";
  read `don.dw.the-emperor-and-the-church` lines 80-92 and the `don.story.macrobius-letter` telling.
- The eight notes files for this part.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 19 revise and 1 pass (part 8) across the 20 files, with 79 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 5e6a07e4), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `retrieve_when`, `narrative_tier_justification` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left, because those fields speak to today's hearer by design; optional points that would add a claim were not added; and the names "Cebarsussi", "Bagai", "310" and "the deacon Maximian" stay wherever they stood before this pass, because they rest on editors' notes or on texts this world's source records do not take in, and whether they may be voiced is the project lead's question. Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/don/` says, under "Round 1 review fixes", what was applied as worded, applied in other words, or declined, and why.

Matters several records tell. Many of the findings were one fault in several records: the same matter told two ways. The fix round gave twenty such matters one shape each, checked at the passage (appeals to the emperors, Tyconius, Macrobius's letter, the Gesta apud Zenophilum, the count at the meeting of 411, the name agonistici, Cirta, the Maximianists, the sermon on the Carthage dead, Marculus, the Acts of Saturninus, Petilian, Donatus, and how a limit is said). The list is in the tracker entry OG-74.

Source-record scope. The source record itself decides what a world may use from a vendored file. `don.source.augustine-contra-epistulam-parmeniani` is licensed for the Maximianist schism's conciliar sentences as Augustine quotes them and for Parmenian's own position; Augustine's praise of Tyconius's argument is not voiced as ours. A new sentence or `sources` entry that stood only on an out-of-scope passage was taken out; a limit the first pass had rightly softened stays softened; the passage is listed in the record's notes as a possible widening for the project lead.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
