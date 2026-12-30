# don.term.anniversaria-commemoratio

Sentences read: 17 | supported+fair: 10 | stretch: 1 | unsupported: 1 | contradicted: 2 | false limit: 1 | rests on unvendored/editor: 2 | changed: 7 | held: 0

## Changes
- senses.informational. OLD: "The commemorative sermon on the bishop of Advocata is the earliest attested instance and, on Monceaux's dating, the earliest Donatist-authored text in the vendored corpus. Its title and date are contested between Mabillon and Monceaux and neither reading is adopted." NEW: "The sermon on the bishop of Advocata is one such sermon, preached on the yearly day itself. Mabillon and Monceaux disagree on its title and its date." Class: stretch (ranking "earliest") and build talk. Passage: Passio Donati ch. IX, cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, lines 541-544: "Nam et anniversalis dies religiosa devotione non immerito celebratur: est enim honorandus dies iste".
- senses.evidential. OLD: "Documented as a practice through two independent routes -- Mabillon's admonitio and Monceaux's reading of the sermon's exordium. Mediated twice over: by a seventeenth-century editor and by a 1920 literary historian, with the sermon's full Latin unread beyond the checked passages." NEW: "Taught in that sermon itself. It says the deeds of open persecutions are read each year at a solemn feast, to honor the martyrs and to build up those who believe. It says our dead were killed and buried inside the basilica, with their names set up there, and that their yearly day is rightly kept. The Latin name used here comes from the heading Mabillon gave the sermon." Class: false limit (the practice rests on the sermon's own words, not only on two modern mediators) and build talk. Passages: ch. I, lines 233-249 ("non otiose ... in honorem martyrum et aedificationem credentium anniversaria solemnitate leguntur"); ch. VIII, lines 532-539 ("intra cujus parietes et occisa et sepulta sunt corpora numerosa, et illic ex titulationibus nominum ... memoria prorogatur"); ch. IX, lines 541-544; Mabillon's admonitio, lines 103-126.
- senses.translational. OLD: "On Monceaux's account this was a new thing when it started, and the dead being honored were killed within living memory by Christians, not by pagans." NEW: "The yearly reading of martyrs' deeds was already kept, and what was new was keeping it for dead who were killed within living memory by Christians, not by pagans." Class: contradicted in part. The sermon's own exordium (ch. I, lines 233-250) treats the yearly reading of the deeds of open persecutions as already kept, and argues that hidden persecutions should "pariter" be written and read. Monceaux's novelty is the feast for the sect's own martyrs (tome 5, cic/texts/monceaux_histoire-litteraire-afrique-chretienne-tome5_1920.txt, lines 3097-3104: "c'etait alors une nouveaute, de feter l'anniversaire des martyrs de la secte").
- false_friend[2]. OLD: "an ancient and settled custom -- Monceaux judges it a novelty at the time of the earliest text". NEW: "a feast for our own dead that was already long settled when the sermon for the Carthage dead was preached". use_note.not_for[2] changed to match. Class: contradicted (as above).
- false_friend[1]: "in the modern sense" to "in the later sense" (horizon word).
- sources: passio-donati-sermon locus given the sermon's own chapters and lines; monceaux tome 5 locus given lines 3094-3104.
- use_note.status reviewed to provisional.

## Checked and left as it is
- plain_meaning: every sentence stands on chs. I, VIII-IX ("at the grave" = the basilica where the dead were buried; "read aloud again, or preached" = "leguntur" and the sermon itself; "formed again" = "aedificationem credentium", fair).
- quick_meaning, senses.personal, use_note.means: fair.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Built from Doc_06 SS1 entry 014 (Tier 3, 'No change'). register is emic-unavailable because the naming phrase is Mabillon's editorial apparatus; Doc_03 SS6 names modern editorial mediation as a distinct risk class, and Doc_06 did not act on it; this record holds that risk.
```

## Not settled
- world_word "(the phrase is Mabillon's editorial note, not the sermon's own words)" is true of the exact phrase; the sermon's own words are "anniversaria solemnitate" (ch. I) and "anniversalis dies" (ch. IX). Treated as a label field and left.
- confidence.divergence_note says the text "most plausibly documents the practice's invention rather than a deeper root"; the sermon's exordium (ch. I) contradicts this for the reading of martyrs' deeds in general. Unvoiced build field; left for the project lead.
- register emic-unavailable: spoken fields still name Mabillon and Monceaux as before.

## Round 1 review fixes

- B5 (applied as worded). `senses.informational`: OLD "The sermon on the bishop of Advocata is one such sermon, preached on the yearly day itself." NEW "The sermon for the dead of Carthage is one such sermon, preached on the yearly day itself." Passage: cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, Mabillon's note, lines 127-135 ("At in ipso sermone neutrius nomen habetur ... Honorati episcopi ... qui ex Abvocatensi oppido Carthaginem venerat ... adversus aliquot Donatistas Carthagini gesta"); ch. VIII, lines 532-536 (the dead killed and buried in the basilica). Now agrees with this record's own false_friend[2] and OG-35.
- B6 (applied as worded). `senses.evidential`: OLD "The Latin name used here comes from the heading Mabillon gave the sermon." NEW "The Latin name used here comes from the note Mabillon set before the sermon." Passage: same file, line 103 (heading "IN REQUENTEM SERMONEM ADMONITIO"), lines 124-125 ("Sermo est habitus 4 Idus Martii in solemni et anniversaria commemoratione").
- Locus of the existing passio-donati-sermon entry: range widened from lines 103-126 to 103-135, with "and its word that the sermon tells of the soldiers' action at Carthage" (no new entry).
- Left for the lead: `confidence.divergence_note` ("the practice's invention"); world_word ruled supported.
- Gates: records don PASS; regate don PASS; m1_world checks 0 findings. YAML parses.
