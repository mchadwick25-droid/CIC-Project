sentences: 13
not_held: 1
findings: 3
bars: 1, 20, 22, 25

# Batch recheck: Tertullian's Voice

Tests the 13 sentences under "Changed after the batch hearing" in `Evidence.md`, each heard with the sentence on either side. Two of them (P1 ¶1 s2, P1 ¶3 s1) went in with commit 58bbe1cb; the other eleven with ac916f77. The diff of the parts since 5bb85d65 shows no change the table does not list. The three part files, joined with one blank line between them, equal `tertullian-s-voice.brief.txt` exactly.

| # | Part ¶ s | Sentence (as it stands) | Rows | Verdict | Reason |
|---|---|---|---|---|---|
| 1 | 1 ¶1 s2 | "Tertullian, whose home was Carthage in Roman Africa, wrote to them around the year 200…" | R66, R86, R94 | OK | R86: "from the city of Carthage in the province of Africa". Who, where and when still come by the third sentence. The date is as before. |
| 2 | 1 ¶3 s1 | "Almost everything known of how Carthage's Christians lived and quarreled in his day comes from his own books." | R54, R79, R52, R27, R12, R116 | OK | Matches the Research file's lopsided-record line and the plan's "said once, Part 1". "His" falls back to Tertullian, the "he" of ¶2 s5. "Almost" leaves room for the other Carthage witnesses the brief sends elsewhere. |
| 3 | 1 ¶4 s1 | "Bound by a shared faith, one discipline and a common hope, Christians met as one body to pray and read their sacred writings." | R9, R10 | BREAK | Bar 25 (and bar 20 in ¶5). Without "Tertullian said", his Apology's picture of his own side, "one discipline", is now the narrator's fact about all Christians. That is the fault claims check 1 found in ¶5. It also sits just after "Other Christians did not always agree with him". The paragraph now names no one, so the last person the listener heard is Jerome (¶3 s2). So ¶5's "By his account" reads as Jerome's account. |
| 4 | 1 ¶4 s2 | "In those prayers they remembered the emperors and all in authority." | R10, R7 | OK | R10: "We pray, too, for the emperors, for their ministers and for all in authority". |
| 5 | 1 ¶5 s1 | "By his account, they fed and buried their poor, and kept orphans and old people who could no longer leave the house." | R12 | BREAK | Bar 1 / 22. "Their poor" narrows the source. Apology 39 (`anf03_tertullian.xml` 3901-3903) says "to support and bury poor people", with no "their" in the English or the Latin ("egenis alendis humandisque"). The listener comes away thinking the fund served only Christians' own poor. The checked text had "the poor". |
| 6 | 1 ¶5 s2 | "The money came from a small gift each made once a month, only if he wished and could." | R12 | OK | R12 (3897-3899): "On the monthly day, if he likes, each puts in a small donation; but only if it be his pleasure, and only if he be able". |
| 7 | 1 ¶7 s1 | "Christians sailed, farmed and served in the army beside the pagans, and shared with them the baths, the inns, the shops, the meat market and the forum." | R116 | OK | R116: "We sail with you, and fight with you… and till the ground with you"; "neither forum, nor shambles, nor bath, nor booth, nor workshop, nor inn". R26 and R117 also show Christians serving, and s2 ("Yet he held…", where "he" goes back to the Tertullian of ¶6) keeps the other side. |
| 8 | 1 ¶8 s1 | "Roman governors sat in judgment on the Christians, and he asked them to hear the accused before they condemned them." | R1, R3 | OK | R1: "seated for the administration of justice"; R3: "not to be condemned unknown. What harm can it do… to give her a hearing?" "He" goes back to the Tertullian of ¶6–7. It does not use the Do not say wording ("to the emperors" or "to the Senate"). |
| 9 | 1 ¶8 s2 | "…he pleaded for mercy, for the governor's own sake and the city's, if not for the Christians'." | R32 | OK | Latin "parce… si non nobis miseris": "spare" is a plea for mercy. The two steps of the source (spare yourself if not us; spare Carthage if not yourself) are folded into one, but a listener takes nothing different away. |
| 10 | 2 ¶1 s1 | "Tertullian the African wrote his book against Marcion three times." | R42, R94 | OK | R94: "Tertullianus Afer". It gives the part its where by the first sentence, and nothing in it is false. |
| 11 | 3 ¶1 s1 | "…and in a Roman camp the men came up for it, crowned with laurel." | R26 | OK | It is the plan's own wording ("In a Roman camp"). The soldiers belong to "our most excellent emperors". The source names no place, and the brief adds none. |
| 12 | 3 ¶1 s3 | "Tertullian told the story under Severus and Caracalla, while the man waited in prison, his end untold." | R28, R86, R94 | OK | As before, without the tag. Who and when come by s3. |
| 13 | 3 ¶4 s1 | "In the same book he asked whether Christians should be soldiers at all." | R117 | BREAK | Bar 22 / 20. The last book the listener heard of is ¶3 s3's "he wrote" (R72, On the Veiling of Virgins), so "the same book" points to that book, which is the wrong one. R117 is The Chaplet 11, the soldier's book (R26-R28). Part 3 never names that book. |

## Replacements (same rows)

1. **P1 ¶4 s1** (R9, R10). Replace with: "As Tertullian described them, Christians met as one body, bound by a shared faith, one discipline and a common hope, to pray and read their sacred writings."
   This puts the witness's name back in another form than latin-apologists' "he wrote, bound them as one body". It also gives ¶5's "his" its person back. At 26 words it is one over, which needs no recast.
2. **P1 ¶5 s1** (R12). Replace with: "By his account, they fed and buried the poor, and kept orphans and old people who could no longer leave the house."
3. **P3 ¶4 s1** (R117, with R26-R28 for the tie to the soldier). Replace with: "Defending that soldier, he went on to ask whether Christians should be soldiers at all."
   The tie to the soldier's story stays, and no untitled book is spoken of (bar 21).

The part file and the joined brief both take each change. Evidence rows P1 ¶4 s1, P1 ¶5 s1 and P3 ¶4 s1 change their "Sentence opens" to match.

## Checks of the whole

- **Stands alone.** Each part still gives who, where and when by its third sentence (part 1: Tertullian, Carthage, about 200; part 2: Tertullian, Africa, about 207; part 3: a Roman camp, Tertullian, Severus and Caracalla). Once the three replacements are in, every pronoun resolves.
- **The plan.** Nothing the plan sends to the brief is lost. Part 1 still has the meeting, the prayer for the emperors, the monthly gift for orphans and the old, life beside the neighbours, the lopsided record said once, Jerome credited, Cyprian, and the Tertullianists. Parts 2 and 3 have each planned row, and their openings are as planned.
- **No row out.** Rows only moved; none was dropped. P1 ¶3 s1 adds R12 and R116, and P2 ¶1 s1 swaps R86 for R94. Both are held.
- **Joined text.** part1 + blank line + part2 + blank line + part3 equals `tertullian-s-voice.brief.txt` byte for byte.

## For Mark

- The mend added the opening "By his account, they…" (P1 ¶5 s1). The apocryphal-and-pseudepigraphal-literature brief in the same batch has the same four words: "By his account, they drew on a tradition…". I read this as a crediting tic of the "he said / he wrote" kind, which your ruling leaves alone, so I have not counted it. If you count it as a line repeat, P1 ¶5 s1 can open "In his account, they…" or "They fed and buried the poor, he said, …" on the same row (R12).

FIX (3)
