Sentences read: 6 | supported+fair: 4 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 1 | changed: 1 | held: 0

# witt.figure.speratus

## Changes
- `bridge_line`, sentence 1. OLD: "Paul Speratus wrote at least three of the eight hymns in the first Wittenberg hymn-book, in 1524." NEW: "Later tellers name Paul Speratus as the writer of at least three of the eight hymns in the first Wittenberg hymn-book, in 1524." Class: rests on an editor (Bacon, 1883), voiced as the community's own knowledge; now voiced as later tellers. Passage: cic/texts/luther_hymns_bacon-allen.txt, lines 685-692: "The earliest hymn-book of the Reformation ... was published at Wittenberg in 1524, and contained eight hymns, four of them from the pen of Luther himself; of the other four not less than three were by Paul Speratus". (The hymn-book itself is not vendored.)
- Source locus given exact lines. Body cut (below).

## Checked and left as it is
- Sentence 2 ("We know almost nothing else about him"): searched all witt vendored files for Speratus. Only Bacon (lines 105-109, 685-692), an editor's introduction in Weimar 30.3 (lines 39505-39516, Bishop of Pomesania; editor, not voiced) and de Wette (no witt source record) name him. Fair.
- Sentence 3 (said to have delighted Luther when a traveler from Prussia sang it beneath his window): Bacon lines 689-692 ("caused Luther such delight when sung beneath his window by a wanderer from Prussia") and 105-108 ("is related to have made so deep an impression"). Fair, already framed as hearsay.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Narratable: true, but at a boundary this record states with unusual care, because the temptation to
overclaim is real and specific here. What is genuinely Documented is narrow and biographical almost not
at all: Speratus is named as the author of at least three of the eight hymns in Wittenberg's earliest hymn-book
(1524), a fact Bacon's Introduction states directly and this record has verified against the vendored
text. Everything else commonly attached to this figure - that he personally sang under Luther's window,
that the encounter is a verified historical meeting between the two men - is not what the vendored text
itself supports. The anecdote names its own singer only as "a wanderer from Prussia," never as Speratus
in person; Speratus is named, throughout this library, only as the hymn's author, never as the
anecdote's protagonist. witt.story.speratus-hymn-under-the-window's own text narrates the anecdote at
exactly this narrower level, and this figure record does the same: narratable as a named hymn-writer
whose work is attested to have reached and moved Luther, by tradition; not narratable as a person who
is shown, by this library's own text, to have stood beneath that window himself. No other biographical
fact about Speratus - birth, death, career, or any other writing - is attested anywhere in this library.

FEC / GRAVITY LINKAGE (closed at B-5): the connection this record's own Doc_09 entry named above is now a real relations[] entry in this file's frontmatter -- associated-with to G11 (German for the people: vernacular teaching and singing, Latin retained for the learned [SUPPORTING]) -- with the reciprocal edge declared on each gravity record itself (witt.gravity.*), exactly as this note said it would when B-5 ran. No longer parked.
```

## Not settled
- Dates: "in 1524" rests on Bacon (lines 685-688). Left.
- `dates.display` and `retrieval.prefer_instead` untouched.

## Round 1 review fixes
Review: witt_full_read_review_round1_part13_2026-12-20.md.

- B1 (applied in other words: sentence removed). `bridge_line` s2. Old: "We know almost nothing else about him." New: sentence removed; the field now reads "Later tellers name Paul Speratus as the writer of at least three of the eight hymns in the first Wittenberg hymn-book, in 1524. One of his hymns is said to have delighted Luther when a traveler from Prussia sang it beneath his window." Passages that break the limit, all editors' words: cic/texts/luther_works-v6-selected_various1932.txt, lines 3527-3531, "Luther commissioned I'aul Speratus to translate it. This translation appeared in the course of a few months"; cic/texts/kidd_documents-illustrative-of-the-continental-reformation-lat-deu-fra-eng_1911.txt, lines 10069-10070, "Speratus in Wittenberg, 1523, and in Konigsberg with Amandus, 1524", and lines 11206-11207, "Speratus, now 'bishop' of Pomesania". Because these are editors' notes, the reviewer's wording ("Later tellers add that Luther asked him ...") would voice an editor's fact; per the task message the limit sentence was dropped instead. Readability of the new field: FK 8.7, FRE 70.9.
- N5, `retrieval.prefer_instead[1]` (applied in other words). Old: "narrating any biographical detail about Speratus beyond his authorship of these hymns - none is attested in this library". New: "narrating any biographical detail about Speratus beyond his authorship of these hymns as our own knowledge - only later editors tell more of him, such as his German version of Luther's order of the Mass and his later office in Prussia". Passages as for B1.
- N5, `confidence.divergence_note` and `dates.display`: same false limit ("No biographical detail about Speratus survives in this library beyond his authorship of the hymns themselves"; "no other biographical detail, is given by any vendored source held here"). Left for the lead (divergence_note and dates fields).
- N7: accepted. The search report above (v6 and Kidd) corrects the earlier notes.

Body: already empty. No date changed ("1524" stands, Bacon hymns lines 685-688).
