# alx.term.prayer

Sentences read: 15 | supported+fair: 9 | stretch: 1 | unsupported: 0 | contradicted: 0 | false limit: 4 | rests on unvendored/editor: 0 | changed: 3 | held: 0

Read in full against the Stromateis VII and the vendored works of Origen on 2026-12-20. Limits tested by grep over every vendored file named by this world's source records (prayer terms: "pray", "prayers", "in silence", "without ceasing", "offer prayers"), and by listing cic/texts for an Origen prayer treatise.

## Changes
- senses.evidential, everything after the Clement sentence. OLD: "There is no Origen attribution here - Comm. John I contains exactly one incidental mention of "Pray," a chapter-heading ("Prayer for Aid to Understand the Mystical Sense of the Work in Hand"), not actual content about prayer; Origen's dedicated treatise On Prayer is not vendored anywhere in this corpus as English evidence. No genuinely supporting Origen locus for this specific claim was found in the vendored Contra Celsum either, so this claim rests on Clement alone." NEW: "Origen says the same of the common believer in Against Celsus VII.44. Wherever he is, the believer prays, and rises in thought above the visible world to God." Class: false limit (three of them) plus record-talk in a spoken field ("vendored", "corpus", "evidence"). Passage: Against Celsus VII.44, cic/texts/anf04_tertullian4-minucius-felix-commodian-origen1-2.xml, lines 59455-59467: "every Christian, even of the common people, is assured that every place forms part of the universe, and that the whole universe is God's temple. In whatever part of the world he is, he prays; but he rises above the universe, "shutting the eyes of sense, and raising upwards the eyes of the soul." And he stops not at the vault of heaven; but passing in thought beyond the heavens ... he offers prayers to God." Also: Origen's On Prayer is in the tree, in Greek, as cic/texts/origen_de-oratione-grc_koetschau1899.txt, so "not vendored anywhere in this corpus" was false too. The Clement sentence and its two quotations were kept; they match Stromateis VII.12 line 51819 and VII.7 lines 50703-50710.
- senses.informational. OLD: "God is always addressing the soul - through Scripture, through the community, through what happens to a person. Prayer is not opening a channel that was otherwise silent; it is the soul turning to attend to an address that never stopped." NEW: "God is ever beside the soul and knows its thoughts before they are spoken. Prayer is not opening a channel that was otherwise closed. It is the soul turning, without distraction, toward the God who is already near." Class: stretch (a scheme of God's address through community and events that the prayer passages do not set out). Passages: Stromateis VII.7, cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 50721-50722: "Such an one is persuaded that God is ever beside him"; lines 50929-50934: "God ... knows absolutely the thoughts of all; and what the voice intimates to us, that our thought, which even before the creation He knew would come into our mind, speaks to God. Prayer, then, may be uttered without the voice ... in un-distracted turning towards God."
- use_note.not_for. Removed the line "attributing this account to Origen, whom no text of ours cites for it". Class: false limit (Against Celsus VII.44, as above). Three lines remain.
- sources: Stromateis locus given exact lines; added alx.source.origen-contra-celsum (VII.44) with exact lines.
- use_note.status: reviewed to provisional.

## Checked and left as it is
- plain_meaning, quick_meaning, use_note.means ("converse with God, spoken or silent ... without distraction"): supported; VII.7 lines 50929-50934 and VII.12 line 51819.
- translational ("Asking was part of it, but not the whole"): supported; VII.7 lines 50920-50922, the Gnostic "makes his request in prayer".
- personal (new and long-practiced believers both turning toward God, differing in depth): fair; Against Celsus VII.44 speaks of the common believer, Stromateis VII.7 of the Gnostic.
- false_friend and the remaining not_for lines: fair.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Imported from the old system's richer lexicon (alexlex028, "Prayer").
```

## Not settled
- Not settled: dates. use_note.years 180 to 215 rests on the standard chronology; left as it is. With Origen now cited, the project lead may want the range widened; I did not touch it.
- cic/texts/origen_de-oratione-grc_koetschau1899.txt (Origen, On Prayer, Greek, Koetschau 1899) is vendored but has no source record in this world. A possible new source record for the project lead; no sentence here rests on it.


## Round 1 review fixes

- Finding 3 (applied as worded). Field senses.evidential. Old: "Origen says the same of the common believer in Against Celsus VII.44. Wherever he is, the believer prays, and rises in thought above the visible world to God." New: "Origen says something close of the common believer in Against Celsus VII.44. Every place is God's temple. Wherever he is, the believer prays, and rises in thought above the visible world to God." Passage: cic/texts/anf04_tertullian4-minucius-felix-commodian-origen1-2.xml, lines 59455-59464: "a Christian, even of the common people, is assured that every place forms part of the universe, and that the whole universe is God's temple. In whatever part of the world he is, he prays". Locus already gave lines 59455-59467.
- Ruling on years range and a De Oratione source record: for the project lead; not acted on.
