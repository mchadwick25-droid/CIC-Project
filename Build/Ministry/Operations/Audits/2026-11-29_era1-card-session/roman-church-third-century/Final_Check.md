# Final Check (roman-church-third-century)

Review 3 of 3. Story: The Roman church in the third century. Kind: tradition (era 1). Brief settled; card brought into the new layout this session.

## Blind renderings

Written before reading the brief, the card or the key.

### roman-church-third-century-01
Source: `cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml` 13855-13857 (ANF English of Hippolytus, Refutation 9; Callistus is quoted, with "(Callistus)" the translator's insertion). Scan clean.

Rendering: "I will not confess belief in two Gods, Father and Son, but in one."

### roman-church-third-century-02
Source: `cic/texts/cyprian_epistulae-lat_hartel1871-csel3-tei.txt` 1129-1133 (Latin, Hartel CSEL 3). Scan clean; 34 words counted.

Rendering: "We have not abandoned those who are cut off from us. We have urged them, and we urge them still, to do penance, if somehow they may be able to receive pardon from the one who is able to grant it. For if we abandoned them, they might become worse."

### roman-church-third-century-03
Source: `cic/texts/cyprian_epistulae-lat_hartel1871-csel3-tei.txt` 6825-6828 (Latin, Hartel CSEL 3). Scan clean; 24 words counted.

Rendering: "A great crowd of the brothers gathered. All of them had one voice, giving thanks to God. They showed the joy in their hearts with tears, and embraced them as if they had been set free from the punishment of prison that very day."

## The quotes

Each id's wording stands word for word in the brief and equals its card entry's `modern`. Each `printed` and `englishPrinted` was read at its file and lines and is verbatim (TEI line-break tags aside). No quotation is under six words, so none is "checked at card".

| id | brief = card `modern` | printed verbatim | verdict | reason |
|---|---|---|---|---|
| roman-church-third-century-01 | yes | yes (H 13855-13857) | SAME | The printed English is the brief's wording; my rendering differs only in "confess" for "profess". |
| roman-church-third-century-02 | yes | yes (CyL 1129-1133; English H 28856-28860) | SAME | Every clause is there: cut off yet not abandoned, urged then and now to do penance, pardon from the One who can grant it, worse if abandoned. "Would grow worse" for the purpose clause "ne ... peiores efficiantur" means the same to a listener. |
| roman-church-third-century-03 | yes | yes (CyL 6825-6828; English H 33011-33015) | MINOR | "Set free from prison" drops "poena" (the punishment of prison); "came running together" for "concursus factus" is the word's own sense. A listener would take neither differently. |

Counts: SAME 2, MINOR 1, MEANING 0.

`secondReading` for release: quotationOriginals[0] "same"; quotationOriginals[1] "same"; quotationOriginals[2] "minor". No `original` to correct (none is given; each `printed` is the original or the held English print).

The `work` lines were checked: Hartel Letter 8 is ANF Epistle II ("Oxford ed.: Ep. viii", H 28783-28786) and Hartel Letter 49 is ANF Epistle XLV ("Oxford ed.: Ep. xlix", H 32944-32947); the lines fall in Letter 8 section 2 (CyL 1099, 1137) and Letter 49 section 2 (CyL 6785). MacMahon as translator: H 980.

## What changed

The brief is settled and unchanged in this session; per the run's scope it is not re-judged, and Revision.md was not opened. There are no changed brief sentences to mark HELD or NOT HELD, and no craft lines to mark.

Heard once as the listener against the card (bar 27): the card's short texts (`shortDescription`, `legacy`, `uncertain`, the entry's new `why`, `relationsSummary` and `teaser`) tell nothing the brief no longer tells, except as listed under The card below. The one listener finding is the card's open question on who led the split of 251 (finding C4), after which a reader would believe an elder other than Novatian set him up.

## The card

Checked against `Card_Edits.md`, `Card.existing.json` and `Entry.existing.json`, with every cited range read at its lines.

1. Edits and fields against their evidence. `shortDescription`, `briefSources` and the twelve `uncertain` items stand on their cited lines, except item 9 (C4). The `legacy` edits: the Refutation sentence holds (H 974 heading; Book IX against Callistus); the Novatian sentence does not (C1). No modern work is stated as content, except the identification in C3.
2. Nothing else moved: the `legacy` sentences not listed are word for word against `Card.existing.json`.
3. `briefReferences`: none on this card.
4. Census rules: keys allowed (layout keys plus `legacy`; quotation keys within `QUOTATION_ORIGINAL_KEYS`); one `quotationOriginals` entry per quoted span (three spans, three entries); each quote's file is in `briefSources`; no quotation marks in card prose; no audit, review or ruling named; American spelling. Timeline files outside `briefSources` (Athanasius, Basil) follow the practice of every other tradition entry with a timeline.
5. Not found and clearly wrong: "That is the answer the Western church kept" is held for Mark and not judged here. "To discredit Callistus" is no longer on the card (the note in Card_Edits "Not found" is stale). Basil's "Dionysius of Rome" is a modern identification told as content (C3). "In the 260s" is a date the old sources do not give (C2).
6. Entry fields: the new `why`, `relationsSummary` and `teaser` stand on the brief (paragraphs 2, 3 and 7; E 38265-38270, 38272-38299). The shown `dates` fail the date rule (C5).
7. Timeline: all 77 lines, 8 headlines and the witnesses were read against their ranges (H 13276-13963, 23728-23733, 28850-28916, 31007-31023, 31631-31714, 33005-33015, 33559-33580, 41160-41204; CyL 1126-1172, 6729-6870, 7673-7719; E 14008-14072, 25090-25106, 32088-32275, 35443-35534, 36476-36526, 36993-37417, 38235-38622, 39321-39404, 41991-42402; LibCat 66790-66830, 67056-67090; Ath 28469-28573, 29870-29888; Bas 28590-28636; Tert 7174-7190). Each holds. Line 52's note ("Cornelius and Eusebius name a Roman elder") holds, since that elder is Novatian himself.

### Card changes (FIX)

**C1 (bar 1; bar 27).** `legacy`. Cornelius tells how Novatian himself forced three bishops to make him bishop (E 38490-38533); no old line says a party set him up. The brief's own wording holds.
- Old: "The quarrel split the city in 251, when a stricter party set up Novatian as a second bishop."
- New: "The quarrel split the city in 251, when Novatian, with a stricter party at his side, was made a second bishop."

**C2 (bar 4; bar 27).** `legacy`. No held old source dates Dionysius's letter (the card's own `uncertain` says so), and his term begins about 259 (LibCat 67081-67083), so "in the 260s" is told more closely than the sources allow.
- Old: "In the 260s, after believers from Alexandria accused their own bishop before him, Dionysius of Rome wrote"
- New: "Later, after believers from Alexandria accused their own bishop before him, Dionysius of Rome wrote"

**C3 (bar 3; bar 1; bar 27).** `legacy`. Basil names only "the illustrious and blessed bishop Dionysius, conspicuous in your see" (Bas 28629-28634); the letter is printed without an address, and "of Rome" rests on the editors (Bas 28593-28595). The sentence credits Basil with the editors' identification.
- Old: "and Basil says Dionysius of Rome sent men to ransom captive believers of the church of Caesarea in Cappadocia."
- New: "and Basil says a bishop named Dionysius, of the see he was writing to, sent men to ransom captive believers of his church of Caesarea in Cappadocia."

**C4 (bar 1; bar 22 as heard; bar 27).** `uncertain`, item 9. Eusebius's "Novatus, a presbyter of the church at Rome" who held the fallen had no hope and led the Cathari is Novatian himself (E 38263-38270, the chapter heading naming Novatian); Cornelius says Novatian forced three bishops to ordain him (E 38490-38533). Neither says an elder set Novatian up.
- Old: "Who led the split of 251. Cornelius and Eusebius say an elder of Rome set up Novatian as a second bishop, and Eusebius's text calls this elder Novatus."
- New: "Who led the split of 251. Cornelius tells how Novatian himself forced three bishops to make him bishop, and Eusebius makes him, an elder of Rome, the party's leader, though his text names that elder Novatus."
(The item's last two sentences stay as they are.)

**C5 (bar 4; bar 27).** Entry `dates`, listed in Card_Edits under Entry fields as a flag and "Not applied". The list of Rome's bishops ends Dionysius's term in the consulship of Claudius and Paternus, about 269 (LibCat 67081-67083); 268 is a modern editor's year. Release applies this on the entry; `start` and `end` only place the entry on the map and stay.
- Old: "c. 200-268"
- New: "c. 200 to the late 260s"

### Notes (optional, not blocking)

- Entry `why` opens "In the early 200s" where the brief and the card's `shortDescription` say "the first half of the 200s"; the fifteen hundred widows and the chosen bishop belong to 236-251. Optional: "In the early 200s the Christians of Rome" to "In the first half of the 200s the Christians of Rome".
- `Card_Edits.md` says the brief no longer carries the fifteen hundred widows; the brief's second paragraph does carry them, so the card and brief agree.
- The `voices` conflicts Card_Edits lists (Caius as presbyter, Zephyrinus "out of his depth", Callistus "convict") are live text this session did not change; by Kit Part 3 they go to `Open-Gaps.md` and Mark, not to this card.

## Verdict

FIX. Apply C1 to C4 to `roman-church-third-century.card.json` word for word, set the three `secondReading` values above at release, and apply C5 to the entry `dates` at release. Each is settled by its exact change; nothing goes to Mark from this check beyond the sentence already held for him.
