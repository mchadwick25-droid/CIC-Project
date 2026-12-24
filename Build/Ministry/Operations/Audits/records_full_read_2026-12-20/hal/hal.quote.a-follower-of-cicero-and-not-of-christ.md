Sentences read: 13 | supported+fair: 12 | stretch: 1 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 1 | held: 0

# hal.quote.a-follower-of-cicero-and-not-of-christ

## Changes
- `confidence.divergence_note`. OLD: "Jerome tells this as a dream during a fever, decades of retelling stand between the event and the letter, and he was later accused ..." NEW: "Jerome tells this as a dream during a fever, from many years before the letter, and he was later accused ..." Class: stretch (unsupported span "decades" and an unsupported history of retelling; even the editor's dates put the illness ten years before the letter). Passage: cic/texts/npnf206_jerome-principal-works.xml, lines 6461-6466, Ep. 22 sec. 30 (div v.XXII): "Many years ago, when for the kingdom of heaven's sake I had cut myself off from home ... and when I was on my way to Jerusalem".
- `sources[0].locus` line range widened from 6479-6489 to 6461-6489 so it holds that passage; the quoted text still lies inside it (quote-locus gate 0).
- `use_note.status` reviewed to provisional.
- Body cut whole: no sentence of it only cited the passage (none names the cic/texts path), so FULL_ADD item 3 keeps nothing; quote-verbatim and quote-locus still pass from the locus.

## Checked and left as it is
- `text` matches the vendored file verbatim, lines 6479-6489 (Ep. 22 sec. 30), ending at "fire of conscience" with the record's ellipsis. Not changed (pinned).
- `modern_rendering` renders it faithfully, adding and dropping nothing. Not changed (pinned).
- `divergence_note` rest: accused of not keeping the vow and defending himself on that point: cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 52446-52465, Jerome's Apology Book I ch. 31 (div vi.xii.i.xxxi): "He brings against me the charge of perjury and sacrilege together ... I describe the promise which I once made when I dreamed that I was before the tribunal of the Judge"; and lines 52536-52554, ch. 32. "a dream during a fever": Ep. 22 sec. 30, "a deep-seated fever fell upon my weakened body" (lines 6473-6474), and Jerome's own "when I dreamed" in the Apology. (Ep. 22 itself also says "this was no sleep nor idle dream", lines 6505-6506; the record's "dream" follows the world's agreed wording and the Apology.) "a letter he circulated": the Apology shows Rufinus had read it. Fair.
- `modern_lens_note`: a fair reading of the Judge's words (lines 6484-6487). The word "modern" stands in this field by its nature; the horizon gate does not check it (horizon 0).
- `use_note.means`, `not_for` (the vow, its breach charged and defended; no condemnation of all classical reading): consistent with the passages above.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
hal.dw.inner-life cites Letter XXII for the restless mind and its discipline;
this quote gives that witness its grounding for F4-P.

Worth reading beside ijc.quote.i-scorned-to-be-a-little-one, in another world.
Two Latin-trained men, a generation apart, both stopped by Cicero on the way to scripture - Jerome
scourged in a dream for loving the prose, Augustine refusing scripture because its prose was too
plain. Neither world knows the other's record; the pair is a fleet-level observation, not a claim
either world makes.

The spoken form is a modern-English translation, not a summary; the original wording stays as text, shown at Level 3.

The rendering is written at the register bar: short sentences, everyday words, translation fidelity kept; the original stays as text for Level 3.

No stray literal backslash characters appear before quote marks in
`text` or `modern_lens_note`. The quote ends at "fire of conscience"
marked with a trailing ellipsis: the source's sentence continues with a
comma into an extended repentance narrative (crying out for mercy, the
bystanders pleading on the dreamer's behalf, mercy granted), which would
change what this quote is being used to show, not just extend it - the
record's gloss and retrieval framing are about the accusation-and-
punishment moment, not its resolution.
```

## Not settled
- Dates: `use_note.means` "writing to Eustochium in 384" and `use_note.years` 374-384 rest on the editor's dating; kept.
- `sources[0].locus` (unvoiced) still says "the dream at Antioch during the illness of 374": the town and year are the editor's (world file, line 606), not Jerome's, who says only "on my way to Jerusalem". Left under the dates rule; flag for the lead.
- The divergence_note cites Jerome's Apology, but the record has no `sources` entry for `hal.source.jerome-apology-rufinus`. I added none, since that sentence was not changed.

## Round 1 review fixes
- No finding or ruling in the part 13 review asks for a change to this record, and the other part reviews raise nothing about it that calls for one (grep of all part files). Shared matters it touches were checked against the passage and agree; no change made.
