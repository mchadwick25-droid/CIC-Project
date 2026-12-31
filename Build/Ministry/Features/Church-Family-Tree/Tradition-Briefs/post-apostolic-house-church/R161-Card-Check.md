# Card check: the fix to R161 (2026-12-08)

Read: `Engine/steps/card-check.md`, `Engine/steps/card.md`, `Engine/Bar.md`, `Engine/standard/` (rigor, craft, accessibility, telling, witness-aloud); `Research.md` rows S3 (source table, line 11; core sources, line 289), R161 (line 247), Words to explain (line 428), Do not say (line 440); `Card_Edits.md`, "The fix to R161 (2026-12-08)"; `post-apostolic-house-church.card.json` lines 383-388 and the card at `origin/main`; `people/ignatius-of-antioch/ignatius-of-antioch.card.json` lines 832-836; `cic/texts/anf01_apostolic-fathers-justin-irenaeus.xml` lines 7750-7790.

## 1. R161 in Research.md

- **Wording.** With the endnote markup set aside, lines 7763-7770 print: "When I heard some saying, If I do not find it in the ancient Scriptures, I will not believe the Gospel; on my saying to them, It is written, they answered me, That remains to be proved. But to me Jesus Christ is in the place of all that is ancient". R161's quote matches this word for word. The quote stops before the colon on line 7770, which is a clean break.
- **Lines.** The quote begins on line 7763 ("When I heard some saying") and ends on line 7770 ("is ancient"). The lines are right.
- **Recension.** Chapter VIII begins at line 7750. Its first paragraph (7754-7772) is the shorter form. The second paragraph (from 7774) is the longer form, with the "archives" wording at 7784-7786. R161 now cites the first paragraph, which is S3's text (line 11: "shorter Greek form").
- **Rendering.** Every clause is there and nothing is added. "Scriptures" is the translator's supplied word; note 947 gives only the Greek adjective. So "the old writings" is fair and does not overstate it. "That is the question" stands for "That remains to be proved". The Library holds no Greek text of Ignatius, so the rendering follows the printed English. Both wordings say that the opponents treated "It is written" as the very point in dispute, so the meaning holds. No word has a misleading modern sense. "In the place of all that is ancient" is stiff but clear.
- **The parenthesis.** Note 947 (lines 7764-7767) says: "The meaning here is very doubtful. Some read ἐν τοῖς ἀρχαίοις, as translated above; others prefer ἐν τοῖς ἀρχείοις, as in the longer recension." The longer form prints "archives" at line 7784. The parenthesis is held.
- **Confidence.** The quarrel is Ignatius's own report in his own letter, so Documented fits. The disputed word is rated Contested, which fits the note's "very doubtful" and its two readings.

## 2. The card line (card lines 383-388)

Text: "He writes that some said they would not believe the Gospel unless they found it in the old writings. When he told them it is written there, they answered that this was the question. For him, he says, Jesus Christ is in the place of all that is ancient."

- **Bar 30, the source.** Each clause stands on lines 7763-7770. "Written there" spells out what "It is written" answers ("if I do not find it in the ancient Scriptures"), so it is held by the exchange itself. The reference "lines 7763-7770" is right.
- **The note.** "The word is read two ways, ancient writings or archives; the longer form has archives." This is held by note 947 and line 7784. "Ancient writings" is our English for ἀρχαίοις, and the note does not present it as a quotation.
- **Bars 1-9.** No added detail, no softening, no modern work, no date problem (it is "date unknown", like the lines around it). The disputed word is flagged in the note, so one reading is not told as fact (bar 6). It uses no longer-form wording that the Do not say row bars (bar 9).
- **Census rules.** The line has no quotation marks, since it is indirect speech. The spelling is American. It names no audit, review or ruling. The card parses as JSON. `tools/validate-census.mjs` checks the census file, which this fix does not touch.
- **Against Ignatius's own card** (lines 832-836, reference lines 7754-7772). It opens with the same words ("He writes that some said they would not believe the Gospel unless they found it in the old writings") and has the same note word for word. Ignatius's line leaves out the "It is written" exchange and adds "with his cross, death and rising" (line 7770). The tradition line keeps the exchange and stops at "ancient". Each is held by its lines, and neither breaks a bar.

## 3. Changes beyond Card_Edits

The only difference from `origin/main` is the one timeline entry: its text, its reference (7784-7786 to 7763-7770), and the new note. These are the three rows Card_Edits lists, word for word. Nothing else changed.

## 4. The three other Research.md edits

- **S3 row, core sources:** "the dispute over the old writings (R161)". Held by lines 7763-7769.
- **Words to explain:** "the ancient Scriptures (Ignatius) | the old writings, which some wanted to check the Gospel against". Held by "If I do not find it in the ancient Scriptures, I will not believe the Gospel". Because it says "old writings", it does not settle the doubtful word.
- **Do not say:** this row bars "If I do not find it in the archives" and "my archives are Jesus Christ" (lines 7784-7786, the longer form). It says to quote the shorter form instead. "Archives is the longer form's" is held by note 947. The row is held and does not mislead.

## 5. Longer-form wording elsewhere

I searched `post-apostolic-house-church.part1.txt` to `part4.txt`, `post-apostolic-house-church.brief.txt`, `Short-Telling.txt` and the card for "archive", "records are", "old records", "7784" and "7786", and for every mention of Philadelphia. "Archives" appears only in the new note, which names it as the longer form's. No brief text uses R161. Nothing still rests on the longer form.

## My rendering of R161

When I heard some people say, "If I do not find it in the ancient writings, I will not believe the Gospel," I told them, "It is written." They answered me, "That has yet to be proved." But for me, Jesus Christ takes the place of everything ancient.

## secondReading

minor. "That is the question" and "That has yet to be proved" both show the opponents rejecting "It is written" as settling the point. "Is in the place of all that is ancient" and "takes the place of everything ancient" say the same thing.

## Notes (not blocking)

- On the card, "they answered that this was the question" is harder to follow in indirect speech than in R161's direct form. "They answered that this had yet to be proved" would follow the printed English more closely and be clearer on one hearing.

PASS
