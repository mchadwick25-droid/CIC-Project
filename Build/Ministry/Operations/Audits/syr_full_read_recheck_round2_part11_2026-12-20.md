# syr full-read fix pass: independent recheck, round 2, part 11 (contested-claim and demonstration records)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-syr`, HEAD `e6f81dc3`. Round 1 state `db7a083a`. Base `aeb86dcd`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 1 non-blocking)

## Round 1 items

| # | Item | Record | Fixed? | Checked against |
|---|---|---|---|---|
| F1 | Blocking: Gwynn's points chosen to favor an early Peshitta | syr.contested.rabbula-peshitta, `held_against[0]`, Gwynn locus | yes | npnf213 lines 13650-13651, 13653-13654, 13665-13671 |
| F2 | Blocking: "only prying" false limit, records disagree | syr.dw.doubt (`text`, `positions[2]`, `use_note.means`, locus) and syr.demo.room-for-doubt | yes | npnf213 lines 24960-24972 (Dem. I); Pearl Hymn I.3 lines 21833-21838, Hymn IV.1-3 lines 21990-22014 |
| F3 | Non-blocking: "our brethren" voices a comparandum; "unfaithful" | syr.demo.marriage-ending, `exchange[1].text` | yes (other words) | anf08 lines 68982-68984; syr.source.bardaisan-book-of-laws |
| F4 | Non-blocking: teacher's own answer to "why" left out | syr.demo.suffering, `exchange[1].text`, locus | yes | npnf213 lines 27988-27990 (Dem. XXI.23) |
| F5 | Non-blocking: add Aphrahat's "Gospel of our Saviour" | syr.contested.diatessaron-name, `held_against[0]`, `use_note.means`, two new loci | yes | npnf213 lines 24764-24766; Parisot lines 2260-2265 |
| F6 | Non-blocking: "ecclesial standing" claims more than Eusebius gives | syr.contested.bardaisan-nicene-floor, `concedes` | yes | npnf201 lines 26633-26638, 26652-26656 |
| R6 | Ruling: "unfaithful" narrower than "commit impurity" | syr.demo.marriage-ending | yes ("fell into impurity") | anf08 line 68983 |
| R8 | Ruling: syr.dw.doubt "only prying" frame faulty | syr.dw.doubt | yes (same as F2) | npnf213 lines 24960-24972 |
| Dates | None listed in round 1 | all | n/a | `git diff aeb86dcd e6f81dc3` on the eight records: no year or span removed |

Rulings 1, 2, 3, 4, 5 and 7 found no faulty sentence or went to the project lead. They are not rechecked here.

## Notes on each fix

- **F1, rabbula-peshitta.** The new `held_against[0]` says Aphrahat "follows the Peshitto rather than the Greek in the Old Testament, though not seldom he departs from both". Gwynn, line 13650-13651: "He follows the Peshitto rather than the Greek, but not seldom departs from both". It names the canon as "his list of New Testament books", which matches Gwynn's following sentences on which epistles he knows (lines 13653-13664). It says "Gwynn says it cannot be claimed that he always or even usually follows the Peshitto text", which is Gwynn's own measure (lines 13669-13670: "It cannot be claimed for the Peshitto that he always or even usually follows its text"). The fixer's choice to keep Gwynn's wording over the round 1 "does not usually follow" is right; it is more exact. The closing "shift already under way" now rests on Hogg, as round 1 asked. The locus was updated to match. `claim`, `concedes` and `means` do not repeat the old fault.
- **F2, syr.dw.doubt and syr.demo.room-for-doubt.** syr.dw.doubt `text` now reads "Our sage did warn against doubt. He tells how Simon began to sink when he doubted. We also distrusted the prying scrutinizer". `positions[2]`: "prying dissection of God was warned against, and so was doubt". `means`: "our teachers warned against doubt and against prying into God". Dem. I, lines 24968-24972: "Doubt ye not, lest ye sink down in the midst of the world, even as Simon when he doubted began to sink". The "only" limit is gone from every field. The demo now reads "He did warn against doubt. He tells how Simon began to sink when he doubted. Our poet warned against prying into God, as if a pearl could be broken to take a piece of it." The two records now tell the same teaching: Aphrahat warned against doubt, Ephrem against prying. The demo's new Ephrem line stands on Pearl I.3 ("search not out the Lord of the sea ... Who would linger and be searching on into the depths of the Godhead?", lines 21833-21838) and IV.3 ("if a man would break thee to take a part from thee, thou art like the faith which with the heretics perishes ... is it any better than this to have the faith scrutinised?", lines 22011-22014). In Ephrem the broken pearl figures the faith, and the pearl is a type of the Son (line 22004, "O type of the Son"). Joining the two as "prying into God, as if a pearl could be broken" is fair liberty. The new `tensions` line in syr.dw.doubt dropped "modern". Its new Dem. I locus is well formed.
- **F3, marriage-ending.** "says the Christians there did not kill a wife who fell into impurity" (anf08 line 68982-68983: "nor do those who are in Edessa kill their wives or their sisters when they commit impurity"). "Our brethren" is gone. The fixer kept "told by the pupils of Bardaisan" in place of round 1's "written down by"; that wording was passed in round 1 and is true. The comparandum policy question stays with the lead.
- **F4, demo.suffering.** New sentence: "Our teacher also said these things came on us because of our sins, and so that what is written would come true." Dem. XXI.23, lines 27988-27990: "And also in our days these things happened to us also on account of our sins; but also that what is written might be fulfilled". True. See finding 1 for a separate mismatch in the sentence before it.
- **F5, diatessaron-name.** "Aphrahat, quoting its opening words, calls it only the Gospel of our Savior, as Parisot reads him". npnf213 lines 24764-24766: "as is written in the beginning of the Gospel of our Saviour:—In the beginning was the Word". Parisot lines 2262-2265: "Sicut scriptum est in capite Evangelii Vivificatoris nostri : In principio erat Verbum » ; his revera Diatessaron orditur". The limit was changed to "the one text ... that gives the harmony a name of its own" in both `held_against[0]` and `means`, which keeps it true now that Aphrahat's phrase stands beside it. The two new `sources` entries each have exactly `source_id`, `locus`, `license`, and both source records exist. "Savior" is American spelling of a paraphrase, not a quoted span; not a finding.
- **F6, bardaisan-nicene-floor.** "Eusebius's praise of him and the faults in his teaching can both be true." Eusebius IV.30, lines 26633-26638 (praise) and 26652-26656 ("Nevertheless he did not entirely wash off the filth of the old heresy"). True, and claims no more than the text.

## Findings

### 1. NON-BLOCKING. syr.demo.suffering, `exchange[1].text`: mismatch with syr.dw.suffering at HEAD (outside the round 1 findings; named in my task)

Record words (unchanged this round): "What we held instead was that God's answer was not a promise of exemption. It was presence, and resurrection after."

syr.dw.suffering at HEAD, this record's own `answer-ground`, was changed this round to: "He was with it, and it received a great reward. Our sage taught that the dead will rise." `positions[2]`: "a great reward, not exemption, is what the persecuted received; our sage also taught that the dead will rise". Its fixer's note says "Dem XXI gives reward, not resurrection, as the vindication of the persecuted; Dem VIII does not tie resurrection to persecution."

Sources read:
- Dem. XXI.8, npnf213 lines 27634-27637: "I will instruct thee about the persecuted, that they have received a great reward, while the persecutors have come to scorn and contempt." Dem. XXI, lines 27414-27994, was searched for resurrect, rise, raise, reward: the vindication it gives the persecuted is "a great reward". It does not promise them resurrection.
- Dem. VIII.25, lines 26840-26841: "have no doubt as to the Resurrection of the dead". Not tied to persecution.
- Dem. XXII.14-15, lines 28311-28341: "Death leads away to himself the persecutors, and the persecuted have rest till they go to him." Then: "And the dead shall arise with a mighty shout ... The risen of the righteous shall go unto life".

Why: "resurrection after" is not false. Aphrahat does teach that the dead, the persecuted among them, will rise (Dem. XXII.14-15). But the demo states it as "God's answer" to the persecution, which is the link its answer-ground now declines to make. The demo's own Aphrahat loci (XXI.1-2 and XXI.22-23) do not carry resurrection, and Dem. XXII is not cited. So the demo and syr.dw.suffering now give the vindication two ways: "a great reward" in one, "resurrection after" in the other. Not blocking, since a vendored passage stands under the demo's words and nothing contradicts them.

Minimal fix: replace "It was presence, and resurrection after." with "It was presence, and a great reward. Our teacher also taught that the dead will rise, and the righteous will go to life." Extend the syr.source.aphrahat-select-demonstrations locus with: "XXI.8 (I will instruct thee about the persecuted, that they have received a great reward; lines 27634-27637); XXII.15 (the dead shall arise; the risen of the righteous shall go unto life; lines 28333-28341)".

## Whole-record read after the fixes

Read whole at HEAD: syr.contested.rabbula-peshitta, syr.contested.diatessaron-name, syr.contested.bardaisan-nicene-floor (concedes and sources), syr.demo.marriage-ending, syr.demo.room-for-doubt, syr.demo.suffering, syr.dw.doubt, syr.dw.suffering. Each reads as one account. No new ranking, universal, staged scheme or added cause beyond finding 1. No "modern", modern scholar's name or late year in any emic spoken field or contested `claim`. Gwynn, Hogg and Parisot are named only in etic contested records. No duplicate or malformed `sources` entries in the changed records.

syr.contested.qyama-structure, syr.demo.jesus and syr.demo.unsettled were not touched this round (`git diff --name-only db7a083a e6f81dc3 -- records/syr`), so nothing in them was rechecked.

## What was searched

- `git diff db7a083a e6f81dc3` for the eight changed records, syr.demo.unsettled, syr.dw.doubt and syr.dw.suffering; `git diff --name-only` for the round.
- Notes files, "Round 1 review fixes" sections, for all eleven records above.
- npnf213: Gwynn lines 13645-13676; Dem. I lines 24762-24767 and 24960-24972; Pearl Hymn I.3 lines 21826-21840 and Hymn IV lines 21986-22016; Dem. VIII.25 lines 26830-26845; Dem. XXI lines 27414-27994 (searched for resurrect, rise, raise, reward, life, kingdom; read 27625-27645 and 27940-27994); Dem. XXII lines 27994-28400 (searched for persecut, martyr, resurrect, rise; read 28300-28340).
- Parisot preface lines 2255-2266. anf08 lines 68978-68986. npnf201 lines 26630-26657.
- Source records present: syr.source.aphrahat-demonstrations-parisot, syr.source.ephrem-hymns-on-faith-pearl, syr.source.aphrahat-select-demonstrations.


## Disposition

Written by the build thread after the recheck, 2026-12-20. Every finding in this file, blocking or not, was applied as the reviewer's minimal fix (commit 65028ceb); each record's notes file has a section "Round 2 recheck fixes". Parts 1 and 12 held one blocking finding each, so the round 2 fixes across all parts went to one round 3 recheck, the last the three-round cap allows: `syr_full_read_recheck_round3_2026-12-20.md`.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
