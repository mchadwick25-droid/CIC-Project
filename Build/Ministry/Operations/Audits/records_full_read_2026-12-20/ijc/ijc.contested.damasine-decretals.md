# ijc.contested.damasine-decretals

Sentences read: 9 | supported+fair: 5 | stretch: 1 | unsupported: 2 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 1 | changed: 3 | held: 0

## Changes

1. `held_against[1]`. OLD: The transmission channel (Rome's own later compilers) is precisely the interested party. NEW: The transmission channel (later compilers of canon collections) is itself an interested party - Percival, the councils' own editor, names the false decretals as forgeries made to advance papal claims. Class: unsupported specific ("Rome's own" compilers: no passage names them; Percival places the false decretals' collection "possibly at Mayence"). Passages: cic/texts/npnf214_seven-ecumenical-councils.xml, lines 890-905 ("Forgeries, as the false decretals, to advance papal claims we are unfortunately familiar with") and lines 2218-2232 ("the 'false decretals' ... This collection was made somewhere about the year 850, and possibly at Mayence ... undoubtedly spurious"). Named as the editor's judgment, in this etic record. New `sources` entry: ijc.source.chalcedon-acts (same edition, Percival's apparatus), license copied from the 25 existing entries for that source (public-domain).
2. `concedes`. OLD: the epigraphic program is contemporary, physical, and witnessed by Jerome, who worked in his chancery. NEW: Jerome records that he had "a fine talent for making verses" and published many brief works in heroic metre. Class: stretch ("epigraphic program ... physical": Jerome speaks of verses, not inscriptions) and rests on texts with no source record or on an editor ("who worked in his chancery" stands only on Rufinus, npnf203 lines 45583-45597, who has no source record in this world, and on the editor's quotation of Jerome's Letter CXXIII inside it). Passage: cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, De Viris Illustribus 103, lines 41380-41384: "Damasus, bishop of Rome, had a fine talent for making verses and published many brief works in heroic metre."
3. `concedes`. Added to "Rome's primacy-claiming under Damasus is Documented" the passage that carries it: (his letter in Theodoret speaks of the reverence due to the apostolic see). Passage: npnf203 lines 16066-16100, Theodoret V.10: "Inasmuch as your love renders to the apostolic see the reverence which is its due".
4. `sources` loci for Theodoret and Jerome given exact lines; the Jerome locus no longer says "epigraphic program".

## Checked and left as it is

- `claim`, `use_note`: the contested position and its guard; fair.
- Theodoret's synodical letters of Damasus: II.17 (npnf203 lines 10196-10323) and V.10-11 (lines 16066-16160). Supported.
- `held_against[0]`: the general incentive to forge rulings for papal claims stands on Percival (lines 890-905). The specific judgment that much of the corpus under Damasus's name is doubtful rests on modern scholarship (the body names Pietri 1976). The world file says this record carries that doubt by decision, so it stays; see Not settled.

## Held claims

None.

## Confidence

None.

## Not settled

- `held_against[0]`: no vendored file of this world names the decretals under Damasus's name as doubtful; I searched every edition this world's source records name for "decretal" with "Damasus", "spurious", "genuine", "forged". It stays because the world's ruling places that doubt in this record.
- Rufinus (npnf203, from line 45583) says Jerome "usually acted for" Damasus in such matters. Rufinus has no source record in this world; possible new source record for the project lead.
- Dates: `use_note.years` 366-384 rest on the standard chronology; left as they are.

## Removed body (verbatim)

```
Rebuilt from the reviewed Doc_02 SS2 (the Damasus entry's Transmission
History finding - "the single most important Transmission History
finding for this strand") and legacy Registry row 15 (Confidence D,
never licensed as a block). Standing discipline across this build: NO
record cites the contested decretal corpus in support of any claim;
Julius, Leo, the synodical letters, and the epigraphy carry Strand A.
This build's step-2 finding sharpens the legacy picture: Theodoret's
embedded synodical documents give Damasus a securely-transmitted
documentary voice the legacy Registry had not separately registered.
Pietri (1976) is the referenced modern treatment. canon_cells: F2-E
(isn't most of what's said about you legend, collected later / where is
your record thinnest - forged-attribution risk is that answer's honest
core for this strand).
```

## Round 1 review fixes

Review: `ijc_full_read_review_round1_part11_2026-12-20.md`, finding B1 (blocking). Applied as worded.

- `sources[2]` removed. Old entry: `ijc.source.chalcedon-acts`, locus "Percival's introduction to the councils (npnf214 lines 890-905, forgeries such as the false decretals made to advance papal claims) and his note on the canonical collections (lines 2218-2232)". Why: `records/ijc/source/ijc.source.chalcedon-acts.md` line 17 scopes the source to "The Definition of Faith, the Canons (esp. Canon 28), and Percival's extracts from the Acts of the Fourth Ecumenical Council". Lines 890-905 and 2218-2232 are Percival's general preface and his survey of the canonical collections, outside that scope.
- `held_against[1]`. Old: "The transmission channel (later compilers of canon collections) is itself an interested party - Percival, the councils' own editor, names the false decretals as forgeries made to advance papal claims". New: "The transmission channel (later compilers of canon collections) is itself an interested party." Passage read: `cic/texts/npnf214_*.xml` lines 897-899, "Forgeries, as the false decretals, to advance papal claims we are unfortunately familiar with"; lines 2219-2225, the Isidore Mercator collection "containing the 'false decretals'", "made somewhere about the year 850"; line 2216, "the Papal Decretals from Siricius to Anastasius II". None names Damasus, so the clause tied the record's subject to the false decretals on no passage, and the passage lies outside the source record's scope in any case.
- `held_against[0]` (the doubt in modern scholarship) left as it is: the world's ruling makes this record the one place that carries that doubt.

### Possible widening for the project lead
- `cic/texts/npnf214_*.xml` lines 890-905: Percival's general preface on papal claims at the councils; says forgeries "as the false decretals" were made "to advance papal claims".
- `cic/texts/npnf214_*.xml` lines 2218-2232: Percival's survey of canonical collections; the Isidore Mercator collection with the "false decretals", about 850, "undoubtedly spurious".
  Either a widening of `ijc.source.chalcedon-acts` or a new source record for Percival's apparatus. Neither names Damasus.
