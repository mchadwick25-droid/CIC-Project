# Desert full-read fix pass: recheck, round 2, part 13

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-desert`, HEAD `2cec904c`. Round 1 saw `e9c840b9`. Base `d958f510`.

Records in this part: `desert.figure.antony`, `desert.figure.evagrius`, `desert.figure.pachomius`, `desert.figure.sarah`, `desert.voice.craft`, `desert.core.desert`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 1 non-blocking)

All four round 1 blocking findings in `desert.core.desert` are fixed, and each new sentence matches its passage. The five round 1 non-blocking findings with a concrete fix were applied, or applied in other words that hold to the passage. Finding 8 was left for the lead by rule. One new sentence in `desert.core.desert` `cautions` 1) still claims a little too much (finding 1 below).

## Round 1 items and what became of them

| Round 1 id | Record | Fixed? | Checked against |
|---|---|---|---|
| F1 (blocking) eight faults, `cautions` 1) | desert.core.desert | yes (see new finding 1 on the last sentence) | Cassian Conf. V.18, npnf211 lines 30915-30916; V.2 lines 30125-30133; Praktikos 6, evagrius_praktikos_dysinger.txt lines 187-196 |
| F2 (blocking) Melitian voice, `thin_topics[2]` | desert.core.desert | yes | Bell lines 4686-4713 |
| F3 (blocking) wilderness reading, `thin_topics[3]` | desert.core.desert | yes | Conf. XVIII.6, npnf211 lines 42572-42575; Conf. V.18 lines 30918-30924 |
| F4 (blocking) women before ch. xxxv, `thin_topics[1]` | desert.core.desert | yes | Budge vol. 1 lines 833-853, 835; Clarke lines 205-217, 473 |
| F5 (non-blocking) Vita's second aim, `guard` | desert.voice.craft | yes (other words, closer to the passage) | Vita 94, npnf204 lines 33583-33596 |
| F6 (non-blocking) who gathered the sayings, `guard` | desert.voice.craft | yes | Budge vol. 2 headings lines 180, 428, 958 |
| F7 (non-blocking) Pachomian count and women's houses, `bridge_line` | desert.figure.pachomius | yes (other words) | Clarke line 405 ("amounting to 7000 men"; "the women's convents"), line 409; Ethiopic Rules line 182 ("they amount to five thousand men"), lines 184, 206 |
| F8 (non-blocking) `dates.died`, `dates.floruit` | pachomius, evagrius | not applied; left for the lead by rule (not a finding) | n/a |
| F9 (non-blocking) "no need of them", `bridge_line` | desert.figure.antony | yes | Vita 73, npnf204 lines 33004-33005 |
| Ruling: `thin_topics[2]` CONTRADICTED | desert.core.desert | yes (same as F2) | Bell lines 4686-4713 |
| Ruling: `thin_topics[3]` CONTRADICTED | desert.core.desert | yes (same as F3) | as F3 |
| Ruling: Evagrius `divergence_note` out of date | desert.figure.evagrius | left for the lead by rule (not a finding) | n/a |
| Part 1 (other reviewer): Praktikos entry with no `license` | desert.figure.evagrius | yes, `license: cc-by-4.0` | source record `desert.source.evagrius-praktikos`, `kind: vendored`, rights_status line 28 |
| Part 2 (other reviewer): Melitian voice | desert.core.desert | yes (same as F2) | Bell |
| Part 4, part 5 (other reviewers): Pachomius `dates` | desert.figure.pachomius | left for the lead by rule (not a finding) | n/a |
| Part 12 (other reviewer): Mark at Alexandria | desert.core.desert | no change needed; `cautions` 7) holds the question open both ways | Institutes II.5 |
| Dates to restore | none listed for this part | n/a; this round removed no year or span from these records | `git diff e9c840b9 2cec904c` |

## Findings

### 1. NON-BLOCKING. desert.core.desert, `cautions` 1), last new sentence

Words: "One learned participant set our teaching on the inner life in careful order in his writing. The eight chief faults were not his alone. Abbot Serapion says that everyone agrees there are eight. What is his own is how he words and orders them. Do not take the rest of his scheme as the wider movement's own way of speaking."

Passages: Praktikos prologue 8, `cic/texts/evagrius_praktikos_dysinger.txt`, lines 158-161: "And these are the words the fathers always say to them: [when conferring it] : 'Faith, o [my] child is steadied by the fear of God ... from these is born apatheia [dispassion], which brings into being love.'" Prologue 9, line 164: "not [merely] what I have heard or seen, but what I have also been taught by [the elders] to say to others."

Why: The first four sentences are sound. Cassian's Serapion does say "Everybody is perfectly agreed that there are eight principal faults" (npnf211 lines 30915-30916), and Praktikos 6 gives the eight in his own order (sadness before anger, where Serapion's list in Conference V.2 runs differently). But "the rest of his scheme" sweeps in teaching that the writer himself gives as the fathers' words, such as the ladder from faith to love. The world brief says that ladder is not his own scheme. So the caution can lead the voice to deny the elders a teaching he says is theirs. Nothing here is false about the eight, so this is not blocking. The fixer's own note cites prologue 9, which shows the gap.

Minimal fix: "Do not take the rest of his scheme as the wider movement's own way of speaking. Where he gives a teaching as the elders' own words, such as the steps from faith to love, say that he does."

## Checks on each changed record

### desert.core.desert

- `cautions` 1): sentences 3 to 6 SUPPORTED (Conf. V.18; Praktikos 6). Sentence 7: see finding 1. "Abbot Serapion says" is told as Cassian gives it; the locus names Conference V.18.
- `thin_topics[1]`: "the martyr Potamiaena" SUPPORTED (Budge line 835, "she was crowned with a good martyrdom"; Clarke line 207, "she died when the pitch reached her neck"). "Alexandra in her tomb" SUPPORTED (Budge line 849, "shut herself up in a tomb until the end of her life"; Clarke line 215). Both stand before ch. xxxv (Budge line 1115) and ch. XLI (Clarke line 473).
- `thin_topics[2]`: "In one, Callistus tells his brothers how brothers of his party were beaten and driven out." SUPPORTED. Bell lines 4686-4687 ("To my beloved brother Apa Paiéou and Patabeit, priests, Callistus greeting"); lines 4704-4706 ("four brethren ... they beat them and made them all bloody ... and cast them forth outside Nicopolis"); line 4712 ("the monks of the Meletian party"). The fixer named Callistus without calling him a monk, since only Bell's note (line 4128) does; this is careful and true. The limit "We cannot say whether their life formed a distinct pattern of its own" is unchanged.
- `thin_topics[3]`: both sentences SUPPORTED (Conf. XVIII.6 lines 42572-42575, "imitating, to wit, John the Baptist ... and Elijah and Elisha"; Conf. V.18 lines 30918-30924). It now agrees with `thinness`.
- `thinness`: "sayings we keep" became "sayings we tell". This meets the ruling of 2026-12-16.
- Sources: license lines added to `pachomian-corpus` and the first `apophthegmata-patrum` entry (both `kind: vendored`, public domain by date). `kellia-excavations` and `nepheros-archive` carry no license line, as the brief requires. New loci checked: Palladius III, V, VI (Clarke lines 205-217, 473); Syriac iij, v, vj (Budge lines 833-853); Conf. V.18 (npnf211 lines 30913-30924). All lines exist and say what the loci say. No entry added or removed.
- Whole read: the world brief's shapes hold. The martyrdom link is kept to Antony alone (`formation_logic`). "In Gaul" stands (`thin_topics[0]`). No Pachomian house count, no "most" sayings, no Kellia or Nepheros sentence. `cautions` 6) does not name Theophilus's order of acts. `cautions` 7) holds Alexandria open both ways.

### desert.voice.craft

- `guard` new sentence "Later hands gathered them by theme under headings for teaching, such as fasting, humility and patience." SUPPORTED by the headings (Budge vol. 2 lines 180, 428, 958). It now agrees with core `cautions` 2). No editor dating is voiced.
- `guard` new sentence "He also asked that it be read, if need be, among those outside the faith, so that they might learn that Christ is God." SUPPORTED. Vita 94, npnf204 lines 33590-33592: "And if need be, read this among the heathen, that even in this way they may learn that our Lord Jesus Christ is not only God and the Son of God". The new SS94 locus (lines 33583-33597) is right.

### desert.figure.pachomius

- `bridge_line`: "Later tellers counted thousands of men keeping his rule, seven thousand in one telling and five thousand in another." SUPPORTED (Clarke line 405; Ethiopic Rules Part I, line 182; Part I runs from line 166 to line 186). No one number is voiced as settled. "They also tell of houses of women across the river, with the same way of life." FAIR: Clarke line 405 has "the women's convents" (plural) and line 409 "the women are on the far side of the river"; Ethiopic line 184 "live on the other side of the river"; line 206 a dwelling "on the opposite side of the river". No ranking, scheme or new link.
- Sources: `license: public-domain` on `pachomian-corpus` (vendored kind). `rousseau-pachomius` and `veilleux-koinonia` carry none. New loci (Ethiopic line 182; Clarke line 405) checked. The locus still names "brother John"; loci are not spoken, so this is not a finding.

### desert.figure.evagrius

- Only change: `license: cc-by-4.0` on the Praktikos entry. Correct per its source record. No spoken field changed.

### desert.figure.antony (unchanged at the pass; whole change checked against `d958f510`)

- `git diff d958f510 2cec904c` shows three changes only: `bridge_line` "no need of them" became "no need of letters" (SUPPORTED, Vita 73 lines 33004-33005); `license: public-domain` on the `apophthegmata-patrum` entry (vendored kind); the body cut, saved verbatim in the notes. `antony-letters` and `brakke-athanasius` carry no license line, as the brief requires. Whole record read: consistent.

### desert.figure.sarah

- No change at the pass or this round (`git diff d958f510 2cec904c` is empty). Nothing to check.

## Not findings (for the build thread)

- The notes files for `desert.figure.antony`, `desert.figure.pachomius` and `desert.core.desert` say the fixer added `license: in-copyright-consultation` to the unvendored entries (antony-letters, brakke, rousseau, veilleux, kellia, nepheros). The records at `2cec904c` carry no such line, which is what the brief requires. The records are right; the notes are out of date.
- `desert.core.desert` has two `sources` entries for `desert.source.apophthegmata-patrum` with different loci (one since the pass, `e9c840b9`). Ten other desert records show the same pattern of one source cited twice with different loci. Neither entry is malformed, and the brief's license rules are met. Whether two loci for one source should be merged into one entry is a format question for the build thread.
- `desert.core.desert` `thinness` says a Melitian voice is known "from a few letters and contracts"; `thin_topics[2]` says "from a few letters". The two do not clash.

## What was searched

- `git diff e9c840b9 2cec904c` and `git diff d958f510 2cec904c` for all six records; each record read whole at HEAD; each notes file's "Round 1 review fixes" section; a grep of all round 1 review parts for each record id (parts 1, 2, 4, 5, 7, 12 name records of mine).
- Vendored passages opened: `npnf211_sulpitius-severus-vincent-lerins-cassian.xml` lines 30125-30133, 30913-30924, 42560-42585; `evagrius_praktikos_dysinger.txt` lines 155-197; `bell_jews-christians-egypt-meletian-papyri_1924.txt` lines 4120-4132, 4680-4765; `palladius_paradise-v1-syriac_budge1907.txt` lines 833-855; `palladius_lausiac-history_clarke1918.txt` lines 205-218, 405, 409, 473; `pachomius_rules-ethiopic_schodde1885.txt` lines 150-218 (part headings at lines 166, 186, 208; "five thousand" at line 182; "seven thousand" at line 156); `npnf204_athanasius-select-works-letters.xml` lines 31168-31188, 33000-33006, 33580-33600.
- Source records read for kind and rights: `desert.source.pachomian-corpus`, `desert.source.evagrius-praktikos`, `desert.source.apophthegmata-patrum`.
- Word scans over the changed spoken fields for "modern", "survive", "came down", "our record", "evidence", "we keep", "what we hold": none in any sentence this round changed. A scan of every desert record for a repeated `source_id` within one record.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 19 files it returned 18 pass (10 with non-blocking findings) and 1 revise, with 1 blocking finding: `desert.quote.composed-by-bishop-palladius-for-the-prefect-lausus` (part 14), where a rewritten lens note dated the sayings to the fourth century though the Syriac sayings carry Arsenius past it. The build thread applied that correction and every non-blocking finding that gave a concrete fix, in parts 1, 3, 4, 7, 10, 11, 12, 13, 14, 15 and 16 (commit 214f4d66); each changed record's notes file has a section "Round 2 review fixes (applied by the lead)". Notes that were not findings (out-of-date notes files, uneven license lines, `divergence_note` and `name` fields that now disagree with a corrected field) were either set right in the notes files or are carried in this world's Open Gaps entry for this read. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
