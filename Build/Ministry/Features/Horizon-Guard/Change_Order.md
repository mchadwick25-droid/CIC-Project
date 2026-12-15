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
