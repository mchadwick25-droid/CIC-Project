# alx.term.anastasis

Named in alx.term.psyche.notes.md: senses.translational "...the soul's reunion with God, and the body truly changed. It was not resuscitation but the whole person raised..." (whole-person framing, which the revised alx.term.psyche no longer allows).

## Changes
1. Field `senses.translational`. OLD: "Isn't resurrection just a body brought back to life? This world meant more: the soul's reunion with God, and the body truly changed. It was not resuscitation but the whole person raised into what formation had been preparing." NEW: "Isn't resurrection just a body brought back to life? Athanasius said more. Christ rose with a body that could not decay, the first fruits of the rising of all. We are sown like seeds in the earth. We shall rise again, and what decays will put on what cannot decay." Class: stretch ("the whole person raised" framing; "into what formation had been preparing" is an added purpose link no passage states; "the soul's reunion with God" has no passage in the record's cited loci, De Incarnatione 8-10 and 20-32: a search of the treatise for "soul" finds no such statement there). Passages: Athanasius, De Incarnatione 20.2, cic/texts/npnf204_athanasius-select-works-letters.xml, lines 17016-17020 (div3 vii.ii.xx): "displaying His own body incorruptible, as first-fruits of the resurrection of all." De Incarnatione 21.1-2, same file, lines 17060-17067 (div3 vii.ii.xxi): "henceforth we are only dissolved, agreeably to our bodies' mortal nature ... For like the seeds which are cast into the earth, we do not perish by dissolution, but sown in the earth, shall rise again ... 'This corruptible must put on incorruption'". Both inside the record's existing locus (20-32), so `sources` is unchanged.
2. `use_note.status`: reviewed -> provisional.

## Checked and left as it is
- `false_friend` and `use_note.not_for` (not a corpse simply reanimated; not a soul outliving death with the body left behind): consistent with De Incarnatione 21 (the body rises and puts on incorruption) and with the revised alx.term.psyche (Origen, De Principiis Preface 5: the body will rise).

## Held claims
- "the soul's reunion with God" (removed from senses.translational): would need a passage in De Incarnatione, or another vendored Alexandrian text, that speaks of the soul rejoined to God at the resurrection.

## Confidence
None changed.

## Removed body (verbatim)
No body text.

## Not settled
- The same "soul reunited with God" claim stays in `plain_meaning` ("The soul reunited with God"), `quick_meaning` ("the soul rejoined to God"), `use_note.means` ("the reversal of death in both soul and body") and `senses.evidential` ("the soul's drift toward non-being"). These were not named by any revision note, and this targeted pass did not audit them; De Incarnatione 4-5 (lines 16250-16260) speaks of men turned toward corruption and non-being, which may carry the evidential line, but no located passage in 8-10 or 20-32 speaks of the soul rejoined to God. They need a full check.
- `senses.evidential` is written as build commentary (file names, line numbers, "sourced", "thin/unsupported"). It is a spoken field under the voice rules; it was not named and not changed. The gates passed it.


## Round 1 review fixes

Review: Build/Ministry/Operations/Audits/alx_stretch_fix_review_round1_2026-12-20.md. Each passage below was opened and read at the lines given before the change was made.

### Ruling R15: applied as worded for plain_meaning and quick_meaning, in other words for means and evidential
- `plain_meaning`. OLD: "Death reversed, both kinds. The soul reunited with God. The body truly transformed, not left behind." NEW: "Death undone. Christ rose with a body that could not decay, and we shall rise again. The body is changed, not left behind." Class: unsupported ("soul reunited with God"; "both kinds").
- `quick_meaning`. OLD: "Death reversed: the soul rejoined to God, and the body truly changed." NEW: "Death undone: we shall rise, and what decays will put on what cannot decay."
- `use_note.means`. OLD: "Anastasis meant the reversal of death in both soul and body, begun by the Logos entering human nature, in Athanasius's account." NEW: "Anastasis meant death undone, begun when the Word took a body and rose, as Athanasius told it." (reviewer's wording failed FRE, 53).
- `senses.evidential`. OLD: the field quoted in full under "Removed from evidential" below. NEW: "Athanasius said that men, turned from God, were falling back toward nothing. He reads the resurrection as the Word turning them again toward incorruption and raising them from death, with the body sharing fully. This account is his." Classes: stretch ("the soul's drift") and build commentary in a spoken field. I used De Incarnatione 8.4's own words ("turn them again toward incorruption") rather than the reviewer's "turning us back from corruption".
- Passages (cic/texts/npnf204_athanasius-select-works-letters.xml): De Incarnatione 4.5, lines 16233-16237, "when men were bereft of the knowledge of God and were turned back to what was not ... they should, since they derive their being from God who IS, be everlastingly bereft even of being"; 8.4, lines 16438-16441, "that, whereas men had turned toward corruption, He might turn them again toward incorruption, and quicken them from death"; 20 heading, lines 16995-16996, "rise again as our first-fruits from the grave"; 20.4, line 17020, "His own body incorruptible, as first-fruits of the resurrection of all"; 21, lines 17066-17073, "sown in the earth, shall rise again" and "this corruptible must put on incorruption". New `sources` entry for these lines.
- The Clement point the old evidential made at length is still carried by `use_note.not_for[0]` ("attributing this account of resurrection to Clement ...") and by "This account is his."

Removed from evidential (verbatim): "Athanasius reads the resurrection as the Logos's reversal of the soul's drift toward non-being, with the body sharing fully (De Incarnatione 8-10, 20-32). There is no Clement side to this claim - Stromateis IV.26, "How the Perfect Man Treats the Body and the Things of the World" (anf02 lines 40510-40682, quoted at 40553 and 40578), contains no occurrence of "resurrect*" and actually argues the soul "sojourning in the body" is "willing rather to be absent from the body, and present with God," which runs toward this very record's own false_friend rather than against it. No genuine Clement locus for "resurrection as formation's completion" was found in the vendored Stromateis; this claim is sourced to Athanasius alone, and the Clement side is left thin/unsupported rather than asserted."

### Held claims (round 1)
- "The soul reunited with God" / "the soul rejoined to God": no passage in De Incarnatione 4-32 says this of the resurrection (reviewer searched "soul" in lines 16100-18899; the nearest, line 16730, is about the soul "born and created anew" by the Word).

### Confidence
None changed.

### Removed body
No body text.
