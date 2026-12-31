# rzg record-talk sweep — 2026-12-16, drafter Sonnet, hits before 16 / after 0

| record id | field | kind | before | after |
|---|---|---|---|---|
| rzg.contested.anabaptist-schism-legitimacy | use_note.not_for | guard | "a claim that our sources settle whether" | "a claim that anything we hold settles whether" |
| rzg.contested.sign-and-the-thing-signified | use_note.not_for | guard | "a claim that our sources settle whether" | "a claim that anything we hold settles whether" |
| rzg.contested.zwinglis-remembrance-vs-negotiated-consensus | use_note.not_for | guard | "a claim that our sources settle which" | "a claim that anything we hold settles which" |
| rzg.limit.hagiography-refused | use_note.not_for | guard | "a hole in our sources rather than our own refusal" | "something we could not find rather than our own refusal" |
| rzg.core.the-reformed-cities-zurich-and-geneva | thinness | voiced | "rests on thin evidence. We do not hold the sources for it." | "is thin. We do not hold the writings of those bodies themselves." |
| rzg.core.the-reformed-cities-zurich-and-geneva | thinness | voiced | "The general teaching is well attested." | "The general teaching we hold plainly." |
| rzg.core.the-reformed-cities-zurich-and-geneva | thin_topics.note | voiced | "No surviving account of ordinary daily or lay religious practice" | "No account of ordinary daily or lay religious practice at either city has reached us." |
| rzg.force.1541-ecclesiastical-ordinances-consistory-founding | description | voiced | "The general doctrine is well attested, in Calvin's own words" | "We hold the general doctrine plainly, in Calvin's own words" |
| rzg.force.no-internal-fracture | description | voiced | "is attested in our years" | "appears in our years" |
| rzg.gravity.consistorial-church-discipline | description | voiced | "The general doctrine is well attested, directly in Calvin's own words." | "We hold the general doctrine plainly, directly in Calvin's own words." |
| rzg.gravity.sovereignty-of-god-predestination-election | description | voiced | "is truly attested in both cities' own founding voices" | "stands plain in both cities' own founding voices" |
| rzg.limit.dentiere-and-womens-voice | statement | voiced | "Our sources link it to her." | "The texts we hold link it to her." |
| rzg.limit.dentiere-and-womens-voice | use_note.means | voiced | "Our sources link the anonymous 1539 work" | "The texts we hold link the anonymous 1539 work" |
| rzg.limit.marburg-bolsec-perrinist-narrative | use_note.means | voiced | "are attested events, but" | "are events we know of, but" |
| rzg.limit.ordinary-daily-practice | statement | voiced | "What survives from our hand is confession" | "What we wrote down is confession" |
| rzg.term.consistory | quick_meaning | voiced | "not yet something our sources can supply" | "We cannot yet supply our own day-to-day case history." |

## False hits
None.

## Escalate
None. Note (not lister hits, left untouched): several rzg witness and term fields still say "our own record" (e.g. rzg.witness.what-we-have-not-agreed, rzg.witness.triple-refusal, rzg.witness.not-a-death-he-sought, rzg.term.providence, rzg.term.sign-and-the-thing-signified); the lister did not report them.

## Gate
Lister TOTAL 0. `python -m engine.m10.cli records rzg`: PASS (one existing waiver note: no search_record, grandfathered world).

## Round 2

Date 2026-12-16, drafter Sonnet. Lister after the widened detector: 3 hits on the first run, 2 more surfaced on the rerun (5 in all). After: 0. Gate PASS.

### R1 review findings: applied 4/4 (finding 3 split in three records)

| # | record id | field | what I did |
|---|---|---|---|
| 1 | rzg.limit.ordinary-daily-practice | statement | "What we wrote down is" -> "What we hold in our own hand is" (reviewer's fix). The same sentence also said "has not reached us in our words" and "has reached us either"; both changed too ("we do not hold in our own words"; "do we hold either") |
| 2 | rzg.core.the-reformed-cities-zurich-and-geneva | thin_topics[0].note | -> "We hold no account of ordinary daily or lay religious practice at either city." (reviewer's fix) |
| 3 | rzg.core.the-reformed-cities-zurich-and-geneva | thinness | -> "Calvin's own words give the general teaching plainly." |
| 3 | rzg.force.1541-ecclesiastical-ordinances-consistory-founding | description | -> "Calvin's own words set out the general doctrine plainly, at first hand." |
| 3 | rzg.gravity.consistorial-church-discipline | description | -> "Calvin's own words set out the general doctrine plainly." |
| 4 | rzg.* | detector | the reviewer's out-of-diff examples are fixed below |

### New-hit edits

| record id | field | kind | before | after |
|---|---|---|---|---|
| rzg.force.transmission-author-gravity-genre-asymmetries | description | voiced | The texts that survive also differ in kind. | The texts we hold also differ in kind. |
| rzg.limit.material-culture-and-worship-space | use_note.not_for | guard | the look, size or furnishing of a worship space is documented | anyone wrote down the look, size or furnishing of a worship space |
| rzg.limit.material-culture-and-worship-space | use_note.means | voiced | no source of ours describes the worship space | none of our texts describes the worship space |
| rzg.limit.ordinary-daily-practice | use_note.not_for | guard | an ordinary citizen's day or experience of a service or summons is documented | anyone wrote down an ordinary citizen's day or experience of a service or summons |
| rzg.craft.theophilus-voice | flavor_notes | voiced | wherever the sources name them | wherever their names are known |
| rzg.core.the-reformed-cities-zurich-and-geneva | thinness | voiced | What comes down to us is richest; the kinds of writing that survive; The gap is evidence the refusal worked. It is not a missing source. | What we hold is richest; the kinds of writing we hold; The gap shows the refusal worked. It is not something lost. |
| rzg.witness.one-supper-two-poles | tensions | voiced | Our own record shows two dated, directly quoted texts | We have two dated, directly quoted texts |
| rzg.witness.one-thing-not-in-dispute | tensions | voiced | where our own record has none | where we hold none |
| rzg.witness.a-narrow-true-church | tensions | voiced | our own record elsewhere states plainly that it did not | we state elsewhere plainly that it did not |
| rzg.witness.what-we-have-not-agreed | tensions | voiced | because our own record does not, | because we ourselves never did, |
| rzg.witness.what-a-stranger-would-notice | tensions | voiced | no vendored source in our own record describes them directly | none of our own texts describes them directly |
| rzg.witness.triple-refusal | tensions | voiced | our own record does not smooth this over | we do not smooth this over |
| rzg.witness.not-a-death-he-sought | tensions | voiced | anywhere in our own record | anywhere among our writings |
| rzg.contested.zwinglis-remembrance-vs-negotiated-consensus | concedes | voiced | This world's own vendored record does not adjudicate which reading is correct; true of our own record | None of our own texts decides which reading is correct; true of what we wrote |
| rzg.contested.sign-and-the-thing-signified | concedes | voiced | This world's own record carries both readings forward | We carry both readings forward |
| rzg.term.sign-and-the-thing-signified | translational | voiced | question about our own record | question about our own agreement |
| rzg.term.reformation | evidential | voiced | Our own record uses this word to describe its own central project | We use this word to describe our own central project |

### False hits

None.

### Escalate

None. Left alone, not in a voiced field the lister reads: `rzg.force.transmission-author-gravity-genre-asymmetries` manifestations ("our own record does not reflect on its own future survival").

### Gate

`rt_hits.py rzg`: TOTAL 0. `python -m engine.m10.cli records rzg`: PASS (existing waiver note: no search_record, grandfathered world).

## Round 3

### R2 recheck findings

| # | record id | field | what I did |
|---|---|---|---|
| 1 | rzg.limit.ordinary-daily-practice | use_note.not_for | -> "a claim that we hold a written account of an ordinary citizen's day, or of how a service or summons felt" (reviewer's wording; restores scope "we hold", no "nobody wrote it") |
| 1 | rzg.limit.material-culture-and-worship-space | use_note.not_for | -> "a claim that we hold a written description of the look, size or furnishing of a worship space" (reviewer's wording) |

Findings applied: 2/2 (one finding, two records).

### Residue (widened detector)

Before: 2 hits. After: 0.

| record id | field | kind | before | after |
|---|---|---|---|---|
| rzg.quote.zwinglis-last-words | use_note.not_for | guard | a claim that these words were independently witnessed direct speech | a claim that Myconius heard these words himself |
| rzg.witness.not-a-death-he-sought | use_note.not_for | guard | a claim that his last words were independently witnessed direct speech | a claim that Myconius heard his last words himself |

Same limit: the record's own note says Myconius was a close friend not present at the moment, so the guard names what is not claimed (first-hand hearing by the teller). The quote's own modern_lens_note was not touched.

### False hits

None.

### Gate

`rt_hits.py rzg`: TOTAL 0. `python -m engine.m10.cli records rzg`: PASS (existing waiver: no search_record, grandfathered world).

## Cap ruling (Mark, 2026-12-16): "Use the reviewer's wording with one review"

Applied by the orchestrating session, in the round-3 reviewer's own wording:

| record id | field | before | after |
|---|---|---|---|
| rzg.quote.zwinglis-last-words | use_note.not_for | a claim that Myconius heard these words himself | a claim that we hold these words from someone who heard them spoken |
| rzg.witness.not-a-death-he-sought | use_note.not_for | a claim that Myconius heard his last words himself | a claim that we hold his last words from someone who heard them spoken |

The review Mark ordered: `Build/Ministry/Features/Horizon-Guard/reviews/rzg_recordtalk_CapRuling_review.md`.

## Detector residue (new cycle, 2026-12-16)

New cycle for the completed detector's residue only; no recheck findings. The two Zwingli last-words guard lines were not touched.

Before: 13 hits. After: 0.

| record id | field | before | after |
|---|---|---|---|
| rzg.core.the-reformed-cities-zurich-and-geneva | horizon | though nothing we hold confirms it | though no text of ours tells it |
| rzg.core.the-reformed-cities-zurich-and-geneva | thin_topics.note | The absence is evidence the refusal worked, not a missing source. | The absence is a sign the refusal worked, not a gap in what we hold. |
| rzg.demo.predestination-and-dread | exchange | not written to be verified by your own certainty | not written to be measured against your own certainty |
| rzg.force.synod-of-dort-international-dimension | description | Nothing we hold confirms it. | No text of ours tells it. |
| rzg.force.transmission-author-gravity-genre-asymmetries | description | the records of daily church life | the papers of daily church life |
| rzg.gravity.sovereignty-of-god-predestination-election | description | the only evidence of election anyone is given. That evidence is the faith itself. | the only sign of election anyone is given. That sign is the faith itself. |
| rzg.limit.consistory-case-narrative | statement | That record exists, in Geneva's consistory registers. It has not reached us. | Such cases were written down in Geneva's consistory registers. We do not hold them. |
| rzg.limit.material-culture-and-worship-space | statement | No source we hold describes it directly. | No text we hold describes it directly. |
| rzg.limit.ordinary-daily-practice | statement | disputation record | the texts of disputations |
| rzg.limit.ordinary-daily-practice | use_note.means | disputation record | the texts of disputations |
| rzg.story.calvins-journey-to-zurich | telling (and text) | calls it a faithful record of the conference | calls it a faithful account of the conference |
| rzg.witness.one-conviction-two-enactments | positions | We read it as evidence the conviction is real | We read it as a sign the conviction is real |

### False hits

None. Two were close to in-world uses (election "evidence", Calvin's "faithful record") and were reworded without loss. The `text` field of the Calvin story carried the same phrase and was changed with it, so the two stay in step.

### Gate

`rt_hits.py rzg`: TOTAL 0. `python -m engine.m10.cli records rzg`: PASS (existing waiver: no search_record). `engine/m1/tests/test_selftest.py`: 1 passed.

## Merge with the N1 absence rule (#2017), under Mark's reconciling ruling, 2026-12-16

| record id | field | main's text | HEAD's text | resolved text | why |
|---|---|---|---|---|---|
| rzg.witness.not-a-death-he-sought | tensions | "we tell no saint's life of him" | "we hold no hagiography anywhere among our writings" | main's text (wrapped over two lines) | Main's corrected fact: the world refused hagiography, it did not lack it. |
| rzg.force.1541-ecclesiastical-ordinances-consistory-founding | description | "The general doctrine is well attested, in Calvin's own words... Calvin's own draft of the plan is dated September and October 1541." | "Calvin's own words set out the general doctrine plainly, at first hand. Geneva's own 1541 text is not in our hands." | "Calvin's own words set out the general doctrine plainly, at first hand. Calvin's own draft of the plan is dated September and October 1541." | Main's facts, HEAD's register. "Not in our hands" dropped: Geneva held its own Ordinances (N1). The limit stays in `divergence_note`. |
| rzg.force.synod-of-dort-international-dimension | description | "Reformed delegates from many lands... Geneva sent two, John Deodatus and Theodore Tronchin." | "Delegates from Geneva and the Swiss cantons are said to have been among them. No text of ours tells it." | main's text | Main found the delegates named in the Library, so HEAD's absence claim is false. |
| rzg.gravity.consistorial-church-discipline | description | "well attested, directly in Calvin's own words" | "Calvin's own words set out the general doctrine plainly... We do not hold the 1541 Ordinances. We do not hold the Consistory's own registers." | main's text with HEAD's "Calvin's own words set out the general doctrine plainly" | HEAD's two "we do not hold" lines denied what Geneva held; main removed them. "Geneva's own weekly practice, case by case, we cannot show" keeps the limit. |
| rzg.limit.consistory-case-narrative | statement | "This account does not give you an ordinary member's case... The Consistory kept those registers... We do not tell them here." | "What we cannot give you is a single real case... We do not hold them." | main's text | Main's states the limit as what the account tells and says the Consistory kept the registers. |
| rzg.limit.dentiere-and-womens-voice | statement; why_sources_cannot_answer | Epistre tres utile (1539) to Marguerite of Navarre, signed M. D., with its argument; Library holds shortened text only | "What she actually argued... has not reached us" | main's text, both fields | Main found the letter and its argument; HEAD's claim is false. The unabridged-edition limit lives in `why_sources_cannot_answer`. |
| rzg.limit.dentiere-and-womens-voice | use_note.means | "...what it cost her herself is not told." | "...we do not hold what she argued." | main's text | Same reason. |
| rzg.limit.hagiography-refused | use_note.not_for | "we tell a saint's life..."; "the missing saints' lives are a hole in our sources rather than our own refusal" | "we hold a saint's life..."; "...something we could not find rather than our own refusal" | "a claim that we tell a saint's life or martyr's legend"; "a claim that the missing saints' lives are something we could not find rather than our own refusal" | Main's "tell" for "hold"; "our sources" is banned, so HEAD's wording on the second line. |
| rzg.limit.marburg-bolsec-perrinist-narrative | use_note.means | "attested events, but Marburg was reported by men who sat in the room, and ... the first-hand account is Calvin's own letters" | "events we know of, but we hold no first-hand narrative of Marburg and only Calvin's own letters on Bolsec and the Perrin conflict" | "...events we know of, but Marburg was reported by men who sat in the room, and for Bolsec and the Perrin conflict the first-hand telling is Calvin's own letters." | Main's fact (Marburg was reported first-hand); "attested" is banned. |
| rzg.core.the-reformed-cities-zurich-and-geneva | body, Dort sentence | "the Swiss churches and from Geneva sat there" | "are said to have sat there, though no text of ours tells it" | main's text | As for the Dort force. |
| rzg.core.the-reformed-cities-zurich-and-geneva | body, thinness paragraph | "we can show you very little... We tell no saints' lives... A martyrs' book was printed at Geneva, by Jean Crespin. We do not tell it here... men who sat in the room wrote reports of Marburg... rests on thin evidence... The general teaching is well attested." | "we have very little... We have no saints' lives... For Marburg, we have no first-hand narrative... We do not hold the writings of those bodies themselves." | main's text, with "rests on thin evidence" changed to "is thin" and "The general teaching is well attested" changed to "Calvin's own words give the general teaching plainly" | Main's facts, with record-talk taken out. |
| rzg.limit.no-teaching-on-wealth-or-marriage (not in conflict) | use_note.not_for | "beyond what a checked record carries" (twice) | "a recorded teaching on marriage / on wealth and poverty" | "a claim about Geneva's marriage ordinance beyond what its draft says"; "a claim about the cities' teaching on wealth and poverty, which this account does not give" | Main's text carried a banned "record" hit into the guard; same limit kept. |

### Flags for the builder

- No `modern_rendering` was in conflict. None changed.
- The Geneva 1541 Ordinances and the Consistory registers: HEAD said "we do not hold" them in voiced fields. These denied held works, so they were dropped. The limit survives in `divergence_note` (1541 force) and "we cannot show" (consistorial gravity). The registers' absence from the Library has no voiced home in the consistorial gravity record, which has no free unvoiced field for it beyond its existing confidence block. Please check this.
- `rzg.limit.no-teaching-on-wealth-or-marriage` and the Agennetos record were not conflicts. They were edited because merged main text tripped the gate.
- No "has come down to" line was found in this world's voiced fields.

### Gate

`rt_hits.py rzg`: TOTAL 0. `python -m engine.m10.cli records rzg`: PASS (existing waiver: no search_record). No conflict markers remain.

### Merge, round 2 (after rzg_n1merge_R1_review)

| record id | field | before | after | finding |
|---|---|---|---|---|
| rzg.core.the-reformed-cities-zurich-and-geneva | thin_topics[].note (ordinary practice) | We hold no account of ordinary daily or lay religious practice at either city. ... | We give no account of ordinary daily or lay religious practice at either city. Doctrine and confession are richly held; daily texture is almost entirely absent. | R1 |

## Reading bar for the fields the sweep touched (regate), 2026-12-17

| record id | field | before (FK/FRE) | after (FK/FRE) | full new text |
|---|---|---|---|---|
| rzg.witness.one-conviction-two-enactments | positions[1] | 10.4/62.4 | 5.8/74.6 | We do not read this as two churches that happen to agree. We read it as a sign that the conviction is real. The same scriptural authority was argued for aloud in one city. In the other it was built up in fixed sequence. It produced doctrine that neither city could have dictated to the other, and neither had to. In 1549 we did put our names to one page together. It changed nothing about how either city tests doctrine day to day. We did not need to become one method to already share one authority. |

### Reading bar, round 2 (after rzg_regate_R1_review)

The reviewer's replacement text was applied word for word. See `reviews/rzg_regate_R1_review.md` for each before and after.
