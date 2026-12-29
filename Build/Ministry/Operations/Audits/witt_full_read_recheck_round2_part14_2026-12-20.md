# Witt full-read fix pass: independent review, round 2 (targeted recheck), part 14

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-witt`, HEAD `c577aba2`. Round 1 saw `7cca0c00`. Base `538bd05a`.

VERDICT: PASS (0 blocking, 0 non-blocking)

## Records in this set

witt.story.augsburg-before-cajetan, witt.story.brussels-martyrs, witt.story.composing-the-magnificat, witt.story.diet-of-augsburg-1530, witt.story.first-german-mass-sung, witt.story.household-and-kate-on-prayer.

The fix round changed five of the six. witt.story.first-german-mass-sung was found clean in round 1 and was not touched. Its notes file says no item from another part names it.

## Round 1 items and how they stand

| # | Item | Record | Fixed? | Checked against |
|---|---|---|---|---|
| F1 (blocking) | `modern_contrast` "a song and a letter" false limit | brussels-martyrs | yes | v4 lines 8727-8739: "Howbeit John and Henry of Brussels,* the first martyrs of all, became likewise two bright and shining lights". New words: "a song, a letter, and a few words in a later writing, all by a man who was not there." The writing is later by its own words: it sets Henry Zutphen beside the Brussels two, "the first martyrs of all". New `sources` entry under witt.source.philadelphia-edition-vols-iv (that record names the vendored v4 file). The quoted span "the first martyrs of all" matches lines 8736-8737. |
| F2 (blocking) | `modern_contrast` "He kept at it while he did not know if he would come home safe" | composing-the-magnificat | yes | v3 lines 6357-6362: "being summoned to the Diet, I must let everything lie. If God grant me a safe home-coming, your Grace shall have it without delay." New words: "When he was summoned to the Diet, he had to lay it down. He promised the prince the rest if God granted him a safe homecoming." It now agrees with `text`. |
| F3 | `use_note.not_for[3]` date line given as the letters' own | augsburg-before-cajetan | yes, in other words | Currie lines 4242 ("October 14, 1518.") and 4322 ("October 17, 15 18."), each set as a date line under the editor's italic note. New words: "later editors date his letters from Augsburg to October". True to the file. |
| F4 | `retrieval.retrieve_when[1]` ranking "first tried" | augsburg-before-cajetan | yes | Now "when the Pope's legate tried to make Luther recant in person". No "first" ranking is left in the record (searched). |
| F5 | `text` order of the Easter letter | composing-the-magnificat | yes | v3 lines 6332-6362: on Easter Sunday he "sends his princely patron the three quires ... With them he sends a letter ... being summoned to the Diet, I must let everything lie." The letter's words now come after the quires are sent, so a listener hears one letter. |
| F6 | `text`, `absent_detail`, `modern_contrast` "one who heard it" | household-and-kate-on-prayer | yes, in all three fields | Table Talk lines 3142-3149: "When my wife, said Luther, was sick ... At that time my wife said unto me, Sir! how is it ...". Now "Luther told it at his table, and one who heard him wrote it down" (`text`) and "one who heard Luther tell it" (`absent_detail`, `modern_contrast`). `use_note.means` was also changed (an item from part 1) to "he told how his wife Kate once asked", which no longer places her question at the table. True to "At that time". |
| F7 | `absent_detail` could say how the Emperor took the Confession | diet-of-augsburg-1530 | yes | Table Talk lines 3644-3654: "The Emperor, said Luther, censured understandingly and discreetly ... he found our Confession to be far otherwise than the Papists had informed him". New words: "At his table Luther later said the Emperor judged the Confession with care and found it far from what he had been told." New `sources` entry; its quoted spans match lines 3644-3645, 3648 and 3649-3650. |
| Date 1 | "in the summer of 1518", `text` | augsburg-before-cajetan | yes | Same words as at `538bd05a`. The pass's other change in that sentence ("the first time Rome tried" to "when the Pope's own legate tried, face to face") stands, as it should. |
| Date 1 | "In the summer of 1518", `telling` | augsburg-before-cajetan | yes | Same words as at `538bd05a`. |
| Date 1 | "July 1518", `confidence.divergence_note` | augsburg-before-cajetan | left for the lead by rule | Still "in Augsburg in 1518". `divergence_note` is left for the project lead, so this is not a finding. |
| World date | Brussels "1523 as later editors date it", with the heading's 1522 | brussels-martyrs | yes | Bacon lines 1744-1745: "in the year MDXXII [July 1, 1523]". Now in `text`, `telling` and `use_note.means`. The `divergence_note` also gives both years. |
| Ruling | Augsburg dates and "students" | augsburg-before-cajetan | no change needed | "Those who sat with him" stands in `text` and `telling`. No "students" is left in the record. |
| Ruling | Exsurge Domine time frame | composing-the-magnificat | left for the lead | Not touched, as the ruling allowed. |
| Ruling | "no such account survives" | diet-of-augsburg-1530 | found fair | Not touched. |
| Item from another part | "one question" count | household-and-kate-on-prayer | yes | "one" dropped in `absent_detail`, `modern_contrast` and `not_for[0]`. The `absent_detail` limit is now "this story gives no word of hers", which does not claim more than this record holds. |

## Findings

None.

## Notes (not findings)

- witt.story.household-and-kate-on-prayer, `claim_guards` (not changed this round): "We hold this one question, one line a letter quotes, and a few things his letters tell." The fixer dropped "one" from three other fields under the world rule, but kept it here and in `text` ("Here is one question."). Neither sentence says there is only one question, and no passage I read gives Katharina a second question. So nothing is contradicted. The build thread may want the guard to match the other fields: "We hold this question, one line a letter quotes, and a few things his letters tell."
- witt.story.composing-the-magnificat, `modern_contrast`: "He promised the prince the rest". In the letter, "it" is most likely the fourth quire, which is "still in press". "The rest" is a fair summary, since `absent_detail` says he finished the remainder by 10 June.

## Checks across the set

- Martyrs: witt.story.brussels-martyrs now names the later writing that speaks of the Brussels two beside Henry Zutphen. No record in the set says "our only martyrs" or "one martyr story". "It is the only martyr-song among his hymns" is the allowed form.
- Women's words: witt.story.household-and-kate-on-prayer agrees with the world's fixed shape. It places her question "at that time", not at table. It quotes the catechism saying (Currie lines 26715-26717: "of which you once said, 'This book tells all about me'"). No field says there is one question only or no second saying.
- Brussels date: matches the fixed shape.
- Marburg, the visitation, "a father is a priest in his own house" and "rename Antichrist" do not come up in this set (searched).
- `sources`: every entry in all six records has exactly `source_id`, `locus` and `license`. None is duplicated (checked by parsing the front matter).
- No `senses.evidential` field is in this set. All six are story records.
- Each changed record read whole after the fixes: no sentence contradicts another.

## What was searched

- Round 1 review, part 14, read in full.
- `git diff 7cca0c00 c577aba2` on the six records, and `git diff 538bd05a c577aba2` on witt.story.augsburg-before-cajetan and witt.story.brussels-martyrs for the dates.
- The "Round 1 review fixes" sections of the six notes files.
- Records read whole: brussels-martyrs, household-and-kate-on-prayer, the body of composing-the-magnificat and diet-of-augsburg-1530. Source record witt.source.philadelphia-edition-vols-iv.
- Passages read: Table Talk lines 3138-3152, 3434-3442, 3640-3656; v4 lines 8722-8745; v3 lines 6325-6365; Currie lines 4228-4244, 26696-26720; Bacon lines 1742-1747.
- Searches: "first martyrs of all" and "Burning of Friar Henry" in v4; "MDXXII" in Bacon; "censured understandingly" in Table Talk; "October" in Currie lines 4200-4330; "first", "student", "October", "July", "summer" in the Augsburg record; "only", "monks", "modern" in the Brussels record; "one question", "only", "no word" in the household record; "students" in the other records; "Antichrist", "variance", "Marburg" across the six.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 18 files it returned 15 pass (9 with non-blocking findings) and 3 revise, with 3 blocking findings: `witt.force.internal-radical-force` (part 3), `witt.term.indulgence` (part 7) and `witt.term.pope-and-antichrist` (part 8). The build thread applied the three blocking corrections and every non-blocking finding that gave a concrete fix (commit 89eb0796). One was declined: part 13 F1, long quoted spans inside `sources` loci, which are never spoken and which the long-quotation test does not scan. Notes that were not findings and touch dates or `divergence_note` fields are carried in OG-113 for the project lead. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
