# don.term.catholicus

Sentences read: 15 | supported+fair: 11 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 2 | rests on unvendored/editor: 2 | changed: 5 | held: 0

## Changes
- senses.informational. OLD: "Both hierarchies claimed universality, and the imperial administration consistently attached the word to the rival. The counter-move preserved in the record is a pun rather than an argument: a Donatist preacher, on Mabillon's reading of the commemorative sermon, twisted 'catholic' from universal into the place where wrongdoing goes unpunished." NEW: "Both sides claimed to be universal, and the emperor's letters gave the word to the rival. One answer of ours was a pun, not an argument. The preacher of our sermon for the dead of Carthage turned 'catholic' from universal into the place where wrong goes unpunished." Class: rests on editor (the pun was voiced as Mabillon's reading; it is the sermon's own, OG-34), archivist talk ("preserved in the record"), stretch ("The counter-move", as if the only one). Passage: Passio Donati ch. XI, cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, lines 645-651: "qualis esse possit apostasia, si digne talis appellatur catholica. Nam et hoc ad injuriam magnopere procuravit nominis inimicus, ut eam vulgo dici fecisset catholicam, ubi impune committitur quicquid publico jure damnatur."
- senses.evidential. OLD: "Widely Accepted rather than Documented at citation level. The pun is reported by a modern editor annotating a sermon whose own full Latin this build has not read, and Doc_02 SS9 item 12 names that gap explicitly. The contest over the word itself is not in doubt; this particular witticism rests on editorial mediation and should be attributed that way if it is used." NEW: "Our sermon for the dead of Carthage teaches it. It says the enemy made people call the rival catholic, though there whatever the law condemns goes unpunished. Our first party, under Majorinus, also sent its charge to the emperor in the name of the Catholic Church." Class: false limit (the pun is in the sermon's own Latin) and build talk. Passages: as above; Optatus Appendix XII (Anulinus's report), cic/texts/optatus_against-the-donatists.txt, line 7338: "Libellus Ecclesiae Catholicae criminum Caeciliani traditus a parte Maiorini" (OCR "Maiovini").
- sources: passio-donati-sermon locus rewritten to the sermon's own ch. XI, lines 645-651; new entry don.source.optatus-appendix-of-documents (Appendix XII line 7338, Appendix XVI line 7374), license public-domain copied from 24 existing entries.
- use_note.status reviewed to provisional.

## Checked and left as it is
- plain_meaning: "Both sides read 'catholic' ... as their own rightful title" (Appendix XII, line 7338); "The state granted it to our rival" (Appendix XVI, line 7374); the pun (ch. XI). Supported.
- senses.personal, translational, quick_meaning, false_friend, use_note: fair.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Built from Doc_06 SS1 entry 007 (Tier 2, no promotion forwarded). No deployment chunk built this cycle. Doc_03 SS6 names modern editorial mediation (Mabillon/Monceaux as a different kind of risk from ancient Author Gravity), and Doc_06 did not act on it; divergence_note holds that risk.
```

## Not settled
- confidence.divergence_note still says the pun reaches the record "through Jean Mabillon's seventeenth-century annotation ... not from the sermon's own Latin read directly"; unvoiced and now wrong (OG-34). Left for the project lead.

## Round 1 review fixes

- Part 4 review: PASS; no finding on spoken fields.
- Consistency with the part 19 review (B5 on don.contested.parallel-hierarchy: our counters to the word include Petilian's argument from its meaning, Answer to Petilian II.38.90, npnf104 line 16657, "the word 'catholic' is merely the Greek equivalent for entire or whole"). Applied in my words. `senses.personal`: OLD "The pun was how we refused when the legal fact could not be changed." NEW "The pun was one way we refused when the legal fact could not be changed." The old words made the pun our only refusal. `senses.informational` ("One answer of ours was a pun, not an argument") already says "one answer" and stays.
- Part 19 also lists this record's `senses.evidential` as saying the pun reaches us through Mabillon. Checked: the spoken field says "Our sermon for the dead of Carthage teaches it" (ch. XI, lines 645-651); only `confidence.divergence_note` names Mabillon. That note is an unvoiced build field; left for the lead.
- Build-thread note from part 4 (context-row gate on the new optatus-appendix-of-documents entry): the entry is needed for the Majorinus sentence (Appendix XII, line 7338) and stays.
- Gates: records don PASS; regate don PASS; m1_world checks 0 findings. YAML parses.
