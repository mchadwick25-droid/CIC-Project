# witt.story.augsburg-before-cajetan

Sentences read: 36 | supported+fair: 29 | stretch: 2 | unsupported: 2 | contradicted: 1 | false limit: 1 | rests on unvendored/editor: 1 | changed: 7 | held: 0

## Changes
1. `text`, OLD: "Years later, at his own table, Luther told his students how it had gone at Augsburg, in the summer of 1518 - the first time Rome tried, in person, to make him take his words back." NEW: "Years later, at his own table, Luther told those who sat with him how it had gone at Augsburg in 1518, when the Pope's own legate tried, face to face, to make him take his words back." Classes: CONTRADICTED ("summer"), STRETCH (ranking, "the first time"), UNSUPPORTED SPECIFIC ("students"). Passages: Luther's letter XXVIII to Carlstadt, dated October 14, 1518, cic/texts/luther_letters-of-martin-luther_currie1908.txt, lines 4234-4259: "My cause has assumed a very dismal aspect these three days ... the only words he will listen to from me are, 'I recant, and confess I have erred'"; letter XXIX to Cajetan, dated October 17, 1518, lines 4316-4325. The hearing was in October, not summer. The Table Talk's "In the year 1518, the 9th of July, when I, said Luther, was cited and summoned" (cic/texts/luther_table-talk_bell1886.txt, lines 3438-3440) can be read as the date of the citation. Legate: Letter to Leo X (Christian Liberty), cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt, lines 11417-11433: "thy legate, Cardinal of St. Sixtus ... to order me to recant"; "all the blame is Cajetan's". No vendored text says this was Rome's first attempt. "Students": Aurifaber's testimony (Table Talk lines 127-160) names Lauterbach, who "noted and wrote out of the holy mouth of Luther," and Aurifaber, "much with and about him"; only the modern introduction by Morley (lines 94-114) calls Aurifaber a disciple. Bell's title (lines 177-181) speaks of discourses "at his Table, held with divers learned men and pious divines."
2. `text`, OLD: "he told his students, he knelt" / "Luther told his students what he had answered". NEW: "he told them, he knelt" / "Luther told them what he had answered". Class: UNSUPPORTED SPECIFIC (as above).
3. `telling`, OLD: "In the summer of 1518 Luther was summoned to Augsburg, as he told his students years later at his own table." NEW: "In 1518 Luther was summoned to Augsburg, as he told those at his own table years later." Classes: CONTRADICTED, UNSUPPORTED SPECIFIC (same passages).
4. `absent_detail`, OLD: "This account is Luther's own later memory, told to students and recorded by them - not a transcript taken at Augsburg in 1518. It gives no exact date beyond "the 9th of July," no other teller of the words exchanged, and no account of Cajetan's own side of the conversation beyond what Luther chose to remember and repeat." NEW: "This account is Luther's own later memory. He told it at his table, and those who heard it wrote it down. It is not a transcript taken at Augsburg in 1518. It gives no exact date beyond 'the 9th of July.' It names no other teller of the words exchanged. It gives Cajetan's side only as Luther chose to remember and repeat it." Class: UNSUPPORTED SPECIFIC ("students"); the rest kept in shorter sentences (readability). Passage: Aurifaber testimony, Table Talk lines 132-145.
5. `modern_contrast`, OLD: "A modern reader may expect a formal hearing with recorded proceedings, the way a trial or a hearing would be documented today. What survives instead is a story - told once, years afterward, at a table among students, the same way any person remembers and retells the day they first stood up to someone far more powerful than themselves. The confrontation itself is not in serious doubt; the exact words are Luther's own memory of them, nothing more and nothing less." NEW: "A modern reader may expect a formal hearing with written proceedings, the way a trial would be kept today. What we have instead is Luther's own word. He wrote of the Legate in letters while it was happening, and years later he told the story again at his table. The confrontation itself is not in serious doubt. The exact words of this telling are his memory of them, nothing more and nothing less." Classes: FALSE LIMIT ("What survives instead is a story ... years afterward": Luther's own letters from Augsburg of October 14 and 17, 1518 are held, Currie lines 4234-4325), UNSUPPORTED SPECIFIC ("told once", "students"), STRETCH ("first stood up"), record-talk ("survives", "documented").
6. `use_note.not_for[3]`, OLD: "a precise date for the meeting beyond the account's own 'the 9th of July'". NEW: "a precise date for the meeting, since the story says 'the 9th of July' but his letters from Augsburg date from October". Class: CONTRADICTED (the old guard implied 9 July was the meeting date). Passage: Currie lines 4234-4259.
7. Unvoiced fields made consistent: `confidence.divergence_note` "in Augsburg in July 1518" to "in Augsburg in 1518" and "students' notes" to "hearers' notes"; `narrative_tier_justification` "recorded years later by students" to "recorded years later by those who heard him".
8. `sources`: added witt.source.luther-treatise-on-christian-liberty (Letter to Leo X, v2 lines 11417-11433) and witt.source.luther-letters-currie (letters XXVIII and XXIX). `use_note.status` reviewed to provisional.

## Checked and left as it is
- The safe-conduct, the warning about the Italians, the three days, the Italian's "Revoco" and the promise of the Pope's favor, the kneeling and lying on the ground, the Cardinal bidding him rise three times, his being pleased, the next day's refusal, the Cardinal's speech and "Under Heaven": all in Table Talk, "Of Imperial Diets and Assemblies in Causes of Religion", lines 3438-3462.
- `tellable_as` and `use_note.means`: supported by the same lines.
- "Years later": the account itself looks back ("After this the Pope humbled himself", line 3462), and Aurifaber gives his own notes as from 1545-1546 (line 140). Fair.
- "no other teller of the words exchanged": true. Files searched for limits (the editions named by records/witt/source/*.md that are vendored): luther_works-v1/v2/v3/v4/v6, luther_hymns_bacon-allen, luther_bondage-of-the-will_cole1823, luther_table-talk_bell1886, luther_letters-of-martin-luther_currie1908, luther_small-catechism_smith1994, luther_large-catechism_bente-dau1921, melanchthon_apology-augsburg-confession_bente-dau1921, melanchthon_augsburg-confession_anon-pg275, kidd_documents-illustrative-of-the-continental-reformation (source record for the Peace of Augsburg only), luther_werke-kritische-gesamtausgabe-bd-30-abt-3 and corpus-reformatorum_v27 (all under cic/texts/). Searched for Cajetan/Caietan in all of them: the other hits are Luther's own letters (Currie 4316, 5518) and his Letter to Leo X (v2 11415-11439), which are Luther again, plus editors' notes. Kidd's Cajetan documents are not under a witt source record that covers them.
- `use_note.not_for` lines 1, 2 and 3: true guards.

## Held claims
None.

## Confidence
None changed.

## Removed body (verbatim)
```
Converted at B-4 from Doc_09 witt-S02 (witt_Doc_09_Story_Inventory.md SS2). Quotations verified
verbatim by this authoring pass directly against cic/texts/luther_table-talk_bell1886.txt, lines
3432-3465 ("Of Imperial Diets and Assemblies," the Cajetan account). Source Registry (Native,
Primary; passages read 3432-3551 per Registry row 31's own verification note).

Register note: close-third-person throughout ("Luther told his students how it had gone"), never
first-person "we" - matching gallic.story.the-cloak-at-amiens' modeled register.

FEC / GRAVITY LINKAGE (closed at B-5): the connection this record's own Doc_09 entry named above is now a real relations[] entry in this file's frontmatter -- associated-with to G2 (The Word: Scripture's authority, and the agent that "must do it" [PRIMARY]) -- with the reciprocal edge declared on each gravity record itself (witt.gravity.*), exactly as this note said it would when B-5 ran. No longer parked.
```

## Not settled
- Dates: `text`, `telling`, `tellable_as`, `use_note.means` and `use_note.years` keep "1518"; the Table Talk gives "the 9th of July" (line 3438) and Luther's letters are dated October 14 and 17, 1518 (Currie 4241, 4323). Whether those date lines are the letters' own or Currie's headings is not shown in the vendored file.
- The world's pattern of calling the Table Talk hearers "students" appears in other records too; whether that wording is acceptable is for the project lead.

## Round 1 review fixes

Review: witt_full_read_review_round1_part14_2026-12-20.md.

- Date restored, `text`: old "how it had gone at Augsburg in 1518, when the Pope's own legate tried"; new "how it had gone at Augsburg, in the summer of 1518, when the Pope's own legate tried". Restores the base words "in the summer of 1518" (git diff 538bd05a) and keeps the pass's sound change of "the first time Rome tried, in person" to "when the Pope's own legate tried, face to face". Passage for the year: cic/texts/luther_table-talk_bell1886.txt, line 3438, "In the year 1518, the 9th of July, when I, said Luther, was cited and summoned, I came and appeared". The reviewer notes that the standard dating puts the meeting in October; the season is for the project lead to rule on.
- Date restored, `telling`: old "In 1518 Luther was summoned to Augsburg"; new "In the summer of 1518 Luther was summoned to Augsburg" (base words). Same passage and same note for the lead.
- `confidence.divergence_note` ("in Augsburg in July 1518" at base): not touched; left for the lead.
- Finding 3, `use_note.not_for[3]`: applied in other words. Old "a precise date for the meeting, since the story says 'the 9th of July' but his letters from Augsburg date from October"; new "a precise date for the meeting, since the story gives 'the 9th of July' and later editors date his letters from Augsburg to October". "Later editors" in place of the reviewer's "the editor", by the brief's rule for naming editors. Passage: cic/texts/luther_letters-of-martin-luther_currie1908.txt, lines 4234-4242 ("October 14, 1518." stands below the editor's italic note on Carlstadt) and 4316-4322 ("October 17, 15 18." below the editor's note on Staupitz and Link); letter XXVIII closes "Martin Luther, Augustinian." with no date (lines 4312-4313).
- Finding 4, `retrieval.retrieve_when[1]`: applied as worded. Old "a participant asks what happened when Rome first tried to make Luther recant in person"; new "a participant asks what happened when the Pope's legate tried to make Luther recant in person". Passage: cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt, lines 11417-11433 (the legate began "to order me to recant").
- No body text to remove (body already empty).
