Sentences read: 18 | supported+fair: 16 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 2 | changed: 3 | held: 1

# lpc.quote.a-hundred-thousand-sesterces

Quote record. text, speaker_or_author and license were not changed.

## Changes
- modern_lens_note. OLD: "Our sources give no such figure." NEW: "Cyprian gives no such figure." Class: wording fix (record-talk 'sources'; the vendored ANF page itself carries an editor's modern-dollar estimate at lines 36084-36086, so the limit is now stated of Cyprian's own letter, which is true: lines 36009-36100 and Hartel Latin lines 10888-10896 give no modern value).
- modern_lens_note. OLD: "What Cyprian says plainly is where it came from: the clergy and people of one church, collected for captives in another province." NEW: "What he says plainly is where it came from: the clergy and people of his own church." Class: rests on editor's text ('another province' comes only from the ANF editor's Argument at lines 36000-36004). Passage: lines 36087-36089, "collected here in the Church over which by the Lord's mercy we preside, by the contributions of the clergy and people established with us".
- modern_lens_note. OLD: "He thanks the Numidian bishops for the chance to give." NEW: "He thanks the bishops who wrote to him for the chance to give." Class: rests on editor's text ('Numidian' is only in the editor's Argument, lines 36000-36001). Passage: lines 36008-36013, "Cyprian to Januarius, Maximus, Proculus, Victor, Modianus, Nemesianus, Nampulus, and Honoratus ... I have read your letter", and lines 36072-36074, "we give you the warmest thanks that you have wished us to be sharers in your anxiety".
- use_note.status set from reviewed to provisional.

## Checked and left as it is
- Text matches cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 36072-36089 (Ep. LIX, section 3), with the two editor's notes removed.
- use_note.means, not_for and the claim guards are supported (the letter gives no outcome and no modern value).
- modern_rendering is faithful.

## Held claims
- That the bishops were Numidian and the captives in another province. Needs a passage in Cyprian's own words or another ancient text with a source record in lpc; the ANF Argument is the editor's.

## Confidence
None.

## Removed body (verbatim)
```
Cyprian, Epistle LIX in the ANF numbering (62 in the Oxford numbering), section 3. English in the ANF translation at cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 36072-36089. Latin in Hartel's edition at cic/texts/cyprian_epistulae-lat_hartel1871-csel3-tei.txt, lines 10888-10896. Two editor's notes inside the passage, one of them a modern-currency estimate, are stripped and are not part of the quotation. The passage carries the story lpc.story.hundred-thousand-sesterces.
```

## Not settled
None.


## Round 1 review fixes

Findings 4 and 5 (non-blocking): finding 5 applied as worded; finding 4 applied in other words (the last sentence names the bishops as "these bishops of Numidia", since the sentence before now already says "the bishops who wrote to him").
- modern_lens_note. OLD: "What he says plainly is where it came from: the clergy and people of his own church. He thanks the bishops who wrote to him for the chance to give." NEW: "What he says plainly is where it came from and where it went: the clergy and people of his own church gave it, and the bishops who wrote to him were to give it out there for the captives. He thanks these bishops of Numidia for the chance to give." (field FK 5.6 / FRE 83.6)
- Passages: cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, Ep. LIX 3, lines 36087-36089: "collected here in the Church over which by the Lord's mercy we preside, by the contributions of the clergy and people established with us, which you will there dispense with what diligence you may"; Ep. LIX 1, lines 36011-36012: "concerning the captivity of our brethren and sisters". For "Numidia": cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 38004-38013 (Ep. LXIX greeting, among others: 'to their brethren Januarius, Saturninus, Maximus, Victor, another Victor, Cassius, Proculus, Modianus, ... Nemesianus, Nampulus, Antonianus, Rogatianus, Honoratus, greeting'), and lines 38349-38352 (Ep. LXXI, Cyprian and others to Stephen: 'a letter which our colleagues previously wrote to our fellow-bishops presiding in Numidia'); Latin cic/texts/cyprian_epistulae-lat_hartel1871-csel3-tei.txt, line 14359, 'coepiscopos in Numidia praesidentes'. All eight names of Ep. LIX (lines 36009-36010: 'Januarius, Maximus, Proculus, Victor, Modianus, Nemesianus, Nampulus, and Honoratus') stand in the Ep. LXIX greeting. Fair synthesis from Cyprian's own letters, all under lpc.source.cyprian-epistles; the ANF headings naming Numidia are the editor's and are not relied on.
- sources[0].locus: appended Ep. LIX 1 lines and the Ep. LXIX / LXXI / Hartel lines.


## Round 2 recheck fixes

Applied from the round 2 recheck (reviewer's minimal fix, checked against the lines the reviewer cites), by the build thread:
- OLD: "the letter of these bishops on the captivity, section 1, lines 36009-36012"
  NEW: "Cyprian's reply to these bishops about the captivity, Ep. LIX section 1, lines 36009-36012"
