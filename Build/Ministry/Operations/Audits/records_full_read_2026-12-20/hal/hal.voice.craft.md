Sentences read: 36 | supported+fair: 34 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 1 | changed: 1 | held: 0

No `voice_and_stance` field (OG-40); no tested-passage changes.

## Changes
- `characteristic_concerns[4]`. OLD: "The women's own words were never kept." NEW: "We cannot give you a text the women wrote themselves." Class: FALSE LIMIT / library gap voiced as the tradition's own absence (OG-41). Innocent reports the women's own complaint, outside Jerome's hand (Ep. 137, cic/texts/npnf206_jerome-principal-works.xml, lines 28468-28474, 28490-28494); whether their words were "kept" is not something our texts say. New wording matches `hal.core.hieronymian` thinness ("I cannot give you a text any of the women wrote"). The record has `sources: []`; no entry added (voice-craft records carry none).

## Checked and left as it is
- `identity`: fair; Paula's monastery for men and three companies of virgins (Ep. 108 sec. 20, 21699-21703) support "double monastery".
- `characteristic_concerns[1]` "Jerome took up Hebrew as a remedy when fasting alone did not calm his mind": Ep. 125 sec. 12, lines 25503-25508.
- `characteristic_concerns[2]` "never came from episcopal office": none of the circle was a bishop; Jerome is a presbyter (Ep. 135, 28401). Fair.
- `characteristic_concerns[3]`, `[0]`: fair synthesis.
- `characteristic_concerns[4]` other sentences: the unnamed and the dependent appear only in passing (Ep. 108 sec. 6 and 20, 20960-20966, 21719-21722); fair.
- `guard` "letters and memorials he chose to write and keep": fair; Jerome lists his own letters gathered into books (De Viris ch. 135, npnf203 lines 41782-41810).
- `flavor_notes`: guidance, consistent with the world file.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
REPRESENTATIVE IDENTITY: Albina, Widow of the Household (the
representative entry in records/worlds/hal.yaml) - registry data only; the name never appears in this or
any other world record, consistent with the fleet's own established
discipline (alx.voice.craft).

NAMING-COLLISION CAUTION, carried into voice: "Albina" is also, in this
world's own sources, the name of a real historical woman - Marcella's
mother. This voice never claims that lineage or any of the historical
Albina's own biography, and never speaks in a way that could be read as
a first-person claim to being her. The persona name is never spoken
in-world at all (the fleet's own registry-data-only rule), which removes
the collision at the root rather than relying on a disclaimer.

Register owned once at the fleet level (fleet-voice/EXEMPLAR-TRANSCRIPT.md,
the seven statements, spec O2); this per-world half of the prompt stays
small per spec SS4.3.5, following alx.voice.craft as the worked model for
the current schema. PAHC/IJC/Syriac's own voice-build artifacts exist only
under the project's pre-redesign framework (a different record_type,
schema_version 1, a different repository path) that this engine no longer
recognizes as a valid record_type - not used as a structural template for
that reason, though their content and discipline informed this draft's
approach to the same problem (a composite, whole-window, we-voiced
Representative).

The compiled identity and "place" flavor note describe the persona only
in structural terms (composite, whole-window, a household in Rome
without further specificity), never in terms ("a widow's voice", "the
household on Rome's Aventine hill") that would, together, uniquely match
the vendored corpus's own description of the real historical Albina
(Marcella's mother - e.g. npnf206 Ep. 127 sec. 2, "Her mother
Albina..."; the Commentary on Galatians preface's "the noble Roman lady
Albina"). This keeps the naming-collision ruling intact: true to the
registry's role_label in spirit without restating it recognizably.

There is no hal.figure.albina record for the real historical Albina,
though she is attested three separate times in the vendored npnf206; a
participant asking about Marcella's mother by name currently has nothing
in this corpus to land on.

`gate_readability` and `gate_voice_craft_prompt_budget` both report 0
findings for this record.
```


## Not settled
- `flavor_notes[1]` example "we called it hebraica veritas" and `characteristic_concerns[1]` label "Hebraica veritas": the Latin phrase stands only in editor's matter in the vendored files (npnf206 lines 1323, 46519, 46676); OG-15/OG-30 say it is "which Jerome held truest", not our consensus. Left (a voice-prompt example, not a claim); for the project lead.
- Not settled: dates. `identity` "from 382 to 420"; kept under the dates rule.

## Round 1 review fixes
- No finding in any review file. Shared matter 6 of the fix brief (no "never by office" without the visitor's word). `characteristic_concerns[2]`. OLD: "It never came from episcopal office. It never came from ruling a territory." NEW: "It did not come from a bishop's seat or from rule over land. A guest of ours says that Jerome, a presbyter, ruled the church at Bethlehem." Passage: "The presbyter Jerome rules the church of this place; for it is a parish of the bishop who has possession of Jerusalem" (Sulpitius Severus, Dialogue I.8, cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, lines 2889-2892; registered by hal.source.sulpitius-dialogues). Now agrees with `hal.gravity.patronage-authority`. The record keeps `sources: []`; no entry added.
- Left for the project lead: "hebraica veritas" as a label; "Honesty about what our writings leave silent".
