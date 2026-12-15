# Horizon guard review: `world_core.living_traditions` (cappadocian, lpc, witt), round 1

- Fields: `cappadocian.core.cappadocian.living_traditions`, `lpc.core.latin-pastoral-congregational-christianity.living_traditions`, `witt.core.witt.living_traditions`
- Round: 1
- Reviewer: Opus
- Date: 2026-12-15
- Verdict: **REVISE** (3 blocking, one per world; exact final text given for each below)

Authority: System Hub Decision Log, 2026-12-14, "Change order: change to Article 29 placement"; `Change_Order.md` item 4. The field is now spoken verbatim by the Facilitator in the `{living_traditions}` slot of `PRESENT_DAY_TEXT["present_church"]["full"]` (`engine/m4/facilitator_turns.py`). The Article 29 determination is unchanged; only who speaks it changes.

Checks run: before text from `git show HEAD:<path>`, after text from the working tree. Each text scored with `engine.m7.turn_readability.score_turn`, alone and inside the filled template (`present_day_turn("present_church", ...)` with the registry's representative name and display name). Facts checked against `records/worlds/<code>.yaml`, the lpc Article 29 record (`Build/worlds/lpc/lpc_Decision_Log.md`, 2026-09-16, and `Build/worlds/lpc/Review-Artifacts/Living_Tradition_Distinguishing_Statement_DRAFT_2026-09-16.md` §2, adopted), and `engine/m10/deployed.py`.

## Scores

| Text | Field alone (FK / FRE) | Filled template (FK / FRE) | Longest sentence |
|---|---|---|---|
| cappadocian, drafter | 7.2 / 60.5 | 7.4 / 66.2 | 16 words |
| cappadocian, final below | 6.6 / 70.5 | 7.1 / 69.8 | 16 words |
| lpc, drafter | unscored (10 words) | 8.4 / 65.7 | 10 words |
| lpc, final below | 5.8 / 75.7 | 8.2 / 66.8 | 14 words |
| witt, drafter | 8.3 / 67.8 | 8.7 / 66.0 | **35 words** |
| witt, final below | 6.0 / 75.2 | 7.4 / 69.9 | 19 words |

All pass the hard limits (FK at most 10, FRE at least 60). Each field alone sits under the FK 8 floor; that is reported, never failing, and the text the participant actually hears (the filled template) sits at 7.1 to 8.2.

## cappadocian: blocking (drafter's point 1)

The draft is readable and neutral, but it loses things a participant needs:

1. **"Basil and Gregory" is ambiguous.** This world has two Gregorys (`card.shaped` lists both). The old field named Gregory of Nazianzus. Restore it.
2. **"as teachers of the whole church"** says what the Catholic honor is. Without it, "honor" is empty. Restore it.
3. **The settled-versus-unfinished point** is the one place the old field told a participant how today's reception differs from the world's own experience. It is the core of the Article 29 distinction for this world. Restore it.
4. **The monastic point** is the same kind of distinction for the world's other main strand (the census id names it "nicene-pastoral-monastic"). Restore it.
5. **"the later Western addition"** is opaque to most participants. Say what it is, "and the Son", in plain English. The old field's Latin term (filioque) is not needed; the gloss is clearer and the Facilitator still does not judge the dispute.

Not restored, deliberately: "We would not have called ourselves the Cappadocian Fathers." The label is not in the slot, the display name or the card, so a participant never meets it here; restating it as the Facilitator would add a dating claim the old field did not make. The old field's "we do not judge … any dispute after our years" and "our words are not the final word" are now carried by the template itself ("speaks only from inside the years", "each tells that story in its own way").

**Final text:**

> The creed of 381 is still said today. Eastern Orthodox churches say it without the phrase "and the Son," which the Western churches added later. Oriental Orthodox churches hold it as their own inheritance. Many Protestant churches say it in its Western form. Roman Catholics honor Basil and Gregory of Nazianzus as teachers of the whole church. These churches do not all agree with each other about the creed. In this tradition's own years, that faith was fought for at real cost, and the fight was not over. Most churches now receive it as settled and whole. In those same years, monastic communities were still finding their shape, case by case. Monastic life as churches know it today is a later, more fixed form of that beginning.

Nothing in it is new against the old field. No church is ranked; each is described by what it says or honors.

## lpc: blocking (drafter's point 2)

**Leave it empty?** No. `records/worlds/lpc.yaml` carries `living_tradition_flag: true`, and lpc is not in `GRANDFATHERED_WORLDS`, so an empty field is a blocking `deployed` finding ("the Facilitator has nothing to speak about it"). It would also leave the adopted Article 29 statement, which Mark ruled Facilitator-carried on 2026-09-16, with no text at all.

**The drafter's line.** "No church now living is named as this tradition's heir" is stronger than the old field and reads oddly: the passive "is named" invites "named by whom?", and on its own it sounds like a refusal rather than a finding.

**The right source.** The old field was the voice's horizon line ("we say nothing of any church that comes after us"); the template now carries that. What the Facilitator should say is the adopted Article 29 content, which was always Facilitator-carried for this world: lpc is "ancestral to the Western church before its divisions. Every Western communion has a claim on this world and none has an exclusive one" (Distinguishing Statement §2, adopted 2026-09-16). The final text below states exactly that and no more. It is therefore not new to the determination, though it is more than the old voiced line said; the coordinator should note that in the sweep log so the source is on record.

**Final text:**

> This tradition is older than the divisions of the Western church. Many churches today share in it, and no one church is its only heir.

It names no church, ranks none, and keeps the adopted finding that no present body is *the* continuation.

## witt: blocking (drafter's point 3)

1. **"nothing here excuses it"** is the Facilitator taking a moral stance, from outside every tradition, on behalf of the program. Remove it. The plain acknowledgment ("is real and part of this tradition's history") is the registry's own approved wording in `witt.yaml`'s `thinness_statement`, and it stands without a verdict.
2. **"The churches that came after give their own account of it"** claims every later church has addressed the treatise. The world_core body says present-day engagement is "not characterized". The old field said only that it does not speak for them. Replace with wording that leaves it to them without asserting what they did.
3. **The first sentence runs 35 words** (limit about 25). Split it.
4. **"Its founder"**: name him. The doorway names Martin Luther; the plain name is clearer from outside the tradition than an in-tradition title.

The old field's other "things we do not carry forward" (the prince-and-council church, the record closing by 1545-46 against the 1580 window) were statements of the voice's own horizon. The template now states the horizon, so dropping them loses nothing a participant needs.

**Final text:**

> This tradition gave rise to a family of churches that lives on under many names and in many lands. Those churches still teach a catechism like its own. They still sing hymns in the language of the people. Martin Luther's 1543 treatise against the Jews is real and part of this tradition's history. What the churches that came after say about it is theirs to say.

## For the coordinator

- Apply the three final texts word for word, as `>-` folded scalars. Then rebuild the packages so `compiled/frame.json` carries `living_traditions_facilitator` verbatim, and run `deployed`.
- The lpc text draws on the adopted Article 29 statement rather than on the old voiced line. Record that in `sweep/lpc.md`.
- No project language and no AI tells in any final text. Each was read in the filled template: the slot follows "each tells that story in its own way." and leads into "I'll put to ... the part of your question its own years can answer." without a seam.
