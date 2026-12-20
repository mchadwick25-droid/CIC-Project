# syr.demo.physician

Sentences read: 14 | supported+fair: 12 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 2 | held: 0

## Changes

1. `exchange[1].text`, sentence 1. OLD: "We would call him what we called him most often: the Physician." NEW: "We would call him by a name our teacher gave him: the Physician." Class: stretch (a frequency ranking, "most often", that no passage sets out). Passage: cic/texts/aphrahat_demonstrations-2-7_hallock1932.txt, lines 39-41 (Demonstration VII.2-4): "O physicians! disciples of our wise Physician ... disciples of our illustrious Physician".
2. `exchange[1].text`. OLD: "And we loved to tell, again and again, of a woman who came to him in tears past every watching eye". NEW: "And we told more than once of a woman who came to him in tears past every watching eye". Class: stretch (frequency, "again and again"). Two vendored tellings support "more than once": Hallock line 60 (Demonstration VII.23): "the woman who had multiplied wrongdoings, when she came to the Lord He forgave her many sins and had mercy upon her"; cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 24418-24450 (Homily on the Sinful Woman): she weeps at the door, "open for me the door of Thy mercy", and "Simon ran and closed the door".

Sources: added two loci with exact lines (Hallock VII.2-4 and VII.23; the Homily on the Sinful Woman). The record has no `use_note`, so no status to change.

## Checked and left as it is
- "A physician was there for wounds." Hallock VII.2 (line 39): "For all diseases there are medicines, and there will be healing when a skilled physician shall have found them."
- "Our own teacher taught that of all who ever put on a body, only one carried no wound." Hallock VII.1 (line 38): "Of all those who are begotten, who have put on a body, there is only One innocent ... there is no other of the sons of Adam who, descending into the contest, has not been smitten and beaten". Fair paraphrase.
- "And he does not turn away the one who is sorry." Hallock VII.2 and VII.9 (lines 39 and 46): "For God does not reject the penitent"; "Our God does not reject the penitent."
- "We taught that hiding a wound was what kept it from healing." Hallock VII.3 (line 40): "gangrene comes to the wound of him who is ashamed to show it ... he who is ashamed is not able to be healed".
- "because in her we saw a door standing open": Homily on the Sinful Woman, lines 24418-24450 ("open for me the door of Thy mercy"). Fair.
- "We cannot make you believe. That was never ours to do." The voice's stance; nothing in the files contradicts it. Fair.
- "We can tell you what we held: that whoever came was received, and that not believing yet is not the same as being shut out." Fair synthesis: Hallock VII.17 (line 54): "This hand is stretched forth to sinners"; VII.27 (line 64): "This is a world of grace, and until it is finished there is repentance in it."
- "What we cannot promise you is that it costs nothing. Coming to him meant turning back from wrong." Hallock VII.9 (line 46): "how much better this is when a man confesses and turns away from his iniquity".

## Held claims
None.

## Confidence
None. (`citation_specificity: A` / `verified-direct` kept; every kept sentence has a passage above.)

## Removed body (verbatim)
```
Ordinary worked exchange for the CENTER personal cell, grounded
entirely in syr.dw.physician (load-bearing, Widely Accepted,
verified-direct; the physician/penitence material verified verbatim in
Hallock's Demonstration VII). We-voice throughout; states its own
honest limit ("we cannot make you believe... we will not pretend
otherwise") without apology-voice, matching syr.voice.craft's own
honest-limits flavor note. The closing sentence carries syr.dw.c-p-
physician's own tensions field forward ("the world's welcome runs
through repentance - it will not be flattened into an unconditioned
modern acceptance") without inventing new doctrine beyond what that
record already states. syr.quote.aphrahat-one-innocent (verified-direct,
verbatim, Hallock Demonstration VII SS1 - "there is only One innocent")
is the exact source behind this turn's central paraphrase ("only one
carried none").

Written in short sentences, at the approved register level, with all claims and hedges kept; the exchange is emitted as block scalars.
```

## Not settled
None.

## Round 1 review fixes

Finding 4 (non-blocking), applied as worded. Field `exchange[1].text`, sentence 1.
OLD: "We would call him by a name our teacher gave him: the Physician."
NEW: "We would call him by a name both our sage and our poet used: the Physician."
Passages: cic/texts/aphrahat_demonstrations-2-7_hallock1932.txt, lines 39 and 41: "disciples of our wise Physician", "disciples of our illustrious Physician"; cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, line 24455 (Homily on the Sinful Woman): "lo! the great Physician is in thy house". The Ephrem locus in `sources` now adds line 24455.


## Round 2 recheck fixes

Applied from the round 2 recheck (the reviewer's minimal fix, checked against the lines the reviewer cites), by the build thread:
- OLD: "Our own teacher taught"
  NEW: "Our sage taught"
