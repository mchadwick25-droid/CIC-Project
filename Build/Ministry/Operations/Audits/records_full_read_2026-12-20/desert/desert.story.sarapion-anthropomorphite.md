Sentences read: 41 | supported+fair: 37 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 4 | held: 0

# desert.story.sarapion-anthropomorphite

(Of the sentences graded, one more was a quoted span not matching the vendored text; it is counted under changes.)

## Changes
1. `text`. OLD: "The letter said that God has no human body, the opposite of how many simple monks had always pictured him in prayer." NEW: "The letter said that God has no human body, the opposite of what many simple monks believed." Class: stretch (universality and a prayer practice given to many where Cassian gives it of Sarapion alone). Cassian, Conference X.2 (cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, lines 35985-35999): the letter "was received by almost all the body of monks ... with such bitterness owing to their simplicity and error"; X.3 (lines 36045-36050): the image "which he used to set before himself in prayer".
2. `text`. OLD: "He had always pictured God in a human shape when he prayed". NEW: "He used to picture God in a human shape when he prayed". Class: stretch ("always" for "used to"). Same passage, X.3.
3. `telling`. OLD: cried out with deep groans: "Alas! I am a wretched man! They have taken my God away from me. Now I have no one to hold on to. I do not know whom to worship, or whom to address." NEW: cried out with deep groans. He called himself a wretched man. They had taken his God away from him, he said. Now he had no one to hold on to, and he did not know whom to worship or whom to address. Class: quoted span not matching the vendored file (wording rule). Cassian X.3 (lines 36050-36053): "Alas! wretched man that I am! they have taken away my God from me, and I have now none to lay hold of; and whom to worship and address I know not." Made indirect rather than lengthened into a long verbatim quote.
4. `absent_detail`. OLD: "What became of Sarapion afterward - ... - is not recorded." NEW: "Cassian does not tell what became of Sarapion afterward - ...". Class: limit worded as an archivist; the limit itself is true (Sarapion appears only in Conference X.3-4; grep for Sarapion and Serapion in Cassian, Socrates, Sozomen and Budge vol. 2 found him nowhere else). `use_note.not_for` "which is not recorded" changed to "which Cassian does not tell". New `sources` entry desert.source.socrates-historia-ecclesiastica (kind vendored), Book VI, ch. 7, lines 17563-17693, for "Theophilus reversed course and the community's own learned monks were driven out": Theophilus "imposed upon the majority of the monks ... Sending letters to the monasteries in the desert, he advised them not to give heed either to Dioscorus or to his brothers, inasmuch as they affirmed that God had not a body ... armed the monks against Dioscorus and his brethren; who being in danger of losing their lives, made their escape with great difficulty". `use_note.status`: reviewed to provisional. Telling readability after the change: FK 6.6, FRE 73.0.

## Checked and left as it is
- Every other sentence of `text` and `telling` against Conference X.2-4 (lines 35962-36080): almost all the monks took it badly; at Scete only Paphnutius, "the presbyter of our congregation", allowed it to be read; Sarapion's long strict life (fifty years, X.4); the view "not ever known to or handed down by his predecessors"; Photinus, a learned deacon from Cappadocia; the Genesis question ("Let us make man after our image and likeness." matches line 36029-36030); the answer "not according to the base sound of the letters, but spiritually"; the old man persuaded; all delighted; the prayer; the image "banished from his heart"; bitter tears; Cassian and the others "terribly disturbed"; the return to Abbot Isaac and the question why the error crept in.
- "Then something happened that none of them expected": fair ("on a sudden").
- `tellable_as`, `use_note.means`, `modern_contrast`, the second sentence of `absent_detail` (Conference X turns from the scene to the teaching on prayer, X.4).

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Authored for the world_front pilot migration (Website V2
world_front design, approved to proceed), reconciling
`cic-website/atlas-v3.html`'s desert-monasticism `documentedStories`
entry "'They Have Taken Away My God From Me'" against this world's own
registered records - no existing `records/desert/story/*.md` record
covered this episode (checked directly against all ten pre-existing
desert story records before drafting this one).

Verified directly against the vendored file
cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, lines
35962-36080 (Conference X, chs. II-IV), rather than carried forward from
the live site's own prose unchecked. The live site's own account is
substantially accurate against the vendored text; this record's own
`text` field is a fresh B2-register retelling rather than a copy of
that site prose, since site copy is never source material for a
canonical record.

The Genesis wording Paphnutius asks about is the vendored translation's
own "Let us make man after our image and likeness" (id="iv.iv.xi.iii-p2",
citing Gen. i. 26), not the more familiar "in our own image" - the two
differ, and this record's own indirect phrasing follows "after...image
and likeness," matching the vendored translation exactly.

DISAMBIGUATION (see desert.quote.they-have-taken-away-my-god's own body
note for the full check): this Sarapion is a different named elder from
the Abbot Serapion of Conference V (desert.quote.eight-principal-faults).
The vendored translation spells the two differently, and its own
editorial apparatus separately raises, without resolving, a THIRD
possible identity question (a Serapion of Arsinöe named by Rufinus and
Palladius). None of the three are conflated here.

Relation to desert.force.origenist-controversy: that force record's own
description states plainly that "no first-person account survives of
how Strand C's own participants experienced this rupture." This story
is not that missing account - it narrates the 399 Festal Letter's own
initial reception at Scete, which precedes and precipitates the 400
council and expulsion desert.force.origenist-controversy actually
describes, not the later rupture itself. The two records are
complementary, not overlapping: this one fills a distinct, narrower gap
(the letter's own first reception) than the one that force record names
as unfilled (participant experience of the subsequent controversy and
expulsion). Flagged in this pilot's own report as a cross-record
relationship worth an independent read, per
`engine.m1.gates.flag_cross_record_consistency`'s own "multi-record
grounding" and "associated-with pair" categories.

Reciprocal `associated-with` relation added on
desert.force.origenist-controversy in the same pass, per this corpus's
own standing convention for a new record wired against an existing one
(gate_reciprocity).
```

## Not settled
- Not settled: dates. `text` "In the year 399", `use_note.means` "In 399", and `years`: the year rests on the translator's note to Conference X.2 ("The festal letters of which Cassian here speaks were issued by him in the year 399"), not on Cassian. Kept per the dates rule.
- Not settled: dates. `absent_detail` "the following year" (Theophilus's turn) rests on chronology; Socrates VI.7 gives no year. Kept per the dates rule.

## Round 1 review fixes

Review: desert_full_read_review_round1_part10_2026-12-20.md.

- Finding 4 (non-blocking), applied as worded, and the field split into short sentences for reading ease (old field FK 17.1). OLD: "Cassian does not tell what became of Sarapion afterward - whether he found a new way to pray, or whether he was still at Scete the following year when Theophilus reversed course and the community's own learned monks were driven out. Cassian's own account is shaped for a teaching purpose (Conference X's larger subject is the right way to pray), so the scene is told because it served that argument, not as a stand-alone report of Sarapion's own later life." NEW: "Cassian does not tell what became of Sarapion afterward. He does not say if Sarapion found a new way to pray. Nor does he say if Sarapion was still at Scete the following year, when Theophilus turned against the learned monks of Nitria and they were driven out. Cassian tells the scene for a teaching purpose, since Conference X is about the right way to pray. So the scene is told because it served that teaching, not as a report of Sarapion's later life." Passage: Socrates VI.7 (npnf202, lines 17689-17693): "went to Nitria where the monasteries are ... and armed the monks against Dioscorus and his brethren; who being in danger of losing their lives, made their escape with great difficulty." "the following year" kept (dates rule).
- Same record-talk fault as the kellia-day ruling, in `modern_contrast`. OLD: "This world's own record does not let the story land there." NEW: "Our telling does not let the story land there." Whether the field is spoken is for the lead.
- License check: both entries carry `license: public-domain`. Sound.
- Body: already empty.
