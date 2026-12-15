---
id: cappadocian.story.macrina-deathbed
world_id: cappadocian-trinitarian
record_type: story
schema_version: 2
status: ready
register: emic
canon_cells: []
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: "Documented that Gregory of Nyssa was present at his sister's death and burial, and that the Life of Macrina and On the Soul and Resurrection are his own composed account of it. Contested, and left so, is how much of the deathbed dialogue's actual argument is Macrina's own words and how much is Gregory's own philosophical composition, staged at her deathbed in the deliberate literary manner of a Christian Phaedo (Doc_02 §1.3, §1.4, §5 debate 2)."
sources:
- source_id: cappadocian.source.gregory-nyssa-life-of-macrina
  locus: "the deathbed, Gregory's grief, and the funeral at Annisa"
- source_id: cappadocian.source.gregory-nyssa-on-the-soul-and-resurrection
  locus: "the deathbed dialogue itself"
retrieval:
  tier: 1
  retrieve_when:
  - "participant asks about death, dying well, or grief and hope held together in this world"
  - "participant asks about Macrina, or about this world's one prominent woman teacher"
  prefer_instead:
  - "participant asks about her refusal of remarriage - retrieve cappadocian.story.macrina-refusal instead"
  - "participant asks about the ascetic community as a whole - retrieve cappadocian.term.adelphotes instead"
relations:
- type: associated-with
  target: cappadocian.figure.macrina
- type: associated-with
  target: cappadocian.figure.gregory-of-nyssa
- type: illustrates
  target: cappadocian.gravity.household-lineage
narrative_tier: 1
narrative_tier_justification: "Tier 1, with a literary frame that must travel with it: Gregory is an eyewitness to the deathbed and burial he describes, so the events themselves are Documented as his own account of what he witnessed. What is Contested, and stated as Contested rather than resolved, is how much of the deathbed dialogue's actual content is Macrina's own words and how much is Gregory's own philosophical composition, staged in her voice."
tellable_as: "A brother finds his dying sister lying on bare boards, and their last conversation becomes a philosophical dialogue on the soul and the resurrection."
text: >-
  In 379, Gregory of Nyssa traveled to see his sister Macrina - the eldest
  of his siblings, whom we called simply the Teacher, hē
  didaskalos - and found her already dying. She lay not on a couch but on a
  plank set on the ground, wrapped in a rough garment, with no possessions
  around her. As she was dying, brother and sister talked - about the soul,
  about the resurrection, about whether death should be feared - and
  Gregory later shaped that last conversation into a full philosophical
  dialogue, On the Soul and Resurrection, staged at her deathbed in the
  deliberate manner of Plato's own account of Socrates' last hours. She
  died that evening. Gregory records his own grief plainly: he says he
  wept, and struggled through the funeral rites that followed. A crowd
  gathered for her burial at the family's estate chapel at Annisa, where
  earlier generations of the family already lay, together, in Gregory's own
  account, with a company of virgins she had gathered and led as the
  community's own mother-figure. Everything in this scene comes through
  Gregory's own literary hand - the Life of Macrina, composed shortly
  after, and the dialogue shaped from their last conversation. He was
  present and grieving. What we hear is a bereaved, literarily accomplished
  brother's account of his sister's death, in words he gives her, so far as
  any of them can be called hers rather than his.
telling: "In 379, Gregory of Nyssa traveled to see his sister Macrina. She was the eldest of the family's children, and we called her simply the Teacher. He found her already dying.\n\nShe lay on a plank set on the ground instead of a couch. She was wrapped in a rough garment, with no possessions around her.\n\nAs she was dying, brother and sister talked about the soul, about the resurrection, and about whether death should be feared. Everything we have of this comes through Gregory's own pen. He wrote a Life of Macrina soon after. He also shaped their last talk into a full dialogue, On the Soul and Resurrection. He staged it at her deathbed, in the manner of Plato's account of the last hours of Socrates. How much of her part there is her own, and how much is his, we cannot say.\n\nMacrina died that evening. Gregory says plainly that he wept, and that he struggled through the funeral rites. A crowd gathered for her burial at the family chapel at Annisa, where earlier generations already lay. Gregory says the company of virgins she had gathered and led came with the crowd."
absent_detail: "Macrina's own words survive nowhere except inside her brother's literary composition; no independent account of her deathbed or funeral exists from any other witness."
modern_contrast: >-
  A modern reader might treat "eyewitness account" as settling the
  question of whose words these are. This world's own record does not let
  the two questions collapse into one: that Gregory was present and
  grieving is Documented; that the philosophical argument he puts in his
  dying sister's mouth is entirely hers is not - and this world tells the
  story with both of those things held together, told as the brother told
  it, rather than one substituted for the other.
use_note:
  means: "Gregory of Nyssa found Macrina dying in 379 and shaped their last talk into On the Soul and the Resurrection, so her words reach you only through him."
  not_for:
    - "the dialogue's argument as entirely Macrina's own words"
    - "an independent witness to her death or funeral"
    - "her refusal of remarriage"
    - "the ascetic community as a whole"
  years: {from: 379, to: 379}
  status: reviewed
---
Derived from Doc_09 entry #6 (Tier 1, with literary frame). Critic Finding
6 is carried forward exactly as Doc_09 states it: the mediation is told as
part of the story itself ("her brother wrote it, and we hear her through
him"), not treated as a reason to omit her - Doc_09's own text is explicit
that "Macrina unmediated does not exist" (Absent Stories) while still
requiring entries 6-7 to exist and be told. NOTE: this is deliberately NOT
a boundary-figure ("no-story") case despite the mediation problem -
cappadocian.figure.macrina is narratable: true and gets full story
records as protagonist; the mediation-transparency discipline here is a
different mechanism from the boundary-figure discipline used for
Eustathius/Eupsychius/Eunomius/Emmelia elsewhere in this batch.

FEC / GRAVITY LINKAGE (parked for B-5; see cappadocian.story.famine-open-
barns's body note for the full statement of this project precedent):
illustrates Supporting Gravity 6 (the household as formation lineage,
Doc_04 §4) at its most vivid, and is the anchor case for the family-
network transmission caveat that gravity's own entry carries.

CONVERTED AT B-5: real relations[] entry added above - illustrates
cappadocian.gravity.household-lineage, with the reciprocal back-edge
declared on that gravity record.
