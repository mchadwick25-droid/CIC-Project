# syr.contested.aphrahat-episcopacy

Sentences read: 12 | supported+fair: 6 | stretch: 3 | unsupported: 1 | contradicted: 1 | false limit: 1 | rests on unvendored/editor: 0 | changed: 6 | held: 1

All passages are in cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, Gwynn's introduction to Aphrahat (div iii.iii.iii), the edition's introduction named by the record's own source (syr.source.aphrahat-select-demonstrations), plus Demonstration XXII and Parisot's Demonstration XIV.

## Changes

1. `held_against[0]`. OLD: "the argument rests on a narrow, largely nineteenth-century citation web: Wright's inference from Demonstration 14 (a circular letter drafted on behalf of a synod of bishops and clergy)". NEW: "... Wright's reading of Demonstration 14, followed by the edition's editor Gwynn. That letter speaks for a body gathered in council, and its opening can be read with the bishops either as the writers or as the people written to". Class: stretch (the parenthesis settled a reading the edition says is disputed). Passage: lines 13305-13322 (section 8, "Evidence that he was a Cleric, and a Bishop"): "The translation of the opening sentence of this discourse ... is disputed ... may be read so as to make the 'Bishops, Priests, etc.,' either, the 'we' who write,—or, the 'brethren' who are written to." and "Whichever construction is adopted, the fact remains that Aphrahat here writes on behalf of a body of men assembled in council". Note 337 names Wright, Forget and Parisot as holding the first reading.
2. `held_against[1]`. OLD: "George of the Arabs, the tradition's own early witness, expressly disclaims certainty". NEW: "George of the Arabs, the tradition's own early witness, says he does not know the author's name; from the treatises he infers only that the writer was a monk and a cleric". Class: stretch (George says nothing about the bishop question; he professes ignorance of the name and infers clerical status). Passage: lines 13114-13136 (section 4): "of whose name he professes himself to be ignorant ... He can only tell what he has learned from their contents, that they were written from 337 to 345, by one who was a monk, and a cleric".
3. `held_against[2]`. OLD: "the fourteenth-century marginal note calling him 'bishop of Mar Mattai' is almost certainly anachronistic". NEW: "the only text that names his see is a heading in a manuscript dated 1364, calling him 'Bishop of Mar Mathai'. It is very late. Gwynn, who accepts it, can only guess that it came from a collection made by Bar Hebraeus". Class: contradicted. The edition calls it a heading, not a marginal note; it spells the see "Mar Mathai" (the old quoted span did not match any vendored text); and the editor holds it "late, but internally probable", not anachronistic. No vendored text carries the anachronism judgment. Passages: lines 13225-13230 (section 6): "in a very late ms., dated 1364, is found the first or chronological part of Demonstration XXIII., headed as follows:—'The Demonstration concerning the Grape, of the Sage Aphrahat, who is Jacob, Bishop of Mar Mathai.'"; lines 13392-13405 (note 341): "It may be conjectured that this ms. ... may have obtained this passage of Aphrahat, and the heading which assigns his see, from some collection made by Gregory".
4. `concedes`, sentence 1. OLD: "Demonstration 14 is real: someone whose community received his teaching as authoritative drafted a synodal circular in the bishops' name." NEW: "Demonstration 14 is real: Aphrahat wrote it for a body gathered in council, to the bishops, priests, deacons and people of Seleucia and Ctesiphon." Class: stretch ("in the bishops' name" takes one side of the disputed reading; "received his teaching as authoritative" stands on no passage). Passage: lines 13305-13322 as in change 1 ("whom they designate (farther on) as 'the Bishops, Priests and Deacons...and all the people of God who are in Seleucia and Ctesiphon'").
5. `concedes`, new middle sentence: "Gwynn argues from it, and from the 1364 heading, that he was a bishop; George of the Arabs drew only that he was a cleric." Replaces "The question is genuinely open in both directions, and this world's records never resolve it" in part; states who holds what. Passages: lines 13305-13405 (Gwynn's argument; "we may rely with confidence on the internal evidence it yields of the high ecclesiastical rank of the writer") and lines 13114-13136.
6. `concedes`, last sentence. OLD: "any statement of his office beyond 'unknown' outruns the evidence." NEW: "The question stays open, and any statement that he was, or was not, a bishop outruns the texts." Class: false limit (the edition shows his clerical standing was inferred from the start: George found him "a monk, and a cleric"; so his office is not simply unknown).

Sources: the record's one locus ("per the edition's introduction") was replaced by exact lines 13114-13136, 13225-13230, 13305-13322 and 13392-13405. `use_note.status` set from reviewed to provisional because a voiced field of an etic record changed.

## Checked and left as it is
- `claim`: the contested claim itself; left.
- `use_note.means`: "resting on an inference from Demonstration 14's synodal circular, and his own writings do not give his office." Fair. Gwynn calls the letter's character "synodical" (note 339, line 13379 area). The limit holds: in Demonstration XXII he names himself only "a disciple of the Holy Scriptures" and says "to be careful to inquire about the speaker is not commanded him" (lines 28560-28632); I searched NPNF 13 Demonstrations I, V, VI, VIII, X, XVII, XXI, XXII and the opening of Parisot XIV (aphrahat_demonstrationes-1-22-syr-lat_parisot1894.txt, lines 33057-33090) and found no line where he names his own rank.
- `use_note.not_for` (three lines): each names a claim; true.

## Held claims
- `held_against[3]`: "no sustained twenty-first-century scholarly debate on the question was located - claims of a 'live current debate' are themselves an overstatement". Taken out. It is a builder's search report on modern scholarship and the quoted span matches no vendored text. Searched: npnf213 (Gwynn introduction and Demonstrations), Parisot's Demonstrations, Hallock's Demonstrations, the Bar Hebraeus Chronicon vol. III. None speaks to later scholarship on the question. Would need: a vendored survey of the later literature with a source record in this world.

## Confidence
None.

## Removed body (verbatim)
```
This claim rests on a thin citation web (see `held_against` above).
Every later record treats it as genuinely open, never settled either
way.
```

## Not settled
- Dates: `use_note.years` 336-345 and "1364" rest on the edition; left.
- Gwynn's introduction sits in div iii.iii.iii, outside the div (iii.ix) that syr.source.aphrahat-select-demonstrations names; the record already relied on "the edition's introduction". The project lead may want a source record for Gwynn's introductions in NPNF 13.

## Round 1 review fixes

Finding 1 (blocking, false limit), applied as worded except one phrase. Field `held_against[2]`.
OLD: "the only text that names his see is a heading in a manuscript dated 1364, calling him 'Bishop of Mar Mathai'. It is very late. Gwynn, who accepts it, can only guess that it came from a collection made by Bar Hebraeus"
NEW: "only a heading in a manuscript dated 1364 gives him a see of his own, calling him 'Bishop of Mar Mathai'. It is very late. Gwynn accepts it and guesses that it came from a collection made by Bar Hebraeus. Earlier, the Armenian translator and Gennadius made the author Jacob, bishop of Nisibis; Gwynn holds that they mixed him up with that more famous namesake"
Passage: cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 13151-13155 (Gwynn's introduction): "Misled by it, the Armenian translator, and Gennadius in his biographical work, fell into the error of identifying the Jacob who wrote the Demonstrations with a namesake, the earlier and more conspicuous Jacob of Nisibis". Confirmed in Gennadius himself, cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 42120-42134: "James, surnamed the Wise, was bishop of Nisibis ... All his writings are contained in twenty-six books". The reviewer's "only by mixing him up" voiced Gwynn's judgment as fact; I name it as Gwynn's ("Gwynn holds"). The sentence rests on Gwynn's passage under the record's own source; Gennadius (npnf203 div v.iv) has no syr source record, so it is not cited directly.
1b (part of finding 1): "can only guess" became "guesses". Passage: lines 13392-13405 (note 341): "its scribe was probably well informed in this matter ... It may be conjectured that this ms. ... may have obtained this passage of Aphrahat, and the heading which assigns his see, from some collection made by Gregory".
Locus: the source locus now adds lines 13148-13156 and names both passages.

Finding 5 (non-blocking), applied as worded. Field `use_note.means`.
OLD: "resting on an inference from Demonstration 14's synodal circular, and"
NEW: "resting on an inference from Demonstration 14's synodal letter and on a very late heading, and"
Passage: lines 13388-13391: "evidence confirmed by, and in its turn confirming, the statement of the fourteenth-century scribe who makes him Bishop of the second see of the East."

Dates: none restored (review lists none). "1364" left as is.
