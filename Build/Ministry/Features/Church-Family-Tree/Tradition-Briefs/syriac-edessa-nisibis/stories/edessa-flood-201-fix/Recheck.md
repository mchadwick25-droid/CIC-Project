sentences: 31
not_held: 0
findings: 0
bars: none

# Recheck: the Edessa flood of 201 (fix)

Brief: `edessa-flood-201-fix.brief.txt`, set beside `checked/edessa-flood-201-fix.brief.txt`. The two differ only in the nine sentences listed under Changed in the mend; no unlisted change. The research changes listed (R15's rendering and Quotes offered; the new Do not say row on "the king's people") are in `Research.md` at lines 68, 143 and 187. Sources opened: `cic/texts/chronicle-of-edessa_cowper.txt` 53, 55, 57, 59, 255; `cic/texts/chronica-minora-pars-prior-versio-lat_guidi1903.txt` 604-690, 1449-1466. Names checked against `cic-website/data/world-census.json`: Abgar son of Ma'nu, Mar Yahab bar Shemesh and Qayoma bar Magartat agree.

## The changed sentences

Each one was read with the sentence on either side and tested against bars 1 to 9, 15, 18, 22 and 25, and against bars 4, 6 and 17 as `steps/claims-check.md` reads them.

| P.S | Sentence opens | Held? | Rows | Finding it answered | Ruling |
|---|---|---|---|---|---|
| 2.1 | It was November, about the year 201 | held | R1 | Claims check, bar 4 | Mended. The year is worked out as the Dates table allows ("about the year 201"). The reckoning by reign is no longer spoken beside it. |
| 2.2 | Before that month was over, the river would kill | held | R1, R4, R7, R9, R17 | Source check F1, bar 22; note (a) | Mended. "More than two thousand of the people of Edessa" is the Do not say row's right wording (Research 177, 187). It keeps "more than". Cowper 53 has "more than two thousand men" and Guidi 634-635 has "hominum perierunt", killed "by that occurrence" and "hoc facto". Those deaths followed the western wall's fall to the river (Cowper 53; Guidi 630-636), so "the river" holds. Both the record and the chronicle set the month in November (Cowper 53, 255; Guidi 607-608, 1453-1454), so "before that month was over" holds. |
| 2.3 | The lasting orders that Abgar son of Ma'nu gave afterwards | held | R1, R10-R13 | Note (b), bar 17; claims check, bar 4 | Mended. "For ever" now comes once, at 8.4. "Abgar son of Ma'nu" is the record's own naming (Cowper 53; Guidi 607): here it names the king and is no longer part of the date. "Lasting" holds for the orders on the river: the ban on building near it (Cowper 55 "no man should build"), the wider channel, and the winter watch "in perpetuum" (Guidi 676-677). The five-year tax relief is not an order about the river, so the sentence does not cover it. See note c. |
| 3.2 | Theirs is the only account made in those days | held | R16, R24 | Claims check, bar 6 | Mended. "Made in those days" makes the claim true of the accounts from the time. It no longer settles R24, a chronicle of about 846, which the research leaves Contested. "Follows the king" is unchanged and stands on Sources held ("writing for the king"). |
| 3.4 | About 340 years later a Christian chronicler | held | R17 | Source check F2, bar 20 | Mended. "To break the city's walls" now comes before "since Christ ascended". That is the order of Cowper 255 and Guidi 1449-1453, and it can no longer be heard as Christ ascending to break the walls. |
| 4.2 | The Daisan, the river that runs through Edessa | held | R4 | Source check F3, bars 20 and 21 | Mended. The sentence carries one gloss, the Research's plain word for "Daisan" (Words to explain). The 26-word sentence is gone. |
| 4.3 | In the scribes' words, it came | held | R4 | Source check F3 (split from 4.2) | Held. Cowper 53 has "neither in its day, nor in its month"; Guidi 619-620 has "die et mense non suo". My rendering is "not on its own day, and not in its own month". The brief's "out of its day and out of its month" carries the same sense, with no clause dropped or added. The credit to the scribes is right. The sentence repeats "out of season" from 4.2, but as the quote set beside its plain sense, which `standard/rigor.md` (Quotes) allows. That makes it no bar 17 tell. See note a. |
| 5.2 | At his order they lifted both the gates | held | R6 | Five seats, bars 20 and 21 | Mended. Cowper 53 has "the gates and the eight cataracts of the western wall of the city where the river flowed out". Guidi 628-630 has "portas et octo cataractas muri occidentalis urbis ... extolli iussit". "Both" makes the two sets two, as the record gives them. |
| 8.3 | Anyone who heard the water coming in | held | R28 | Two seats, bar 21 | Mended. "Treating the king's order with contempt" renders Guidi 675-676 "regis iussum sprevisset" and Cowper 55 "him that despised the command of the king". It is plainer than "scorning", with the same sense. The row is still told in the Do not say wording: "anyone", and "punished". The two printed versions still differ on the punishment, and that difference stays on the card, as the source check ruled. |
| 9.2 | No tax was asked of them for five years | held | R15, R16 | Source check F4, bar 22; F5, bar 8 | Mended. The credit now goes to the two scribes by name: Cowper 59, Guidi 687-688. They were named in full at 3.1, so the short form is heard as the same two men, and "their" no longer points to the taxpayers. On the quote, Cowper 57 has "until the city was enriched with men, and was crowned with buildings". Guidi 686-687 has "donec civibus aucta est urbs atque aedificiis exornata". My rendering is "until the city grew rich in people and was crowned with buildings", and it matches the brief's word for word. "Again" is gone. At 26 words, the sentence gives the relief, how long it lasted and its credit as one thought. Keep it. |

The unchanged sentences beside these were read again in their new setting: 1.3, 3.1, 3.3, 4.1, 4.4, 5.1, 5.3, 8.2, 8.4 and 9.1. None of them now misleads or loses the listener. Paragraph 4 has five sentences after the split (`checks/check_brief.py`). It holds one idea, the night rain and the river held back at the wall, so it is no bar 20 finding.

## Disputed

None listed. Nothing to rule on.

## Rows the mend took out

`python checks/check_record.py <folder>` lists two look lines, the same two the source check weighed:

- **R18, the record set first in the chronicle.** It was untold before the mend and is still untold. Out by weight to its one home, the card: no finding.
- **R29, Bardaisan's teaching on the stars.** It was untold before the mend and is still untold. Out by weight to its one home, `bardaisan-of-edessa`: no finding.

The mend cut no row. "In the reign of Abgar son of Ma'nu" moved from 2.1 to 2.3, and R1 is still told.

## Bars 20 and 22 outside the mend

I read the whole brief through once more as a listener. No sentence outside the mend leaves a false belief or loses the thread. The source check noted (a) that "the water" in 2.2 could be heard as the spring. The mend's "the river" answers that.

## Do not say

None of the barred wordings appears in the mended brief, the new row included ("the king's people").

## Notes (not blocking)

a. 4.2 and 4.3 now say "came down out of season" and then "it came 'out of its day and out of its month'". The plain sense alongside the quote is allowed. If the author wants it tighter, 4.3 could let the quote carry the sense alone.

b. The evidence record's line for 9.2 lists only R15 and Cowper 57 / Guidi 686-687. Its new spoken credit stands on R16 (Cowper 59; Guidi 687-688), which Changed in the mend lists. The line could add it.

c. 2.3 "The lasting orders" is meant to point to the orders on the river. A listener could take it to cover the tax relief too, which lasted five years. The sentence's own "beside its river" limits it, so this is a note, not bar 22.
