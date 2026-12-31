# hal full-read fix pass: independent review, round 2 (targeted recheck), part 9

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-hal`, HEAD `78df7a85`; fix round `79918c49..78df7a85`; base of the pass `3a71d46a`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 1 non-blocking; 0 dates missing)

"npnf206" is `cic/texts/npnf206_jerome-principal-works.xml`. "npnf203" is `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`. "npnf211" is `cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml`.

## Round 1 findings, faulty rulings and dates

| Item | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking), locus range | hal.figure.pammachius | yes | Locus now reads "50761-50764". npnf203 50763 ends "for he has counted his rank as"; 50764 opens "nothing worth". 46470-46472 holds "a distinguished member of the Senate, Pammachius". |
| Finding 2, bridge_line | hal.figure.pammachius | yes | npnf206 17692-17696: "that he remaining behind may be Christ's servant. Although he was his wife's heir, others ... the poor ... are now in possession of his inheritance". The new locus clause "the poor now hold his inheritance" stands inside 17691-17718. |
| Finding 3, absent_detail | hal.story.attack-416 | yes | npnf206 28472-28474: "they have left untold the name and motive of his human agent". 28596-28600: "completely destroyed by the onslaughts of the heretics". |
| Finding 3, modern_contrast | hal.story.attack-416 | yes | Same passages. "Rather than filling the gap with a name" now agrees with "Jerome laid the violence to heretics". |
| Finding 3, same fault in narrative_tier_justification | hal.story.attack-416 | yes | "the man behind the attack unnamed by the community itself". Same passages. |
| Part 12, "the women's report" | hal.story.attack-416 | yes, both places in `text` | npnf206 28468-28470 "have deplored to me"; 28490 "These ladies tell me". |
| Finding 4, modern_contrast | hal.story.ciceronian-dream | yes | Rufinus, npnf203 49126-49130; Jerome, 52452-52453: "I have sometimes made mention of the learning which I then condemned". |
| Finding 4, same fault in `text` ("pointed out") | hal.story.ciceronian-dream | yes | Now "later charged". Same passages. |
| Finding 5, absent_detail | hal.story.day-at-monastery | yes, in other words | npnf206 21702-21716: Alleluia, hours, "On the Lord's day only they proceeded to the church". Leaving out the reviewer's "and no more" is right, since the letter gives more. |
| Finding 5, modern_contrast | hal.story.day-at-monastery | yes, in other words | Same passage. |
| Part 3 ruling 10, "never individuated" | hal.story.day-at-monastery | yes; one word in the new sentence too wide, finding 1 below | npnf203 55562-55565 and 51987; npnf206 28543 "the deacon Alentius". |
| No finding | hal.figure.paula-younger, hal.story.desert-romances | no change made, none needed | Diff empty for this round. |
| No finding | hal.figure.paula, hal.figure.rufinus | unchanged | Bridge lines agree with matters 6 and 9. |
| Dates to restore | none in this part | n/a | `git diff 3a71d46a 78df7a85`: no year or span lost from a kept sentence. "In 416" and every `years` value stand. |

## Findings

1. NON-BLOCKING. `hal.story.day-at-monastery`, `absent_detail`, new sentence: "How many the men were, and how any one member spent a day, we do not tell, and we will not invent it."
   - Why: the old words spoke of "the unnamed members" and "their own days". The new words, "any one member", take in Jerome too. The same field calls the men's regimen "a visitor's sketch of one man", and the `text` says "the scholar there was always at his books, day and night, reading or writing something".
   - Passage: npnf211 2960-2962: "He is always occupied in reading, always at his books with his whole heart: he takes no rest day or night; he is perpetually either reading or writing something."
   - Not blocking: `absent_detail` is not in the story list of `engine/m1/spoken_fields.py`, and the visitor gives a habit and not the course of a day, and the field says so two sentences earlier. The sentence can be read truly.
   - Fix: "How many the men were, and how any other member spent a day, we do not tell, and we will not invent it."

## Matters several records tell

- 3, the attack. `attack-416` and `paula-younger` agree. The women "told" the pope. "Heretics" is Jerome's word. No spoken field says "Pelagian", "letter" of the women, "report", or "monasteries" for the house that was struck. The word "monastery" in `modern_contrast` speaks to what today's reader hears.
- 6, Paula. `figure.paula` and `day-at-monastery` agree with Ep. 108 sec. 20 (npnf206 21691-21765). The men "lived in a house of their own".
- 7, Bethlehem's people. `day-at-monastery` carries the set sentence word for word. The one count is Palladius ch. 41 ("a convent of fifty virgins", Clarke file line 475). It is of the women, and it is voiced as "one outsider's count".
- 9, Rufinus. "The old friend" in `figure.rufinus` fits the shape. Its loci name whole works and do not rest on chapter heads.
- 10, the dream. One enemy, no town and no year in a spoken sentence, the oath taken as sworn. The `telling` has one weak verb; see the lead list.
- 12, names. No "Pelagius" added. "Paula the younger" stands.
- Matters 1, 2, 4, 5, 8, 11, 13, 14 and 15 are not told in a spoken field of these eight records.

## For the project lead

- `hal.story.ciceronian-dream`, recorded `telling`: "He pointed out that his pages never stopped quoting the classics." The words are given as Rufinus's, and Jerome partly owned the point, so the telling is not untrue. "He charged that" would match the corrected `text` and matter 10.
- Unspoken fields still out of step: `figure.paula` `dates.floruit` (386-404 against "twenty years at Bethlehem", npnf206 22237-22238); `figure.rufinus` `dates.floruit` ("from their student days") and `dates.died` ("Gothic"); `figure.paula-younger` `dates.floruit` ("reported"); `figure.pammachius` `dates.floruit` ("monk's profession").

## What was searched

- The fix-round diff and the whole-pass diff for all eight records; each of the eight read whole at HEAD; the "Round 1 review fixes" notes of the six changed records.
- Every round 1 review file, for each of the eight record ids (parts 3 and 12 raised items here).
- npnf206: Ep. 22 sec. 30 (6456-6512); Ep. 57 (13188-13201, 13768-13781); Ep. 77 sec. 10 (17685-17720); Ep. 108 secs. 20 and 35 (21688-21770, 22230-22241); Epp. 136-139 (28405-28605); Life of Malchus secs. 1-2 and close (31109-31147, 31392-31402).
- npnf203: Rufinus's Apology I.1 (46462-46474), II.6-8 (49070-49180), II.44 (50735-50766); Jerome's Apology I.3, I.6, I.21, I.30-31 and III.24 (51130-51146, 51278-51288, 51985-51988, 52445-52468, 52530-52560, 55560-55565).
- npnf211: Sulpitius, Dialogue I.8-9 (2875-2970). Palladius (Clarke) ch. 41 (line 475).
- License lines of all hal entries for eight cited sources; duplicate and incomplete `sources` entries (none); YAML load of all eight records (clean).
- `engine/m1/spoken_fields.py` for the story fields.

## Disposition

Written by the build thread after the recheck, 2026-12-24. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the fifteen shared matters in the spoken fields of every record, changed or not. Across the 17 files it returned 13 pass (six of them with non-blocking findings) and 4 revise (parts 5, 10, 11 and 17), with 6 blocking and 10 non-blocking findings and no date missing. The build thread opened each cited passage and applied all 16, together with part 11's note that `hal.dw.hell` carried the same half sentence as `hal.demo.hell`: 25 wording and locus changes in 17 records. Four used other words than the reviewer's: the recorded telling of `hal.story.marcella-standing` took three added words and nothing else; `hal.story.rome-crisis` says "church document", Jerome's own word, because the horizon gate rejects "record"; `hal.term.propositum` leaves "Latin" out of one field for the readability floor; `hal.term.virginitas` names Rufinus with "took offense". Part 12's note on fuller line ranges for one `hal.limit.martyrdom` locus was left, since the reviewer found the present ranges not wrong. Each changed record's notes file ends with a section "Round 2 review fixes (applied by the build thread)".

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
