Sentences read: 9 | supported+fair: 3 | stretch: 2 | unsupported: 1 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 3 | changed: 4 | held: 5

# ijc.quote.a-fine-talent-for-making-verses

The quotation `text` matches cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 41382-41385 (De Viris Illustribus ch. CIII). It was not touched. `modern_rendering` is faithful ("heroic metre" becomes "the verse form of epic poetry").

## Changes
1. `modern_lens_note`. OLD: "This is easy to read as a hobby and it was not one. Damasus's verses were cut into stone and set over the tombs of the martyrs in the Roman catacombs - the poems ARE the monuments, and this one-sentence notice is the nearest contemporary witness to a program that physically reshaped the city's holy places. What survives of that world for an archaeologist to find is largely this man's poetry in marble." NEW: "This is easy to read as a hobby. Yet in Jerome's short notice of Damasus, these verses are the only work he names." Classes:
   - The inscriptions over the martyrs' tombs: rests only on an editor's note, npnf203 lines 10222-10228, which quotes Northcote and Brownlow's Roma Sotterranea.
   - "nearest contemporary witness" and "physically reshaped": stretch (ranking and scale).
   - "What survives ... poetry in marble": unsupported, and archivist talk.
   - The new sentence rests on ch. CIII itself (lines 41382-41385), where the verse works are the only works named.
2. `use_note.means`. OLD: "Jerome, once Damasus's secretary, records that the Roman bishop was known for publishing many short works in verse and died under Theodosius near eighty." NEW: "Jerome records that Damasus, bishop of Rome, had a fine talent for verse and published many short works in it, and that he died under Theodosius near eighty." Class: "secretary" rests on a text with no source record in this world (see Not settled). "Known for" was a mild stretch. The new wording follows ch. CIII, lines 41382-41385.
3. `use_note.not_for[1]`. OLD: "...rather than an admiring former secretary of Damasus". NEW: "...rather than as one who praises Damasus". Same reason as change 2. The praise is "had a fine talent" (line 41382).
4. `retrieval.retrieve_when`: removed "participant asks what physically survives of this world, or what a dig would find" and "participant asks how the martyrs were remembered or marked". Both were forced by the removed lens-note claim; the record no longer answers them.
5. `use_note.status`: changed from reviewed to provisional, because spoken fields changed.

## Checked and left as it is
- `modern_rendering`: faithful to lines 41382-41385.
- `use_note.not_for[0]`, on the notice not describing the inscriptions: true of ch. CIII.

## Held claims
- "Damasus's verses were cut into stone and set over the tombs of the martyrs in the Roman catacombs", "the poems ARE the monuments", and "a program that physically reshaped the city's holy places".
  - Searched every edition file named by records/ijc/source/*.md for catacomb, epigram, inscription and tomb near Damasus.
  - The only match is the editor's endnote at npnf203, lines 10222-10228.
  - Supporting these would need a vendored ancient text, such as Damasus's own epigrams, with a source record in this world.
- "Jerome, once Damasus's secretary".
  - Searched all ijc source files.
  - The support found is Jerome's Apology against Rufinus II.20 (npnf203, lines 53850-53858: "He had given me some papers about church affairs to get copied") and an editor's endnote quoting Jerome's Ep. 123 (npnf203, lines 45585-45592).
  - The Apology has no source record in this world (only De Viris does).

## Confidence
None.

## Removed body (verbatim)
```
Opened for F3-T and F5-E together - both cells were served by a term record citing
this same chapter, and one sentence honestly answers both. ijc.term.primatus cites it for "the
epigraphic program's contemporary witness"; ijc.term.martyrium for "the verse program's".

The sentence is slight and the lens note carries the weight, which is the honest arrangement: what
Jerome wrote is a line about a talent, and what it points at is a city rebuilt around its
martyrs.
```
The old body held no sentence that only cites the passage, so nothing was kept. The quote checker resolves the file from the source record's `edition` (gate quote-verbatim: 0).

## Not settled
- A possible new source record: Jerome, Apology against Rufinus, in cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml (from line 50868; II.20 at lines 53850-53858). It would support "once Damasus's secretary" or a milder form.
- `confidence.divergence_note` (not a spoken field, left as it is) still says "a bishop he had served as secretary" and "known as his defining public work". "Defining" is a stretch. The project lead should decide on it.
- Dates: `divergence_note` "c. 393" and `use_note.years` 392-393 rest on the standard chronology (ch. CXXXV gives "the fourteenth of the Emperor Theodosius", npnf203 line 41788). Left as they are.
- `retrieval.retrieve_when[0]` ("whether this world's church is the same as any church today") does not fit this quote. It was left alone because no removed claim forces the change.

## Round 1 review fixes
Review: `ijc_full_read_review_round1_part12_2026-12-20.md`.

- Finding 3, applied as worded. `modern_lens_note`: OLD "This is easy to read as a hobby. Yet in Jerome's short notice of Damasus, these verses are the only work he names." NEW "This is easy to read as a hobby. In Jerome's short notice of Damasus, these verses are the only works he speaks of." Passage: cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, De Viris CIII, lines 41382-41385: "had a fine talent for making verses and published many brief works in heroic metre. He died in the reign of the Emperor Theodosius at the age of almost eighty." No work is named by title.
- World shape rule (Damasus: "No inscriptions"; Jerome's notice names no shrine), applied in my own words. `use_note.not_for[0]`: OLD "a claim that this notice itself describes the verse inscriptions over the martyrs' tombs". NEW "a claim that this notice names any shrine, tomb or inscription". The old line took the inscriptions as given, which no licensed passage here grounds (the reviewer's search of damasus near martyr/tomb/inscri found only an editor's endnote). The notice at lines 41382-41385 names none of the three.
- Ruling on `confidence.divergence_note` ("secretary", "defining"): left for the project lead (a `divergence_note`; part 14 of the review names the same words).
- Ruling on `retrieve_when[0]`: no fault forces a change; left as it is.
- Dates "c. 393" and years 392-393: left for the project lead.
