# Church Family Tree, era 4: narrated texts brought inside the reading limits (2026-12-16)

**Ruling carried out.** System Hub Decision Log, "2026-12-16 - Fix pass: the twelve open calls", item 7, option A (Mark: "approve all the recommendations"): the 660 narrated texts over the reading limit are rewritten one era at a time, starting with era 4; each era is recorded once with the approved settings; Mark listens to the first era before the rest go ahead. The entry reached `main` in pull request 2007, after this branch was cut.

**Branch.** `claude/cft-era4-readability`, from `origin/main` at `4d9d0101f`. No pull request is open. Census release 63.

## What changed

40 census texts of era 4 (622 to 1054): 15 tradition briefs (`longDescription`) and 25 documented stories (`documentedStories[].text`). All 40 now pass the hard limits (grade 10 and reading ease 60, names left out). Their 40 keys are out of `tools/narrated_readability_baseline.txt`, which now lists 620.

No other field of any entry changed: titles, teasers, caveats, sources and verification lines stand as they were.

## What this pass is, and what it is not

It is a rewrite for reading level only, by one hand (Fable 5.2), sentence by sentence from the live text. Long sentences were divided or relinked, dashes became clauses or sentences, and a few heavy words became plain ones. No fact was added from outside the live text and its own teaser. Every quotation stands word for word. Each new text was scored with `engine/m1/profile_readability.py` and counted with `Engine/checks/check_brief.py`.

It is not a run of the brief engine. None of these was done:

- research from the Library, a research file, a plan or an evidence record;
- any check by a fresh hand: the research check, source check, claims check, six seats, recheck, listen, AI-skeptic reading or outside review (Brief-Kit Part 3, reviews 1 to 3);
- a card pass.

So no text here has had an independent review, and none is certified by this pass. The 40 texts were never engine briefs: the briefs are "Pre-Survey Candidate" entries marked "AI-checked", and each story's `verification` reads "from reference summaries; primary text not yet read". They still carry things the kit bars and this pass did not judge: modern historians' readings told in the text, closing lines that sum up, "The window closes" lines, and words such as tonsure, office, see and miaphysite with no plain sense beside them. Removing those is a change of substance, which the brief asked this pass not to make.

## Two repairs to broken sentences

- **The Emperor Turned Away at the Door on Christmas Day.** The live text read "His mistress Zoe Karbonopsina bore one in 905". It now reads "bore him a son in 905". The same text calls the child "the future Constantine VII" and "the boy whose birth had caused it all".
- **The Hermit Who Heard the Demons Complain.** The live text read "The pilgrim did, and Odilo, Jotsald says, decreed", with nothing for "did" to point to. It now reads "The pilgrim told the abbot. Odilo, Jotsald says, then decreed". The story's own teaser has the pilgrim tell the abbot of Cluny.

## Scores

Grade / reading ease / words a sentence, names left out. Characters are the new text's length.

| Text | Before | After | Characters |
|---|---|---|---|
| anglo-saxon-christianity: Leoba Asks to Be Remembered | 13.5 / 60.6 / 35 | 7.5 / 77.0 / 20 | 1344 |
| anglo-saxon-christianity: The Sparrow Through the Hall | 12.1 / 62.7 / 30 | 8.2 / 73.3 / 21 | 1338 |
| bagratid-armenian-christianity: The King Who Would Not Eat Without the Poor | 13.4 / 53.3 / 31 | 8.0 / 67.8 / 17 | 1420 |
| byzantine-imperial-church-macedonian: A Hundred and Six Questions from Bulgaria | 10.1 / 66.5 / 25 | 7.4 / 73.7 / 18 | 1363 |
| byzantine-imperial-church-macedonian: The Emperor Turned Away at the Door on Christmas Day | 12.0 / 55.7 / 26 | 8.2 / 66.6 / 17 | 1383 |
| cluniac-reform-monasticism: The Count Who Fought with the Flat of His Sword | 16.5 / 48.2 / 40 | 8.6 / 69.0 / 20 | 1305 |
| cluniac-reform-monasticism: The Hermit Who Heard the Demons Complain | 15.5 / 52.2 / 38 | 7.8 / 73.3 / 19 | 1273 |
| coptic-christianity-under-early-islam: The Lament Over the Lost Language | 12.7 / 53.8 / 28 | 8.1 / 67.3 / 17 | 1453 |
| cyrillo-methodian-slavic-christianity: Methodius in the Bavarian Prison | 12.0 / 61.5 / 30 | 7.7 / 73.7 / 19 | 1449 |
| cyrillo-methodian-slavic-christianity: The Argument in Venice About Three Languages | 13.1 / 60.9 / 34 | 7.7 / 75.4 / 20 | 1338 |
| georgian-revival-tao-klarjeti: Grigol and the Prince’s Mistress | 14.5 / 52.7 / 35 | 7.8 / 70.8 / 18 | 1397 |
| georgian-revival-tao-klarjeti: The Monk Who Went Back to War to Build a Monastery | 11.0 / 63.3 / 27 | 7.4 / 73.6 / 18 | 1411 |
| iconophile-byzantine-monasticism: Stephen the Younger Dragged Through the Mese | 12.2 / 50.3 / 24 | 8.3 / 62.8 / 15 | 1403 |
| iconophile-byzantine-monasticism: Theodore Writes from the Prison at Bonita | 13.9 / 50.0 / 31 | 8.8 / 63.3 / 18 | 1407 |
| kievan-rus-christianity: Boris Sends His Retinue Away | 11.1 / 64.8 / 28 | 7.1 / 75.6 / 18 | 1411 |
| kievan-rus-christianity: Vladimir’s Carts | 10.0 / 66.8 / 24 | 7.9 / 72.2 / 19 | 1355 |
| late-anglo-saxon-christianity: Dunstan Drags the King Back to His Coronation Feast | 14.7 / 50.5 / 34 | 8.7 / 66.4 / 19 | 1383 |
| late-anglo-saxon-christianity: Ælfheah Will Not Be Ransomed | 17.9 / 48.9 / 46 | 7.4 / 76.6 / 19 | 1273 |
| melkite-arabic-christianity: Why the Christians of Edessa Stopped Bowing to the Icon | 16.0 / 43.8 / 35 | 9.1 / 62.7 / 18 | 1483 |
| mozarabic-christianity: Flora and Maria in the Prison at Córdoba | 14.2 / 48.3 / 31 | 7.9 / 65.0 / 15 | 1462 |
| mozarabic-christianity: The Bishop Who Jailed the Priest, and the Girl in the Priest’s House | 13.9 / 49.5 / 30 | 7.5 / 66.9 / 14 | 1426 |
| paulicians: The Empress’s Commissioners in Armeniakon | 16.1 / 39.7 / 34 | 8.0 / 63.8 / 15 | 1475 |
| scandinavian-conversion-christianity: Raud the Strong and the Snake | 13.7 / 58.9 / 35 | 7.4 / 75.5 / 19 | 1313 |
| scandinavian-conversion-christianity: The Assembly at Birka Casts Lots | 11.3 / 58.6 / 25 | 9.0 / 64.8 / 19 | 1455 |
| st-thomas-christians-of-india: Who Signed the Kollam Plates | 14.7 / 45.5 / 31 | 7.8 / 66.5 / 16 | 1579 |
| anglo-saxon-christianity | 12.5 / 52.6 / 26 | 8.6 / 62.8 / 16 | 999 |
| byzantine-imperial-church-heraclian-iconoclast | 14.4 / 45.0 / 30 | 8.4 / 61.7 / 15 | 1083 |
| byzantine-imperial-church-macedonian | 15.3 / 34.4 / 27 | 8.1 / 65.0 / 16 | 896 |
| carolingian-reform-christianity | 14.2 / 44.9 / 29 | 8.7 / 64.2 / 18 | 1041 |
| cluniac-reform-monasticism | 20.3 / 30.3 / 45 | 8.1 / 63.0 / 15 | 1094 |
| coptic-christianity-under-early-islam | 12.1 / 51.4 / 24 | 9.4 / 61.5 / 19 | 1388 |
| cyrillo-methodian-slavic-christianity | 14.6 / 52.5 / 35 | 7.9 / 71.0 / 18 | 1053 |
| kievan-rus-christianity | 11.5 / 57.0 / 25 | 8.6 / 65.2 / 18 | 1055 |
| makurian-nubian-christianity | 14.0 / 49.1 / 30 | 7.8 / 67.5 / 16 | 946 |
| melkite-arabic-christianity | 19.6 / 29.7 / 42 | 8.5 / 62.6 / 16 | 1069 |
| mozarabic-christianity | 12.3 / 45.9 / 22 | 8.3 / 65.7 / 17 | 998 |
| post-aksumite-ethiopian-christianity | 12.1 / 54.3 / 26 | 8.3 / 65.9 / 17 | 1094 |
| st-thomas-christians-of-india | 18.2 / 36.1 / 40 | 8.5 / 64.2 / 17 | 1002 |
| syriac-orthodox-under-islam | 13.6 / 43.7 / 26 | 7.8 / 62.2 / 13 | 943 |
| the-church-of-the-east-on-the-silk-road | 16.0 / 39.4 / 33 | 8.3 / 63.9 / 16 | 1033 |
18 of the 40 score under grade 8 with names left out (7.0 to 7.9). The engine calls that an alarm for a reader to judge, not a fault (`Engine/standard/accessibility.md`, The floor). No text averages under 12 words a sentence. Nothing was kept over a hard limit.

## Five map stories dated in era 4: drafted, not changed

The map places a story in an era by its year. Five listed stories fall in 622 to 1054: Cædmon's Hymn (670), Hugeburc Signs Her Name in Code (780), Kassia the Hymnographer (843), Hrotsvitha Writes Plays in a Saxon Convent (965) and The Peace of God at Charroux (989). They are still in the baseline and their live text is untouched.

Reason: a map story's player plays `audio/stories/<id>.mp3` with no check that the recording matches the text (`cft-website/index.html`, `briefPlayerHTML` for a story). A tradition brief and a documented story hide their player when the text changes; a map story would go on playing the old words under new text. `cft-website/audio/stories/` has no manifest, and `Brief-Kit/Recording_Settings.md` names no tool or settings for a map story. The five drafts, which pass the limits, are in `Held_Map_Story_Drafts.md` beside this file.

| Text | Before | Draft | Characters |
|---|---|---|---|
| caedmons-hymn | 11.7 / 61.9 / 28 | 8.3 / 70.5 / 20 | 1089 |
| hugeburc-of-heidenheim | 18.7 / 38.2 / 43 | 8.4 / 66.5 / 18 | 1067 |
| kassia-the-hymnographer | 12.4 / 50.2 / 25 | 8.5 / 63.5 / 17 | 1064 |
| hrotsvitha-of-gandersheim | 13.1 / 52.2 / 29 | 8.2 / 66.7 / 17 | 1227 |
| peace-of-god | 16.0 / 39.9 / 34 | 7.9 / 63.4 / 14 | 1230 |
## Recordings

Nothing was recorded. No ElevenLabs key is in the session's environment, the texts have had no independent review (Brief-Kit Part 3: "A story is recorded only once its brief and card have finished every step"), and the 25 documented stories wait for new scripts (below).

The 40 recordings no longer match their texts. The tree pages and the map hide a player whose recording does not match, so these 40 players are hidden from the moment this branch is live; the mp3 files and manifest lines stay until replaced, as with the three person references (Open-Gaps, "The three person references: re-recording", 2026-11-24). Both dry runs list them.

**The 15 tradition briefs (Daniel).** Settings as `Brief-Kit/Recording_Settings.md`, "A council or a tradition". The dry run plans 15 requests and 16,215 characters sent as text, one attempt each; a brief may take up to 3 attempts, each counted against the cap. One brief first, for Mark's ear:

```
node Build/tools/generate_tree_narration.mjs --only anglo-saxon-christianity --voice-id onwK4e9ZLuTAKqWW03F9 --model eleven_multilingual_v2 --output-format mp3_44100_64 --voice-settings '{"stability":0.95,"similarity_boost":0.68,"style":0,"use_speaker_boost":true}' --approved-run "<the run, with Mark's words>" --char-cap 3192
```

(1,064 characters sent, times 3 attempts.) Then one brief a command for the other 14, the same settings, each with its own cap of three times its sent count from the dry run:

```
node Build/tools/generate_tree_narration.mjs --dry-run --only anglo-saxon-christianity,byzantine-imperial-church-heraclian-iconoclast,byzantine-imperial-church-macedonian,carolingian-reform-christianity,cluniac-reform-monasticism,coptic-christianity-under-early-islam,cyrillo-methodian-slavic-christianity,kievan-rus-christianity,makurian-nubian-christianity,melkite-arabic-christianity,mozarabic-christianity,post-aksumite-ethiopian-christianity,st-thomas-christians-of-india,syriac-orthodox-under-islam,the-church-of-the-east-on-the-silk-road
```

After each run: the printed settings checked against the settings page, the read-back (`check_narration_words.mjs --id <slug> --transcript <file>`), `python Build/tools/align_tree_narration.py --only <slug>`, and `node Build/tools/generate_tree_pages.mjs`.

**The 25 documented stories: not recorded now.** Mark ruled on 2026-12-16 that documented stories have two voices: their existing recordings stay in the older voice and are not recorded again as they stand, and a documented story is recorded in Alice's settings once its new script is done through the brief kit (Decision-Log, "Documented stories keep two voices", 2026-12-16). These 25 (34,899 characters, so at least two runs) keep their players hidden until their new scripts are written; then each is recorded once, in Alice (Open-Gaps, "Era 4's 25 documented stories wait for new scripts", 2026-12-16). The plan, free:

```
node Build/tools/generate_docstory_narration.mjs --dry-run --only anglo-saxon-christianity-1,anglo-saxon-christianity-0,bagratid-armenian-christianity-0,byzantine-imperial-church-macedonian-0,byzantine-imperial-church-macedonian-1,cluniac-reform-monasticism-0,cluniac-reform-monasticism-1,coptic-christianity-under-early-islam-1,cyrillo-methodian-slavic-christianity-1,cyrillo-methodian-slavic-christianity-0,georgian-revival-tao-klarjeti-0,georgian-revival-tao-klarjeti-1,iconophile-byzantine-monasticism-0,iconophile-byzantine-monasticism-1,kievan-rus-christianity-0,kievan-rus-christianity-1,late-anglo-saxon-christianity-1,late-anglo-saxon-christianity-0,melkite-arabic-christianity-1,mozarabic-christianity-0,mozarabic-christianity-1,paulicians-0,scandinavian-conversion-christianity-1,scandinavian-conversion-christianity-0,st-thomas-christians-of-india-0
```

## Checks run on the branch

- `node tools/validate-census.mjs --base <main's census> --atlas cft-website/index.html --tree cft-website/tree cic-website/data/world-census.json`: 0 errors, 4 warnings (the four `shortName` lengths already on `main`). Release 63 satisfies the release rule.
- `python -m engine.m1.profile_readability --census`: 1,195 texts graded, 620 listed, 0 new failing, 0 stale.
- `python -m engine.m6.cli atlas-check`: no differences.
- `node Build/tools/check_narration_words.mjs --all`: 1,248 scripts, every one says the approved words.
- `bash Build/tools/check_all.sh --quick`: 38 of 38 pass on the committed branch.
