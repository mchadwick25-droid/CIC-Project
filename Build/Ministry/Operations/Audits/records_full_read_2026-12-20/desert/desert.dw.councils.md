# desert.dw.councils

Sentences read: 20 | supported+fair: 14 | stretch: 6 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 6 | held: 1

Read whole against its sources. Vendored files searched for limits and before holding: anan-isho_paradise-v2-sayings_budge1907.txt, npnf204_athanasius-select-works-letters.xml, bell_jews-christians-egypt-meletian-papyri_1924.txt, npnf211_sulpitius-severus-vincent-lerins-cassian.xml, evagrius_praktikos_dysinger.txt, npnf203_theodoret-jerome-gennadius-rufinus.xml, npnf206_jerome-principal-works.xml, macarius_fifty-spiritual-homilies_mason1921.txt, anf09_gospel-of-peter-diatessaron-origen-commentaries.xml, anf04_tertullian4-minucius-felix-commodian-origen1-2.xml, origen_philocalia_lewis1911.txt, pachomius_rules-ethiopic_schodde1885.txt, palladius_lausiac-history_clarke1918.txt, palladius_paradise-v1-syriac_budge1907.txt, npnf202_socrates-sozomen-ecclesiastical-histories.xml (all in cic/texts/).

## Changes
- text, first sentence. OLD: "We were not the ones who sat in council and decided what the church would hold." NEW: "As monks, we were not the ones who sat in council and decided what the church would hold." Class: STRETCH (universal). Passage: npnf202 Socrates I.8 and I.11 (cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 2784-2786, 3745-3791): "Paphnutius, bishop of Upper Thebes" was among the bishops at Nice, and "from a boy he had been brought up in a monastery"; he "arisen in the midst of the assembly of bishops" and the assembly assented. Sozomen I.23 (lines 28101-28132) tells the same. So a monk-raised bishop did sit; monks as monks did not.
- text, last sentence. OLD: "But the bishops still sent for him, because that authority mattered enough to be worth summoning." NEW: "Yet the bishops and the brothers sent for him. And the people rejoiced to hear the heresy condemned by such a man." Class: STRETCH (added causal link). Passages: cic/texts/npnf204_athanasius-select-works-letters.xml, lines 32924-32930, Vita SS69: "being summoned by the bishops and all the brethren, he descended from the mountain"; lines 32950-32952, SS70: "All the people, therefore, rejoiced when they heard the anti-Christian heresy anathematised by such a man."
- positions[0]. OLD: "conciliar and episcopal authority decided doctrine; desert participants did not sit in council or cast a vote". NEW: "the bishops in council decided doctrine. We monks, as monks, did not sit in council or cast a vote". Class: STRETCH (universal; Paphnutius). Passage: as above.
- positions[1]. OLD: "the authority this world's own participants exercised was earned, not conferred by office - but it was still, on at least one occasion, formally summoned..." NEW: "Antony's authority was earned, not given by office. Yet at least once the bishops sent for him to defend the faith in public". Class: STRETCH (generalized from Antony to all). Passages: Vita SS67 (cic/texts/npnf204_athanasius-select-works-letters.xml, lines 32872-32878, Antony "willing that all the clergy should be honoured above himself"), SS69.
- use_note.means. OLD: "This witness says desert monks did not sit in councils, yet the Life of Antony shows bishops summoning Antony to Alexandria to denounce the Arians." NEW: "This witness says monks did not decide doctrine in council, yet the bishops sent for Antony to speak against the Arians." Class: STRETCH (follows the text).
- use_note.not_for[0]. OLD: "a claim that desert monks voted or sat in church councils". NEW: "a claim that monks, as monks, voted or sat in church councils". Class: STRETCH (the old guard would deny Paphnutius).
- sources: Vita locus given exact lines and SS70 added. divergence_note's "no source in this corpus has ... any other desert participant ... sit in a council" corrected to name Paphnutius. use_note.status reviewed -> provisional.

## Checked and left as it is
- "He came down from his own mountain to the city, stood up in public, denounced them, and taught what the settled faith actually held": supported, Vita SS69 (cic/texts/npnf204_athanasius-select-works-letters.xml, lines 32924-32946).
- "His authority to do that came from a life spent in discipline, not from any office in the church": fair synthesis (SS67, SS70 "by such a man").
- positions[2]: supported, SS68-69 (cic/texts/npnf204_athanasius-select-works-letters.xml, lines 32908-32946).
- tensions[0]: fair synthesis; the record states it as an extension.

## Held claims
- "because that authority mattered enough to be worth summoning": the bishops' reason. Searched Vita SS67-71 and the files listed in the apostolic notes; no text gives the bishops' reason. Replaced with what SS69-70 say.

## Confidence
None.

## Removed body (verbatim)
```
Reasoned from desert.quote.antony-arians-serpents and
desert.quote.antony-nicene-formula together with
desert.gravity.authority-tension's own person-vs-office framing,
extended (explicitly, in the tensions field) from this world's internal
governance question to its relationship with the wider church's own
conciliar authority - a genuine extension this record names rather than
disguises as a claim the underlying sources make directly.

SS69, inside this record's own cited range, shows Antony summoned by
the bishops to Alexandria to publicly argue against the Arians, teaching
the Nicene position in positive terms - argument, at episcopal summons.
The third position states what the record shows of Antony: refusal
of communion at home, and summoned public argument in the city.
```

## Not settled
- Paphnutius (Socrates I.11; Sozomen I.23) is now only reflected in the narrowing "as monks" and in the divergence_note. Whether the voice should tell his story is for the project lead (OG-50's five men named Paphnutius apply).
- Unchanged tensions[0] fails readability at the base; left as is.
- Dates: use_note.years left as is; the editor's date for the Alexandria visit (Vita note 1116, "July 25-27, 338") is not voiced.

## Round 1 review fixes
- Finding 4, applied as worded. text. Old: "The bishops sent for him." and later "Yet the bishops and the brothers sent for him." New: "The bishops and the brothers sent for him." and "Yet they sent for him." Passage: cic/texts/npnf204_athanasius-select-works-letters.xml, lines 32927-32928 (Life of Antony SS69): "being summoned by the bishops and all the brethren, he descended from the mountain".
