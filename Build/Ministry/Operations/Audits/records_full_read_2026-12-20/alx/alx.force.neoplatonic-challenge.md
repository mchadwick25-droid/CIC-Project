# alx.force.neoplatonic-challenge

Sentences read: 12 | supported+fair: 4 | stretch: 4 | unsupported: 3 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 1 | changed: 9 | held: 3

## 1. Changes

- `description`, OLD: "The Platonic current matured under Plotinus and Porphyry." NEW: "Eusebius tells that in his own times the philosopher Porphyry wrote books against us. Porphyry mocked those who read the plain words of Moses as riddles full of hidden mysteries. He slandered Origen, whom he had met in his youth." Class: STRETCH (development story) resting on the editor: "Plotinus was the greatest master and Porphyry the chief expounder" is McGiffert's note, not Eusebius. Passage: HE VI.19.2-5, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 34958-34984: "Porphyry ... who lived in Sicily in our own times and wrote books against us"; "they boast that the plain words of Moses are enigmas, and regard them as oracles full of hidden mysteries"; "attempting especially to slander Origen, whom he says he knew in his youth". Voiced as Eusebius's telling (later teller).
- `description`, OLD: "It became a clear institutional rival. It had schools. It had a teacher-student structure." NEW: "He wrote that Origen had been a hearer of the philosopher Ammonius and was always studying Plato. The philosophers had their own teachers and hearers." Class: STRETCH ("institutional rival") and fair core kept. Passage: HE VI.19.6-8, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 34985-35050: "having been a hearer of Ammonius"; "he was continually studying Plato".
- `description`, OLD: "It offered an ascent without Incarnation, sacraments, or community." NEW: "Celsus, the critic Origen answered, pointed to Plato as the better teacher about God. Celsus said that God could not come down among men." Class: UNSUPPORTED (a modern summary of Neoplatonism; the only vendored wording near it is the editor's note at HE VI.19). Milder supported form kept: Contra Celsum VII.42, cic/texts/anf04_tertullian4-minucius-felix-commodian-origen1-2.xml, lines 59331-59333: "Celsus next refers us to Plato as to a more effective teacher of theological truth"; IV.14, lines 46740-46750: "But if he come down among men, he must undergo a change ... God, then, could not admit of such a change."
- `description`, OLD: "The fellow-seekers of the ascent had become a rival school." NEW: removed. Class: STRETCH (staged development no text sets out).
- `description`, OLD: "It ran through flesh and sacrament and shared life. It was not the soul climbing alone." NEW: "Origen answered that the Word was made flesh to show all people what Plato said could not be shown to all. Human nature cannot seek God or know Him clearly without His help. It was not the soul climbing alone." Class: UNSUPPORTED in part (sacrament and shared life). Passage: Contra Celsum VII.42, cic/texts/anf04_tertullian4-minucius-felix-commodian-origen1-2.xml, lines 59349-59370: "God the Word ... who was made flesh, in order that He might reveal to all men truths which, according to Plato, it would be impossible to make known to all men"; "human nature is in no way able to seek after God, or to attain a clear knowledge of Him without the help of Him whom it seeks."
- `manifestations[1]`, OLD: "the sharpened christological specificity of the Logos against the impersonal One" NEW: "the Word made flesh to reveal to all what Plato said could not be made known to all (Contra Celsum VII.42)". Class: STRETCH (development and an unsupported "impersonal One").
- `sources`: Contra Celsum and HE VI.19 loci given exact lines (IV.14-15, VII.42; VI.19.2-8).

## 2. Checked and left as it is

- "The difference had to be said plainly." Fair: Contra Celsum is Origen's reply.
- "The community knew an ascent that ran through a Word who had come DOWN." Supported: Contra Celsum IV.15, cic/texts/anf04_tertullian4-minucius-felix-commodian-origen1-2.xml, lines 46785-46790: "with respect to His having descended among men, He was 'previously in the form of God;' and through benevolence, divested Himself".
- `manifestations[0]` (Porphyry's attack, HE VI.19): supported; its "~lines 34975-34991" sit inside the passage (34958-35050).
- `name` dates "c. 200-350" left (Not settled: dates).

## 3. Held claims

- "under Plotinus": Plotinus appears in Eusebius only in McGiffert's notes; Socrates (II.35, VII.15, cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 8376, 19550) names Plotinus but says nothing of a rivalry with us in the horizon. Taken out.
- "without ... sacraments, or community" and "It ran through flesh and sacrament and shared life": searched Contra Celsum, HE VI.19 and all fourteen vendored files named by records/alx/source/*.md (anf02, anf04, anf06, anf08, anf09, npnf201, npnf202, npnf203, npnf204, npnf214, origen_philocalia_lewis1911, origen_commentarii-in-epistolam-ad-romanos (Latin), palladius_lausiac-history_clarke1918, palladius_paradise-v1-syriac_budge1907) for Porphyry, Plotinus, Ammonius; no world text sets philosophic ascent against sacraments or shared life. Would need a vendored text with a source record that says so.
- "It became a clear institutional rival" / "had become a rival school": the rivalry framing is McGiffert's note (HE VI.19, note 1903); held.

## 4. Confidence

None.

## 5. Removed body (verbatim)

```
Cell 2A. Enabled-by (matured from) the initiating Platonic environment;
intensifies logos-unity's christological specificity (associated-with).
```

## 6. Not settled

- Dates: `name` "c. 200-350" rests on the standard chronology; left as it is.

## Round 1 review fixes

- F6 (non-blocking). Field `description`. Old: "Celsus, the critic Origen answered, pointed to Plato as the better teacher about God." New: "Before them, Celsus, the critic Origen answered, had pointed to Plato as the better teacher about God." Applied as worded. Passages: cic/texts/anf04_tertullian4-minucius-felix-commodian-origen1-2.xml, lines 59328-59329 (Contra Celsum VII.42): "Celsus next refers us to Plato as to a more effective teacher of theological truth"; line 47905: "this Epicurean Celsus". Celsus wrote before Origen answered; Porphyry met Origen in his youth and wrote later (npnf201, lines 34958-35050).
- F9 (non-blocking, optional wording). Declined. The reviewer's line rests on Socrates II.35, cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 8362 and 8376: "the Ephectic academicians, ... who expound the writings of Plato and Plotinus, censure". Socrates speaks in the present tense of philosophers of his own day, and he writes after the horizon. "The philosophers of the time" would place that teaching inside this force's span without a passage. The hold leaves nothing false.
- F13 (non-blocking). Field `manifestations[0]`. Old: "Porphyry's attack on Christian allegory, naming Origen (HE VI.19, npnf201 ~lines 34975-34991 - the pagan critic within the horizon)". New: "Porphyry's attack on Christian allegory, naming Origen (Eusebius, History VI.19)". Applied as worded. Lines checked inside npnf201 34958-35050; the exact lines stay in the Eusebius locus.
- Dates in `name` ("c. 200-350") and the scholars' label in `name`: left for the project lead.
- Body: already empty.
