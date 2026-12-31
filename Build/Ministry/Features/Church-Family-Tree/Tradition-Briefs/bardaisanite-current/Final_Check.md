# Final check: Bardaisan and the Bardaisanites

**FIX.** 13 changes, below. Each card text is a JSON string value, quoted here without its JSON escapes.

## The validator

Run on a scratch copy of the census with this card swapped in and the three parts as `longDescription` and `briefParts`: 5 errors, 4 warnings. All five errors are this card's: `quotationOriginals[0]` to `[4]` have no `secondReading`, which this check sets (changes 1 to 5). The four warnings are other entries' `shortName` lengths. With the 13 changes made, the card gives no error.

## secondReading

| Quote | Set | Against |
|---|---|---|
| Wherever we are, we all bear Christ's one name… | same | the source checker's: "called by the one name of Christ", "we gather" |
| Are you to be called a Christian, or a Daisanite weed? | same | the source checker's: "Should you be called", "tare" |
| But I cannot believe unless I am convinced. | same | the source checker's, word for word |
| If people had been made that way… | minor | the source checker's: "the instrument of whoever moved them"; the brief adds "in the hand" |
| They bear sickness, poverty, suffering, and what is counted as disgrace. | same | the source checker's: "They are subject to… what is counted disgrace" |
| O Teshri, mother of the year… | same (kept) | unchanged |

Same 5, minor 1, changes meaning 0. Each `modern` is the brief's span word for word, and each `printed` and `original` stands at its file and lines (the validator finds every one). No printed wording rests on a damaged scan alone. The Christian-name quote's Syriac is unreadable, but Nau's Latin (53781-53789) confirms Pratten's English. The Greek of the sufferings quote is a scan with letter faults (kai), which the entry names, and Gifford's English (18350-18351) confirms its words, so it stays.

## Fixes

### A. secondReading (step 5)

`bardaisanite-current.card.json`, `quotationOriginals`. Add `"secondReading"` after each entry's `uncertain`:

1. The entry whose `modern` begins `Wherever we are`: `"secondReading": "same"`
2. `Are you to be called a Christian`: `"secondReading": "same"`
3. `But I cannot believe`: `"secondReading": "same"`
4. `If people had been made that way`: `"secondReading": "minor"`
5. `They bear sickness`: `"secondReading": "same"`

### B. The sufferings quote's printed wording (bar 8)

6. The entry whose `modern` begins `They bear sickness`, `printed`. Its first clause is one the rendering does not give; the brief tells it in the narrator's voice ("Their stars do not drive them to the wrongs Christ forbade"). The Greek `original` already starts at νόσῳ, sickness. Lines stay 18350-18351.
- Old: `practise the evils forbidden by their teacher, but they submit to sickness and poverty and sufferings and reputed infamies.`
- New: `they submit to sickness and poverty and sufferings and reputed infamies.`

### C. Timeline lines against their sources (bars 2, 3, 7, 30)

7. Period "Bardaisan's lifetime or soon after", the line on the poor and the sick, `text` (bar 2; the brief restored this after the source check's generosity finding). `anf08` 68145-68150: "he is able also to give of that which he has; moreover, to support with strength of body him that is sick".
- Old: `One who is well can also support the sick and weak with his strength.`
- New: `One who is well can also give from what he has, and support the sick and weak with his strength.`

8. Period "The middle 300s", the sun and moon line, `text` (bar 7). Nau 47421-47422: "Intuitus est Solem et Lunam. Hanc matrem (esse) imaginatus est, illum patrem": hanc, the latter, is the moon. After "the sun and the moon", "the one as mother" is heard as the sun. The brief has it right.
- Old: `pictured the one as mother and the other as father`
- New: `pictured the moon as a mother and the sun as a father`

9. Period "Bardaisan's lifetime or soon after", the line on the six thousand years, `note` (bar 1). `anf08` 69032-69037 shows the passage after "Here endeth the Book of the Laws of Countries" and a rule line; nothing there speaks of a hand.
- Old: `The note is in a later hand.`
- New: `It stands after the words that end the Book of the Laws of Countries, and does not name its writer.`

10. Period "The late 300s and the 400s", the Clementine Recognitions line (bar 3). "That are the dialogue's" and the note rest on the modern editor's note (`anf08` 18279-18281) and refer to modern editors' argument. The two texts share the Seres example (18334-18341; 68616-68624), and the old sources say no more.
- `text`. Old: `that are the dialogue's.` New: `that also stand in the dialogue.`
- `note`. Old: `The editor's note says these chapters rework the dialogue (lines 18279-18281). Which text borrowed from which is argued by modern editors.` New: `The old sources do not say which text drew on the other.`

11. Period "About 700", George's line, `text` (bar 3). "Nau notes that George… has a text of Bardaisan" is Nau's own heading (47887-47888), a modern editor's claim. George's own words begin "Ut aiunt discipuli Bardesanis" (47901).
- Old: `Nau notes that George, bishop of the Arabs, has a text of Bardaisan on the course of the planets and the end of the world. George says`
- New: `George, bishop of the Arabs, says`

12. Period "About 700", `headline` (bars 4, 7, 30). The passage gives no date for the debate (47836-47841): "testimonium hominis cuiusdam". The headline places the man at Edessa about 700. The source check found the same fault in the brief, and the brief was mended.
- Old: `A man of Bardaisan's school is known at Edessa, and George reports the disciples' star-reckoning`
- New: `Jacob of Edessa records a man of Bardaisan's school at Edessa, and George reports the disciples' star-reckoning`

### D. Card_Edits.md (bar 30: the evidence must hold the edit)

13. `Card_Edits.md`, Entry fields, the `dates` and `end` row, Evidence column. Same ground as change 12.
- Old: `the school is at Edessa about 700 (R95)`
- New: `Jacob of Edessa, about 700, records an undated debate with a man of Bardaisan's school at Edessa (R95)`

## The card hand's flags for Mark, ruled by the evidence

- **`dates` and `end`.** "Later 100s" holds: Eusebius and Jerome place Bardaisan in the reign of Marcus Aurelius, and the chronicles' years (about 134 to about 168) are Contested. "To the 900s" holds on the Fihrist (`mani…fluegel1862.txt` 8284-8287), which knows communities in its own day. Al-Biruni, about 1000, says the same of the sects' gospels. Both are late outsiders. About 700 does not show the school at Edessa, since the debate is undated (change 13). Moving the end year moves the entry on the map, so it stays Mark's call. The evidence supports the 900s.
- **`regions`.** Adding "Greater Asia" rests on the Fihrist alone (China and Khorasan). Persia is "Middle East" on the tree (persian-church-of-the-east-early). It is held, on one late outside witness, and it is Mark's call.
- **`legacy`, paragraph 2.** The evidence settles this one. The Life of Rabbula (Nau 47786-47812) tells of the meeting house pulled down and the baptism. It does not say the community ended. Philoxenus, about 500, has the disciples still praising Bardaisan (47728-47729). The Do not say list bars "The Bardaisanites died out under Rabbula". The card hand's new wording stands.
- **The story text on Avida's reason.** The new wording holds. Avida says "I began first of all to question my brethren here, because I was too bashful to ask thee" (`anf08` 67944-67946). Nothing there has him sitting apart, or wanting to seem to have found the answer. Note, not a finding: in the dialogue Bardaisan's saying on teachers (67939-67943) comes before Avida's answer.
- **`documentedStories[0].verification`, "primary text not yet read".** Leave it. The opening and the Eusebius sentence are now read against the dialogue, but the rest of the item is not. That rest holds claims that only modern works make, and bar 3 blocks them: "the earliest sustained Christian argument for free will in any language", the caveat's "scholars disagree", and Drijvers in its sources. Its "takes the whole afternoon" has no held source. Marking the item read would claim more than was done. The whole item should go through the story step.

## Notes (not blocking)

1. `uncertain`, "Marinus the Bardaisanite": this rests only on a note in Migne's Origen (Huet). It is carried from the old card and says it is not the record. It could be dropped when the card is next opened.
2. `uncertain`, "The line on the daughter", and the timeline line on the school's hymn lines name Nau for what he says of the Latin translation. That is allowed, since it concerns the text.

## After the batch review

**FIX.** 1 change, below. Every edit that `Card_Edits.md` lists under "After the batch review" holds, and the card's diff since it was made has those edits and no others.

### What was checked

- **The 13 Final_Check changes.** Each is on the card, or in `Card_Edits.md`, word for word as given above.
  - `secondReading`, changes 1 to 5: same, same, same, minor, same. They agree with the source checker's renderings (`Source-Check.md`, Quotes). The sufferings quote is "same": the mended brief now says "what is counted as disgrace", the checker's own words.
  - The sufferings quote's `printed` (change 6) stands at Gifford's English, 18350-18351.
  - The line on the poor and the sick (7) holds at `anf08` 68145-68150: "he is able also to give of that which he has".
  - The sun and moon line (8) holds at Nau 47421-47422 ("Hanc matrem ... illum patrem"). It is now as the brief's "As Ephrem tells it" sentence has it.
  - The six thousand years note (9) holds at `anf08` 69032-69037. The passage stands after "Here endeth the Book of the Laws of Countries" and a rule line, and names no writer.
  - The Clementine Recognitions line and its note (10) hold. The Seres example stands at 18334-18341 and at 68616-68624. The editor's note (18279-18281) is no longer leaned on.
  - George's line (11) now starts at George's own words, "Ut aiunt discipuli Bardesanis" (47901).
  - The About 700 headline (12) now puts the record with Jacob of Edessa and no longer dates the debate. Nau 47836-47841 gives no date. It agrees with the brief's "Jacob of Edessa, about 700, tells of".
  - The `dates` and `end` evidence in `Card_Edits.md` (13) is in, as given.
- **In step with the mended brief.**
  - The new-world line holds at `anf08` 69013-69018: "serve to repress the violence of these beings, so that they should not inflict harm on one another to the full". It tells what the brief's "The world's order, they taught, holds in check..." tells. The reference 69013-69030 covers it.
  - The Of Domnus line holds at Mitchell 1487: "all (men) are not able to smell equally ; nor do they hear equally". It agrees with the brief's "Ephrem answers that people do not all smell or hear alike". The reference 1485-1487 covers it.
  - The `Card_Edits.md` counts (30 paragraphs; 10, 10, 10) match the part files.
- **Fields that restate the brief.** Each quote's `modern` is the brief's span word for word, and each stands once in the brief and once in its part. No other card field restates a sentence the mend changed. The card's lines on the colors, the stars and Harmonius are its own source lines, and none says anything the mended brief has dropped or contradicts.
- **Checked and left.** The two items `Card_Edits.md` leaves (`legacy` paragraph 2 on Jacob and Vologes, and the `uncertain` item on the rising of the dead) still hold (R95, R54). No change is needed.

### Fix

1. `bardaisanite-current.card.json`, `quotationOriginals`, the entry whose `modern` begins `They bear sickness`, `original` (step 4: the original as printed at its file and lines). This entry was edited in this pass. The Greek at `eusebius_praeparatio-evangelica-t1-libri-1-9-grc_gifford1903.txt` line 29142 prints νόσῳ, omega with iota subscript (U+1FF3). The card has a plain omega (U+03C9). The rest of the line, kai included, matches. The check above ("each `printed` and `original` stands at its file and lines") missed this.
- Old: `νόσω δὲ καὶ πενίᾳ kai πάθεσι kai ταῖς νομι-`
- New: `νόσῳ δὲ καὶ πενίᾳ kai πάθεσι kai ταῖς νομι-`
