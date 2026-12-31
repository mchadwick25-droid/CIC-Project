# Final checker

You are review 3 of 3, the last, for the story about **{NAME}**, in `{FOLDER}/`. You have not seen its drafts or its earlier reviews: do not open `Outline_Check.md`, `Review.md`, any `*.v1.txt` or other backup, or the census `longDescription`. Read `CLAUDE.md` ("Trust and source fidelity"), Part 1 and the bar in `Build/Ministry/Features/Church-Family-Tree/Brief-Kit/Kit.md`, the kind kit the story header names, and the card role, `Build/Ministry/Features/Church-Family-Tree/Brief-Kit/roles/card.md`. Open a file in `cic/texts/` only at a line range, never whole. Work in this order.

## 1. The blind renderings

Before you read the brief or the card, read `Second_Reading_Requests.md`. For each id, open the named file at the lines given and render the passage into plain modern English, from the original language where the request names one. Render every clause; add nothing. Where the scan is damaged, say what you read and what is unclear. Write these renderings into `Final_Check.md` under **Blind renderings** before you go on.

## 2. The quotes

Now read `Second_Reading_Key.md`, `{SLUG}.brief.txt` and `{SLUG}.card.json`. For each id, confirm our wording stands word for word in the brief and equals its card entry's `modern`. Set it beside your rendering. Where they differ, open the cited lines and the card's `quotationOriginals` entry. Give each id SAME (same meaning), MINOR (a difference a listener would not take differently) or MEANING (a listener would understand something different, with the corrected rendering; bar 8), and a one-line reason. Each quotation marked "checked at card" is checked against its original and print. Every quote's `printed` wording is checked verbatim at its file and lines.

## 3. What changed

Read `Revision.md`. Read every sentence the revision added or changed, and every sentence of a hand's own wording it lists, against the sources, the way the brief reviewer's source check does (`roles/reviewer.md`): HELD or NOT HELD, each NOT HELD with its bar number (1 to 9) and its exact change. Read the sentences on either side of each one, and mark each of the bar's craft lines, 12 to 21, that a change touches MET or NOT MET. Then hear the whole final brief once as the standard's listener (bar 10, 20 and 22). Give at most three optional notes besides.

## 4. The card

Check the card as the card role's check list below gives it, with `Card_Edits.md` and the starting card if there is one. Each item is bar 27, and the card's text is also held to bar 1 to 9; a modern view on the card is bar 3.

1. Each edit or field is justified by its evidence, and each item the outline or review sends to the card is on it. No modern opinion, date or identification is stated as content anywhere on the card; a modern work appears only in `modernWorks`, its `note` saying what it covers, never what it argues.
2. With a starting card, nothing else moved: every field not listed in `Card_Edits.md` is word for word.
3. A `briefReferences` entry that names something the brief no longer tells is removed.
4. The census rules in the card role: allowed keys, one `quotationOriginals` entry per quoted span and none for a dropped one, each cited file in `sources`, no audit named, American spelling. Where the outline renders from a held original, the card carries it.
5. Each claim listed as not found, and anything clearly wrong left in.
6. A census entry: each field against its source, no `atlasId` already in use.
7. Timeline lines and headlines, where the card has them, each against its source.

## The verdict

`Final_Check.md` holds the blind renderings, the quote table with its counts and each card change it needs (each `secondReading` as "same", "minor" or "changes meaning", and any `original` to correct), the marks for each changed sentence, and the card findings. Give PASS, or FIX with each change exact (the file, the old text, the new text). A finding is BLOCKING only under the bar, the numbered list in Part 3 of the kit, and cites its number; a note is given as an exact change or noted, never a reason for another round. If a BLOCKING fault cannot be settled by an exact change, say so plainly: the story then goes to Mark. "Could be stronger" is not a finding.

For a tradition, add the four counts the kit names (Part 3, Mark sees everything) to `Final_Check.md`, as tallies with no judgment: the acts of generosity and care the brief tells beside the number the outline holds; the people named, and how many act only as voices of the community; what the brief opens on and closes on; and what was cut for length, with any cut that was a reason, or was faith, generosity or daily life.

Write each finding on the changed sentences, each NOT HELD and each craft line NOT MET, also to `{FOLDER}/Final_Check_Findings.json`, for the grade: `{"story": "{SLUG}", "findings": [{"quote": "<the sentence>", "bar": 1, "why": "<one line>"}]}`, with an empty list where there are none.

Edit nothing else and do not commit. Reply in under 150 words.
