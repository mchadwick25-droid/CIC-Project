missed_sources: 2
row_faults: 6

# Research check: the witnesses of Pergamum, Carpus, Papylus and Agathonice

Run 2026-12-14 by a fresh Opus hand, against `Research.md` as it stands. `python checks/check_record.py --research <folder>` (from `Engine/`) prints only "the record is in step": no `look` lines, so the rows tested below were chosen across the sources by this hand.

The sweep was my own. I read the map (`cic/corpus-map/post-apostolic-house-church.yaml`), then searched all of `cic/texts/` for the names in each held language and script: Agathonic-/Agathonik-/Agathonica, the Greek forms in small and capital letters, accented and with the scans' ϑ; Papyl-/Πάπυλ-/Παπυλ-/ΠΑΠΥΛ-/Papul-/Papyri-/Paputi/Pamfil-/Babylas; Κάρπ-/Carpus/Carpi/Karpus/Karpos beside Pergamum, Thyatira, Agathonice, Papylus, "martyr", "bishop" or "episcopus". The sweep took in the collections of acts, the Acta Sanctorum volumes held, the Greek, Armenian and Coptic synaxaries, the Syriac and Latin chronicles (Guidi's Chronica minora, Barhebraeus, Jerome's Chronicle, Mommsen's Chronica minora), the Protestant martyr books (Crespin, van Braght) and the Syriac catalogues. `cic/texts/INDEX.sqlite` is not built, so `shelf_leads.py` was not run here either.

Every quoted run in the Rows table (R1-R52) and in Quotes offered was checked mechanically against its cited file and lines: each run is found, word for word, inside its cited range. R44's run is found once the World English Bible's word tags are set aside (the file is tagged XML); its words match.

## Missed sources

### 1. The Syriac Chronicle to the year 846: Carpus "bishop of Pergamum", Papylus "deacon", and "a virgin", under Marcus and Lucius

Not in the file's sources, its sweep or its Set aside list. It is a West Syrian chronicle in Chabot's Latin (Guidi's Chronica minora, CSCO). The editor dates its completion under the patriarch John (846-873) and guesses a monk of Qartmin as its writer. He lists Eusebius among its sources, and his note at this passage points to Eusebius, Church History IV.15. The Syriac is in the book, but the Library's scan does not recover it; only the Latin can be read.

- `chronica-minora-pars-prior-versio-lat_guidi1903.txt` 9133-9134 "GCHRONICON" … "AD ANNUM DOMINI 846 PERTINENS"
- 9142-9144 "Id Chronicon ad consecrationem Iohannis patriarchae lacobi-" … "tarum anno 846 factam pertinet, unde videtur eo ecclesiam" … "gubernante (846-873) completum esse"
- 9147-9149 "Aucto-" … "rem monachum Qartaminensem fuisse e variis notulis" … "coniectare licet."
- 10684-10685 "Postquam rexit Antoninus Pius annos 22, [XV*^] Mareus Aurc-" … "lius et Verus Antoninus Lucius regnaverunt."
- 10687-10691 "Eorum diebus fuit persecutio et mulü martyrium passi sunt;" … "inter quos Polycarpus cuius consummatio agonis supra consignata" … "philosophus, et Carpus episcopus e Pergamo, et Papulus? diaconus" … "et virgo, iubente proconsule."
- 10729 "—? EKus., H. E., IV, xv."

What it adds:
- A later writer who places the three under Marcus Aurelius and Lucius, with Polycarp and Justin, as Eusebius does. Its own editor ties the passage to Eusebius IV.15, so it is a reader of Eusebius, not a second, independent dating. Its weight in the dating dispute is that, and no more.
- A third set of titles: Carpus "bishop of Pergamum". The Latin has "of Gurdos" (R24), and the Greek calendars "of Thyatira" (R45, R47). It also calls Papylus a deacon, as the Latin and the Greek calendars do.
- The woman is not named. She is called "a virgin" ("virgo"). This conflicts with the Greek's "your son" (R20) and the Latin's "your children" (R35). It belongs in Do not say, and in What came of them, as a later writer's own wording.
- "by order of the proconsul", unnamed.

It should be a new source (later writer), with one row rated Contested, a line in Sources held and the sweep, a line under What came of them, and lines under Do not say and Who is named aloud.

### 2. The Armenian Synaxary (S9): the passage that follows the Greek account, with no row

R48 quotes only the opening of this notice and the lines on Agathonica as Carpus's sister. The rest of the notice follows the short Greek account closely, and against the Latin. That passage has no row, and part of it (her death, 36659-36662) falls outside R48's lines and S9's cited range (36581-36658).

- `patrologia-orientalis-tomus15_petit-documents-concile-de-florence-purgatoire-grc-fra_graffin-nau1927.txt` 36592-36593 "On pendit Carpus ἃ un arbre et on Ια] dechira le corps. On cloua" … "egalement A un arbre Babylas dont on dechira atrocement le corps. On"
- 36596 "eloua de möme Carpus qui eut un sourire, On lui demanda : Pourquoi as-tu"
- 36647 "ce sourire? Il röpondit : J’ai vu la gloire de Dieu et j’en suis heureux."
- 36649-36652 "On alluma un grand feu; le saint se mit ἃ prier et dit : Tu es beni," … "Seigneur Jesus-Christ, fils de Dieu, qui nous as rendus dignes, nous" … "pscheurs, de la partieipation. Et 115. rendirent aussitöt leur äme entre les" … "mains des anges, le 13 Octobre, le 4 sahmı."
- 36659-36662 "Elle se depouilla de ses vetements, et s’etendit de tout son corps sur le" … "bois; les flammes l’envelopperent, et elle eria par trois fois : Seigneur," … "Seigneur, Seigneur, aide-moi, car je me suis röfugiee en toi. C'est d'une" … "telle confession qu’elle rendit son Ame ἃ Dien."

What it adds: a later witness, in another church's calendar, that sides with the Greek account on the Contested rows. It gives the smile and "I saw the glory of God" to Carpus, not to the deacon (R16 against R31). It gives Carpus the Greek's prayer, "Blessed are you, Lord Jesus Christ, Son of God, who have made us sinners worthy of the share" (R18 against R33). It has the woman stretch herself on the wood unsentenced and cry three times "Lord, Lord, Lord, help me, for I have fled to you" (R19, R22 against R34-R36). And they die by fire, not by the sword of the Greek calendars (R46). So the later Eastern memory is two memories: one close to the short Greek account (Armenian), one after the longer Metaphrastic life (the Greek calendars). R48's note and What came of them should say so, and S9's lines should run to 36662.

## Sides missed

- Their own voice (the Greek and the Latin accounts), the opponent's voice (the proconsul, inside both accounts), the onlookers (R11, R21, R36) and later writers (Eusebius, the calendars, van Braght) are all held.
- No outsider's account is held, and none is known to the file; it says so.
- One later writer's side is missing: the Syriac chronicle above, the only held witness from the Syriac-speaking churches.

## Rows tested

Tested at their files and lines, across the sources: R1, R4, R10, R13, R17, R19, R20, R24, R29, R31, R38, R41, R45, R48. Each line is copied exactly. The faults found are below. The others hold: their renderings keep every clause of the lines quoted, and their levels are right.

## Row faults

1. **R29: the rendering drops a clause.** The row's lines run to 1275, and the scan's last sentence there is not rendered and not marked as left out: `knopf_ausgewaehlte-maertyrerakten-lat-grc-deu_krueger1929.txt` 1274-1275 "1am vero paulo ante" … "diat tibi daemoniis me sacrificare non posse." (iam vero paulo ante dixi tibi daemoniis me sacrificare non posse). Add: "And I told you a little while ago that I cannot sacrifice to demons."
2. **R31: the rendering softens the verb.** "primo Pamfilum ligno crucifixerunt" (1294) is rendered "first fastened Pamfilus to the stake". The Latin says they nailed him to it, as the Greek does at R15 and R16 (προσηλωθείς). Render: "first nailed Pamfilus to the stake".
3. **R45: wrong level.** It is rated Documented, but what it holds conflicts with both accounts: Decius, a proconsul Valerian, the year 250, physicians, "bishop of Thyatira", Agathonice as Papylus's sister. R46 and R50, the same kind of row (a later text's own retelling), are rated Contested. The file's own Do not say treats these as wordings not to use (R45 there). Rate it Contested, keeping its note.
4. **R47: wrong level,** for the same reason: "bishop of the church in Thyatira", a servant Agathodorus, the sister, "in the year 250". Rate it Contested.
5. **R48: wrong level,** for the same reason: "Babylas", physicians, Agathonica as Carpus's sister. Rate it Contested. Its note should also say that the rest of the notice follows the Greek account (missed source 2).
6. **Quotes offered, the fourth quote ("Καὶ ἡμεῖς τῆς αὐτῆς μητρὸς…").** The column "The original" stops at "ἀλλ᾽ ἀφο-" (1238). The rendering carries the last clause, "But we look to the true judgment seat, and so we endure everything", whose words are not quoted. Add `acta-martyrum-selecta_gebhardt1902.txt` 1239-1240 "ρῶντες εἰς τὸ δικαστήριον τὸ ἀληϑινὸν πάντα ὑπομέ-" … "vonev." and keep the note that "ὑπομένομεν" is Aubé's correction of the manuscript's "ὑπομένωμεν" (R17, R51).

## Each Contested row

Each row rated Contested says how the sources differ (R10, R15-R20, R24, R27, R29, R31-R37, R39, R40, R46, R50). R27, R31-R36 do so by pointing back to the row that gives the difference ("see R10"), which is enough.

## The dating dispute and the home reasoning

The rows rate the dispute honestly: R37 and R39 are Contested, each naming the other side, and R40-R42 set out the context without settling it. The Dates table tells the brief to name both, and Do not say forbids either date as fact. Two things are not stated fairly.

1. **The Home section overweights Eusebius.** It says the home "rests on Eusebius's placing, the only old witness that dates the record he read". That is not fair as worded:
   - Eusebius gives no year and no emperor for these three. He sets their record in a chapter whose heading is "Under Verus", next after the Smyrna records he says were joined to the letter on Polycarp.
   - That same chapter also sets Pionius "about the same period of time" (R40), and Pionius's own record puts him "under Decius" (R41). The Home section leaves this out, though the rows hold it. It is the strongest reason to hold Eusebius's placing loosely, and the reader of the Home section should see it there.
   - "the record he read" assumes that the record Eusebius knew was the short Greek account. That is the NPNF editor's view, which the file itself sets under Not for the brief. No old source says which version he read.
   - The Latin account is an old witness too, and it does date the record (R37). Its date is Contested, not absent.
   
   A fair statement: the home rests on Eusebius's placing, the earliest held witness that sets the three in time. He sets them in his chapter under Marcus, but gives no year, and in that same chapter he sets Pionius, whom Pionius's own record puts under Decius. The Latin account dates them under Decius, which would put them outside the window. The Syriac chronicle to 846 follows Eusebius (missed source 1) and adds no independent date. Mark to confirm at the card, as the file already says.
2. **The Dates table's wording for the brief,** "Eusebius sets it in the reign of Marcus Aurelius", should be paired with a Do not say line: not "Eusebius dates it to Marcus Aurelius" or "Eusebius says it happened under Marcus". The right wording is that Eusebius tells of their record in his chapter on Marcus's reign, gives no year, and in the same chapter sets Pionius, whom Pionius's own record puts under Decius (R39, R40, R41).

## Who is named aloud, and why

The table is mostly fair. It sends each place where the accounts differ to the account that tells it, and keeps the vision, the wonder and the charge in their speakers' voices. Mends:

- **The name Pamfilus.** The table does not list the name difference (Greek and Eusebius: Papylus; Latin: Pamfilus, R24, R27). If the brief tells any Latin-only detail of the deacon, the listener meets a second name. Add it to the Latin account's line.
- **The kept remains (R23).** The Greek's closing, which Harnack brackets, is told by one source whose own editor doubts it. If the brief tells it, the Greek account is named aloud. Add it to the Greek account's line.
- **"Agathonice, in the Greek account's voice".** The witness to be named here is the Greek account, not Agathonice. Fold it into the Greek account's line, or relabel the "Who" as "The Greek account (of Agathonice)".
- **Eusebius's line** should carry the Pionius point: if the brief says "Eusebius sets it under Marcus", it says that he gives no year (R40, R41).
- **New lines** once the missed sources are added: the Syriac chronicle to 846 (titles "bishop of Pergamum" and "deacon", "a virgin"; a later writer; not for the brief except as a later writer) and the Armenian calendar (its agreement with the Greek, if the brief tells what came of them).

## Nothing invented

I found no claim in the file that its sources do not hold. The census leads are kept apart and answered. The Not held list is accurate as far as this sweep could test: Book IV of Eusebius's Greek, Rufinus's Book IV, Musurillo, Lightfoot and the Acta Sanctorum for April vol. 2 are not in the Library. The home facts were checked against `cic-website/data/world-census.json`: start 70, end 200, region "Antioch, Asia Minor, Rome". So were the home's research rows R141-R143, R147, R182, R183 and R68, and `Card-Handover.md` line 34.

## Mends needed

This check does not edit `Research.md`. The fresh hand that mends it, per `steps/research-check.md`, should:

1. Add the Syriac Chronicle to 846 as a new source (later writer), with one Contested row on the lines above, and lines in Sources held, the sweep, What came of them, Connections (no entry fixed), Do not say ("Agathonice was a virgin": only the Syriac chronicle, which does not name her, against her son or children in both accounts; "Carpus, bishop of Pergamum": only this chronicle) and Who is named aloud.
2. Add a row for the Armenian notice's passage that follows the Greek account (36592-36662), rated Documented as what the calendar says, in its voice. Extend S9's lines to 36662. Note in R48 and What came of them that the Armenian memory follows the short Greek account and has them die by fire.
3. Mend R29's rendering and R31's verb, as above.
4. Rate R45, R47 and R48 Contested.
5. Complete the fourth quote's original column.
6. Restate the Home reasoning fairly, as above, and add the Do not say line on Eusebius's placing.
7. Mend the Who is named aloud table, as above.
8. Run `python checks/check_record.py --research <folder>` and mend each line but `look`.
