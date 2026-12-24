# hal full-read fix pass: independent review, round 2 (targeted recheck), part 17

Reviewer: independent Opus review, round 2 (targeted recheck)

Fix round judged: `git diff 79918c49 78df7a85`. Base of the pass: `3a71d46a`. Line numbers are in
`cic/texts/npnf206_jerome-principal-works.xml` unless a file is named.

VERDICT: REVISE (2 blocking findings, 0 non-blocking findings; 0 dates missing)

Both findings are false limits. Each needs one short sentence changed. Everything round 1 asked for was applied.

## Round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| Part 17 finding 1 (blocking), `cautions` 7) | hal.core.hieronymian | Yes, in other words | Secretaries and copyists 47123-47125; Rufinus II.8, npnf203 49302-49310 |
| Part 17 finding 1, `thin_topics[3].note` | hal.core.hieronymian | Yes, in other words | Same passages; agrees with `hal.term.scriptorium` |
| Part 17 finding 1, optional loci | hal.core.hieronymian | Yes | Both ranges hold the cited words; both divisions registered (vii.iii, vi.xi) |
| Part 17 finding 2 (non-blocking), `modern_lens_note` | hal.quote.they-have-left-untold-the-name | Applied as worded, but the wording is itself untrue: finding 1 below | 28468-28497; npnf105 10586-10590 |
| Part 3 ruling 10, `thinness` | hal.core.hieronymian | Yes | Apology III.24, npnf203 "I sent the presbyters, Vincentius, Paulinianus, Eusebius, Rufinus" |
| Part 3 ruling 10, `thin_topics[1].note` | hal.core.hieronymian | Yes for the names; the rest of the changed sentence is finding 2 below | Same; 41070-41073, 42352-42353 |
| Part 12, same fault elsewhere ("their report") | hal.core.hieronymian | Yes: "what they said" | "These ladies tell me" 28490 |
| Part 7, Alaric in the locus | hal.quote.the-city-which-had-taken-the-whole-world | Left for the lead by rule | Unspoken |
| Dates to restore | all | None listed. None was removed since `3a71d46a` | Diff against the base |

## Findings

### 1. BLOCKING. hal.quote.they-have-left-untold-the-name, `modern_lens_note`, last sentence

Record words, new in this round: "The deaths in that attack are told only in someone else's rebuke to a third party."

A vendored ancient text tells of a death in that attack outside Innocent's rebuke. Augustine, On the
Proceedings of Pelagius, ch. 66 (`cic/texts/npnf105_augustine-anti-pelagian-writings.xml`, lines
10586-10590): "They are said to have most cruelly beaten and maltreated the servants and handmaidens
of the Lord who lived under the care of the holy presbyter Jerome, slain his deacon, and burnt his
monastic houses".

Why: "only" is a false limit that a vendored text contradicts. The sentence is round 1's own wording,
so the fault began with the reviewer, who had searched only Jerome's letters. The notes for
`hal.story.attack-416` already list this passage. The work has no hal source record, so it may soften
the limit but may not ground a new claim.

Minimal fix: "Innocent tells of the deaths in that attack while he rebukes a third party." This rests
on Ep. 137 alone ("murders", 28471; "their relations murdered and dead", 28481-28482). Name no deacon
and add no `sources` entry.

### 2. BLOCKING. hal.core.hieronymian, `thin_topics[1].note`, second half

Record words: "Besides Jerome, we name few of the Bethlehem men, and we tell little of any one of them; no text of ours tells of their catechumenate or ordinary-lay formation."

This round changed the first half of the sentence. The second half was kept, and it is an absolute
limit that Jerome's own vendored work contradicts. Against John of Jerusalem:

- sec. 42, lines 42352-42353: "presented forty candidates of different ages and sexes to your presbyter for baptism". The speakers are "we, who as a complete household at Bethlehem communicate in the Church" (42347-42348).
- sec. 13, lines 41070-41073: "Our custom is, for the space of forty days, to deliver public lectures to those who are to be baptized on the doctrine of the Holy and Adorable Trinity."

Why: these lines do tell of people brought to baptism at Bethlehem, and of the teaching before baptism.
"No text of ours tells" is therefore false. The change also made "their" point only to the men, so the
sentence no longer speaks of the lay believers its keywords name. The kept words are older than this
round, but they stand in a sentence the round changed. The work (division vi.viii) has no hal source
record, so soften only.

Minimal fix: "Besides Jerome, we name few of the Bethlehem men, and we tell little of any one of them. We tell little of how ordinary believers were taught or brought to baptism."

## Checks on the other changed sentences

- hal.quote.they-have-left-untold-the-name, `means`: "deplored to him murders and fires" matches "have deplored to me the ravages, murders, fires" (28470-28471). One sentence. Sound.
- hal.voice.craft, `characteristic_concerns[2]`: "A guest of ours says that Jerome, a presbyter, ruled the church at Bethlehem." Sulpitius, Dialogue I.8: "The presbyter Jerome rules the church of this place" (npnf211 2889-2891). "Guest" is fair: "I stayed with Hieronymus six months" (I.9, line 2952). It is voiced as his word. "It did not come from a bishop's seat" is sound, since the same line calls the place "a parish of the bishop who has possession of Jerusalem". Agrees with `hal.gravity.patronage-authority`.
- hal.core.hieronymian, `formation_logic`: "Jerome was a presbyter, not a bishop." Ep. 135, "Our fellow-presbyter Jerome" (28401). Sound.
- hal.core.hieronymian, `cautions` 7) and `thin_topics[3].note`: Rufinus is named and called hostile. "The old authors" stands for "Maro and the comedians and lyrical and historical writers" (npnf203 49306). I found no text that names a copying room or a school house.
- hal.core.hieronymian, sources: 8 entries, 8 different source ids. The new `hal.source.rufinus-apology` entry covers division vi.xi, which is registered. Its range 49302-49311 holds the words. Its `public-domain` license is the one the other hal entries carry. The vulgate-prefaces range 47120-47125 is Jerome's text, not the editor's note at 47115-47117. The Ep. 135 clause points at Innocent's own line, not the headnote.

## The 15 shared matters, in spoken fields of this set

- 3, the attack: "told", "deplored", "our district". No letter, report, Pelagian or burned monastery. Both records agree with the shape, apart from finding 1's "only".
- 4, Marcella: "household in Rome" and "Marcella's circle". No house is named as the place of study, and there is no "Aventine".
- 5, the sack: no Goth or Alaric in a spoken field.
- 6, Paula and office: the presbyter and the guest are told as the fix brief asks.
- 7, Bethlehem's people: the core record uses the agreed words. In voice.craft, "The unnamed crowd were never described one by one" speaks only of the unnamed, so it is true.
- 11, 12, 14: nothing in this set departs from them. The Hebrew shape ("as a young man", "partly acquired it") stands.
- 1, 2, 8, 9, 10, 13, 15: not told in this set.

No record in this set carries a `telling`. The unchanged records (she-put-on-sackcloth, the-city-which-had-taken-the-whole-world, those-of-my-own-order) agree with their passages and with these matters.

## For the project lead

- Possible widenings: Augustine, On the Proceedings of Pelagius, ch. 66 (npnf105 10586-10590), for the attack; Jerome, Against John of Jerusalem (npnf206 division vi.viii), for baptism and teaching at Bethlehem. Neither has a hal source record.
- `hal.quote.they-have-left-untold-the-name` `divergence_note` still says "the report it answers" and "is lost, and survives only as this reply". Left by rule.
- `hal.quote.the-city-which-had-taken-the-whole-world` locus still names Alaric. Left by rule.

## What was searched

- The round's diff and the whole-pass diff for all six records; each record read whole; the "Round 1 review fixes" notes; round 1 files of parts 3, 7 and 12 where they name these records.
- npnf206: Ep. 22 sec. 28; Ep. 77 secs. 3-4; Ep. 108 secs. 6, 20, 27; Ep. 125 sec. 12; Ep. 127 secs. 3, 5, 7, 10, 12-14; Epp. 135, 137, 138, 139; the preface to the books of Solomon; Against John of Jerusalem secs. 13 and 42; searches for "copyist", "secretar", "catechumen", "forty".
- npnf203: Rufinus's Apology II.8; Jerome's Apology III.24; De Viris ch. 135. npnf211: Dialogue I.8-9. npnf105: Proceedings of Pelagius chs. 65-66.
- Source records: attack-letters-416, rufinus-apology, vulgate-prefaces, sulpitius-dialogues, jerome-ep45, ep108, ep125, ep127.

## Disposition

Written by the build thread after the recheck, 2026-12-24. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the fifteen shared matters in the spoken fields of every record, changed or not. Across the 17 files it returned 13 pass (six of them with non-blocking findings) and 4 revise (parts 5, 10, 11 and 17), with 6 blocking and 10 non-blocking findings and no date missing. The build thread opened each cited passage and applied all 16, together with part 11's note that `hal.dw.hell` carried the same half sentence as `hal.demo.hell`: 25 wording and locus changes in 17 records. Four used other words than the reviewer's: the recorded telling of `hal.story.marcella-standing` took three added words and nothing else; `hal.story.rome-crisis` says "church document", Jerome's own word, because the horizon gate rejects "record"; `hal.term.propositum` leaves "Latin" out of one field for the readability floor; `hal.term.virginitas` names Rufinus with "took offense". Part 12's note on fuller line ranges for one `hal.limit.martyrdom` locus was left, since the reviewer found the present ranges not wrong. Each changed record's notes file ends with a section "Round 2 review fixes (applied by the build thread)".

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
