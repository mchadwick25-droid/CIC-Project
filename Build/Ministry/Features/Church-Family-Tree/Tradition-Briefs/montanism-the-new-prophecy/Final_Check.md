# Final check: Montanism (the New Prophecy)

**FIX: 9 changes, all in `montanism-the-new-prophecy.card.json`, plus the ten `secondReading` verdicts below. One question goes to Mark: the entry's `end` year.**

I checked the card against the brief as it stands now: its parts, with Mark's two line choices and the outside mend. It passes `node tools/validate-census.mjs` once it is set into a copy of the census, except for the ten missing `secondReading` verdicts set below. Every quote's rendering equals the brief's. Every printed wording stands at its file and lines. The brief's three parts, joined by a blank line, equal `montanism-the-new-prophecy.brief.txt`. They hold 14, 13 and 10 paragraphs, as `Card_Edits.md` says. Nothing on the card changed that `Card_Edits.md` does not list, and each item the plan sent to the card is on it.

## Fixes

### 1. Timeline, period 1, second line (bar 9: the Do not say row for R4)

"Urge him on" is barred. The elder says they "challenged" the spirit "and were cheated and deceived by him" (npnf201 29678-29686). The new wording follows the brief as Mark chose it.

- Old: `Others, who think themselves filled with the Holy Spirit, urge him on, and he can no longer be kept silent.`
- New: `Others, who think themselves filled with the Holy Spirit, call forth the spirit in him and are taken in by it, and he can no longer be kept silent.`

### 2. Timeline, period 1, `witness` (bar 9: the Do not say row for R10 and R20)

The elder calls the heresy recent, but he writes "more than thirteen years since the woman died" (npnf201 29880-29890).

- Old: `"witness": "The church elder whose account Eusebius copied, an opponent writing while the movement was new",`
- New: `"witness": "The church elder whose account Eusebius copied, an opponent writing more than thirteen years after Maximilla died",`

### 3. Timeline, period 2, the lyre line (bar 30: the line is not held as worded)

ἐφίπταμαι means "fly over", as the card's own note on the quote says. "Plays" adds an act the saying does not give.

- Old: `Montanus says a man is like a lyre and he plays over him like a plectrum;`
- New: `Montanus says a man is like a lyre and he swoops over him like a plectrum;`

### 4. Timeline, period 3, the elder's question (bar 21; `standard/accessibility.md`: "the Jews" in our own English, on the card too)

- Old: `was persecuted by the Jews or killed by lawless men`
- New: `was persecuted by the Jewish people or killed by lawless men`

### 5. Timeline, period 6, `when` (bar 9: the Do not say row for R72 and R102, "Tertullian took up their cause 'around 200'")

- Old: `"when": "Around 200, under the emperors Severus and Caracalla",`
- New: `"when": "Under the emperors Severus and Caracalla",`

### 6. Timeline: Epiphanius's line of about 375 sits in a second-century period (bar 30: `steps/card.md`, time order)

Cut this object, with its following comma, from period 4 ("Maximilla dies..."):

```
    {
     "when": "\"the twelfth year of Valentinian and Valens and the eighth of Gratian\", about 375",
     "text": "Epiphanius says that the end Maximilla foretold has not come, though so many emperors have reigned up to his own time.",
     "reference": "Epiphanius, Panarion 48.2, cic/texts/epiphanius_panarion-haer-34-64-gcs-bd2-grc_holl1922.txt lines 17222-17227",
     "note": "About 375: counted from the start of the reign of Valentinian and Valens in 364."
    },
```

Paste it, unchanged, into period 8 ("Imperial law takes their meeting houses..."), directly before the object whose text begins `Epiphanius writes that Pepuza lies deserted and razed`.

### 7. Timeline: Sozomen's line on the time of Constantine sits in the fifth-century period (bar 30: time order)

The line's own note sets it in Constantine's time. Cut this object, with its following comma, from the head of period 10 ("In Phrygia they are still many"):

```
    {
     "when": "date unknown",
     "text": "Sozomen says some thought that the term of one substance could not be admitted without blasphemy, and that it involved the error of Montanus and Sabellius.",
     "reference": "Sozomen, Church History II.18, cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml lines 29471-29473",
     "note": "What some thought, as Sozomen tells it of the time of Constantine."
    },
```

Paste it, unchanged, into period 8, directly after the object whose text begins `Constantine's law, addressed to the Cataphrygians`.

### 8. `quotationOriginals`, the Spirit's call to martyrdom (`steps/card-check.md` step 5: an original held only in a damaged scan)

On Flight's Latin is held only in Oehler's 1853 scan. That scan is damaged at these lines and around them ("io iectulis", "iebribus", "giorificetur", "Yobis"; nearby, "sermooe", "yroducit"), and no other print of it is held. So the card gives the English alone, as the census does for other quotes in this case.

- Old:

```
   "printed": "Nolite io iectulis nec in aborsibus et iebribus mollibus optare exire, sed in martyriis, uti giorificetur qui est passus pro Yobis",
   "work": "Tertullian, On Flight in Persecution 9, ed. Oehler",
   "file": "cic/texts/tertullian_quae-supersunt-t1-apologetica-lat_oehler1853.txt",
   "lines": "46475-46477",
   "uncertain": "Spelled as the scan of Oehler's print reads: io iectulis, iebribus, giorificetur and Yobis stand for in lectulis, febribus, glorificetur and vobis.",
   "englishPrinted": "seek not to die on bridal beds, nor in miscarriages, nor in soft fevers, but to die the martyr’s death, that He may be glorified who has suffered for you",
   "englishFile": "cic/texts/anf04_tertullian4-minucius-felix-commodian-origen1-2.xml",
   "englishLines": "11454-11466"
```

- New:

```
   "printed": "seek not to die on bridal beds, nor in miscarriages, nor in soft fevers, but to die the martyr’s death, that He may be glorified who has suffered for you",
   "work": "Tertullian, On Flight in Persecution 9, English in Ante-Nicene Fathers 4",
   "file": "cic/texts/anf04_tertullian4-minucius-felix-commodian-origen1-2.xml",
   "lines": "11454-11466",
   "uncertain": "The Latin is held only in a damaged scan (Oehler's print, cic/texts/tertullian_quae-supersunt-t1-apologetica-lat_oehler1853.txt lines 46475-46477), so the English stands alone. The modern wording follows the Latin read through that scan.",
   "secondReading": "minor"
```

The Holl quotes stay as they are. Holl's scan faults are letter misreadings the notes name, and Oehler's held print of Epiphanius confirms the words: lines 2559-2560, 2731-2732, 3325 and 3281-3287, and the lyre at 1691-1693.

### 9. `briefSources`: five sources the brief stands on are missing (bar 30: `steps/card.md`, "the sources the brief stands on")

`Evidence.md` cites five files for sentences in the brief that the list does not hold:

- Jerome's Chronicle (R106, 1.2.3)
- the Martyrdom of Pionius (R117, 1.11.4)
- the canons (R112, R113, 1.12.3)
- Justinian's Novel 45 (R122, 1.12.1)
- Cyril (2.4.1)

- Old:

```
   "file": "cic/texts/theophanes-confessor_chronographia-pg108-grc-lat_migne1863.txt"
  }
 ],
```

- New:

```
   "file": "cic/texts/theophanes-confessor_chronographia-pg108-grc-lat_migne1863.txt"
  },
  {
   "title": "Chronicle, his Latin version of Eusebius's",
   "author": "Jerome",
   "file": "cic/texts/jerome_eusebii-chronici-canones-lat_fotheringham1923.txt"
  },
  {
   "title": "The Martyrdom of Pionius, in Greek",
   "file": "cic/texts/acta-martyrum-selecta_gebhardt1902.txt"
  },
  {
   "title": "Canons of Laodicea and of Constantinople, in English",
   "file": "cic/texts/npnf214_seven-ecumenical-councils.xml"
  },
  {
   "title": "Novel 45, in Latin and Greek",
   "author": "Justinian",
   "file": "cic/texts/justinian_novellae-corpus-iuris-civilis-v3-lat-grc_schoell-kroll1895.txt"
  },
  {
   "title": "Catechetical Lectures, in English",
   "author": "Cyril of Jerusalem",
   "file": "cic/texts/npnf207_cyril-jerusalem-gregory-nazianzen.xml"
  }
 ],
```

## Second readings

Each brief rendering is compared with the source checker's own rendering in `Source-Check.md`. None of these quotes was reworded after the source check. Add `"secondReading"` to each entry, after its last field:

| Entry (its `modern` begins) | Verdict | Why |
|---|---|---|
| "Now the world is ruined" | same | The checker gives "is going to perish"; "disaient-ils" is carried by "wept" in the brief. |
| "Look, a human being is like a lyre" | minor | "Swoop" for "fly over", "stay awake" for "keep awake", "puts" for "drives". |
| "I am the Lord God Almighty" | same | |
| "Do not listen to me" | same | |
| "Today there is a sister among us" | minor | "Given" for "granted", "receives" for "undergoes", "Sunday services" for "Lord's-day rites"; "even" (etiam) is not rendered. |
| "in Christ Jesus there is neither" | same | Only the linking "for" is dropped. |
| "Christ came to me in the form of a woman" | same | |
| "The church can forgive sins" | same | "Sins" for the generic "a sin". |
| "Do not seek to die in bridal beds" | minor | "Bridal" reads lectulis as the marriage bed; "seek" for "wish". Set in fix 8. |
| "will lead you into all truth" | same | |

The wolf keeps "same". "In part" (ex parte) and "Psychics" (psychicorum) keep "checked at card"; both match.

## Entry fields

- `longDescription` and `briefParts`: pass.
- `shortDescription`: pass. "Montanists" is the name in the laws and in their opponents (R99, R114, R119). Their own name is the new prophecy (R33, R131).
- `modernWorks`: pass. Each note says what the work covers.
- `regions`: pass, "Asia Minor", "Mediterranean" and "Africa". Rome holds Mediterranean: Proclus, their leader there (R37 to R39), and the follower who pressed Marcella (R145). Carthage alone holds Africa: Tertullian's circle, and the Tertullianists (R111). Alexandria does not: Clement only knew their name, and Didymus does not say where his Montanists lived.
- `dates` "2nd-8th c.": pass. The last held report, Theophanes (R125), falls in the eighth century. The print's year heading, "A. C. 714", is in its own Alexandrian count, and Leo is named at PG108 72412.
- `end` 799: **for Mark.** No held source gives a year in our reckoning. Theophanes places the forced baptism and burning in Leo III's reign (717 to 741, Widely Accepted). Its year in our count, about 722, comes from converting Theophanes's world era, and the research's Dates table has no row for it. 799 is only the century's last year. Whether the map should end at 722, at 741 or at 799 is a judgment beyond the sources.

## Told elsewhere

Nothing needs placing. `checks/build_notes.py` prints the "Told elsewhere" section of `Card-Handover.md` on the notes page, and the entry has no Connections field for it. The list in `Card_Edits.md` is a copy, and it is not published. `steps/card.md` says this list goes "under Connections", but there is no field for that. That gap is in the engine, not in this card.
