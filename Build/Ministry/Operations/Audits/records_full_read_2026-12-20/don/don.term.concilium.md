# don.term.concilium

Sentences read: 17 | supported+fair: 8 | stretch: 4 | unsupported: 1 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 9 | held: 2

## Changes
- plain_meaning. OLD: "Our bishops governed by council, as any true church does. That our councils could judge and discipline our own dissidents was part of our claim to be one." NEW: "Our bishops ruled by council, and our councils could judge and punish those of ours who broke away." Class: stretch (universal "as any true church does"; added causal link "part of our claim"). Passage: Letter 185, ch. 4, sec. 17, cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 19493-19494.
- senses.informational. OLD: "and the much larger council at Bagai condemned that election in 394 and later received his clergy back." NEW: "The council at Bagai, speaking for the greater part of our bishops, condemned that choice in 394. Later we took some of his clergy back." Class: unsupported specific ("much larger", a count only an editor's endnote gives) and stretch (the reception was not the Bagai council's act). Passage: Letter 185, sec. 17: "as this displeased the greater part of them, they condemned the aforesaid Maximinus, with twelve others ... But afterwards some of these twelve ... were received by them without degradation from their orders". Also "Cebarsussi elected Maximian" kept as "chose".
- senses.evidential. OLD: "Documented at the level of these two councils and their sentences, because Augustine quotes them. Beyond that the conciliar life of this church is invisible: no acta of its own survive, so how often it met, how it deliberated, and what else it decided are not recoverable from the vendored corpus." NEW: "Taught to you through the councils' own sentences, which Augustine quotes against us. The council at Bagai condemned Maximian and the twelve who ordained him, and gave the rest a day by which to come back. Beyond these sentences, we cannot show you how often our councils met or how they deliberated." Class: build and archivist talk; limit kept in a milder, true form. Passages: Letter 185, sec. 17; On Baptism I.5.7, lines 10905-10910 ("to use the language of their own Council"). Searched for other councils of ours: Optatus I.19 (cic/texts/optatus_against-the-donatists.txt, lines 218-229) tells of the bishops who came to Carthage, judged Caecilian and consecrated Majorinus, so "what else it decided" was dropped from the limit.
- senses.personal. OLD: "They are also where our sharpest inconsistency played out. Their record survives because an opponent found it useful." NEW: "They are also where we condemned the Maximianists and then took some of them back. You hear their sentences from an opponent who quoted them against us." Class: stretch (ranking "sharpest"), record-talk.
- senses.translational. OLD: "What they did not have, in the end, was custody of their own records." NEW: "But you hear their sentences from an opponent." Class: archivist talk (OG-65, OG-73).
- false_friend[2]. OLD: "a proceeding whose records survive on its own terms; what survives is an opponent's quotation". NEW: "a proceeding whose own acts we can show you, when you hear our councils through an opponent's quotation". Class: record-talk.
- sources: new entry don.source.augustine-correction-of-the-donatists (Letter 185, ch. 4, sec. 17, lines 19493-19494), license public-domain copied from existing entries.
- use_note.status reviewed to provisional.

## Checked and left as it is
- quick_meaning, false_friend[0-1], use_note.means and not_for: fair ("deposed and restored clergy": Letter 185, sec. 17).

## Held claims
- "as any true church does"; "was part of our claim to be one": no passage; searched npnf104 (On Baptism I, Answer to Petilian, Letter 185), Optatus, the Petschenig file.

## Confidence
None.

## Removed body (verbatim)
```
Built from Doc_06 SS1 entry 017 (Tier 3, 'No change'). Development is modest by design; the Cebarsussi/Bagai material is drawn from Doc_04 SS3.6 and Doc_05 SS4.
```

## Not settled
- Dates: 393, 394 and use_note.years left under the dates rule.
- The names Cebarsussi and Bagai, and Bagai's sentence, rest on Contra Cresconium (presence only in this world) and NPNF endnotes (editor), with On Baptism I.5.7 and Letter 185 sec. 17 describing the council without naming it. Existing claims, left; the project lead may wish to confirm.

## Lead edit after the first pass

- `plain_meaning`: "Our bishops ruled by council" became "Our bishops governed by council" (the base wording of those words), because the build-attribution gate reads "ruled by" as a build note.

## Round 1 review fixes

- B7 (applied as worded). `senses.evidential`: OLD "Beyond these sentences, we cannot show you how often our councils met or how they deliberated." NEW "We cannot show you how often our councils met." Passage: cic/texts/optatus_against-the-donatists.txt, Book I, ch. XIX, lines 209-229 (our first bishops meet at Carthage against Caecilian; Purpurius: "Let him stand forth as if he were to be consecrated Bishop, and let his head be well smacked in Penance."), which shows a council deliberating.
- N6 (applied). New `sources` entry: `don.source.augustine-answer-to-petilian` (vendored), locus "Book I, ch. 10, sec. 11 - Felicianus of Musti and Praetextatus of Assura counted among the twelve ordainers of Maximianus, and the council's sentence quoted (cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 15504-15512)", license public-domain (the value every other don entry for this source carries). Passage, line 15508: "who are counted among the twelve ordainers of Maximianus".
- N7 and the ruling on Cebarsussi and Bagai: left for the lead; names left as they stood.
- Left for the lead: `confidence.divergence_note`.
- Gates: records don PASS; regate don PASS; m1_world checks 0 findings. YAML parses.

## Round 2 review fixes (applied by the build thread)

- OLD "these councils deposed and restored clergy" NEW "these councils judged and condemned clergy"
- OLD "was fought and closed." NEW "was fought."
- OLD "Taught to you through the councils' own sentences, which Augustine quotes against us." NEW "Taught to you through our council's own sentence, which Augustine quotes against us."
- OLD "where we condemned the Maximianists and then took some of them back." NEW "where we condemned the Maximianists. Later we took some of them back."
- OLD "with power to judge and to restore." NEW "with power to judge."
- OLD "lines 15504-15512" NEW "lines 15504-15513" Passage: npnf104 line 15513 holds the end of the quoted sentence ("they fail to find so much as burial").
- Each change answers a round 2 recheck finding for this record; the recheck file names the passage opened for it.
