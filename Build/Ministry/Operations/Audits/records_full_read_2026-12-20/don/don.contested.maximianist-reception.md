# don.contested.maximianist-reception

Sentences read: 16 | supported+fair: 14 | stretch: 1 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 1 | changed: 1 | held: 0

Fields read: claim (6), held_against (3 items, 5 sentences), concedes (3), use_note.means and not_for (3), sources loci.

## Changes
1. concedes, sentence 1. OLD: "and it is independently corroborated across multiple works in Augustine's own primary text". NEW: "and it is stated across multiple works in Augustine's own primary text". Class: stretch (several works of one hostile author are not independent corroboration; held_against item 2 of this same record makes that point). Passages: npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 10834-10840 (On Baptism I.1.2: Felicianus "was not held by the Donatists themselves to have lost either the sacrament of baptism or the sacrament of conferring baptism") and lines 10906-10911 (I.5.7, "settles the whole question in dispute, and removes all controversy"); npnf101_augustine-confessions-letters.xml, lines 29615-29617 (Letter 51: "you restored some of them without re-ordination, and accepted their baptism as valid").

## Checked and left as it is
- claim (the contested position): "The Primianists were the main Donatist party": Letter 43.26, npnf101 lines 28372-28388 (the faction of Maximianus small "when compared with that of Primianus"; "the rest of the multitude throughout Africa which was in communion with him"). Fair. The reception without repeated ordination or baptism: On Baptism I.1.2 and I.5.7, Letter 51, as above.
- held_against item 1: rests on the NPNF editor's prolegomena summary of Contra Cresconium III (npnf104 line 10353: "The Synod had granted a season of delay during which all who returned should be held innocent"), and the record says so in the item itself. The world file keeps the prolegomena's Cresconius line as a Donatist claim Augustine rejects. Left as it is.
- held_against item 2: the justification reaches us only through Augustine. Tested by searching npnf101, npnf104, pl11 and Petschenig for Felicianus, Praetextatus and Bagai: every hit is Augustine's text or an editor's note (the Clarentius defense, npnf104 line 10295, is the editor's summary of Augustine's Letter 70). True as stated.
- held_against item 3: line 10910, I.5.7. Supported.
- sources: Petilian locus matches npnf104 line 15514 ("sucking back Felicianus and Prætextatus once again within their pale"); Letter 51 locus matches npnf101 lines 29615-29617. The Contra Cresconium and Psalmus loci were not used for any changed sentence (both are presence-only in this world).
- use_note: fair.

## Held claims
None.

## Confidence
None changed. use_note.status left at reviewed: no use_note field changed; concedes of contested records is not compiled (engine/m1/gates.py, line 896).

## Removed body (verbatim)
```
Re-derived from Doc_01_World_Identification_Boundaries_Orientation.md SS4 (Strand Determination) and Doc_02_Source_Ecology.md SS1's own 'Maximianist schism's rebaptism-theology evidence' paragraph and its own following paragraph on the Cresconius-account apologia, both read in full this session. relations[] carries three gravity edges (T2, G1, G2) named in this script's own docstring under RECIPROCITY and PRIMARY-GRAVITY COVERAGE -- Doc_04 SS6's own Interaction Matrix names G1<->T2 and G2<->T2 as X (reshaping) specifically because this episode reshapes both Primaries' own internal consistency, not only T2's own standing as a Tensional gravity. **Article 29 Limb 2 handling:** this record's own extensive citation of Augustine's primary text is ordinary Author Gravity discipline (Doc_01 SS7 item 1), not a touch on Augustine's own standing as a source in the Article 29 Limb 2 sense -- see this script's own docstring, THE TWO RESERVED QUESTIONS, item 2, in full.
```

## Not settled
- Dates: use_note.years 393 to 411, left (dates rule).
- The Contra Cresconium entry's locus quotes the NPNF editor's summary ("the Synod had granted a season of delay ...") as if from Contra Cresconium; held_against item 1 already labels it the editor's English. The locus was left as it is.

## Round 1 review fixes

- Finding 7 / Ruling 6 (non-blocking), two loci. Applied in close words.
  - don.source.augustine-contra-cresconium locus. OLD ends: "all who returned should be held innocent'". NEW ends: "all who returned should be held innocent' (the NPNF editor's summary of Book III, npnf104_augustine-anti-manichaean-anti-donatist.xml, line 10353)". Line 10353 reads "The Synod had granted a season of delay during which all who returned should be held innocent."
  - don.source.augustine-psalmus-contra-partem-donati locus. OLD: "'Why rebaptize us... when you do not repeat the rite upon your once expelled but now restored Maximianists?'". NEW: "'Why rebaptize us... when you do not repeat the rite upon your once expelled but now restored Maximianists?' (the NPNF editor's summary, in the prolegomena, npnf104_augustine-anti-manichaean-anti-donatist.xml, line 10180)". Line 10180 reads "Why rebaptize us, he exclaims, when you do not repeat the rite upon your once expelled but now restored Maximianists?" (the ellipsis stands for "he exclaims,"). The closing quote mark was moved so the YAML string stays one scalar.
- Finding 8 (Bagai as the council's name rests on NPNF notes): for the project lead (matter 8: "Bagai" stays where it stood before the pass; it stood at bf700a7e). No change.
- Matter 20: held_against item 2 ("reaches this record", "surviving", "survives") is etic build wording in an unspoken field; left, listed in the return message.
- Sources: none added or removed. Gates pass for this record. YAML parses.
