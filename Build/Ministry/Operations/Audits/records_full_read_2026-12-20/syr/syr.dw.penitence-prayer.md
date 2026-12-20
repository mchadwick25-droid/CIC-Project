# syr.dw.penitence-prayer

Sentences read: 19 | supported+fair: 15 | stretch: 1 | unsupported: 1 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 0 | changed: 4 | held: 0

## Changes
1. text. OLD: "The only fatal mistake is hiding the wound until it gets worse." NEW: "The deadly mistake is hiding the wound until it gets worse." Class: STRETCH ("only"). Decides: Aphrahat, Demonstration VII, cic/texts/aphrahat_demonstrations-2-7_hallock1932.txt, line 40 (VII.3, "gangrene comes to the wound of him who is ashamed to show it") and line 42 (VII.5). The same Demonstration names other dangers: line 43 (VII.6, a second wound in the scar is hard to heal) and line 62 (VII.25, "there is one who confesses his sin, and penitence is not given to him").
2. text. OLD: "And we kept praying, answering that God's faithfulness is longer than one generation's rescue." NEW: "Our sage answered them. God's own people, he said, were persecuted for many years before they were delivered. And the persecuted receive a great reward." Class: UNSUPPORTED (the old wording is not the sage's answer). Decides: Demonstration XXI.7-8, cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 27604-27640: "As to those that reproach us (saying):- 'Ye are persecuted and are not delivered,' let them be ashamed themselves, that at every time they have been persecuted, even for many years before they were delivered" and "I will instruct thee about the persecuted, that they have received a great reward".
3. positions[2]. OLD: "unanswered prayer was a lived, named question - met with endurance, not explanation". NEW: "prayer that seemed unheard was a real question to us; we endured it, as God's people of old waited many years to be set free". Class: FALSE LIMIT ("not explanation": Demonstration XXI is a long reasoned answer, lines 27419-27994).
4. use_note.means. OLD: "Aphrahat teaches penitence as medicine, confession as showing a wound to a physician bound to mercy and secrecy, and unanswered prayer under persecution as endured, not explained." NEW: "We say penitence is medicine, a wound shown to a healer who keeps it secret, and we bore unheard prayer as the saints of old bore it." Class: FALSE LIMIT (same as 3); also brought under the readability gate (old FK 18.1, new 9.8).
5. sources: VII and XXI loci given exact lines.
use_note.status reviewed to provisional.

## Checked and left as it is
- Everyone wounded: VII.1, Hallock line 38 ("there is no other of the sons of Adam who, descending into the contest, has not been smitten").
- The physician must not turn you away or publish: VII.4, line 41 ("you should not withhold healing ... when he has revealed to you do not publish it").
- The healed fighter returns: VII.3, line 40 ("again returns to go down into the conflict").
- The taunt to our faces: XXI.1, npnf213 lines 27419-27431.
- "We did not pretend the silence away. We endured inside it.": fair synthesis.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
F4-P: Dem VII's penitence teaching verified verbatim (the wound,
the physician, the no-publishing rule, the return to battle);
Dem XXI.1's taunt verified. Companion quote:
syr.quote.aphrahat-medicine-penitence.

Written in short sentences, at the approved register level, with all claims and hedges kept.
```

## Not settled
- The tensions line says "techniques for quieting the mind are not this world's own idiom". Not contradicted by what I read, but Demonstration VI (npnf213 lines 25848-25852) praises the one who will "sit alone and be silent"; the lead may want to judge whether that bears on the line.

## Round 1 review fixes

- Finding 4 (blocking, stretch): applied in other words. `positions[2]` OLD "prayer that seemed unheard was a real question to us; we endured it, as God's people of old waited many years to be set free" NEW "prayer that seemed unheard was a real question to us; our sage said the persecuted of old won a great reward". Reviewer's wording kept "waited long"; I dropped it, because the "waited many years" line (cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, XXI.7, lines 27604-27606, "they have been persecuted, even for many years before they were delivered") is said of the taunters' own people, while the reward line (XXI.8-9, lines 27635-27642, "the persecuted, that they have received a great reward ... Jacob was persecuted ... Joseph was persecuted") is said of Jacob, Joseph and the rest; joining them would repeat the fault.
- Same fault in `use_note.means`: OLD "We say penitence is medicine, a wound shown to a healer who keeps it secret, and we bore unheard prayer as the saints of old bore it." NEW "We say penitence heals the wound we show, and we bore unheard prayer, holding that the persecuted win a great reward." ("as the saints of old bore it" carried the same added model link.) The healer's secrecy is dropped from `means` only, to pass readability as one sentence; it stays in `text` and `positions[0]`.
- Finding 9 (non-blocking): applied as worded. `text` OLD "God's own people, he said, were persecuted for many years before they were delivered." NEW "Their own fathers, he said, were persecuted for many years before they were delivered." Passage: lines 27604-27606 (above) and 27615-27631, "In vain have I smitten your sons, for they did not accept chastisement"; line 27637, "the Jew reproached the children of our people".
- Locus for XXI extended: "and were chastised because they did not amend ... as Jacob and Joseph" (lines 27604-27640, unchanged range).
- Ruling on `tensions` "techniques for quieting the mind": fair; no change.
- Gate readability (m1_world): `positions[0]` OLD "penitence is medicine, confession is showing the wound, and the healer is bound to mercy and confidence" NEW "penitence is medicine; to confess is to show the wound; the healer must not refuse healing or tell what he sees" (Hallock VII.4, cic/texts/aphrahat_demonstrations-2-7_hallock1932.txt line 41, "you should not withhold healing ... when he has revealed to you do not publish it"). `positions[1]` OLD "'restoration is real: the healed return to the community''s full life and struggle'" NEW "'healing is real: the healed go back to the full life and struggle of the church'" (VII.3, line 40, "he who is not ashamed has his wound healed, and again returns to go down into the conflict").


## Round 2 recheck fixes

Applied from the round 2 recheck (the reviewer's minimal fix, checked against the lines the reviewer cites), by the build thread:
- OLD: "XXI.1 and XXI.7-8 ("
  NEW: "XXI.1 and XXI.7-9 ("
