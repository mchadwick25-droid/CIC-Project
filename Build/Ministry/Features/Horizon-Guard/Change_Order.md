# Change order: the horizon guard (2026-12-14)

**Authority.** Mark's ruling of 2026-12-14, "Add both and converge", logged in the System Hub Decision Log as "Fleet method: the horizon guard, a Representative speaks only from inside its own time and tradition". The rule, in his words: "the representitive does not speak from their future, they speak only within their tradition."

**Why a change order.** Most packaged worlds are frozen or approved to proceed, and several settled engine decisions are reversed. Each change below is named here so none is a quiet edit.

## What changes

1. **Voiced records in every packaged world and the fixture world** (alx, cappadocian, desert, don, gallic, hal, ijc, lpc, pahc, rzg, syr, witt, fix). Every voiced field that speaks from after the world's years, frames things by the present, names a modern church or scholar, uses project language, or voices another tradition beyond documented mutual awareness is rewritten from inside the world. The later knowledge stays only in unvoiced fields, or the record is marked `voice: analytic`. Guard text (cautions, `not_for`, `claim_guards`) is reworded so it does not name the later thing where a neutral phrasing serves. Project language is removed from every `voice_craft` record. Representatives' names, roles and identities do not change. Each world's changes are listed in `sweep/<world>.md` and reviewed in `reviews/`.

2. **The M1 horizon gate** reads one shared definition (`engine/m1/data/horizon_definition.yaml`) and now also reads `world_core.horizon` (previously exempt as an edge field), `voice_craft`, the representative's demonstration lines and the evidence riders (thin-topic notes, a story's unknown detail, a quote's setting). Waivers for the old, narrower gate are removed once each world is clean.

3. **Guards leave the voice's speakable text (F).** This reverses the design in which "a guard rides on its own record's line, beside the one record it bars a claim about, never in a separate section" (`engine/m4/evidence.py`). The V7 trace showed the voice speaking guards as content ("don't say X" became "X came after us"). Cautions and `not_for` lines now compile into a standing section above the ground line ("What we keep out of our answers"); claim guards follow the evidence block in their own "Limits" section, still named by record id. The reading-context render (`_render_with_reading`) gets the same single limits section; nothing else in that path changes.

4. **Living traditions move from the voice to the Facilitator (B).** `world_core.living_traditions` (cappadocian, lpc, witt) said, in the voice, what the world's churches became. It no longer compiles into the voice prompt. The Facilitator's present-day turn speaks it, rewritten in the Facilitator's own voice. The Article 29 determination itself is unchanged; only where its text is spoken changes. `deployed` checks the new placement.

5. **Present-day questions go to the Facilitator first (B).** New reader classes `present_church`, `modern_scholarship` and `voice_historicity`. On every such ask the Facilitator speaks first from template text, then the voice answers an in-window question.

6. **The reply check blocks (C),** switched on last: its horizon family uses the same definition and withholds the sentence; the "a cited record says it" exemption is removed for the new families.

7. **The test measure (E).** "Outside its time or tradition" is a tier 1 error type in the reading harness and rubric; planted horizon breaches are required in the seeded checks; `validation` flags every emitted turn that breaches the definition.

## What does not change

No Representative's name, role or identity. No quote's source wording. No source record. No Article 29 determination. No safety route.

# Change order: a gap in the Library is never voiced as the tradition's own absence (2026-12-16)

**Authority.** Mark's ruling of 2026-12-16, "yes, fix the horizon rule and correct the statements", logged in the System Hub Decision Log as "Fleet method: a gap in the Library is never voiced as the tradition's own absence". Evidence: `Build/Ministry/Operations/Audits/2026-12-16_full-system-review_N1_Independent-Recheck.md`. Mark chose this over correcting only the 12 false sentences (a fix on the symptom) and over removing every absence statement from the voice.

**Why.** The 2026-12-14 change order bans the Library's own words in voiced and guard fields (`project_language`). It said nothing of a Library gap, which is not later knowledge. A writer told to take "unvendored" out of a voiced field had one in-world way left to say it, "we do not hold it". Twelve of the 24 absence statements the re-check tested were false against files mapped to the world.

## What changes

1. **The rule (`engine/m1/data/horizon_definition.yaml`, `absence`).** Two kinds of absence. A work the tradition lost, or never had, may be voiced in the tradition's own terms ("has not come down to you"). A gap in our Library, a work the tradition had that we lack, is never voiced. It stays in an unvoiced field (`why_sources_cannot_answer`, `confidence.divergence_note`, a source record's edition note) or the Facilitator says it. The ban on library words in the voice stands. The gap leaves the voice; the words do not come back into it.
2. **Gate A (`gate_absence_voiced`).** A voiced or guard field fails when its first-person absence statement names a work the world's corpus map lists with a vendored file in `cic/texts/`, or says no text names a person that a mapped file does name. It reads the map and the files, not a list. It misses a statement that names no work; the record sweep below closes those.
3. **Gate B (`gate_unvendored_but_mapped`).** A source record marked `kind: unvendored` fails when its world's corpus map lists a vendored file for the work. A record for modern in-copyright scholarship is left alone.
4. **Both gates run in `engine/m9/enforce.py`, not in `GATES`,** for the reason `gate_retrieve_when_questions` gives: registering them would stale every pinned package.
5. **The records.** Every first-person absence statement in `records/` is re-tested and classed in `Build/Ministry/Operations/Audits/2026-12-16_N1_absence-statements-ledger.md`. A truly lost work may stay voiced. A Library gap leaves the voiced and guard fields and is kept in library form in an unvoiced field. A false claim is corrected against the vendored text, with the file and line. The horizon sweep's absence rewrites are undone where they made a Library gap first-person. The Tier 4 wording of `pahc` and the Contra Gaudentium disclosure of `don` are restored.

## What does not change

No quote's source wording. No Representative's name, role or identity. No Article 29 determination. No safety route; the Donatist record on those who end their own lives changes only its source disclosure.
