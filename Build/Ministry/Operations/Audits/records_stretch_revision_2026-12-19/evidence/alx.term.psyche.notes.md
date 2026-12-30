# Notes: alx.term.psyche

## Removed body commentary
Verbatim body of the current record (to be relocated to a build log; a CI check fails on it):

```
Imported from the old system's richer lexicon (alexlex010, "Soul / Psyche") at Mark's direction, as a
draft, not a final version. Origen's more speculative tripartite/pre-existence material is left to the
Nous and Fall/Descent entries, per the old record's own note.
```

## What changed
- The core meaning is no longer "the whole human person". All three teachers treat the soul as one of two things in a person: Clement calls it "the better part of man, and the body the inferior" and says man is "composed of things diverse, but not opposite—body and soul" (Strom. IV.26); Athanasius says the soul "is truly distinct from what is to be seen in the body" and "presides over the body" (Contra Gentes 31-32); Origen defines soul as a substance that feels and moves and sets it "between the weak flesh and the willing spirit" (De Princ. II.8.1, II.8.4).
- What the sources do support, and the draft now says: the soul is the life God breathed into man (Gen 2:7 in De Princ. II.8.1; Paed. I.3); it feels, chooses and moves the body (De Princ. II.8.1, II.8.5; Contra Gentes 31-33); the body is not bad by nature and those who vilify it are wrong (Strom. IV.26); the Word heals both body and soul (Paed. I.2); the soul is made in God's image and, cleansed of sin, sees the Word as in a mirror (Contra Gentes 34); the body will rise (De Princ. Preface 5).
- "This world refused that picture directly" is gone. On whether the soul is held in the body, the teachers differ, and `senses.translational` now gives each voice: Clement (body and soul not opposed; the soul sojourns in the body as a guest, ready to leave), Athanasius (not shut in by the body's small size), Origen (the mind shut in by the fetters of flesh and blood).
- Dropped the unsupported practice claims (prayer, fasting, kneeling, the shared meal as "formation itself"; body as "partner in formation").
- `false_friend[0]` changed from "an inner spirit lodged in flesh, waiting to be freed from a material prison" (too close to Origen's own fetters image to call false) to "a good soul set against a body that is bad by nature" (refused by Clement in so many words). `false_friend[1]` kept. Structure kept: `false_friend` list, `senses` with the four keys, `distortion_risk: high`.
- `use_note.not_for`: "describing the soul as an inner spirit freed from a material prison" replaced by "a claim that our teachers called the soul the whole person" and "describing the body as evil, or as the soul's enemy"; the Origen guard kept.
- `retrieval`, `relations`, `canon_cells`: unchanged. The retrieve_when line "whether Christian life is about the soul or the whole person" is a trigger, not a claim, so it stays.
- `use_note.years`: unchanged (180-373); Contra Gentes (in or shortly before 318) falls inside.
- `use_note.status`: reviewed -> provisional.
- Sources: dropped `alx.source.athanasius-de-incarnatione` (locus 3-8): those sections have no passage on what the soul is and no use of "soul" at all (N 16142-16446). Added `alx.source.clement-stromateis` (IV.26), `alx.source.origen-de-principiis` (Preface 5; I.1.5; II.8.1-5), and a placeholder `alx.source.athanasius-contra-gentes` (see below). `clement-paidagogos` kept with precise lines.

## Held claims
- "when the community prays, fasts, or shares the Eucharist, the soul does those things through the body": no passage found in Paed. I.2-3, Strom. IV.26, De Princ. Preface/I.1/II.8, Contra Gentes 30-34, De Incarn. 3-8. Would need a vendored Alexandrian passage that ties a named practice to the soul acting through the body (Paed. II on eating and drinking, anf02 lines 21205ff, may be a place to look; not tested).
- "bodily practices such as fasting, kneeling and the shared meal were formation itself": same; no passage found.
- body as the soul's "partner in formation": no passage found.

## False limits corrected
- "this world refused that picture directly" (senses.translational), refusing the picture of the real self as a soul "trapped in this body". Contradicted by Origen, De Princ. I.1.5, `cic/texts/anf04_tertullian4-minucius-felix-commodian-origen1-2.xml` lines 22778-22780: "So our understanding, when shut in by the fetters of flesh and blood, and rendered, on account of its participation in such material substances, duller and more obtuse". Also Clement, Strom. IV.26, `cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml` lines 40552-40555: the soul "as sojourning in the body ... as about to leave the tabernacle if the time of departure summon."
- "Clement and Athanasius both treat the soul as the whole person" (senses.evidential). Contradicted by Clement, Strom. IV.26, anf02 lines 40537-40538: "The soul of man is confessedly the better part of man, and the body the inferior." and by Athanasius, Contra Gentes 31.5, `cic/texts/npnf204_athanasius-select-works-letters.xml` lines 14302-14303: "shews that it is truly distinct from what is to be seen in the body."

## Confidence
- citation_specificity: B -> A. Every locus names a division and lines, read this session.
- verification_state: named-not-rechecked -> verified-direct. Every remaining claim checked against vendored text in this pass. No quoted spans in spoken fields. (Contingent on the Contra Gentes source record being created; if it is not, see the fallback below.)
- evidentiary_weight: load-bearing -> load-bearing (unchanged; high distortion risk term).
- formation_confidence: Widely Accepted -> Documented. Each claim stands on a named passage; where the teachers differ the record says so.
- divergence_note: null -> note that the teachers differ on how the soul stands to the body, that De Principiis is Rufinus's Latin, and that Contra Gentes has no source record yet.

## New source record needed
- **Athanasius, Contra Gentes (Against the Heathen)**, in `cic/texts/npnf204_athanasius-select-works-letters.xml`. The draft cites it as `alx.source.athanasius-contra-gentes`, which does not exist yet; the referential gate will fail until it is created (or the fallback is applied).
  - Edition line from the file's own header: line 48, `<DC.Title>NPNF2-04. Athanasius: Select Works and Letters</DC.Title>` (the same volume the existing `alx.source.athanasius-de-incarnatione` names as "trans. Archibald Robertson, NPNF series 2 vol. 4 (1892)"). Treatise division: line 12730, `<div2 title="Contra Gentes. (Against the Heathen.)" ... id="vi.ii">`.
  - Rights line from the file's header: line 68, `<DC.Rights>Public Domain</DC.Rights>`.
  - Date: the NPNF introduction gives "in or shortly before 318 A.D." (lines 12090-12092), inside the alx window (150-400).
  - Exact lines used: §31 lines 14271-14274, 14298-14303; §32 lines 14344-14347; §33 lines 14369-14370, 14384-14387; §34 lines 14441-14449.
  - Fallback if no source record is wanted: remove the `alx.source.athanasius-contra-gentes` sources entry, and in `senses.informational` replace the two Athanasius sentences with "Origen said the soul moves everything in the body."; in `senses.evidential` drop the last two sentences; in `senses.translational` drop the Athanasius sentence. Everything else stands on Clement and Origen.

## Sibling records repeating a changed claim (not edited)
- records/alx/gravity/alx.gravity.soul-transformation.md, description: "Formation is a real turning of the whole person toward a share in the divine life." and use_note.means: "Formation was the whole person's stepwise turning toward a share in divine life" (whole-person framing; not the same claim as psyche = whole person, but it leans the same way)
- records/alx/world_core/alx.core.alexandria.md, formation_logic: "Formation as transformation of the whole person toward God" (same framing)
- records/alx/term/alx.term.anastasis.md, senses.translational: "...the soul's reunion with God, and the body truly changed. It was not resuscitation but the whole person raised..." (same framing)
- records/alx/term/alx.term.nous.md, plain_meaning: "The highest faculty of the soul ... Where the image of God is most fully present." (consistent with the draft; note that Origen, De Princ. II.8.3, offers the soul as a fallen understanding, so "faculty of the soul" is one teacher's frame, not all)
- records/alx/term/alx.term.eikon.md, senses.evidential: "Clement reads the image as the soul's constitution" (consistent with Contra Gentes 34 in the draft; not checked against Clement here)

## Open questions for the project lead
- Create `alx.source.athanasius-contra-gentes`, or apply the fallback? Contra Gentes 31-34 is the clearest Alexandrian account of what the soul is, and it is in a vendored volume already used by this world.
- The retrieval trigger asks "whether Christian life is about the soul or the whole person". The sources answer that God cares for and heals both, but none calls the soul the whole person. If a "whole person" voice is wanted, it would need to come from a passage on the resurrected body and soul together (e.g. Athanasius's own resurrection chapters in De Incarnatione), which this pass did not test.
