# Final check: Polycrates of Ephesus (review 3 of 3)

Scope: era 1 person; the brief is settled and is used only as the reference for the card. Not opened: Review.md, Revision.md, Outline_Check.md, Timeline_Check.md.

## Blind renderings

`Second_Reading_Requests.md` holds no requests. `tools/list_second_readings.py` on this folder lists both quoted spans as CARRIED ("same"). The brief is unchanged and each span stands word for word in a passage already read, so the earlier blind verdicts stand. Nothing to render.

## The quotes

Both card `modern` wordings equal the brief's word for word (the listing tool matches each span to its entry). Both `printed` wordings re-read at their lines in `cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml` and stand verbatim. Neither entry carries an `original`. No quote is under six words, so none is "checked at card".

| entry | lines | printed verbatim | verdict | reason |
|---|---|---|---|---|
| quotationOriginals[0] "We keep the day exactly ... fallen asleep." | 31324-31326 | yes | SAME | "observe the exact day" as "keep the day exactly"; the span stops before "which shall rise", as printed. |
| quotationOriginals[1] "So, brothers, I have lived sixty-five years ... human beings.'" | 31396-31400 | yes | SAME | One periodic sentence split into four; "not affrighted by terrifying words" as "not frightened by what is said to terrify us"; "man" as "human beings" (Acts 5:29). |

Counts: SAME 2, MINOR 0, MEANING 0. Each `secondReading` stays "same"; no `original` to correct.

## What changed (the brief)

The brief is settled and unchanged; nothing to mark HELD or NOT HELD, no craft lines touched. Heard once as the listener against the card (bar 27): the card says nothing the listener would take as contradicting the brief (Philip "whom he calls" an apostle, seven relatives and he the eighth, the break's end and his death unrecorded, Nicaea and the later councils). No finding. `Final_Check_Findings.json` holds an empty list.

## The card

Checked against `Card_Edits.md`, `Card.existing.json`, `Entry.existing.json`, the brief and the cited lines of every timeline line, `legacy`, `uncertain` and `sources` item.

1. **Evidence.** Every listed edit holds at its evidence except the two findings below. Modern views (McGiffert, Hefele, Lightfoot, Duchesne) appear only as named views in `uncertain` and timeline notes; no modern date or identification is the card's own content. Dates: "About 189" with Eusebius's tenth year of Commodus beside it; 325 and 341 noted as Widely Accepted; no year given for the synods, the letter or his death.
2. **Nothing else moved.** Unchanged fields (`otherNames`, `datesNote`, `placeNote`, `role`, `briefReferences`, `quotationOriginals`) are word for word; the six old `uncertain` items are kept word for word; every changed field is listed in `Card_Edits.md`.
3. **briefReferences.** Each item still names something the brief tells.
4. **Census rules.** Keys are the allowed set, no `briefLength`; one `quotationOriginals` entry per quoted span, none stale; each quote's file is in `sources`; no audit, review or ruling named; American spelling ("Savior", "neighborly").
5. **Not found / clearly wrong.** None of the old claims is unsupported. Two new lines do not hold at their sources (below).
6. **Entry fields.** The `teaser` change equals the new `knownFor` and says no more than the brief. `dates`, `start`, `end` unchanged. `modernWorks`: Hefele (moved word for word) and McGiffert's NPNF 2nd series vol. 1, 1890 (Source_Sheet line 6) hold; Duchesne rightly left out. The entry has no `atlasId`, `why` or `relationsSummary`. All pass.
7. **Timeline.** Every headline and line was read at its cited lines. All hold except the first finding below.

### Card changes (BLOCKING, bar 27)

**C1. Bar 27 (a timeline line its source does not hold; bar 2).** Polycrates calls himself "the least of you all" (EUS 31385), meaning the least of those he writes to at Rome (Jerome: "the least of all your servants", npnf203 40405-40406). "The least of them" makes him the least of the saints just listed.
- File: `polycrates-of-ephesus.card.json`, timeline, "Polycrates writes to Victor and the church of Rome".
- Old: `He says that he too, the least of them, keeps the day as his relatives did,`
- New: `He says that he too, the least of those he writes to, keeps the day as his relatives did,`

**C2. Bar 27 (a field its evidence does not hold; bar 1).** Abelard cites the letter, from the Latin Eusebius, for the apostle Philip and his daughters, in a passage on whether the apostles had wives (abelard PL178 130320-130344). He does not read it for John's death. The card's own timeline line gives this correctly. Smith (smith 1936-1940) and the Synaxaristes (12048-12056) do read it for John's death.
- File: `polycrates-of-ephesus.card.json`, `legacy.remembered[4]`.
- Old: `Later writers read the letter as a witness to John's death at Ephesus: Abelard, Thomas Smith in 1680, and the Synaxaristes of Nikodemos the Hagiorite in its 1900 edition.`
- New: `Later writers read the letter as a witness to the graves of the apostles in Asia: Abelard, for the apostle Philip and his daughters, and Thomas Smith in 1680 and the Synaxaristes of Nikodemos the Hagiorite in its 1900 edition, for John's death at Ephesus.`

### Notes (optional)

- N1. The timeline line on Socrates keeps Socrates's own wording but changes its object: Socrates says "against the Quartodecimans" (npnf202 16227-16228), and he means those in Asia Minor named just before. Old: `fulminated a sentence of excommunication against the Asians.` New: `fulminated a sentence of excommunication against the Quartodecimans, those in Asia who kept the fourteenth day.`
- N2. `legacy.remembered[3]` is the card's own English (Part 1, Accessibility). Old: `Later councils cast out any bishop who kept Easter with the Jews.` New: `Later councils cast out any bishop who kept Easter at the same time as the Jewish people.`
- N3. `briefReferences[6]` (an old item, unchanged) groups Abelard with the readers for John's death. If C2 is applied, for consistency: Old: `Later readers of the letter for John's death and burial at Ephesus: Abelard (Patrologia Latina 178), Thomas Smith, An Account of the Greek Church (1680), and the Synaxaristes of Nikodemos the Hagiorite (1900 edition).` New: `Later readers of the letter: Abelard (Patrologia Latina 178), for Philip and his daughters; Thomas Smith, An Account of the Greek Church (1680), and the Synaxaristes of Nikodemos the Hagiorite (1900 edition), for John's death and burial at Ephesus.`

## Verdict

**FIX.** Two exact card changes, C1 and C2, both settled by exact change; nothing goes to Mark. Quotes: SAME 2, MINOR 0, MEANING 0. Entry fields in `Card_Edits.md` pass as listed. The brief is untouched.
