---
id: ijc.story.vision-and-alliance
world_id: imperial-juridical
record_type: story
schema_version: 2
status: ready
register: emic
canon_cells:
- F3-E
- F3-I
confidence:
  citation_specificity: A
  verification_state: verified-direct
  evidentiary_weight: load-bearing
  formation_confidence: Documented
  divergence_note: null
sources:
- source_id: ijc.source.eusebius-vita-constantini
  locus: "I.28-32 (npnf201 from line 61185); the edition's notes doubt the details of the daylight vision"
  license: public-domain
- source_id: ijc.source.lactantius-de-mortibus
  locus: "24; 34-37; 44; 48 (anf07 lines 10337, 10477-10500, 10675-10690: Constantine restores Christian worship, 306; Galerius lets Christians worship again, April 311; Maximinus Daia withdraws that toleration in the East; the agreement of Constantine and Licinius, 313). Lactantius writes as Constantine's supporter."
  license: public-domain
retrieval:
  tier: 1
  retrieve_when:
  - how this world's alliance with imperial power began
  - Constantine's conversion
  - the Milvian Bridge or the Edict of Milan
  prefer_instead:
  - the participant asks specifically about Lactantius's differently-detailed account (the dream story instead, or both together if the divergence itself is the question)
relations:
- {type: illustrates, target: ijc.gravity.church-state-alliance}
- {type: illustrated-by, target: ijc.quote.vc-conquer-by-this}
- {type: tension-with, target: ijc.story.dream-before-battle}
narrative_tier: 1
narrative_tier_justification: 'Tier 1 (documented historical narrative): a named text by a named author
  who states his chain of testimony plainly - Constantine, under oath, to Eusebius, years after the
  event. Documented at the level of what Eusebius wrote Constantine told him; Contested at the level of
  what the vision was or meant, because Lactantius''s earlier, differently-detailed account is not
  reconcilable with it in specifics - a court panegyrist''s report of his patron''s own account, with
  that limitation carried, not smoothed.'
tellable_as: the vision Constantine saw, as Eusebius tells it, which the emperor told to him himself.
text: >-
  In 311, after a long persecution, the emperor Galerius let Christians worship
  again. The next year Constantine marched on Rome. Eusebius tells what
  Constantine himself told him, long afterward and under oath. On campaign,
  about noon, Constantine saw
  with his own eyes a cross of light in the sky, above the sun, carrying the
  words: Conquer by this. His whole army, he said, saw it too. That night, in his sleep,
  Christ appeared to him with the same sign and commanded him to make a
  standard of it and carry it before his armies. He did. Then came the battle at the Milvian Bridge. Eusebius is
  careful about how he knows this. He is a witness once removed, reporting
  what a ruler wanted remembered about his own rise, after that ruler's death.
  Constantine won the battle. In 313 he and his fellow emperor Licinius went further than Galerius had.
  They gave all people the freedom to worship as they chose,
  and they ordered that the churches get back the property they had lost.
telling: "In 311, after a long persecution, the emperor Galerius let Christians worship again. The next year Constantine marched on Rome.\n\nEusebius tells what Constantine himself told him, long afterward and under oath. While he was on campaign, about noon, Constantine said he saw with his own eyes a cross of light in the sky above the sun. It carried the words \"Conquer by this.\" His whole army, he said, saw it too.\n\nThat night, Eusebius says, Christ appeared to Constantine in his sleep with the same sign. Christ commanded him to make a standard of it and to carry it before his armies. Constantine did so, and then came the battle at the Milvian Bridge.\n\nEusebius reports what a ruler wanted remembered about his own rise, and he wrote it after that ruler's death.\n\nConstantine won the battle. In 313 he and his fellow emperor Licinius went further than Galerius had. They gave all people the freedom to worship as they chose, and they ordered that the churches get back the property they had lost."
absent_detail: "What Constantine actually experienced, and when his own convictions actually changed, is not recoverable - the account is his own telling, decades on, through his own admiring historian. The earlier account (Lactantius) has a dream, and shields, not a standard; the two are told side by side, never merged. The outcome is not in doubt; the experience is testimony."
modern_contrast: >-
  A modern reader may take Eusebius's account as a straightforward eyewitness report, the way a
  modern reader treats a first-person historical record, and assume it is the single correct version
  of what happened. It is a court historian's rendering, decades later, of what the emperor himself
  wished remembered about his own rise - and this world's own record holds a second, incompatible
  telling (Lactantius's dream) beside it, deliberately unmerged, rather than settling on one as the
  true account.
use_note:
  means: "Eusebius gives Constantine's vision before the Milvian Bridge as the emperor told it to him decades later, kept beside Lactantius's dream and unmerged."
  not_for:
    - "a claim that Eusebius's account is a straightforward eyewitness report"
    - "a claim that it is the single correct version of what happened"
  years: {from: 311, to: 313}
  status: reviewed
---
Rebuilt from the reviewed legacy Doc_09 story 1
(Story-Chunks/ijcstory001) with its tier discipline intact; text
re-verified against the vendored VC passage (the quote record carries
the verbatim sentence). The tension-with relation to the dream story
encodes the two accounts' documented divergence
(ijc.contested.constantine-conversion) at the story layer, per the
legacy chunk's own pairing instruction.

The text is written at the register bar: short sentences, everyday words; every claim, name, quote, and reviewed constraint holds.
