# Review: era 4 narrated texts, reading-level rewrite (2026-12-16)

Reviewer: Opus 5.5, independent of the writer. Commit reviewed: `aa318cd19` on `claude/cft-era4-readability`. Mark's ruling: an Opus review of the changed sentences; the merge waits until the texts are recorded again.

Judged against `Build/Ministry/Features/Church-Family-Tree/Brief-Kit/Kit.md`, Part 3, "The bar". This review judges the changed sentences only, old against new. It does not judge what the README lists as never checked (modern readings told in the text, summing-up closes, "The window closes" lines, unexplained words). Those stand as they did on `main`.

## Verdict

**FAIL, on one blocking finding.** It passes once the one change below is made. The other 39 texts are clean.

Method:

- Old and new compared from the merge base (`4d9d0101f`), field by field. Exactly 40 fields changed: 15 `longDescription` and 25 `documentedStories[].text`, plus the release number. Nothing else in the census moved.
- Every changed text was read side by side, sentence by sentence.
- Quotations were extracted by script (‘…’, “…”, "…") and compared with the old text, in order. All 40 match character for character. Every number in each text survives.
- Content words dropped from each text were listed by script, and each one was checked against its new wording.
- The two repairs were checked against the stories' own teasers:
  - "bore him a son in 905": the teaser says Leo married "to legitimize his heir".
  - "The pilgrim told the abbot": the teaser has the pilgrim tell the abbot of Cluny.

  Both hold.

## Per text

Tradition briefs:

| Text | Result |
|---|---|
| anglo-saxon-christianity | clean |
| byzantine-imperial-church-heraclian-iconoclast | clean |
| byzantine-imperial-church-macedonian | clean |
| carolingian-reform-christianity | clean |
| cluniac-reform-monasticism | clean |
| coptic-christianity-under-early-islam | clean |
| cyrillo-methodian-slavic-christianity | clean |
| kievan-rus-christianity | clean |
| makurian-nubian-christianity | clean |
| melkite-arabic-christianity | clean |
| mozarabic-christianity | clean |
| post-aksumite-ethiopian-christianity | clean |
| st-thomas-christians-of-india | clean |
| syriac-orthodox-under-islam | clean |
| the-church-of-the-east-on-the-silk-road | clean |

Documented stories:

| Text | Result |
|---|---|
| anglo-saxon-christianity: The Sparrow Through the Hall | clean |
| anglo-saxon-christianity: Leoba Asks to Be Remembered | clean |
| bagratid-armenian-christianity: The King Who Would Not Eat Without the Poor | clean |
| byzantine-imperial-church-macedonian: A Hundred and Six Questions from Bulgaria | clean |
| byzantine-imperial-church-macedonian: The Emperor Turned Away at the Door on Christmas Day | clean |
| cluniac-reform-monasticism: The Count Who Fought with the Flat of His Sword | clean |
| cluniac-reform-monasticism: The Hermit Who Heard the Demons Complain | clean |
| coptic-christianity-under-early-islam: The Lament Over the Lost Language | clean |
| cyrillo-methodian-slavic-christianity: The Argument in Venice About Three Languages | clean |
| cyrillo-methodian-slavic-christianity: Methodius in the Bavarian Prison | clean |
| georgian-revival-tao-klarjeti: Grigol and the Prince’s Mistress | clean |
| georgian-revival-tao-klarjeti: The Monk Who Went Back to War to Build a Monastery | clean |
| iconophile-byzantine-monasticism: Stephen the Younger Dragged Through the Mese | clean |
| iconophile-byzantine-monasticism: Theodore Writes from the Prison at Bonita | clean |
| kievan-rus-christianity: Boris Sends His Retinue Away | clean |
| kievan-rus-christianity: Vladimir’s Carts | clean |
| late-anglo-saxon-christianity: Ælfheah Will Not Be Ransomed | clean |
| late-anglo-saxon-christianity: Dunstan Drags the King Back to His Coronation Feast | clean |
| melkite-arabic-christianity: Why the Christians of Edessa Stopped Bowing to the Icon | clean (see note 1) |
| mozarabic-christianity: Flora and Maria in the Prison at Córdoba | clean (see note 2) |
| mozarabic-christianity: The Bishop Who Jailed the Priest, and the Girl in the Priest’s House | clean |
| paulicians: The Empress’s Commissioners in Armeniakon | clean |
| scandinavian-conversion-christianity: The Assembly at Birka Casts Lots | clean |
| scandinavian-conversion-christianity: Raud the Strong and the Snake | clean |
| st-thomas-christians-of-india: Who Signed the Kollam Plates | **finding 1** |

### Finding 1: st-thomas-christians-of-india, "Who Signed the Kollam Plates" (bar 2, Softened)

**Old:** "...conveyed land, tenant families, and a bundle of rights... The rights are specific: exemption from certain taxes, the right to collect duties in the market, jurisdiction over the tenants, the services of carpenters, and the protection of the Christians..."

**New:** "The church was freed from certain taxes, could collect duties in the market, and had jurisdiction over the tenants and the services of carpenters."

In the old text, the services of carpenters are a right of their own. Heard once, the new sentence makes them a second thing the church had jurisdiction over. That is a different grant.

Smallest change:

- **Old:** "and had jurisdiction over the tenants and the services of carpenters."
- **New:** "and had jurisdiction over the tenants. It also had the services of carpenters."

## Limits

`engine/m1/profile_readability.py` (the checker that keeps `tools/narrated_readability_baseline.txt`) scores all 40 new texts inside grade 10 and reading ease 60, names left out:

- Grade: 7.1 to 9.4.
- Reading ease: 61.5 to 77.0.

The scores match the README table. `--census`: 1,195 texts graded, 620 listed, 0 new failing, 0 stale.

The 40 keys taken out of the baseline are exactly the 40 changed texts. Two texts carry the checker's under-grade-8 note: Boris Sends His Retinue Away, and A Hundred and Six Questions from Bulgaria. Read for flatness, neither is flat.

## Generated pages

11 tree pages lose about 380 lines, not 12:

- anglo-saxon-christianity
- carolingian-reform-christianity
- cluniac-reform-monasticism
- cyrillo-methodian-slavic-christianity
- kievan-rus-christianity
- makurian-nubian-christianity
- melkite-arabic-christianity
- mozarabic-christianity
- post-aksumite-ethiopian-christianity
- st-thomas-christians-of-india
- the-church-of-the-east-on-the-silk-road

Three other changed briefs had no player on `main` already: byzantine-imperial-church-heraclian-iconoclast, coptic-christianity-under-early-islam and syriac-orthodox-under-islam. The fourth, byzantine-imperial-church-macedonian, had only story players.

What each of the 11 pages lost:

- **The brief's player block** (`<div class="bp">`): the audio element, its label "The brief · <name>", and its hidden "Keep listening" panel. That panel shows only when the audio ends. Its people and "Where it led" links stay elsewhere on the page. Only its in-page `#story-n` jump links go.
- **The "Read along" wrapper.** The brief's text now stands open in `<div class="reading">`.
- **The player's `<style>` block, `narration-player.js` and the inline player script.** About 370 of the 380 lines are these.
- **One `<div class="narration">` audio element per changed documented story.**

Outside the player, the visible text of every changed page was compared before and after. The only differences are the two labels above and the rewritten texts. Every heading, timeline, source list, Voices in the Record list and story stays.

The other one-line changes are on 13 linked pages, such as hild-of-whitby and alopen. In those pages' hidden "Keep listening" panels, the link to a changed brief loses "audio brief m:ss" and its play icon becomes the read icon.

The generator (`Build/tools/generate_tree_pages.mjs`) shows a player only when the manifest's `text_sha256` matches the current text (`recordingMatchesText`). Running it again on the branch changes nothing. So the removal is the intended hiding of stale players, and nothing else is lost.

## Checks

On the branch (`review-era4` at `aa318cd19`):

- `bash Build/tools/check_all.sh --quick`: 38 passed, 0 failed.
- `node tools/validate-census.mjs --base <merge-base census> --atlas cft-website/index.html --tree cft-website/tree cic-website/data/world-census.json`: 0 errors, 4 warnings (the four `shortName` lengths already on `main`).
- **The same against today's `origin/main`: 1 error.** "the census changed but meta.release.number is still 62". Pull request 2012 (Ignatius, 24 August) has since merged to `main` as census release 62. Git merges the two cleanly. Before merge, the branch must be brought up to date with `main` and take release 63, with the README's "Census release 62" changed to match. This is a merge condition, not a finding on the texts.
- `python -m engine.m1.profile_readability --census`: 0 new failing, 0 stale.
- `python -m engine.m6.cli atlas-check`: no differences.
- `node Build/tools/check_narration_words.mjs --all`: 1,248 scripts, every one says the approved words.
- `node Build/tools/generate_tree_pages.mjs`: no change to the committed pages.
- `python tools/check_live_commentary.py --surface cic-website` and `--surface cft-website`, `--base origin/main --enforce`: both exit 0.
- `node tools/check_tree_domains.mjs`: not run to a result. It checks the live domains after a deploy and cannot reach them from here.

## Notes (optional)

1. **melkite-arabic-christianity, Edessa story.** "it was embarrassment, not a decree, that was taking the icon away" moves who acts. The old line had the Christians giving up the icon themselves ("the icon in question was being abandoned... by embarrassment"). The sentences before it make the meaning clear, so this is not blocking. "that was making them abandon the icon" would keep the old sense.
2. **mozarabic-christianity, Flora and Maria.** The old text kept Flora's scars, the threat and the women's answer inside "he also wrote afterwards what he had seen — ...". The new text tells them as three plain sentences after "Afterwards he also wrote down what he had seen." The attribution still covers them on one hearing. "He wrote that Flora showed him the scars..." would hold it more tightly.
