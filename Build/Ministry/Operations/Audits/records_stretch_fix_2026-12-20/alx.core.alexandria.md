# Notes: alx.core.alexandria

## Changes
No change.

## Checked and left as it is
- `formation_logic` "Formation as transformation of the whole person toward God", flagged in the alx.term.psyche notes as the same framing. The psyche revision removed the claim that our teachers called the soul the whole person. This line does not say that; it says formation concerns the whole person. That is fair: cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 18795-18798, Paedagogus I.2: "the Word of the Father, who made man, cares for the whole nature of His creature; the all-sufficient Physician of humanity, the Saviour, heals both body and soul." Revised alx.term.psyche cites the same lines. Left as it is.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
No change to the record, so its body was left in place.

## Not settled
- `formation_logic` already fails the readability gate at the base (regate reports FK 19.8, FRE 11.8, not a regression). Not in this pass's scope.
- `cautions` says Origen's "sermons to the congregation are not among the texts we can draw on". Rufinus's Latin of Origen's homilies on Numbers is vendored (cic/texts/rufinus-aquileia_origenes-werke-bd7-homilien-numeri_baehrens1921.txt) but has no alx source record, so the line is true of the world's sources as they stand. The lead may want to check it if that file is ever given a source record.


## Round 1 review fixes

Review: Build/Ministry/Operations/Audits/alx_stretch_fix_review_round1_2026-12-20.md. Each passage below was opened and read at the lines given before the change was made.

### Finding 4 (blocking): applied in other words
- `formation_logic`. OLD: "Formation as transformation of the whole person toward God, with Scripture read at depth as its primary instrument and the Logos as the center that makes reading, learning, worship, and transformation one movement rather than four activities. Two channels: the school channel (teacher-student depth formation, the literate minority) and the whole-community channel (baptism, Eucharist, the Paschal calendar - reaching the non-literate majority without literacy)." NEW: "Formation is the change of the whole person toward God, with Scripture read in depth as its main tool. The Logos is the center that makes reading, learning, worship and change one movement, not four tasks. It runs in two channels. One is the school, where a teacher forms in depth the few who can read. The other is the whole church, through baptism, the Eucharist and the yearly Easter feast." Class: held claim repeated in a sibling (a channel that reached a "non-literate majority", held in alx.source.athanasius-festal-letters for want of a passage). The yearly feast is the Festal Letters' work: Festal Index heading, cic/texts/npnf204_athanasius-select-works-letters.xml, lines 64063-64066, "The Festal Letters of Athanasius, Bishop of Alexandria, which he sent year by year, to the several cities and all the provinces subject to him". I left out the reviewer's "which all shared", a universality no passage shows.
- Why the rest of the field was reworded: once the field changed, the regate counted it as edited, and it failed the readability gate (FK 17.6, FRE 23.9). Review item R1 leaves the field's readability to the lead, but a failing gate on an edited field is mine to fix. Every claim of the old field is kept, in plainer words: whole person, Scripture in depth as main instrument, the Logos as center, one movement not four, two channels, the school for the literate few. No claim was added. New scores FK 5.6, FRE 80.4.
- `thin_topics[1].note`. OLD: "All the texts we have are literate and Greek-educated; the non-literate majority is reached by the whole-community channel (baptism, Eucharist, the Paschal calendar) but never heard from directly." NEW: "All the texts we have are by educated people who could read Greek. Those who could not read are never heard from directly." As worded.

### Ruling R2: applied in other words
- `cautions`. OLD: "His sermons to the congregation are not among the texts we can draw on." NEW: "Of his sermons to the people we have only a few passages, in the Philocalia." Class: false limit. Passages: cic/texts/origen_philocalia_lewis1911.txt, line 93, "From the 39th Homily on Jeremiah."; line 97, "From the 5th Homily on Leviticus, near the beginning."; line 128, "Again, from the 4th Homily 180 on the Acts"; line 145, "From the 20th Homily on Joshua, the son of Nun." Searched "homil" in that file: those four works are the only homily headings. The reviewer's "gathered later" was dropped: the file itself does not say when or by whom the Philocalia was gathered. "congregation" became "people" for readability (the reviewer's wording scored FK 11.3). New `sources` entry for the Philocalia with these lines.

### Confidence
None changed.

### Not settled (round 1)
- The Rufinus Latin of Origen's Homilies on Numbers is vendored but has no alx source record, as the first-pass notes say; the new caution speaks only of the Philocalia.

### Removed body (verbatim)
The record's body was cut now that a spoken field changed (body rule).

```
Draft world_core for source-research and ecology-reconstruction purposes.
Identity, name, and scope are Mark's per-world touchpoint (Build-Blueprint
SS4) - this record deliberately mirrors the Artifact-1 worked example's
working scope and flags rather than decides. The registry entry in
records/worlds.yaml is likewise held for the build thread + Mark.
The open emphasis question (150-400 evenly vs 'richest 180-260, thinner
late') is flagged in SOURCE-REQUEST-MANIFEST.md SS0.

ABSENT STORIES (the required question, answered specifically - step 4).
The stories this world conspicuously does NOT have, and why:
(1) No ordinary believer's own conversion or life story - every narrative
in the repository centers a teacher, bishop, martyr, or their circle,
because narrative survival required literary production. (2) No woman's
own told story - Potamiaena is remembered BY others (Tier 3), Origen's
mother acts decisively and namelessly; no female-authored account exists
(see alx.limit.f5-women-own-words). (3) No child's story beyond children
appearing in others' arcs. (4) No enslaved person's story from inside a
Christian household. (5) No rural or Coptic-speaking community's story in
its own voice - the Arsinoite villagers appear only in their bishop's
account of persuading them. (6) No deathbed/ordinary-death story of an
ordinary member - death is narrated only at scale (plague) or as
martyrdom. These absences are structural (who could write), are data for
the thinness statement and honest_limit records, and are never to be
filled by invention (no Tier 5, ever).
```
