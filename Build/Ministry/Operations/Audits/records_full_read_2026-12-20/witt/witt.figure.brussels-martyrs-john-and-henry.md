Sentences read: 9 | supported+fair: 5 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 2 | changed: 3 | held: 1

# witt.figure.brussels-martyrs-john-and-henry

## Changes
- `bridge_line`, sentences 3-4. OLD: "He later named others who died for the teaching. Henry of Zutphen was burned in Holstein in 1524, Caspar Tauber at Vienna, and George the bookseller in Hungary." NEW: "In a later letter he told of another who died. Henry von Zutphen, the Bremen evangelist, was hanged and burned in Dietmarschen in 1524." Class: rests on a vendored text with no source record in this world, plus an editor's place. The list (Zutphen, Tauber at Vienna, George the bookseller in Hungary) comes from Luther's The Burning of Friar Henry in Dithmarschen, cic/texts/luther_works-v4-selected_various1931.txt, lines 8733-8742 ("Of these your Henry Zutphen doth verily outshine all ... With them belong also Caspar Tauber burned at Vienna,* and George the bookseller in Hungary"), but no witt source record names that work. "Holstein" is the 1931 editor's word (same file, line 8555, introduction). What a witt source does carry: Luther to John Brismann, 11 January 1525, cic/texts/luther_letters-of-martin-luther_currie1908.txt, lines 9334-9362: "Our Henry von Zutphen, the Bremen evangelist, was hanged and burned with cruel fanaticism in Dietmarschen." The Zutphen death is kept in that form.
- `confidence.divergence_note`. OLD: "the ballad that is this library's only source for them is composed in a hagiographic, commemorative register". NEW: "the ballad, this record's main text for them, is composed in a hagiographic, commemorative register (Luther's own July 1523 letter in Currie also names them, as Heinrich and Johann)". Class: false limit. Passage: Currie lines 8290-8312, to the Christians in Holland, Brabant, and Flanders (July 1523): "Christ's two precious gems, Heinrich and Johann in Brussels, should have held their lives of so little account as to yield them up to His honour."
- `sources`: added witt.source.luther-letters-currie with both loci.
- Body cut (below).

## Checked and left as it is
- `bridge_line` sentence 1 (two young monks, John and Henry, burned at Brussels for refusing to recant): Hymn V, cic/texts/luther_hymns_bacon-allen.txt, lines 1744-1800: "One of these youths was called John, / And Henry was the other"; "They bade them God's dear Word abjure"; "Their monkish garb from them they take"; "Two fires were lit". Supported.
- `bridge_line` sentence 2 ("Luther wrote his only martyr-ballad for them"): of all the hymns in Bacon's complete edition, only Hymn V is a martyr song (search for "martyr" in the file finds only Hymn V's heading and stanza 2, Bacon's introduction on it, and a later hymn's "martyrs' noble army" line 3804). Fair.
- `divergence_note` remark that "Augustinian" does not occur in connection with them: true of the ballad. The word "Augustine monks" occurs only in Currie's editorial headnote (line 8295) and "Augustinian" in the 1931 editor's introduction (v4 line 8537); both are editors.

## Held claims
- "Caspar Tauber at Vienna, and George the bookseller in Hungary" (and "He later named others"). Searched every witt vendored file named by a source record (luther_works v1-v4, v6, Currie, Table Talk, Bacon hymns, Bondage, catechisms, Augsburg Confession and Apology, Kidd, Weimar 30.3, Corpus Reformatorum 27, Smith Small Catechism). Only v4's The Burning of Friar Henry (lines 8740-8742) carries them, and it has no witt source record. Needed: a witt source record for that work.

## Confidence
None.

## Removed body (verbatim)
```
Narratable: true as a pair, and only as a pair - the boundary this record holds to deliberately, per
this project's own discipline against inventing individual distinction the source does not supply. The
vendored ballad names both men and states plainly that they died together, for the same refusal, on the
same day; it gives no line, image, or reported word that belongs to one of them rather than the other.
Building two separate figure records, or narrating one as somehow more central than the other, would
manufacture a distinction the source itself never draws. This single record accordingly stands for both
men together, exactly as the ballad itself presents them.

What is documented: two named monks, burned at Brussels on 1 July 1523, after examination by Louvain
theologians, for refusing to give up an evangelical teaching. What is not documented, anywhere in this
library: either man's age, family name, order beyond what the ballad itself implies ("their monkish
garb... and gown of ordination" taken from them before the burning - the vendored text's own words,
not a stated religious order by name), or any individually attributed word, thought, or action. The
scholarly identification sometimes given outside this library (Hendrik Vos and Johann van Esschen, as
Augustinian friars) is not this library's own text and is carried here, in names[], only as a disclosed
external identification - never narrated as though the vendored ballad itself supplied it.
```

## Not settled
- Possible new source record for the project lead: Luther, The Burning of Friar Henry in Dithmarschen (1525), vendored in cic/texts/luther_works-v4-selected_various1931.txt (introduction from line 8530, text from about line 8700, "The History of Friar Henry Zutphen" from line 8866). It would carry the held names and Luther's calling John and Henry "the first martyrs of all".
- Dates: `bridge_line` "in 1523" (Bacon's bracketed correction of the ballad's own MDXXII, hymns file line 1745) and "in 1524" for Zutphen (the 1931 editor, v4 line 8555, "December 10, 1524"; Luther's letter of 11 January 1525 says only that it had happened). Left as they are.
- `dates.display` and `retrieval.prefer_instead` untouched (code-like and retrieval fields).

## Round 1 review fixes
Review: witt_full_read_review_round1_part13_2026-12-20.md, plus cross-set items in parts 2, 14 and 18.

- World rule, Brussels date (applied). `bridge_line` s1. Old: "Two young monks, John and Henry, were burned at Brussels in 1523 for refusing to recant." New: "Two young monks, John and Henry, were burned at Brussels in 1523, as later editors date it, for refusing to recant. The song's own heading gives the year as 1522." Passage: cic/texts/luther_hymns_bacon-allen.txt, lines 1744-1745, "the Sophists of Louvain in the year MDXXII [July 1, 1523]" (the bracket is Bacon's); lines 148-150, "Which took place in the year 1522." [The real date of the event was July 1, 1523". The year 1523 is kept (dates stay). Locus added to the hymn source entry: heading lines 1744-1745. Readability: FK 6.6, FRE 68.7.
- N1, `confidence.divergence_note` ("Augustinian" ... "the vendored text"): left for the lead (divergence_note). Passage: Currie line 8295, "Heinrich Voes and Johann Esch, Augustine monks" (Currie's headnote).
- Part 18, "say the Brussels two are the only people shown to have died for the teaching": declined. The record names Henry von Zutphen (bridge_line s5; Currie 9359-9361) and says nothing of "only". "his only martyr-ballad" is fair: Bacon gives one martyr hymn (hymns lines 1740-1745).
- Part 2, count told two ways (this record names Zutphen, not Leonhard Kaiser): declined. "In a later letter he told of another who died" makes no exclusive claim; nothing in it contradicts Currie 11138-11170.
- Part 14, The Burning of Friar Henry (v4 lines 8733-8739): this record makes no limit that the passage breaks (it does not say Luther wrote only a song and a letter). No witt source record names that work, so it is not added. Left as it stands.
