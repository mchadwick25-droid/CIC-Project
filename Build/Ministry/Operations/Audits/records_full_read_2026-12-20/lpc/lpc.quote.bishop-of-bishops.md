Sentences read: 13 | supported+fair: 12 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 1 | changed: 1 | held: 1

# lpc.quote.bishop-of-bishops

Quote record. text, speaker_or_author and license were not changed.

## Changes
- use_note.means. OLD: "At the council of 256, Cyprian says no bishop makes himself a bishop of bishops, and each has his own right of judgment." NEW: "Cyprian tells a council of bishops at Carthage that none makes himself a bishop of bishops, and each has his own right of judgment." Class: rests on editor's text (the year). The ancient preface at cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 56851-56853 gives only "in the kalends of September, a great many bishops ... had met together at Carthage"; the only year on the page is the editor's heading at lines 56835-56838 (a.d. at line 56838), and it says "a.d. 258", not 256.
- retrieval.retrieve_when line. OLD: "participant asks what Cyprian said at the start of the council of 256" NEW: "... at the start of the council at Carthage". Forced by the removed year.
- use_note.status set from reviewed to provisional.

## Checked and left as it is
- Text matches cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 56871-56884, with the translator's notes removed.
- modern_lens_note: 'said by the man presiding' and 'how a council among us proceeds' are fair (lines 56858-56871: Cyprian addresses 'my dearly beloved colleagues' and sets the order, 'each of us should bring forward what we think, judging no man'). 'The episcopate is one undivided office' stands in On the Unity of the Church 5, same file, lines 42285-42291 ("prove the episcopate itself to be one and undivided ... The episcopate is one, each part of which is held by each one for the whole"); 'rather than a hierarchy of ranks' is fair given the passage's 'neither does any of us set himself up as a bishop of bishops'.

## Held claims
- The year 256 for the council. Needs an ancient passage with a source record in lpc that dates it.

## Confidence
None.

## Removed body (verbatim)
```
This is the text the term lpc.term.bishop-of-bishops cites; this record gives it a quote record and a modern_rendering. The passage stands at cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 56871-56884; two translator's endnotes inside the span are not part of the quoted text. Augustine quotes the same proposition back while arguing against it, in cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml at lines 11292, 11626 and 12207.
```

## Not settled
- The code-like field use_note.years {from: 256, to: 256} carries the same year, which no ancient vendored passage gives (the ANF editor's heading says 258). Left as is per the rules on code-like fields.
- The modern_lens_note sentence on the one episcopate rests on De Unitate 5 (lpc.source.cyprian-de-unitate), which the record's sources do not list. The sentence was not changed, so no locus was added.


## Round 1 review fixes

Dates 1 and 2: restored. Ruling on modern_lens_note: sources entry added.
- Date 1, use_note.means. OLD (pass): "Cyprian tells a council of bishops at Carthage that none makes himself a bishop of bishops, and each has his own right of judgment." NEW (restored as before the pass, git diff ff184f9a): "At the council of 256, Cyprian says no bishop makes himself a bishop of bishops, and each has his own right of judgment." (FK 9.1 / FRE 69.1)
- Date 2, retrieval.retrieve_when. OLD (pass): "participant asks what Cyprian said at the start of the council at Carthage" NEW (restored): "participant asks what Cyprian said at the start of the council of 256".
- Date check: no ancient vendored text contradicts 256. The council preface, cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 56851-56852, gives only "in the kalends of September". The ANF editor's own notes disagree with each other: the Proemium heading, lines 56835-56838, prints "a.d. 258", while an editor's note at line 38426 reads "In the year of Christ 256, a little after the seventh council". This conflict is for the lead.
- Ruling (modern_lens_note "the episcopate is one undivided office rather than a hierarchy of ranks"): supported; sources entry added for lpc.source.cyprian-de-unitate, locus "On the Unity of the Church, section 5 (the episcopate one and undivided, each part held by each one for the whole); cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 42285-42291". Passage, lines 42285-42291: "prove the episcopate itself to be one and undivided ... The episcopate is one, each part of which is held by each one for the whole." Field text unchanged.
- use_note.years (256) left for the lead (code-like field).
