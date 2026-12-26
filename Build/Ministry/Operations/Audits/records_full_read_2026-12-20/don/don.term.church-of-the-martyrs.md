# don.term.church-of-the-martyrs

Sentences read: 14 | supported+fair: 8 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 3 | rests on unvendored/editor: 1 | changed: 7 | held: 0

## Changes
- senses.evidential. OLD: "The underlying self-understanding is about as well attested as anything in this world, because it survives in texts this communion wrote itself. The phrase used to name it is a modern scholarly summary, and this record does not present it as a quotation." NEW: "The acts of the Abitina martyrs teach it. They set the church of the martyrs against the gatherings of the traditores. Our sermon for the dead of Carthage teaches it too, and so do the passion of Marculus and Macrobius's letter on Isaac and Maximianus." Class: false limit (the phrase stands in a vendored text) and record-talk. Passage: Acta Saturnini, ch. XIX, cic/texts/monumenta-vetera-donatistarum-303-340_migne-pl8.txt, lines 2254-2284: "unum atque idem esse existimet et Ecclesiam martyrum et conventicula traditorum?"
- false_friend[2]. OLD: "a fixed formal Latin title -- what survives is the self-understanding, not a quoted slogan". NEW: "a fixed formal title of the communion, when the acts of the Abitina martyrs use the words as a contrast with the gatherings of the traditores". use_note.not_for[2]: "a claim that it was a fixed formal Latin title or quoted slogan" to "a claim that it was a fixed formal title of the communion". Class: false limit (same passage).
- world_word. OLD: "the church of the martyrs, as modern scholars call it". NEW: "ecclesia martyrum, the church of the martyrs". Class: false limit (same passage) and horizon word.
- senses.translational. OLD: "but few define themselves by the claim that the other church's favor with the ruling power is exactly what disqualifies it. That inversion is what this name is doing." NEW: "true, but this name says more. It says the true church is the one that suffers persecution, not the one that inflicts it." Class: stretch (an untested comparison with other churches). Passage: Letter 185 (Correction of the Donatists), ch. 2, sec. 10, cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, line 19431: "as they said in the course of the conference that the true Church must necessarily be the one which suffers persecution, not the one inflicting it".
- senses.informational: "The positive counterpart to every refusal" to "to our refusals" (stretch, universal); "the visible evidence" to "the visible proof" (record-talk).
- sources: new entries don.source.acta-saturnini-abitinian-martyrs (ch. XIX, lines 2254-2284) and don.source.augustine-correction-of-the-donatists (ch. 2, sec. 10, line 19431), each with license public-domain copied from existing entries (4 and 3 of them).
- use_note.status reviewed to provisional.

## Checked and left as it is
- plain_meaning: fair synthesis (Acta ch. XIX; Passio Donati ch. IX "omnis Ecclesia Dei confessa ... coronata est", lines 541-544).
- senses.personal: "One side had the emperor's favor. The other had its dead." Fair (Passio Donati ch. II, "regali amicitia muneribusque terrenis", lines 304-305).
- quick_meaning, use_note.means, false_friend[0-1]: fair.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Built from Doc_06 SS1 entry 012 (Tier 2; full depth deliberately carried inside the Martyr/Martyrdom Tier-1 entry rather than promoted). Slug uses the Latin form for id stability; world_word keeps the English, since no fixed Latin title is quoted anywhere in the build.
```

## Not settled
- The Acta Saturnini source record marks the text's transmission as contested (Donatist or Catholic); the evidential sentence does not call these acts ours. The project lead may wish to confirm the new citation at that record's confidence.
- confidence.divergence_note still says "no vendored passage in this build quotes a fixed Latin title"; unvoiced build field, now outdated.
- The Frend entry stays (waiver count unchanged).

## Round 1 review fixes

- Part 4 review: PASS. Applied matter 17 of the brief (Acts of Saturninus marked Contested in its source record, lines 12-13 and 30-32: "whether the surviving text is a Donatist or a Catholic transmission is not settled"). `senses.evidential`: OLD "The acts of the Abitina martyrs teach it." NEW "The acts of the Abitina martyrs teach it, though we cannot be sure their teller was one of us." Passage for the rest of the sentence unchanged: cic/texts/monumenta-vetera-donatistarum-303-340_migne-pl8.txt, ch. XIX, lines 2282-2283 ("Ecclesiam martyrum et conventicula traditorum").
- Left for the lead: whether a Contested, named-not-rechecked source may carry an emic `evidential` line; `confidence.divergence_note`.
- Gates: records don PASS; regate don PASS; m1_world checks 0 findings. YAML parses.
