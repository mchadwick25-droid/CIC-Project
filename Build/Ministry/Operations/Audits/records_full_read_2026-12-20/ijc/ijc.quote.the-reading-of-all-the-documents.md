Sentences read: 7 | supported+fair: 3 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 2 | held: 0
(Also 1 sentence that broke the 2026-12-16 archivist-wording ruling, counted under stretch.)

## Changes
1. `modern_lens_note`, OLD: "They ruled that the shouting was not evidence and called for the papers." NEW: "They ruled that the shouting would help neither side, and they called for the papers." Class: STRETCH (the ruling says the cries "will not assist either side", not that they are "not evidence"; "evidence" is also barred record-talk). Passage: cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 3288-3290, "The vulgar cries are not worthy of bishops, nor will they assist either side. Suffer, therefore, the reading of all the documents."
2. `modern_lens_note`, OLD: "That is why this world's record survives in a form a library can test: its own decisive procedure was documentary, the shorthand writers took down the abuse along with the argument, and the acclamations that make the church look worst are preserved by the church's own clerks." NEW: "Their way here was to read the documents. The acts of our council set down the abuse along with the argument, even the cries that make the church look worst." Class: STRETCH ("decisive" ranking; "shorthand writers" and "the church's own clerks" as the hands that wrote the acts are named in no line read) and archivist wording barred by the 2026-12-16 ruling ("record survives", "a library can test", "preserved"). Passage: lines 3231-3300, the acts as printed, which set down both parties' cries ("Cast out the fighter against God! Cast out the Jew!", "Cast out the murderer Dioscorus!") and end "And at last they were silent, and Constantine, the most holy Secretary and Magistrate of the Divine Synod, read these documents."
3. `use_note.status`: reviewed to provisional.
4. `sources`: added a second entry for ijc.source.theodoret-he, lines 3231-3300. License `public-domain` copied from the existing entry. The quoted lines stay first in the first locus.

## Checked and left as it is
- `text` matches the file verbatim at lines 3288-3292.
- `modern_rendering` faithful.
- `modern_lens_note` first sentence, including both quoted cries: the spans "Cast out the murderer Dioscorus" (line 3280) and "Cast out the Jew" (line 3272) match the file; the Easterns and the Egyptians both shout, so "on both sides" holds.
- `use_note.means`, "imperial presiding officials": fair. The acts at cic/texts/npnf214_seven-ecumenical-councils.xml, Session I, lines 19172 onward, name the presiding body "the most glorious judges and the full senate"; the prolegomena editor (line 3207) calls them the imperial Commissioners.

## Held claims
None. Searched npnf214 and npnf203 for "notar", "shorthand" before rewording: the acts show notaries reading documents (npnf214 lines 20040-20042) but no line says who wrote the acts down, so the new wording names no writer.

## Confidence
None.

## Removed body (verbatim)
```
Opened for F2-E, served by ijc.dw.record-under-question alone, whose loci read 'the acts
and canons' and 'the embedded documents versus the narrative frame' - bodies of text, which is why the
instrument ruled this NEEDS READING.

The second of those loci is exactly right and points at a real thing: the acts sit EMBEDDED inside a
narrative volume, and the embedded document is the harder evidence. This sentence is one of them.

The spoken form is a modern-English translation, not a summary; the original wording stays as this record's text, shown at Level 3. It is rendered from this record's own text field only - nothing added from the source beyond it.
```

## Not settled
- `confidence.divergence_note` ("The acts reach us through the conciliar collections; ... is preserved because a notary was writing it down") uses archivist wording and names a notary no line shows; it is a confidence field and was not changed here.
- `retrieval.retrieve_when` line "how much of this world's account would survive scholarly checking" is a trigger line, left as it is.
- The quoted acts stand inside the editor's prolegomena of the Theodoret volume; the same session is also vendored in npnf214 under ijc.source.chalcedon-acts. Whether the citation should move there is for the project lead.

## Round 1 review fixes

Review: `Build/Ministry/Operations/Audits/ijc_full_read_review_round1_part16_2026-12-20.md`.

- Finding 3, applied as worded. `modern_lens_note`: OLD "even the cries that make the church look worst." NEW "even the cries that make the church look bad." Passage: `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`, lines 3271-3280, "Cast out the fighter against God! Cast out the Jew!" ... "Cast out the murderer Dioscorus!"; nothing ranks them. Readability: FK 8.0, FRE 76.8.
- Finding 2 (non-blocking, reviewer asked no fix) and brief rule (b) with the one-entry-per-source rule: the pass's NEW second `ijc.source.theodoret-he` entry is REMOVED. Its words: "Chalcedon, the acts as printed in the volume's prolegomena on Theodoret, the shouting of both parties at Theodoret's entry and the presidents' rulings until the documents were read (cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 3231-3300)" with `license: public-domain`. Why: a new entry citing the editor's prolegomena, which lies outside the `work:` of `ijc.source.theodoret-he` (the Historia Ecclesiastica), and a second entry for a source the record already cites. The base entry (lines 3288-3292) stays exactly as it was. The spoken sentences of the note stood at base on the same scene (base note already quoted lines 3272 and 3280) and on the quoted text itself; no sentence was taken out.

### Possible widening for the project lead
- `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`, lines 3231-3300: the acts of Chalcedon's first session as quoted in the editor's prolegomena (from Labbe, note 84), the shouting at Theodoret's entry and the presidents' rulings until Constantine the secretary read the documents. Whether this stands under `ijc.source.theodoret-he`; the scene is not in npnf214 (reviewer searched "vulgar cries", "Cast out the Jew", "murderer Dioscorus").

### Left for the lead
- `divergence_note` ("reach us", "preserved", "a notary was writing it down"); reviewer's minimal wording if edited: "what a shouting room sounded like is set down in the acts." Not changed here (divergence_note is the lead's).
- `use_note.years` (451), unchanged.

Gates: all PASS / 0 failures; PyYAML loads.
