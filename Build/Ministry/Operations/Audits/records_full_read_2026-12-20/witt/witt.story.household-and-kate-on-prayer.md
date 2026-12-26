# witt.story.household-and-kate-on-prayer

Sentences read: 33 | supported+fair: 25 | stretch: 1 | unsupported: 1 | contradicted: 0 | false limit: 2 | rests on unvendored/editor: 0 | changed: 9 | held: 0

## Changes
1. `text`, OLD: "His students recorded one saying about patience at Luther's own table. "I must have patience with the Pope," Luther told them;" NEW: "One saying about patience was written down at Luther's own table. "I must have patience with the Pope," Luther said;". Class: UNSUPPORTED SPECIFIC ("students"). Passage: Aurifaber's testimony, cic/texts/luther_table-talk_bell1886.txt, lines 127-160: Lauterbach "noted and wrote out of the holy mouth of Luther"; Aurifaber "writ and noted down"; "fragments that fell from Luther's Table". Only Morley's modern introduction calls Aurifaber a disciple.
2. `text`, OLD: "Luther's answer, as his students recorded it, was". NEW: "Luther's answer, as it was written down, was". `telling`, OLD: "His students wrote down what Luther said one day at table about patience." / "Luther answered, as his students recorded it," NEW: "Those at his table wrote down what Luther said one day about patience." / "Luther answered, as it was written down,". `tellable_as`, OLD: "At his table, Luther told his students that his whole life was patience." NEW: "At his table, Luther said that his whole life was patience." `absent_detail`, OLD: "(a student's own notes, then Aurifaber's collection), none of them checkable" NEW: "first the notes of one who heard it, then Aurifaber's collection. None of them can be checked". Class: UNSUPPORTED SPECIFIC (same passage); absent_detail also split for readability.
3. `tellable_as`, `telling`, `use_note.means`: OLD "while their own household prayed cold and careless" / "while their own household was cold and careless in prayer" / "while their own household prayed cold". NEW: "while their own people prayed cold and careless" / "while their own people were cold and careless in prayer" / "while their own people prayed cold". Class: STRETCH (narrows the "we" of the question to the household). Passage: "Of the Power of Prayer", Table Talk lines 3146-3152: "how is it, that in Popedom they pray so often with great vehemence, but we are very cold and careless in praying?"; the contrast is with Popedom, so "we" is their side. `use_note.means` also shortened to pass the readability gate ("his wife Kate", from "Kate my wife", line 3014).
4. `text`, OLD: "Katharina von Bora's words are recorded here, and in one line of a letter of Luther's that quotes her on the little catechism: one question, set down by a student and passed through later editors. It tells us little about her. It is a single sentence." NEW: "Katharina von Bora's own words are few. Here is one question, written down by one who heard it and passed through later hands. One of Luther's letters also quotes what she once said of the little catechism, "This book tells all about me." Beyond these, his letters tell only in passing what she said or wrote. Together they tell us little about her." Classes: UNSUPPORTED SPECIFIC ("a student"), muddled limit ("It is a single sentence") made true. Passages: Currie letter CCCCXCVIII, dated February 7, 1546, cic/texts/luther_letters-of-martin-luther_currie1908.txt, lines 26699-26717: "the little catechism of which you once said, 'This book tells all about me'"; in passing, line 10701 ("Kathie, my wife and commander, ordered me to thank you"), line 13877 ("My wife writes that the Elbe is dry").
5. `modern_contrast`, OLD: "A modern reader might expect a founder's household to be either fully documented or entirely silent. What this library actually holds is one sentence - a single question, asked by one woman, about their own household's own coldness in prayer, recorded because a student happened to write it down. It is real, and it is also nearly everything this library has of her own voice; the temptation to build more around it than it can bear is exactly what this record exists to resist." NEW: "A modern reader might expect a founder's household to be either fully known or entirely silent. What we hold of her own voice is very little. There is this one question about their own side's coldness in prayer, written down by someone who heard it, and one line that Luther quotes in a letter. It is real, and it is nearly all we have of her own words. We should not build more around it than it can bear." Classes: FALSE LIMIT ("one sentence"; the letter quote is held), STRETCH (household), UNSUPPORTED SPECIFIC ("a student"), record-talk and process talk.
6. `claim_guards[0]`, OLD: "expanding Katharina's voice or role beyond the one recorded question - this is the only trace of her own speech we hold, and it must not be elaborated into a fuller portrait than what we hold supports". NEW: "making Katharina's voice or role bigger than the little we hold of her words. We hold this one question, one line a letter quotes, and a few things his letters tell." Class: FALSE LIMIT (the letter of February 7, 1546 quotes her; Currie lines 26716-26717).
7. Unvoiced fields made consistent: `divergence_note` and `narrative_tier_justification` "student-recorded" to "hearer-recorded".
8. `sources`: Table Talk locus given lines (3008-3017, 3140-3152); added witt.source.johann-testimony-concerning-luthers-divine-discourses (Aurifaber, lines 127-160) and witt.source.luther-letters-currie (letter CCCCXCVIII and two passing reports). `use_note.status` reviewed to provisional.

## Checked and left as it is
- The patience saying, word for word: Table Talk lines 3011-3015.
- The sickness, the prayer, "a goodly farm at Zolfdorf", "a fruitful year", the question and the answer ("the devil driveth on his servants continually ... but we, indeed, are ice cold therein, and negligent"): lines 3143-3152.
- `absent_detail` "we give no word of hers and no second conversation" beyond these: true of this telling. Searched the Table Talk for "my wife", Kate, Katharin and Bora: the only other "my wife" hits are Bell's own narrative (lines 264-281) and line 2032 (not her words). Files searched for limits (the editions named by records/witt/source/*.md that are vendored): luther_works-v1/v2/v3/v4/v6, luther_hymns_bacon-allen, luther_bondage-of-the-will_cole1823, luther_table-talk_bell1886, luther_letters-of-martin-luther_currie1908, luther_small-catechism_smith1994, luther_large-catechism_bente-dau1921, melanchthon_apology-augsburg-confession_bente-dau1921, melanchthon_augsburg-confession_anon-pg275, kidd_documents-illustrative-of-the-continental-reformation (source record for the Peace of Augsburg only), luther_werke-kritische-gesamtausgabe-bd-30-abt-3 and corpus-reformatorum_v27 (all under cic/texts/).
- `use_note.not_for`: fair guards.

## Held claims
None.

## Confidence
None changed.

## Removed body (verbatim)
```
Converted at B-4 from Doc_09 witt-S08 (witt_Doc_09_Story_Inventory.md SS2). Quotations verified
verbatim by this authoring pass directly against cic/texts/luther_table-talk_bell1886.txt, lines
3010-3020 (the patience saying) and 3143-3152 (Katharina's question and Luther's answer). Source
Registry (Native, Primary).

Register note: close-third-person throughout; Katharina's own recorded words are quoted directly but
never elaborated beyond what the source states, per Doc_09 witt-S08's own explicit instruction ("the
only household scene; do not expand it").

FEC / GRAVITY LINKAGE (closed at B-5): the connection this record's own Doc_09 entry named above is now a real relations[] entry in this file's frontmatter -- associated-with to G4 (The household catechism as this world's prescribed formation mechanism [PRIMARY]), G8 ("Must" and "free": liberty bound by love to the weak, and the pace of reform [TENSIONAL]) -- with the reciprocal edge declared on each gravity record itself (witt.gravity.*), exactly as this note said it would when B-5 ran. No longer parked.
```

## Not settled
- Dates: `use_note.years` 1531 to 1546 rests on the standard chronology of the Table Talk notes. Left as is.
- `divergence_note` still calls this "the only household scene in this library with a named, speaking participant on the household's own side"; unvoiced and not tested against every letter; left as is.

## Round 1 review fixes

Review: witt_full_read_review_round1_part14_2026-12-20.md; also part 1 (line 98) and part 18 (line 106) items naming this record.

- Finding 6, `text`: applied as worded. Old "Here is one question, written down by one who heard it and passed through later hands."; new "Here is one question. Luther told it at his table, and one who heard him wrote it down. It passed through later hands." Passage: cic/texts/luther_table-talk_bell1886.txt, lines 3141-3147 ("When my wife, said Luther, was sick ... At that time my wife said unto me, Sir! how is it ..."); Aurifaber's testimony, lines 132-145 (Lauterbach "wrote out of the holy mouth of Luther").
- Finding 6, `absent_detail`: old "first the notes of one who heard it"; new "first the notes of one who heard Luther tell it". Same passage.
- Finding 6, `modern_contrast`: old "There is this one question about their own side's coldness in prayer, written down by someone who heard it,"; new "There is this question about their own side's coldness in prayer, written down by one who heard Luther tell it,". "one" dropped by the world rule that no record counts her words as "one question"; she has a second saying, Currie lines 26712-26713 ("of which you once said, 'This book tells all about me'").
- Same rule, `absent_detail`: old "Beyond that and this one question, we give no word of hers and no second conversation."; new "Beyond that and this question, this story gives no word of hers and no second conversation." The old "we give no word of hers" could be heard as a limit on all our texts, while the letters report her words in passing (Currie 13877, "My wife writes").
- Same rule, `use_note.not_for[0]`: old "Katharina's one remembered question as evidence ..."; new "Katharina's remembered question as evidence ...".
- Part 1 item, `use_note.means`: old "At table Luther said his whole life was patience, and his wife Kate asked why ..."; new "At table Luther said his whole life was patience, and he told how his wife Kate once asked why ...". The text places her question "At that time" (line 3144), not at the table; Luther tells it.
- Part 18 item ("may say hers is the only trace of a woman's voice"): checked every spoken field; none says so. "Katharina von Bora's own words are few" and "nearly all we have of her own words" are about her words only. No change.
- No body text to remove (body already empty).
