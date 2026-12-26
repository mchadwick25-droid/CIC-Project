# Recheck of the syr sibling fix pass, round 2, part 1 (2026-12-20)

Reviewer: independent Opus review, round 2 (targeted recheck)

VERDICT: PASS WITH NON-BLOCKING. 0 blocking findings, 2 non-blocking findings. All 10 round 1 blocking findings are fixed. Of the 6 round 1 non-blocking findings, 4 are fixed, 1 waits on the lead by round 1's own terms (finding 14), and 1 was left unfixed (finding 13, carried below). syr.dw.failures, reviewed as new work, passes.

Repo `/home/claude/cic-project`, branch `claude/records-stretch-fix-2`, diff `70f8654a..421dbfb5`. Round 1 file: `syr_stretch_fix_review_round1_part1_2026-12-20.md`. Nothing in the repo was changed except this file. Scope: the records of round 1 part 1, plus syr.dw.failures. The "twenty years" edits in syr.dw.decides, syr.force.shapur-persecution, syr.gravity.authority-ambiguity and syr.contested.papa-primacy belong to part 2 and were not checked here.

## Round 1 findings and rulings

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| 1 (B) | syr.story.choirs-tradition, 676 canon under the 410 record | yes | Diff: synod sentence gone from `text`, closing paragraph gone from `telling`, Chabot source entry gone. grep of the record for synod, canon, vigil, burial: no hits. Chabot 32111 ("de la 57e année de l'empire des Arabes") |
| 2 (B) | syr.story.choirs-tradition, "philosopher of Edessa's royal court" | yes | `telling` now "charmed by the songs of Bardaisan." npnf201 9459-9462 is a modern note only |
| 3 (B) | syr.story.qyama-morning, madrasha moved onto the covenanters | yes | `text`, `telling` and `use_note.means` all now say "They keep watch, and sing psalms and pray. A madrasha is raised" (means: "psalms and prayer, a madrasha raised"). npnf213 25803-25804, "they are wakeful and vigilant and sing psalms and pray" |
| 4 (B) | syr.voice.craft, "keeps its vow among its own people" | yes | Now "You are a teacher within the covenant order." |
| 5 (B) | syr.voice.craft, "Ihidaya, undivided allegiance" and "formed toward" | yes, other words | Both lines now "the ihidaya, the solitary who took the vow and did not marry". npnf213 25843-25846, "my beloved solitaries, who do not take wives, and to the virgins who do not marry"; matches the revised syr.term.ihidaya. No "undivided" or "formed toward" left |
| 6 (B) | syr.voice.craft, "twenty years" (three places) | yes, close to the reviewer's words | Bar Hebraeus 2481-2485, "Turn episcopi caput sibi constituere practermiserunt, eo quod illi quos adhuc constituerant omnes occisi fuissent." (OCR as in file). The figure stands only in the editors' note, 2513-2514. grep "twenty" in the record: none left |
| 7 (B) | syr.voice.craft, "four of the twenty-three demonstrations" | yes | npnf213 28536-28552 (Dem. XXII.25). See non-blocking finding 1 on eight against nine |
| 8 (B) | syr.core.syriac, caution 7 "In the writings we keep" | yes | Now "The Persian church's synod of 410 gives that title to the bishop of Seleucia and Ctesiphon." Chabot 16169-16172, "catholicos et archevèque de tout l'Orient" |
| 9 (B) | syr.demo.someone-like-me, "sharpest voice ... deception" | yes | Now "Our poet answered all three in one argument, and he said they preached Error." Mitchell 991, "one inquiry is directed against the three of them"; 1045, "they have decided against themselves that they are preachers of Error" |
| 10 (B) | syr.term.madrasha, "chief vehicle", "dominant vehicle", "often acrostic" | yes, other words | `senses.informational` and `use_note.means` changed; grep for chief, dominant, acrostic: none left. Keeping "in which doctrine was taught as song" in place of "so that" adds no link |
| 11 (NB) | syr.demo.someone-like-me, locus for syr.dw.failures | yes | The locus "the anti-Jewish material: real, face to face, their words given only as our own writers set them down" now matches syr.dw.failures `text` and `positions[1]` |
| 12 (NB) | syr.contested.qyama-structure, held_against[0] and claim | yes | Hallock line 57, "to warn all (who are in) the covenant of God before baptism, and to those who choose for themselves virginity and holiness". New locus checked: words match |
| 13 (NB) | syr.force.qyama-commitment, `name` | no | Not in round 1's list for the lead, but the fixer treated it as one. Carried as non-blocking finding 2 |
| 14 (NB) | syr.voice.craft, identity against "Our poet" and "Our own story of Addai" | deferred | Round 1 tied it to lead item 8 (the voice's span). Not re-raised |
| 15 (NB) | syr.term.ihidaya, limit over all writings | yes | Now "In the hymn on the pearl, Ephrem speaks of Christ, not of the vowed." npnf213 21861-21916 |
| 16 (NB) | syr.core.syriac, horizon | yes | Now "the first dated Christian community life". Chronicle of Edessa line 53 |
| Ruling | syr.contested.qyama-structure, "Malki Malki 2024" | yes | Now "Malki 2024" |
| Ruling | syr.story.choirs-tradition, Jacob's "royal court" | yes | As finding 2 |
| Ruling | syr.story.choirs-tradition, 676 canon | yes | As finding 1 |
| Ruling | syr.demo.someone-like-me, "deception" | yes | As finding 9 |
| Ruling | syr.term.madrasha, "dominant/chief vehicle", "often acrostic" | yes | As finding 10 |
| Ruling | syr.voice.craft, "twenty years" | yes | As finding 6 |
| Ruling | syr.voice.craft, "four of the twenty-three" | yes | As finding 7 |
| Ruling / lead 7 | syr.dw.failures, "no other side", "one deception", "no ... dissent is attested" | yes | See the next section |

## syr.dw.failures, reviewed as new work

Every changed sentence was checked against its passage.

- `text` "Our great poet, who sang so well, could also be scornful. He answered three different rivals in one argument and said all three preached Error, though each taught something different." Mitchell 991 (the Fifth Discourse to Hypatius) names "Mani and Marcion ... with Bardaisan in the middle, one inquiry is directed against the three of them", and says Bardaisan "chose one and rejected the other", so they differ. Mitchell 1045, "they are preachers of Error". "Great" is praise, not a ranking. Fair.
- `text` "Our argument with the Jews was real and face to face. In our writings, we have their words only as our own writers set them down." npnf213 27421-27423 (Dem. XXI.1), "a man, who is called wise amongst the Jews, questioned me". True, and the old false limit ("nothing of our neighbors' answers") is gone.
- `text` "They carry a real bitterness." npnf213 27429, "he was blaspheming". Fair. The untested limit "our writings never balance" is gone.
- `positions[0]` and `positions[1]`: same passages, same claims. Fair.
- `tensions[0]` "Any voice among us that objected ... would have to come from our own writings. We do not invent one." A guard, not a limit. The old "no internal Christian dissent ... is attested" is gone.
- `use_note.means` "polemical scorn against our rival teachers": the "flattened" claim is gone. Fair.
- New loci: Mitchell lines 991 and 1045 are inside the Discourses to Hypatius (heading at 952, "THE FIFTH DISCOURSE AGAINST THE FALSE TEACHINGS"), and the source record's `work` names that volume. Dem. XXI is in the `work` of syr.source.aphrahat-select-demonstrations ("XXI Of Persecution"), and lines 27415-27470 hold XXI.1-3. The dropped Koltun-Fromm entry stood only for the removed "entirely one-sided" line.
- Read whole: no old false limit remains. grep for deception, no other side, attested, Koltun: no hits in syr.dw.failures, syr.demo.someone-like-me, syr.voice.craft or syr.core.syriac. `status` is provisional. The body is empty.

## Findings

### 1. NON-BLOCKING. syr.voice.craft, `voice_and_stance`: "At least eight" against "at least nine" in two sibling records
- Record's words: "At least eight of his demonstrations take it up."
- Other records: syr.core.syriac caution 4, "It fills at least nine of Aphrahat's Demonstrations." syr.dw.failures `text`, "At least nine of the sage's letters argue against the Jews."
- What I read: npnf213 28536-28552 (Dem. XXII.25) gives eight titles. Dem. XXI (npnf213 27415-27470) holds the dispute with the Jewish wise man, which makes nine. Round 1 offered "eight" and noted that nine counts Dem. XXI.
- Why it matters: both are true as "at least". But one voice now gives two counts across its records.
- Minimal fix: "At least nine of his demonstrations take it up."

### 2. NON-BLOCKING. syr.force.qyama-commitment, `name` (round 1 finding 13, not fixed)
- Record's words: "Early Institutional Commitment to the Covenant Order [1B-2 - initiating/internal]".
- What I read: round 1 made this a finding with a concrete fix. It is not in round 1's "For the project lead" list. The fixer's notes say "finding 13 ... is for the lead and was left".
- Why it matters: a participant label still carries a build code. "Early" also sits against the record's own "No text of ours says how much earlier it began."
- Minimal fix: "Commitment to the Covenant Order".

## What was searched

- `git diff 70f8654a 421dbfb5` for syr.contested.qyama-structure, syr.demo.someone-like-me, syr.story.choirs-tradition, syr.story.qyama-morning, syr.term.ihidaya, syr.term.madrasha, syr.core.syriac, syr.voice.craft (word diff) and syr.dw.failures. syr.force.qyama-commitment and records/worlds/syr.yaml: empty diffs. Each record's "Round 1 review fixes" notes section, and the full notes for syr.dw.failures.
- Passages read with `sed`: Bar Hebraeus 2466-2520; Mitchell 950-960, 991, 1045 and the Hypatius headings; npnf213 27415-27432; Hallock line 57; the `work` fields of syr.source.ephrem-prose-refutations and syr.source.aphrahat-select-demonstrations. Round 1's readings of npnf213 25797-25853, 21861-21916, 28536-28552 and Chabot 16155-16172, 32105-32115 were relied on where the fixer's quotes matched them word for word.
- Leftover scans: synod, canon, vigil, burial in syr.story.choirs-tradition; madrash, sing, sung, choir in syr.story.qyama-morning; chief, dominant, acrostic in syr.term.madrasha; twenty, Ihidaya, Our poet, Addai in syr.voice.craft; deception, sharpest, greatest, no other side, attested, Koltun in four records. Duplicate source ids across syr records (common, not a fault).
- Not checked: the part 2 records, the regate command, and the fast gate (not run).

## Disposition

Written by the build thread after the recheck, 2026-12-20. No blocking finding. Finding 1 was applied ("at least nine"). Finding 2, the `name` of `syr.force.qyama-commitment`, was not applied: every force record's name carries its matrix code, and changing one name is a naming decision for the project lead; it is listed in the world's Open Gaps entry. The records in this set, and `syr.dw.failures`, stand at Cleared review.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
