# witt.term.catechism

Sentences read: 19 | supported+fair: 15 | stretch: 1 | unsupported: 2 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 0 | changed: 3 | held: 0

## Changes
- `senses.informational`. OLD: "...and the common people 'throw the book into a corner.'" NEW: "...and many who think they know it 'throw the book into a corner.'" Class: UNSUPPORTED SPECIFIC (who). Passage: luther_large-catechism_bente-dau1921.txt, Preface, lines 86-90: "many regard the Catechism as a poor, mean teaching, which they can read through at one time, and then immediately know it, throw the book into a corner". The preface's "common people" line (lines 79-80) is about the Gospel, not the book.
- `senses.informational`. OLD: "Our confession claims the practice before the Emperor: 'with us the pastors and ministers of the churches are compelled publicly to instruct and hear the youth; and this ceremony produces the best fruits.'" NEW: "Our confession claims the practice before the Emperor: with us 'the pastors and ministers of the churches are compelled publicly [and privately] to instruct and hear the youth; and this ceremony produces the best fruits.'" Fault: the quotation dropped the edition's "[and privately]" with no mark. Passage: melanchthon_apology-augsburg-confession_bente-dau1921.txt, Article XV, lines 6896-6899.
- `senses.evidential`. OLD: "Documented as the whole of our 1529 output, in the founder's own voice and the confession's; whether any household or parish actually kept it is a different question our library does not answer from inside any household's own report." NEW: "We set it down in 1529 in the founder's own voice, and our confession speaks of it too. How far households kept it we can show only in part. Our founder writes to the Elector that the young in his land are well taught in Scripture and Catechism. He reminds his wife that she once said of the little catechism, 'This book tells all about me.'" Classes: STRETCH ("the whole of our 1529 output": the world also holds 1529 writings that are not the catechism, such as the Marburg Articles, luther_werke-kritische-gesamtausgabe-bd-30-abt-3-deu-lat_weimar1910.txt from line 11161, and hymn XXVI of 1529 in luther_hymns_bacon-allen.txt) and FALSE LIMIT (no household's own report). Passages: luther_letters-of-martin-luther_currie1908.txt, to the Elector John of Saxony, lines 13704-13711 ("The young people, too, are so well instructed in Scripture and Catechism that I feel quite touched"); to Katherine Luther, lines 26709-26717 ("Do thou read, dear Kathie, the Gospel of St. John and the little catechism of which you once said, 'This book tells all about me'"). Searched every witt vendored file for "catechism"; the Table Talk hits (lines 2337, 2394) are teaching, not household report.
- `sources`: Apology locus now gives Article XV and lines 6896-6899; added witt.source.luther-letters-currie with lines 13704-13711 and 26712-26717.
- `use_note.status`: reviewed to provisional.

## Checked and left as it is
- `plain_meaning`, `quick_meaning`, `use_note.means`: three parts hold everything in Scripture (luther_works-v2-selected_jacobs-spaeth1916.txt, Kurze Form, lines 13181-13186); daily exercise (LC title, lines 42-46; preface lines 101-106); father teaching his household (luther_small-catechism_smith1994.txt, headings at lines 51, 172, 233); founder still a pupil (LC 101-106).
- `senses.informational`: every other quotation found: LC 231-233, LC 372, LC 46, LC 102-106, LC 51.
- `senses.personal`: weekly examination (LC 241-243, "examine his children and servants at least once a week"); singing at work (SC 563-564, "go about your work and perhaps sing a song inspired by the Ten Commandments"); gate to the Sacrament (LC 233-235, "nor be admitted to any Sacrament"); written because of negligence (LC 49-51). Fair.
- `senses.translational` and `use_note.not_for[2]` (weekly examination held as prescription only): no vendored text reports a household's weekly examination; the letters above speak of learning, not of a weekly test. Holds.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Built from Doc_06 §5 entry 4.1 (catechism / 'the three parts', Tier 1, confirmed at Doc_03's own estimate). Register emic. Doc_06 tags: [SC][TC][RT]. Author Gravity: none for the practice; the household mechanism is the household entry's own. Quotations carried from Doc_06's own script-verified base (§10), not independently re-opened against the vendored files by this authoring pass.

Reported-Experience Status (Doc_06 §5 entry 4.1): reported as our own self-understanding, not assessed for historical accuracy; the catechism program sits under the same divergence as household -- formationally central and prescriptively documented to the hour, while whether any household or parish actually held it is Inferential/Thin.

Relations above are this batch's own reading of Doc_06's own Related Terms line for this entry, closed for structural reciprocity by this script's close_reciprocity() (see module docstring, disclosed-scope item 1) -- not Doc_06's own §7 candidate-return-link reconciliation pass, which was not separately re-run here.
```

## Not settled
- Dates: `senses.evidential` "1529"; `use_note.years` from 1520. Left as they are.
- `confidence.divergence_note` (not a spoken field) still calls household practice "Inferential/Thin"; the two letters make it thin rather than absent. Not changed (confidence block); flagged for the project lead.


## Round 1 review fixes

Review: witt_full_read_review_round1_part5_2026-12-20.md.

- Finding 4 (`sources` locus, witt.source.luther-letters-currie). Applied in other words. OLD: "Currie 13704-13711 (to the Elector John, the young 'so well instructed in Scripture and Catechism'), 26712-26717 (to Katherine Luther, the little catechism, 'This book tells all about me')". NEW: "luther_letters-of-martin-luther_currie1908.txt, to the Elector John, May 20, 1530, the young 'so well instructed in Scripture and Catechism' (lines 13716-13719); to Katherine Luther, February 7, 1546, the little catechism, 'This book tells all about me' (lines 26705-26717)". Passages: Currie line 13684 ("May 20, 1530."), lines 13716-13717 ("The young people, too, are so well instructed in / Scripture and Catechism"); line 26705 ("February 7, 1546."), lines 26716-26717 ("This book tells all about me"). Katherine span starts at the letter's date line (26705), not 26713, so the date is inside it.
- `senses.evidential` checked against the brief's list of build talk: none present; left as it is.
