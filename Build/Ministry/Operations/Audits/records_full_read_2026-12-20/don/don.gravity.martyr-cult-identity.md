# don.gravity.martyr-cult-identity

Sentences read: 28 | supported+fair: 25 | stretch: 2 | unsupported: 1 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 3 | held: 0

## Changes

1. description, paragraph 3. OLD: "Our worship calendar is built around it." NEW: "We kept our martyrs' days each year in worship." Class: stretch (a whole calendar built around the cult is more than the texts say). Passage: Passio Donati, ch. I, cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, lines 233-249 ("Si manifesta persecutionum gesta ... in honorem martyrum et aedificationem credentium anniversaria solemnitate leguntur"), and ch. IX, lines 541-545 ("Nam et anniversalis dies religiosa devotione non immerito celebratur"). Locus added to the existing passio-donati-sermon entry.
2. manifestations[2]. OLD: "the annual reading, every twelfth of March, of the Passio Donati at the martyrs' own grave". NEW: "... of the Passio Donati on the day kept for the dead". Class: unsupported specific. Ch. VIII (lines 532-537) says the dead were killed and buried inside the basilica; no line says where the sermon was read.
3. use_note.means. OLD: "... with the claim to legitimacy and the worship calendar drawing on it." NEW: "... and the yearly keeping of the martyrs' days drawing on it." Class: stretch, same as change 1.
4. use_note.status reviewed to provisional.

## Checked and left as it is
- Three Donatist texts: Passio Marculi, Macrobius's letter on Isaac and Maximianus, the Passio Donati sermon (monumenta-vetera-donatistarum_migne-pl8.txt).
- Deo laudes at Bagai and elsewhere: don.source.deo-laudes-acclamation-cil8 work line names CIL VIII 17732 (Bagai), 20482, 17368, 18669.
- "proved true by what we suffered", "We preached on their anniversaries", "We kept the martyrs' memory in worship": Passio Donati chs. I and IX (lines above).
- "Each new wave of persecution brought new texts of remembrance": the Passio Donati (persecution under Leontius and Ursacius) and the Macarian texts; fair synthesis.
- "The sermon names Honoratus, a bishop of Sicilibba, as wounded": ch. VIII, lines 526-528 ("Honoratum sanctissimi Scilibensis episcopi jugulum tribuni gladius etsi non penetravit, tamen compunxit"); OG-35 spelling kept.
- Marculus's vision of a cup, a crown and a palm in the night: Passio Marculi, lines 1108-1125 ("ex nitidissimo argento poculum ... coronam auro rutilo refulgentem, et sublimissimam palmam"), told as his vision (OG-42).
- "Its deep root was Diocletian's persecution" and "The Macarian repression ... set off the Passio Marculi and Macrobius's letter": fair synthesis of the texts' own settings.

## Held claims
None.

## Confidence
None changed.

## Removed body (verbatim)
```
Re-derived from the approved Doc_04 SS3.3 (G3). relations[] carries the gravity<->gravity edges (G1, G4, G5) and gravity<->force edges (1A-1, 2A-2, 2B-3, 3B-2) named above.
```

## Not settled
- Dates: "every twelfth of March" (manifestations[2]) rests on the sermon's heading in Mabillon's print, "4. Idus Martii Sermo de Passione SS. Donati et Advocati" (line 228), and on Monceaux (tome 5, cited in sources); the world file says the Passio Donati dating is contested. "347-348" (description) and use_note.years 317-348 rest on the standard chronology. Left as they are.
- "at Novapetra" (manifestations[1]): the place stands only in editors' notes quoting the 411 acts, cap. 187, Dativus "episcopus Donatistarum Novapetrensis" (pl11-zeno-optatus-collatio-carthaginiensis_migne.txt, line 92034; monumenta-vetera-donatistarum_migne-pl8.txt, line 733). I found no line of the acts' own text with it (OCR is poor). Other records carry the same place (don.figure.marculus, don.story.passio-marculi, don.dw.becoming-one-of-us, don.dw.room-for-dissent). Left for the project lead.
- This record is register etic but its description speaks as "we". Left as it is (not rewritten either way).

## Round 1 review fixes

- B3 (applied as worded). Field `description` paragraph 2. OLD: "Three texts of ours carry it." NEW: "Texts of ours carry it, these three among them." Class: stretch (count read as all). Passage: Answer to Petilian II.90.196 (cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, line 17569), Petilian's own words: "He ordained that we should undergo death for the faith ... For Christianity makes progress by the deaths of its followers." Agrees with the twin `don.gravity.church-of-the-martyrs`.
- B3, same count in `use_note.means`. OLD: "carried by three Donatist-voiced texts and the Deo laudes stones". NEW: "carried by Donatist-voiced texts, three among them, and the Deo laudes stones". Same passage.
- Brief matter 16 and part 15 lead ("the night before"). Field `manifestations[1]`. OLD: "Marculus's vision of a cup, a crown, and a palm in the night before his death at Novapetra (don.story.passio-marculi)". NEW: "Marculus's own telling of a vision of a cup, a crown and a palm, in the last night before his death, while held at the fort of Nova Petra (don.story.passio-marculi)". Class: vision told as fact (OG-42). Passage: Passio Marculi (cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt): lines 990 and 1010-1011, "statim eum secum ad castellum ... Novae Petrae, quod ardui montis praecipitio ei nomine et vicinitate conjunctum est"; lines 1077-1121, near the end of the night, "praesentium fratrum fideli sermone patefecit. Videbam, inquit, ... poculum ... coronam ... palmam"; lines 1158-1163, the executioner set on at once "antelucano". "The night before" here is Marculus's own last night, not the Maximianus sign of matter 3. Locus of `don.source.passio-marculi` given the lines: "(held at the fort of Nova Petra beside a steep cliff; his vision of a cup, a crown and a palm, told to the brothers before dawn; ... lines 990-1011 and 1070-1121)".
- Brief matter 11. Field `manifestations[2]`. OLD: "the annual reading, every twelfth of March, of the Passio Donati on the day kept for the dead (don.story.passio-donati-sermon)". NEW: "the Passio Donati sermon, preached for the day kept each year, every twelfth of March, for the dead (don.story.passio-donati-sermon)". Class: stretch (the sermon itself said to be read every year). Passage: Passio Donati ch. IX (pl8 lines 541-546), the day kept each year; ch. I (lines 247-249), "anniversaria solemnitate leguntur" of the deeds of the persecutions. The date "twelfth of March" is kept under the dates rule.
- N3 (no change needed): "lived in graveside commemoration" in `use_note.means` left; Passio Donati ch. VIII (pl8 lines 534-537) bears out memory kept in the basilica where the dead lie.
