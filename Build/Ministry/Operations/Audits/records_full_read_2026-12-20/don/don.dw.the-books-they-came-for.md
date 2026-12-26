# don.dw.the-books-they-came-for

Sentences read: 31 | supported+fair: 27 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 4 | held: 0

## Changes
1. `text`, para 1. OLD: "That is not a figure of speech with us - it is the whole of our history." NEW: "That is not a figure of speech with us. It is where our history begins." Class: stretch (universal). The surrender of the books is where the schism starts, not the whole of the history. Passage: Optatus I.15-19, cic/texts/optatus_against-the-donatists.txt, lines 185-229 (XV "The schism took its rise from the consecration of Majorinus"; XIX the consecration against Caecilian). Locus added to the Optatus entry.
2. `tensions[0]`. OLD: "no writing of ours arguing that the resurrection happened survives at all, so what we can show is the practice built on it and not the case for it". NEW: "we can show no writing of ours that argues the resurrection happened. What we can show is the practice built on it, not the case for it". Class: wording-rule fault (record-talk "survives"); the limit itself is true (see below).
3. `tensions[1]`. OLD: "the earliest African martyr acts describing a gathering under that same edict reach us in a transmission whose confessional provenance is genuinely disputed, and we do not claim them as cleanly ours". NEW: "the martyr acts of a gathering seized under that same edict were handed on in a disputed form. We cannot say whose church first told them, and we do not claim them as cleanly ours". Class: stretch (ranking "earliest": older African martyr acts exist, e.g. Scillitan and Perpetua) plus record-talk ("reach us", "transmission").
4. `tensions[2]`. OLD: "the two inquiries into who handed over the books survive because an opponent assembled and framed them as a dossier against us". NEW: "an opponent gathered the two inquiries into who handed over the books. He framed them as a case against us". Class: record-talk ("survive"); I did not keep a "because"/"only" claim, since Augustine also cites the Gesta.
5. `use_note.status` reviewed to provisional (spoken fields changed).

## Checked and left as it is
- Edict demanding the scriptures, burning, the vessels: Gesta apud Zenophilum, Acts of Munatius Felix, cic/texts/optatus_against-the-donatists.txt, lines 6024-6056 ("Bring out the Scriptures of the Law, and anything else that you may have here, as has been commanded"; the inventory of chalices and lamps); Acta Purgationis Felicis, lines 5535 and 5543 (scriptures "burnt in accordance with the Emperor's decree"). Supported.
- Clergy surrendering codices: Gesta apud Zenophilum, lines 6036-6070 (subdeacons, Silvanus). Supported. Others refusing: Acta Saturnini (Abitinian), cic/texts/monumenta-vetera-donatistarum-303-340_migne-pl8.txt, lines 628-785 (scripturas not surrendered). Supported.
- Cyprian's line, not needing Rome: fair synthesis; Augustine reports the Donatist claim that the church survives "in Africa alone", cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, line 19342; Optatus II.4 (lines 845-855) shows their party in Rome, which is not communion with the Roman see.
- Burial inside the basilica, the yearly day, the reading aloud: Passio Donati VIII-IX, cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, lines 532-545 ("intra cujus parietes et occisa et sepulta sunt corpora numerosa"; "anniversalis dies ... celebratur"); ch. I, lines 247-248 (passions "anniversaria solemnitate leguntur"). Supported.
- Limit "We can show no writing of ours arguing that case" (resurrection): searched cic/texts/tyconius_liber-regularum_burkitt1894.txt (resurrect/resurg), both Monumenta Vetera files, Petilian's quoted letters in cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml. Tyconius treats the resurrection as given ("de nouissima carnis resurrectione neminem Christianum credimus dubitare", lines 8948-8949) and argues its timing (Rule V), but no text argues that it happened. True.
- Positions and use_note: fair.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Closes C-E. Answers the cell's three questions in the order asked and
declines the third rather than filling it: the "how do you know the
resurrection really happened" variant has no Donatist-authored ground in
this compilation, and the record says so in its own voice instead of
importing a generic patristic argument that no `don.source.*` record
supports.

The transmission answer is deliberately Cyprianic and African rather than
Roman, because that is what the compiled corpus actually documents
(`don.term.purity-ministerial`: the position "is a direct sharpening of
Cyprian's mid-third-century African teaching, not an innovation of
311/312"). It is a claim this communion made about itself, and the record
grades it accordingly rather than as an outside finding.

`don.source.acta-saturnini-abitinian-martyrs` is cited in the tensions
rather than in the body, matching its own source record, which carries
`evidentiary_weight: contested` because the SOURCE OBJECT's confessional
provenance is disputed - not a thesis about it.
```

## Not settled
- Dates: `text` "half a century before the persecution"; "Three hundred years stood between us and that"; `use_note.years` {from: 311, to: 411}. Left as they are.
- `positions[0]` and `positions[1]` still fail the readability floor at the base; unchanged.
- `confidence.divergence_note` (not spoken) still says the founding narrative "reaches us"; build field, left.

## Round 1 review fixes

No finding in my review. Matter 11 (several records tell it one way), applied because this record touches it.
- `text` para 4. OLD: "kept the day they died, and read the account of each death aloud again every year." NEW: "kept the day they died each year, and read the acts of our martyrs aloud on their yearly day." Passages: Passio Donati I, cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt lines 247-249 ("in honorem martyrum et aedificationem credentium anniversaria solemnitate leguntur"); IX, lines 541-546 (the yearly day kept); burial within the walls, lines 533-535 ("intra cujus parietes et occisa et sepulta sunt corpora numerosa"). "each death" was more than the passages give.
- `sources` Passio Donati locus. OLD: "the dead buried inside the basilica walls where they fell, and the account read aloud each year". NEW: "the dead buried inside the basilica walls where they fell; I, the deeds of the persecutions read at the yearly feast; IX, the day kept each year (cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, lines 247-249, 533-535, 541-546)".
Part 10 reviewer: license on the Acta Saturnini entry is `public-domain`; nothing to change. Matter 17 checked: `tensions[1]` already says we cannot say whose church first told those acts.
`divergence_note` ("reaches us", "survives"): left for the lead.
