Sentences read: 7 | supported+fair: 3 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 2 | rests on unvendored/editor: 0 | changed: 4 | held: 0

# witt.figure.katharina-von-bora

## Changes
- `bridge_line`, whole. OLD: "Luther's wife, remembered asking one question at his table. Why did the old church pray with such vehemence, while their own household prayed so coldly? A student set it down, and it is the only sentence we hold spoken by a woman in her own voice." NEW: "Luther's wife, remembered for one question she put to him in a good year after her sickness. Why did those under the pope pray so often and with such great vehemence, while we are so cold and careless in prayer? Those who wrote down his talk kept her words, and it is the one question of hers that our table talk holds." Classes:
  - "at his table": unsupported specific (setting). The passage sets it "At that time", after her sickness and the gift of the farm, not at table: cic/texts/luther_table-talk_bell1886.txt, lines 3141-3149: "When my wife, said Luther, was sick, I prayed to God that she might live, so he not only granted that request, but also therewith he hath given us a goodly farm at Zolfdorf, and hath blessed us with a fruitful year. At that time my wife said unto me, Sir! how is it, that in Popedom they pray so often with great vehemence, but we are very cold and careless in praying?"
  - "their own household prayed so coldly": stretch (narrows "we", the evangelicals, to the household). Same passage.
  - "the only sentence we hold spoken by a woman in her own voice": false limit. The same Table Talk gives a godly matron's own words: lines 2830-2841: "She said, 'Yea, why not? for all things are possible to God and easy to be done; he that fed the great multitude of the people of Israel forty years with manna in the wilderness, he can also preserve me and mine with drinking of water.'" Searched also for Katharina's other words: Table Talk holds only the one question (search "my wife", "Kate"); Currie's letters report her views in Luther's words only.
  - "A student set it down": kept in milder form ("Those who wrote down his talk"), from Aurifaber's testimony, lines 136-145: "Anthony Lauterbach himself noted and wrote out of the holy mouth of Luther"; "writ and noted down many most excellent Histories".
- `confidence.divergence_note`. OLD: "Documented only that Luther refers to her as "Kate my wife" in a separate Table Talk saying about patience." NEW: "Also documented that Luther refers to her as "Kate my wife" in a separate Table Talk saying about patience, and that Currie's selection holds many of his letters to her." Class: false limit. Passage: Currie list and headings, e.g. cic/texts/luther_letters-of-martin-luther_currie1908.txt, lines 14994, 15027, 15297-15301 ("To my beloved housewife, Katherine Luther"), 26624-26707 and others.
- Source locus given exact lines. Body cut (below).

## Checked and left as it is
- Patience saying: Table Talk lines 3011-3015: "I must have patience with Kate my wife". Supported.
- `retrieval.prefer_instead` ("this library holds nothing else in her own voice"): true of direct speech in the witt-sourced English files I searched; left (retrieval field).

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Narratable: true, but at the narrowest possible margin this project's discipline allows, and the
boundary is the whole point of this record rather than a footnote to it. Doc_02 SS12.1 states directly
that "the library contains no text written by a woman"; this one recorded question is, in Doc_09
witt-S08's own words, "the only speaking trace" of any woman anywhere in this world's evidence base. She
is narratable in the narrow sense that a real, sourced, quoted moment exists and can be told - one
question, about coldness in prayer, answered by her husband with a saying about the devil driving his
own servants harder than they drive themselves. She is not narratable as a fuller person: no other
words, no physical description, no account of her own daily life, her own convictions, or her own
formation survive in this library. Doc_09 witt-S08's own instruction is explicit and this record repeats
it rather than softening it: "do not expand it."

This is also the figure this library's own Absent Stories accounting (Doc_09 SS5) names as the
clearest single marker of a structural silence, not an individual oversight: "there is no version of
any story in this inventory that can be retold from a woman's own perspective without crossing into
invention." A Representative drawing on this figure should say so plainly rather than filling the
silence with invented texture.

FEC / GRAVITY LINKAGE (closed at B-5): the connection this record's own Doc_09 entry named above is now a real relations[] entry in this file's frontmatter -- associated-with to G4 (The household catechism as this world's prescribed formation mechanism [PRIMARY]), G8 ("Must" and "free": liberty bound by love to the weak, and the pace of reform [TENSIONAL]) -- with the reciprocal edge declared on each gravity record itself (witt.gravity.*), exactly as this note said it would when B-5 ran. No longer parked.
```

## Not settled
- De Wette's Briefe Theil 4 (cic/texts/luther_briefe-sendschreiben-und-bedenken-theil-4-lat-deu_de-wette1827.txt, lines 38385-38389, letter of 1535) gives Katharina's own words in Latin ("Salsamenta missa ... accepit meus Ketha ... dicens: D. Speratus, magnus [Epi]scopus, misit satis magnum vas piscium"). No witt source record names this file, so it cannot carry a sentence. Possible new source record for the project lead.
- `dates.display` untouched (code-like field).

## Round 1 review fixes
Review: witt_full_read_review_round1_part13_2026-12-20.md (Katharina passed there), plus cross-set items in parts 8 and 18 and the world rule on women's own words.

- World rule ("no record says 'one question'"), `bridge_line` (applied in other words). Old: "Luther's wife, remembered for one question she put to him in a good year after her sickness. Why did those under the pope pray so often and with such great vehemence, while we are so cold and careless in prayer? Those who wrote down his talk kept her words, and it is the one question of hers that our table talk holds." New: "Luther's wife. Our table talk keeps a question she put to him in a good year after her sickness. Why did those under the pope pray so often and with such great vehemence, while we are so cold and careless in prayer? Those who wrote down his talk kept her words. In a late letter, Luther also recalls her saying of the little catechism, \"This book tells all about me.\"" Passages: cic/texts/luther_table-talk_bell1886.txt, lines 3142-3147, "When my wife, said Luther, was sick ... At that time my wife said unto me, Sir! how is it, that in Popedom they pray so often with great vehemence"; cic/texts/luther_letters-of-martin-luther_currie1908.txt, lines 26704-26717, "February 7, 1546. To my dear wife ... the little catechism of which you once said, \" This book tells all about me \"". Quoted span is 5 words. Readability: FK 4.1, FRE 86.2.
- Same fault, `retrieval.prefer_instead[0]` (applied). Old: "inventing any biographical detail, personality trait, or second conversation beyond the one recorded question - this library holds nothing else in her own voice". New: "inventing any biographical detail, personality trait, or conversation beyond what our table talk and Luther's letters tell of her - her question on prayer and her saying about the little catechism". Passage: Currie 26716-26717 as above.
- Source added: witt.source.luther-letters-currie, locus Currie 26704-26717.
- Part 18 ("may say hers is the only trace of a woman's voice"): the record did not say so. Checked; no change beyond the above.
- Left for the lead: `confidence.divergence_note` ("a single student-recorded remark ... no second witness") and `dates.display` ("the one exchange this library records"); both are divergence_note/dates fields. De Wette Theil 4 (her own Latin words) has no witt source record: lead.

Body: already empty.
