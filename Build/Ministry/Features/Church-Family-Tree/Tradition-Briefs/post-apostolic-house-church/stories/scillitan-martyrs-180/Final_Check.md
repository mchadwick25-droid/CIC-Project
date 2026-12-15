# Final check: the Scillitan martyrs of Carthage, 180

**FIX: 9 changes.** All are worded fixes. None needs the brief or the card rebuilt. Two matters go to Mark: the census gap story's removal route, and (as a confirmation only, not a stop) the reading of tier 1.

## What holds

- **Edits and fields (step 1).** Title, `when`, verification, teaser and sources hold against their rows and lines. The teaser's "twelve are sentenced" stands on the decree's "and the others" (Robinson 7647-7648) and the herald's twelve (7654-7658). The caveat holds except for three sentences (fixes 1-3). The period 17 changes listed in `Card_Edits.md` hold, except line 1.1's reference (fix 6). No card text uses a wording the research's Do not say list bars: no "court transcript", Scillium, Publius, Marcus Aurelius, "every year", "seven men and five women", sacrifice or incense outside the later layers, each of which is credited.
- **Nothing unlisted (step 2).** The item is new, and the home card is unedited; every change to it is listed in `Card_Edits.md` with old words, new words and evidence. Nothing in the census was edited.
- **Plan items (step 3).** Every piece in Card-Handover, Sent to the card, is on the card: the consuls (1.2, open question 4), the two endings (1.16, 1.29), "King of kings" (1.7, 1.21), Laetantius and Caelestinus and the missing Generosa (1.15, 1.28), the books (1.11, 1.24, 6.7, open question 2), the call to sacrifice (1.4), "and Africa" (Entry fields 1), and the census leads, which enter neither brief nor card. Every Told elsewhere row has its line, each pointer naming an entry by its census name (Tertullian, Augustine of Hippo, Conference of Carthage, Victor of Vita, Mozarabic Christianity). The pointers sit as timeline notes, as the home card's own pointers do.
- **Quotes (step 4).** Each `modern` is the brief's own span. The empire answer is one entry over the two spans the brief breaks around "Speratus answered", which the validator joins. Each `printed` stands at its ANF 9 lines (19778-19781, 19782-19783, 19787-19791 with the endnote between "see." and "I have", 19795-19796, 19801-19802, 19803, 19804, 19807-19820, 19815-19816, 19828-19829, 19834). Each `original` stands at its lines: Robinson 7388, 7393, 7508-7509, 7516, 7517, 7519-7528, 7525, 7652-7653, 7658, and Gebhardt 1498-1501 and 1543-1544, where Robinson's page breaks the Latin with a line number. Both files are cited by the item or the entry's briefSources.
- **Second readings (step 5).** Set from the source checker's renderings in `Source-Check.md`, The quotes, rendered from the Latin. Donata, Secunda, the books and Nartzalus: same. The empire answer and the persuasion: minor (fixes 4, 5). The four four-word spans ("Our religion is simple", "the mystery of simplicity", "I am a Christian" for Vestia and for Speratus, "Thanks be to God") stay "checked at card", which the validator reserves for quotes under six words: I checked each against its Latin and its print, and each is exact. "Our religion is simple" came into the brief after the source check and has no rendering there; "Simplex est religio nostra" (7388) is rendered exactly. No quote's original stands only in a damaged scan: the Latin lines quoted are clean, and Gebhardt prints the same words. No quote changes meaning, so there is no bar 8 finding.
- **Timeline (step 6).** I read every line from 1.1 to 6.8 at its cited lines in Robinson, Gebhardt, ANF 3, Morin, Migne PL 38 and PL 8, Gaume, Halm, Mansi, Mommsen, the Breviarium Gothicum, the Missale Mixtum and Férotin. Four fail (fixes 6-9). The period `when` values, headlines and witnesses hold. Period 2's "at Carthage" stands on Tertullian's "first here", written at Carthage to the proconsul of Africa (S4). Period 3's basilica at Carthage stands on Victor (Halm 508-512).
- **Census rules (step 7).** The four modern works each have one line on what they cover. Quotation marks are only around sources' words. No audit file, review or ruling is named. American spelling holds in the card's own text; "Honour" and "Cæsar" are printed wording. The fields the validator reads (quotationOriginals keys and wording, `secondReading`, verification, modernWorks keys) pass by reading. `node tools/validate-census.mjs` was not run here, because this check runs read-only. The release runs it.
- **The tier (step 7).** Tier 1 holds. The framework's four tiers sort a story by how it stands in its sources. Tier 1 is documented historical narrative from a text: the template's Tier 1 register tells it "as historical narrative with the ... source named", with "the author's perspective and limitations ... acknowledged". Tier 3 tells "the tradition's own account of what a formed life looks like", "not as historical fact about specific events". The oldest Latin Acts and the Greek record one dated hearing: questions, answers, a decree read from the tablet, the herald's list. There is no wonder, no portrait and no speech the record does not hold, and every row the brief tells is rated Documented. Setting tier 3 with Contested would tell the hearing as not historical fact, against the research's own ratings. The wonders, prison, sacrifice and "minister of Christ" of the later layers are tier 3 material, and the card already marks those lines Contested and keeps them apart. "Named author" is not met to the letter, since the record is anonymous. But it is a named text, and the census sets the anonymous record of Justin's trial at tier 1 on the same ground. The brief names the text and says plainly that no one knows who wrote it. No FIX. Mark may confirm this reading of "named author", since the writer asked. It is not a stop.
- **Entry fields (step 8).** Item 1, `region` to "Antioch, Asia Minor, Rome and Africa", holds: the hearing is at Carthage before the proconsul of Africa (R1, Robinson 7375-7377). The place label "Antioch · Asia Minor and beyond" still reads from it (`checkPlaceLabel` matches "Antioch", then "Asia Minor", in order), and no start or end year moves (180 lies inside 70 to 200). Item 3 holds. Item 2 goes to Mark (below).

## Fixes

| # | Bar | File | Old text | New text |
|---|---|---|---|---|
| 1 | 30, 1: the brief credits the Greek once, for Ischle (P12), and credits the Latin twice ("in the Latin account", P2; "In the Latin", P10). Other differences in the Greek, such as "our books, and besides them" (Gebhardt 1600-1602), are not credited in the brief. A reader would believe every Greek difference is marked | `scillitan-martyrs-180.card.json`, `caveat` | The telling follows the printed Latin text and credits the Greek where it differs. | The telling follows the printed Latin text and names the Greek once, for where they came from. |
| 2 | 30, 1: copy C, "Presente Claudiano consule" (Robinson 7412), also gives both names, as one consul. Line 1.2 says so. Two consuls are named only by B and the Greek | same file, `caveat` | The Greek and one Latin copy give both names, | The Greek and one Latin copy name two consuls, |
| 3 | 30, 1: the card's own period 2 gives Tertullian, a generation later, on what came of the governor (`anf03_tertullian.xml` 8777-8778). The Greek version, the road and the Spanish office are undated, so "two and three hundred years later" is not held for every later witness | same file, `caveat` | What came afterward is known only from writers two and three hundred years later. | What came of them afterward is known only from later writers: Augustine about two hundred years on, Victor of Vita about three hundred, and others whose dates are not known. |
| 4 | Step 5: the source checker renders "I do not recognize the empire of this age ... whom no human being has seen ... I have committed no theft; but if I buy anything, I pay the toll". The brief has know, world, no one, stolen nothing, and no "but". The sense is the same and the wording differs | same file, `quotationOriginals[2].secondReading` (the empire answer) | "secondReading": "same", | "secondReading": "minor", |
| 5 | Step 5: the source checker renders "It is an evil persuasion to commit murder, to bear false witness". The brief has "The evil persuasion is" and adds "or". A listener takes it the same way | same file, `quotationOriginals[3].secondReading` (the persuasion) | "secondReading": "same", | "secondReading": "minor", |
| 6 | 30: line 1.1's last sentence, "That is why they honor their emperor", is "propter quod imperatorem nostrum obseruamus" at Robinson 7384, outside the cited 7375-7382 | `Card_Edits.md`, line 1.1 | lines 7375-7382. note: That consular year | lines 7375-7384. note: That consular year |
| 6 | (same) | `Card_Edits.md`, Changes to existing words | Not changed: the period's headline, its date `when`, and line 1.1's reference and `confidence`. | Not changed: the period's headline, its date `when`, and line 1.1's `confidence`. Line 1.1's reference becomes lines 7375-7384, so that it holds the line's last sentence. |
| 7 | 30, 1: B changes only "animaduerti" to "animas percuti" (Robinson 7667). "Gladio" stands in every copy, so B keeps the sword | `Card_Edits.md`, line 1.17 | Copy B has their souls struck where the others have the sword. | Copy B has their souls struck by the sword, where the others have them put to death by the sword. |
| 8 | 30: the Monte Cassino heading is at Morin 6092-6093. Lines 6090-6091 only introduce it ("et is ita inscriptus:") | `Card_Edits.md`, line 3.4 | cic/texts/augustine_sermones-post-maurinos-reperti-lat_morin1930.txt lines 833-835, 6090-6091. | cic/texts/augustine_sermones-post-maurinos-reperti-lat_morin1930.txt lines 833-835, 6090-6093. |
| 9 | 30, 1: the verb behind "proclaim" is unreadable in the only held copy ("AiiH>lincciit", Breviarium Gothicum 111289). No held print gives the hymn's text: Férotin (64708-64709) gives only its first words | `Card_Edits.md`, line 6.3 | His tomb flourishes with great wonders, the hymn says, as those who live there proclaim. | His tomb flourishes with great wonders, the hymn says. |

## The damaged-scan lines 6.3 and 6.4

Keep both, with fix 9 on 6.3. Neither line quotes, so step 5's rule on printed wording does not reach them. Each gives our English of the hymn and says in its note that the scan is badly damaged. The words each line stands on can be read at their lines:

- **6.3:** "Speraii Sancii m^rtyris / PaUoam virliktis inclyiam" (Speratus, holy martyr, the glorious palm); "Carthago servai M4riyrem" (Carthage keeps the martyr); "Amplectiique Occiduos ... P6pulut" (the people of the West embrace him); "Florci ejusdem iumulus / Eximiis virtulibus" (his tomb flourishes with great wonders). Only the last clause rests on an unreadable verb, and fix 9 drops it.
- **6.4:** "c6giiur ad viciimam" (forced to the sacrifice), "Thura libaiida id6lis" (incense to be offered to idols), "Qiristi miuister rgo »iim" (I am a minister of Christ), "^r.Tsiil jm|»i4ts / Goiniii6tu8 ir^ insaiiir" (the impious governor, stirred to mad anger), "gladio / C7lla" (the necks, with the sword).

These lines matter. They are where the card shows that the incense, the cry and the anger belong to the Spanish hymn and not to the Acts. Those wordings are on the Do not say list (R61, R62). Dropping the lines would leave the card unable to say so.

## For Mark

1. **The census gap story `scillitan-martyrs` (Entry fields, item 2).** Under N17 the new story replaces it at release. The writer is right that removing it fails CI. `tools/validate-census.mjs` line 994, run with `--base` against `main`'s census in CI (`.github/workflows/ci.yml` line 358), errors on any base story id that is gone: "story ... was published and is gone". Unlike links (`retiredLinks`, lines 834-841, 860, 862) and movements (`retiredMovements`, lines 842-849, 861), stories have no retirement list. `meta.identifiers` promises permanence only for movement and link ids, while the validator treats story ids as permanent (lines 958-960). So the route is a named change order before the release, in one pull request:
   - Add `retiredStories` to the census: each entry gives `id`, `date`, `reason` and the replacement (`replacedBy`: the movement `post-apostolic-house-church` and the story's title).
   - Extend `meta.identifiers` to say the same for story ids.
   - In the validator, build the set of retired story ids. Require id, date and reason. Fail if a retired id still stands in `stories` or is listed twice, and fail if `replacedBy` names a movement that does not exist. Line 994 then skips retired ids. Add a check against the base that no `retiredStories` entry is dropped, as line 862 does for links. Add the retired ids to `checkStoryText`'s id set (line 937), as retired movements are.
   - Add a test beside the "published and is gone" test (`tools/tests/validate_census_story_text.test.mjs` 90-97): a retired story passes, and an unretired one still fails.
   - The release then removes the story, adds its `retiredStories` entry and runs `python -m engine.m6.cli atlas-sync`, so the map page's copy of `stories` matches (validator lines 996-1004).

   No page or redirect carries the story's id: it appears only in the census and the map page's copy. This changes the census's permanence promise, so it is Mark's change order and not a mechanical fix. Until then the story stays. If it is kept, the corrections in `Card_Edits.md` item 2 stand on their evidence: R1, R13, R14, R16, R18, R32, R37 and R42 hold each one.
2. **Tier 1:** to confirm only (above).
3. **Waiting list:** `Tradition-Briefs/Waiting-List.md` has no line for this story (`Card_Edits.md`, Needs Mark 5). Whether to add a closed line for the record is Mark's choice. It does not block the card.

## Notes, not blocking

- `sources[0].note` says Robinson's text "takes a few readings from the later two". It also restores "regem regum" from Baronius's manuscript and the Greek (7493-7496), and it makes its own reading of the answer on time to think (R54). Lines 1.7 and 1.10 say both, so the card as a whole does not mislead.
- Source 3's "preached at Carthage": the sermon's heading gives only the Basilica Novarum (Morin 42612-42613). Victor places that basilica at Carthage (Halm 818, I.25), which the card's Victor lines (508-512) do not include.
- Line 1.15's note on Generosa stands on Robinson 7671-7672, outside its reference. Line 1.4's "fear and worship the emperor" drops the research's bracket in "[him]" (R21). The syntax carries it, and the line is marked Contested.
- When the release sets the readings, the reading column of `Card_Edits.md`'s quote table (the empire and persuasion rows) still says "same".

## Applied

Each FIX was applied word for word, by an Opus hand, at release step 1. The card JSON parses.

| # | File | Status |
|---|---|---|
| 1 | `scillitan-martyrs-180.card.json`, `caveat` (the Greek named once) | Applied |
| 2 | `scillitan-martyrs-180.card.json`, `caveat` (two consuls) | Applied |
| 3 | `scillitan-martyrs-180.card.json`, `caveat` (later writers) | Applied |
| 4 | `scillitan-martyrs-180.card.json`, `quotationOriginals[2].secondReading` to "minor" | Applied |
| 5 | `scillitan-martyrs-180.card.json`, `quotationOriginals[3].secondReading` to "minor" | Applied |
| 6 | `Card_Edits.md`, line 1.1 reference to 7375-7384 | Applied |
| 6 | `Card_Edits.md`, Changes to existing words, the "Not changed" sentence | Applied |
| 7 | `Card_Edits.md`, line 1.17 (copy B and the sword) | Applied |
| 8 | `Card_Edits.md`, line 3.4 reference to 6090-6093 | Applied |
| 9 | `Card_Edits.md`, line 6.3 (the unreadable verb dropped) | Applied |

Second readings in the card, as Second readings (step 5) gives them: the empire answer and the persuasion "minor"; Donata, Secunda, the books and Nartzalus "same"; the four four-word spans "checked at card". The other seven already stood so.

Not applied, because no FIX words it: the Notes item on the reading column of `Card_Edits.md`'s quote table (the empire and persuasion rows still say "same"). It goes to Mark.
