# Whose book, whose voice: the Donatist shelf and the rest (2026-12-26)

## The correction

Seventeen works by or under the name of Augustine, written against the Donatists, stood on the Donatist shelf as the tradition's own. They now stand there as `context`, the role the map gives a contemporary opponent. The ruling and its details are in `Build/worlds/_cross-world/LIBRARY-DECISION-LOG.md`, 2026-12-26.

| Under Donatism | Before | After |
|---|---|---|
| Works on the shelf | 57 | 57 |
| Question-to-passage links found | 427 | 427, the same ones |
| Passages found | 230 | 230 |
| World records found | 210 | 210 |
| Passages quoting Petilian, on three questions tried | 4 | 4 |
| Passages called the tradition's own | 124 | 39, none by Augustine |
| The Latin Pastoral shelf | | unchanged |
| The engine's access check | clean | clean |

The lookup now follows a work to every row that places it, so a second placement is never lost.

**One consequence.** The passage-finding step searches only a tradition's own works, so it no longer reaches Petilian, Parmenian, Cresconius, Gaudentius or Emeritus inside Augustine. The lookup does. The step has never been run for the Donatists; before it is, it needs a ruling on searching an opponent's book for the world's own quoted words. Its reader already checks who is speaking.

## What an answer now tells apart

| | From | Limit |
|---|---|---|
| Document's author | corpus map | |
| Document's tradition | the shelves that call it their own | none given where no shelf does |
| Historical speaker | the context record, word for word | |
| Speaker's tradition | recorded nowhere | shown as "not recorded" |
| Subject tradition | the shelves that hold it as an outside view | |
| Direct quotation, or a retelling | the record's own phrase | 991 passages say quoted, 892 say reported; 4,196 do not say |
| Author's view of another tradition | author speaking, on an outside shelf | a caution is printed: not that tradition's own testimony |
| Editor's or scholar's words | the record's own phrase | 66 passages |

## Similar shelving elsewhere

`Sandbox/library-release/shelf_check.py` reads the map and changes nothing. Three signs: a title written against the tradition it is shelved with; an author whose own shelf is across a quarrel the family tree records; one work given two roles on one shelf. Run on the map as it was, it caught 17 of the 17. Of 3,565 rows shelved as a tradition's own, 89 show a sign (`shelving-signs.csv`). Most have a good reason. A sign is a reason to look, never a verdict.

These look like the same fault. This is the coordinator's reading of titles and authors, not a ruling:

| Shelf | Rows | What they are |
|---|---|---|
| Pelagianism | 14 of its 15 own | Thirteen by Augustine, one by Jerome. Only Pelagius's letter to Demetrias is its own |
| Novatianism | 5 of its 7 own | Cyprian (3), Dionysius of Alexandria, the anonymous treatise against Novatian. The scan caught Cyprian's three; the other two were found by reading the shelf |
| Gallic monastic-ascetic | 3 | Augustine's late works on grace, written in answer to monks of Gaul |
| Priscillianist asceticism | 2 | Augustine, Against Lying, in English and Latin; found by reading |
| Gothic and Vandal Homoian | 2 | Councils of Toledo; Isidore's History of the Goths |
| Hieronymian | 1 | Rufinus, Apology against Jerome |
| Cyrilline Miaphysite | 1 | Cyril's anathemas with Theodoret's replies: both voices |
| Tridentine | 1 | Jewel's letter on the Council of Trent |

About 29 rows. The scan needs a recorded quarrel or a telling title, so it can miss others. Pelagianism matters most: as shelved, nearly all of "its own voice" is its opponents'.

## `voice_of`: an unfinished feature

It is neither obsolete nor lost data. It was designed, ruled on by the project lead (Library-Access-Gate Decision Log, entry 15, 2026-09-15) and built into the engine (`engine/m9/confinement.py`, `voicing-pair`). The data was never entered: no real row carries it, and `PAIRS.yaml` holds only a test pair. Because of that, 220 findings in six worlds are waived until 2027-03-15, 95 of them Donatist.

**What it means.** It names whose own voice an outside book speaks in. On the Donatist shelf, a book by Augustine would carry `latin-pastoral-congregational-christianity`. It does not name the people quoted inside the book. Earlier reports here said it did; that was wrong.

**Simplest remedy.**
1. Keep the field as it is, and add none.
2. Fill it where the map already says the answer: 144 of 2,097 outside-view rows place a work that exactly one other shelf calls its own. Code can propose them; a person approves.
3. The two rulings the engine also needs stay with a person: which traditions knew one another, and which works belonged to the exchange.
4. For people quoted inside a book, use the speaker already in every context record.

## The 20 founding questions with no passage link

**Seven can be linked by identifier now.** A founding question's id is its place in the approved list (Program Spec, Appendix A). The question bank quotes that list, so the place in the list joins them even where the wording was later changed.

| Founding question | Question bank id | Asked within |
|---|---|---|
| f1-p-01 room for doubt | C14-02 | C14.S4 |
| f2-e-01 how a historian would judge it | C16-01 | C16.S1 |
| f2-p-01 what a modern reader misses | C5-05 | C5.S2, C5.S2e |
| f3-p-01 holding their own to account | C14-08 | C14.S6 |
| f4-p-01 a mind that will not quiet | C14-12 | C14.S8 |
| f6-e-01 the clearest outside account of worship | C8-07 | C8.S3 |
| f6-t-01 were outsiders going to hell | C3-01 | C3.S7 |

One needs a look first. The original of f6-e-01 asked about the two enslaved women tortured for their testimony, and the bank files it there; the founding question now asks for the clearest outside account of worship.

**Thirteen have no counterpart in the question bank under any id.** Most were added to the list after the bank was drawn from it, or were left out of it. Existing links give a short list of sub-questions for each: those that share its cell, and those whose world records carry its cell. That names the family, not the match. A person can settle each in a line. Four are plain from the labels: f4-i-05 (wrongs and return) with C7.S5, confession and penance; f1-t-04 (what must I do to be saved) with C4.S1; f2-i-04 (which writings you relied on) with C5.S1e; f6-t-04 (what happens when someone has died) with C3.S5 and C3.S6. The rest: f1-i-02, f1-i-05, f1-p-04, f3-i-04, f3-i-06, f3-i-07, f6-i-01, f6-i-02, f6-p-01.

None is linked yet.
