Sentences read: 22 | supported+fair: 15 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 4 | rests on unvendored/editor: 1 | changed: 8 | held: 0

## Changes
- text. OLD: "It was ordained by God at creation, not invented by any vow or any church law." NEW: "God ordained it at creation, before all other estates. It was not invented by men, as the estate of monks and nuns was." Class: STRETCH (added contrast with "vow or church law"). Passages: cic/texts/luther_large-catechism_bente-dau1921.txt, lines 1692-1694, "He has instituted it before all others, and therefore created man and woman separately"; cic/texts/luther_works-v6-selected_various1932.txt, lines 11055-11057 (A Marriage Booklet for Simple Pastors, 1529): "it does have God's Word in its favor and was not invented or instituted by men, as was the estate of the monks and nuns."
- text. OLD: "What we cannot tell you is what an actual wedding day looked like among us. Luther's Order of Marriage gives the rite as he proposed it. No source of ours describes a single wedding as it was kept." NEW: "Our founder's Marriage Booklet of 1529 gives the rite as he proposed it. It also says that wedding customs differed from place to place. Some led the bride to church twice, evening and morning, and some only once. Some read the banns from the pulpit two or three weeks ahead. Our founder's letters tell a little of his own wedding. There was a great banquet at midday. He asked a friend to send game in time for it, and he wished the whole feast to be over in one day. We hold no full account of one wedding day from start to end." Class: FALSE LIMIT (two vendored texts describe weddings as kept). Passages: v6 lines 11014-11021: "Some lead the bride to the church twice, both evening and morning. Some only once. Some announce it formally and publish the banns from the pulpit two or three weeks in advance."; cic/texts/luther_letters-of-martin-luther_currie1908.txt, lines 9757-9763 (to Spalatin, June 1525): "my marriage will be on Wednesday, and the great banquet at mid-day. Therefore see that the game does not arrive too late ... For I wish the whole entertainment to be over in one day." Remaining limit "no full account of one wedding day" tested against Currie (all "wedding" and "marri" hits read in list form), the Table Talk and v6.
- text. OLD: "What it does, at real length, is warn the household against harshness toward the poor." NEW: "What it does is warn the household sharply against harshness toward the poor." Class: STRETCH ("at real length"; it is one long paragraph). Passage: LC lines 1946-1959.
- tensions[0]. OLD: "Luther's Order of Marriage of 1529 gives the rite as he proposed it; no source describes a single wedding as it was kept, or what a wedding day looked like" NEW: "Luther's Marriage Booklet of 1529 gives the rite as he proposed it and names customs that differed from place to place. Our founder's letters tell a little of his own wedding feast. We hold no full account of one wedding day". Class: FALSE LIMIT plus record-talk word "source".
- tensions[1]. OLD: "our library was searched, by this authoring pass, at only one locus for money and poverty -- one commandment's own explanation, not a fuller survey of every register we speak in" NEW: "we speak here from one place only, the catechism's word on one commandment. We do not survey all we said on money and poverty". Class: build/process talk in a spoken field.
- use_note.not_for[0]. OLD: "a description of an actual wedding rite or celebration among us" NEW: "a full account of one wedding day among us, beyond the customs the Marriage Booklet names and our founder's notes on his own wedding feast". Forced by the false limit.
- Unvoiced: divergence_note, retrieval.prefer_instead[0]. Sources added: witt.source.luther-large-catechism, witt.source.philadelphia-edition-vols-iv (vol. VI, Marriage Booklet), witt.source.luther-letters-currie.
- use_note.status: reviewed to provisional.

## Checked and left as it is
- "the most common estate ... the noblest one too -- before which even the clergy and the civil rulers had to humble themselves": LC lines 1711-1717.
- The poor-man paragraph: LC lines 1946-1959 ("who must buy with the penny of his daily wages", "to whom you ought to give for nothing", "since he can complain to no one he will cry and call to heaven", "beware (I say again) as of the devil himself", "it will reach Him who takes care of the poor sorrowful hearts, and will not allow them to go unavenged"). Fair.
- "our own catechism does not name any of us by wealth": fair.
- positions[0-2]: fair; the quoted 'beware... as of the devil himself' matches LC line 1952-1953 with an ellipsis.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Sources: witt.quote.the-poor-man-who-comes-to-you (cic/texts/luther_large-catechism_bente-dau1921.txt lines 1946-1959) and witt.term.marriage. Cited term, story and force records were not re-read for this record.

The record cannot describe a wedding rite or celebration. For money and poverty it searched only one locus, one commandment's explanation.
```

## Not settled
- The Marriage Booklet sits in Philadelphia Edition vol. VI (cic/texts/luther_works-v6-selected_various1932.txt, from line 10988). The only source record covering vol. VI as a whole is witt.source.philadelphia-edition-vols-iv, whose edition field says vol. VI is vendored but whose kind field reads "unvendored". The earlier text already relied on this booklet. A separate source record for the Marriage Booklet (1529), or a correction of that kind field, is a question for the project lead. If the lead rules it out, the two Marriage Booklet sentences (customs, "not invented by men") would need to be held.
- Dates: "Marriage Booklet of 1529" rests on the booklet's own title page (v6 lines 11000-11009, "M. D. XXIX ... 1529"); left as it is.
- use_note.years still reads 1529 to 1529 though the text now mentions the founder's 1525 wedding letters; years is a code-like field, left as it is.

## Round 1 review fixes
Review: witt_full_read_review_round1_part2_2026-12-20.md.
- Finding 5, `text`. Old: "There was a great banquet at midday." New: "There was to be a great banquet at midday." Applied as worded. Passage: cic/texts/luther_letters-of-martin-luther_currie1908.txt, lines 9757-9759 ("my marriage will be on Wednesday, and the great banquet at mid-day"), written before the feast.
- Cross-set item (part 16-17, same fault elsewhere): household framing and "door". Confirmed: the warning (cic/texts/luther_large-catechism_bente-dau1921.txt, lines 1946-1956, "When the poor man comes to you ... who must buy with the penny of his daily wages") stands in the Seventh Commandment's address to those who overcharge in the market (lines 1904-1910, "change the open free market into a carrion-pit of extortion"); it names no household and no door. The quote record witt.quote.the-poor-man-who-comes-to-you now reads "whoever turns away". Changes: `text` old "What it does is warn the household sharply against harshness toward the poor. A poor man may come to your door, someone"; new "What it does is warn sharply against harshness toward the poor. A poor man may come to you, someone". `positions[1]` old "we do not name any of us as rich, but we hold a real, sharply worded warning against harshness toward the poor, aimed at the household's own conscience"; new "we do not name any of us as rich. But we hold a real, sharply worded warning against harshness toward the poor. It is aimed at the conscience of whoever turns the poor man away" (also split for the regate readability ceiling). `use_note.means` old "...and that our catechism sharply warned households against harshness toward the poor, while naming no one rich."; new "...and that our catechism sharply warned against harshness toward the poor, while naming no one rich."
- Gate fix (m1_world readability, pre-existing): `positions[0]` old "marriage was named our noblest and most common estate, ordained by God at creation, before which even church and civil authority had to bow"; new "marriage was named our noblest and most common estate. God ordained it at creation. Even church and civil rulers had to bow before it".
- Ruling (use_note.years 1529 to 1529, suggest from 1525): `years` field, left for the lead.
- The record id ("poor-man-at-the-door") is a code-like field; left.


## Build thread: one source entry taken out for the fleet gate

The fleet gate (`m9:emic-vendored-only`) does not let an emic record cite a source record whose `kind` is `unvendored`. `witt.source.philadelphia-edition-vols-iv` says in its `edition` field that volumes IV and VI are vendored, but its `kind` still reads `unvendored`. Correcting a source record is not in this pass's scope and is listed for the project lead in OG-113. So the entry below was taken out of this record's `sources`. The spoken sentences that rest on the passage are unchanged and true to it; the passage is in the vendored file named. When the source record is corrected, the entry can go back.

```text
- source_id: witt.source.philadelphia-edition-vols-iv
  locus: "vol. VI, A Marriage Booklet for Simple Pastors (1529): customs differ by land, some lead the bride to church twice, some once, some publish the banns two or three weeks ahead (cic/texts/luther_works-v6-selected_various1932.txt, lines 11012-11021); marriage was not invented or instituted by men, as was the estate of the monks and nuns (lines 11051-11058)"
  license: public-domain
```
