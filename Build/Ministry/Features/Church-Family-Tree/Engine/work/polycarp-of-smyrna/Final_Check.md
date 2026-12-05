# Final check: Polycarp of Smyrna

**FIX** (six findings, eleven exact edits below). Everything else passes.

## What was checked

1. **Evidence and the card's own text (bar 1 to 9, 30).** The changed fields (shortDescription, datesNote, placeNote, keyWorks, legacy, uncertain, sources, briefSources, briefReferences, timeline) were tested against the rows they cite and, where a line was in doubt, against the source at its lines (anf01 8855 "adjacent Churches"; Guidi 10530–10534 and note 10577; anf01 4258–4265). The Roman-count days (25 April, 23 February) are correct. American spelling holds across the card. No audit file or ruling is named.
2. **Changes listed.** Every field was compared with the census entry's existing card. knownFor and role are unchanged. shortDescription, datesNote, placeNote, keyWorks and legacy match `Card_Edits.md` word for word. Some unlisted wording changes in the uncertain items and one timeline note: Finding 3. One old timeline detail was dropped although no source contradicts it: Finding 2.
3. **Plan items.** Every item the plan and `Card-Handover.md` send to the card is on it: R3, R5 to R7, R9, R14, R17 to R19, R21, R22 (timeline period 3); who made him bishop (period 1, uncertain 10); later memory (periods 8 and 10, legacy); R89, R90; R58 (7.7); dates (datesNote, 7.6, uncertain 3); the dove (6.22, uncertain 6); the Jewish residents' part (6.15, 6.17, 7.1, 7.2, uncertain 7); R55 (7.3, legacy); Pionius kept apart from the copyist (period 9, 7.7, 10.6, uncertain 8). R59 and R98 appear only as absences (uncertain 8 and 15). This is correct: the plan's Out table marks both "Nowhere: Inferential-Thin", and `standard/rigor.md` keeps that rating off the card. Neither claim is told as his.
4. **Quotes.** All 17 renderings equal the brief's. The one difference, in Philippians 11, is the brief's "he told the church" between the two halves. Every printed wording stands at its file and lines, except one stop: Finding 1. `Card_Edits.md` says eighteen entries, but the card has seventeen: Finding 5.
5. **secondReading.** Set against `Source-Check.md`, The quotes, rendered afresh. They agree with the values already on the card, so the release step changes nothing:

   | # | Quote | Verdict |
   |---|---|---|
   | 1 | as on a rock that cannot move | same |
   | 2 | Stand firm, like an anvil under the hammer… | same |
   | 3 | Do not treat them as enemies… | same |
   | 4 | antichrist | checked at card (same) |
   | 5 | the firstborn of Satan | checked at card (same) |
   | 6 | Do you know me? | checked at card (same) |
   | 7 | I know you: the firstborn of Satan. | same |
   | 8 | Good God, what times you have kept me for… | minor (the question becomes an exclamation) |
   | 9 | Away with the atheists! Find Polycarp! | same |
   | 10 | God's will be done. | checked at card (same) |
   | 11 | Away with the atheists. | checked at card (same) |
   | 12 | I have served him eighty-six years… | same |
   | 13 | Hear me say it plainly: I am a Christian. | same |
   | 14 | You threaten me with a fire… | same |
   | 15 | This is the teacher of Asia… | minor ("the gods" is the English's word, not the Greek's; uncertain 13 says so) |
   | 16 | more precious than the finest jewels | same |
   | 17 | the birthday of the blessed martyr Polycarp | same |

   No quote changes meaning.
6. **Timeline and headlines.** The 100 lines and 10 headlines were tested against their rows and references. Each holds, and each line carries its reference.
7. **Census rules.** No modern work is used for its argument. The editions of Gebhardt, Ruinart, Guidi and Routh are named only as the prints that hold the old texts. Quotation marks surround only a source's own words. A trial run of `node tools/validate-census.mjs` on a scratch copy, with this card and the two parts in place, gave errors for Polycarp only of the kind "quotation not found verbatim". These are the quote-rendering listings that the release step makes. The census rule "Use American spelling" fails in the entry's longDescription: Finding 6.

## Fixes

### Finding 1 (bar 8, bar 30): printed wording not as printed

The source, anf01 4037, reads "reserved for the ungodly. But", with a full stop.

- File: `polycarp-of-smyrna.card.json`, quotationOriginals[13].printed
- Old: `eternal punishment, reserved for the ungodly,"`
- New: `eternal punishment, reserved for the ungodly."`

### Finding 2 (bar 30): an old claim dropped that no source contradicts

The old timeline said the church sent its account to Philomelium, "which had asked for it". The new card drops this detail, yet `Card_Edits.md` says no old claim is dropped. The detail holds: Martyrdom 20, anf01 4263–4265 reads "Since, then, ye requested that we would at large make you acquainted with what really took place, we have for the present sent you this summary account through our brother Marcus".

- File: `polycarp-of-smyrna.card.json`, timeline[6].lines[4].text
- Old: `It sends this short account by its brother Marcus, asks that it be sent on to the brothers farther away, and names Evarestus as the writer.`
- New: `Since the church at Philomelium had asked to hear what happened, it sends this short account by its brother Marcus, asks that it be sent on to the brothers farther away, and names Evarestus as the writer.`

### Finding 3 (bar 30): changes `Card_Edits.md` does not list

These changes are held by the sources, but they are not listed. The most important one reverses the old card's point: the old item said his church "names no eyewitness", and the new item says "the writers say they saw it".

- File: `Card_Edits.md`
- Old: `4. The trial: kept, with 'the story' changed to 'the brief' and 'a Roman province' dropped. Held: R41, R42, R32.`
- New: `4. The trial: kept, with 'the story' changed to 'the brief', 'a Roman province' dropped, 'the proconsul promises' changed to 'the governor promises', 'Fortune' to 'fortune', 'revile' to 'curse', and 'it first rose after Germanicus died bravely in the stadium, with the cry that Polycarp be sought out' changed to 'the cry first rose after Germanicus faced the beasts bravely in the stadium, together with the demand that Polycarp be sought out' (R32). Held: R41, R42, R32.`

- File: `Card_Edits.md`
- Old: `5. The arrest: kept, with the country house and small farm point added (Gebhardt 640–660; ANF 3859–3880).`
- New: `5. The arrest: kept, with 'young slaves' changed to 'young servants', 'but not where' to 'but does not say where', 'the second farm' to 'the second place' and 'the account's word' to 'the letter's word', and the country house and small farm point added (Gebhardt 640–660; ANF 3859–3880).`

- File: `Card_Edits.md`
- Old: `6. The wonders: kept. 'The Jews of Smyrna' changed to 'Jewish residents' (accessibility standard);`
- New: `6. The wonders: kept, with 'The flame' changed to 'The fire', 'the Smyrna church's own report, and it names no eyewitness' changed to 'his church's own report; the writers say they saw it' (S3, Martyrdom 15, "we, to whom it was given to witness it"), and 'Eusebius leaves it out' changed to 'Eusebius's copy leaves it out'. 'The Jews of Smyrna' changed to 'Jewish residents' (accessibility standard);`

### Finding 4 (bar 30): timeline changes `Card_Edits.md` does not list

This entry also lists the fix to Finding 2.

- File: `Card_Edits.md`
- Old: `- Old death period kept and extended with the day,`
- New: `- Old note on the sail-shaped fire, 'it names no eyewitness', now reads 'the writers say they saw it' (Martyrdom 15). Old 'which had asked for it' on the letter to Philomelium is kept in line 7.5 (Martyrdom 20, ANF 4263–4265).\n- Old death period kept and extended with the day,`

  (`\n` is a line break; the new bullet goes on its own line above the existing one.)

### Finding 5 (bar 30): the count of quotation entries

- File: `Card_Edits.md`
- Old: `Eighteen entries cover every quotation in the brief`
- New: `Seventeen entries cover every quotation in the brief (one entry serves both spoken "Away with the atheists.")`

### Finding 6 (bar 30, census rule: American spelling): longDescription

- File: `polycarp-of-smyrna.part2.txt`
- Old: `It was their cry against Christians, who would not honour the gods.`
- New: `It was their cry against Christians, who would not honor the gods.`

- File: `polycarp-of-smyrna.brief.txt`
- Old: `It was their cry against Christians, who would not honour the gods.`
- New: `It was their cry against Christians, who would not honor the gods.`

## Notes, not blocking

- Timeline 10.2 says "bishop of Lyons", but the census spells the person "Irenaeus of Lyon", and legacy uses "Lyon". The card could use one spelling of the city throughout.
- keyWorks says the letter "asks the church not to treat him as an enemy". The letter speaks of Valens and his wife together ("them"), as timeline 3.16 has it.
- For Mark, carried from `Card_Edits.md`: the entry's start 110, end 155 and activeYear 155 rest on modern dating. No new value is proposed, and these fields place the entry on the tree, so the choice is his.
