# alx.term.hamartia

Named in alx.dw.original-sin.notes.md: plain_meaning, quick_meaning and use_note.means rank "a wound" over "a debt owed or a law broken" (the same physician-over-courtroom ranking the revision removed; Paedagogus I.2 gives both physician and judge); false_friend "guilt before a judge who requires payment" (Clement calls the Word judge); senses.translational to be checked.

## Changes
1. Field `plain_meaning`. OLD: "The soul turned away from God and pointed at lesser goods: more a wound than only a debt owed or a law broken." NEW: "The soul turned away from God, toward lesser goods. This was more than a wrong act. It brought corruption and death, a debt that had to be paid and a sickness that needed a physician." Class: stretch (ranking wound over debt). Passages: Athanasius, De Incarnatione 5.1, cic/texts/npnf204_athanasius-select-works-letters.xml, lines 16252-16258 (div3 vii.ii.v): "men, having rejected things eternal, and, by counsel of the devil, turned to the things of corruption, became the cause of their own corruption in death". De Incarnatione 7.3-4, lines 16376-16380 (div3 vii.ii.vii): "if there were merely a misdemeanour in question, and not a consequent corruption, repentance were well enough." De Incarnatione 9.2, lines 16467-16469: "satisfied the debt by His death". De Incarnatione 20.2, lines 17012-17013: "the debt owing from all should be paid again". Clement, Paedagogus I.2, cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 18788-18790 (div4 vi.iii.i.ii): "the paternal Word is the only Pæonian physician of human infirmities, and the holy charmer of the sick soul."
2. Field `quick_meaning`. OLD: "The soul turned away from God, toward lesser goods: a wound more than only guilt for breaking a rule." NEW: "The soul turned from God toward lesser goods. It brought corruption and death, not only a broken rule." Class: stretch (same ranking). Passages: as change 1 (De Incarnatione 5.1, 7.4).
3. Field `use_note.means`. OLD: "Hamartia meant the soul turned from God toward lesser goods, more a wound than only a debt owed or a law broken." NEW: "Hamartia meant the soul turned from God toward lesser goods, which brought corruption and death and was more than a broken rule." Class: stretch (same ranking). Passages: as change 1.
4. Field `senses.translational`. OLD: "Isn't sin just breaking God's rules? This world heard something more like a wound: a soul turned away from its own life. The penalty of death was real, but the need was to be turned back, not only forgiven." NEW: "Isn't sin just breaking God's rules? Athanasius said that if it were only a wrong deed, repentance would be enough. But turning from God brought corruption and death on us. The Word paid the debt of death for all. Clement called him the physician of the sick soul, and also our judge." Class: stretch ("something more like a wound" ranking). The old last sentence did not speak of newborns, so the original-sin concern did not arise; it was rewritten to state what De Incarnatione 7 actually says. Passages: De Incarnatione 5.1, 7.4, 9.2, 20.2 (as change 1); Paedagogus I.2, lines 18744-18745: "He alone is judge, because He alone is sinless", and lines 18788-18790 (physician).
5. Field `false_friend[1]`. OLD: "guilt before a judge who requires payment" NEW: "a broken law and nothing more, with no corruption to heal". Class: false limit (it denies a frame the texts use: Clement calls the Word judge, Paed. I.2, lines 18744-18745; Athanasius says the debt owing from all had to be paid and the Word satisfied it by his death, De Incarnatione 9.2 and 20.2). The new line names what De Incarnatione 7.4 rules out (a mere misdemeanour with no consequent corruption).
6. Field `use_note.not_for[1]`. OLD: "framing it as guilt before a judge who requires payment" NEW: "a claim that our teachers spoke of sin only as a debt or a broken law". Class: false limit (same as change 5).
7. `sources`: added `alx.source.athanasius-de-incarnatione` (5, 7, 9, 20 with exact lines) and `alx.source.clement-paidagogos` (I.2 with exact lines). Existing entries untouched.
8. `use_note.status`: reviewed -> provisional.

## Checked and left as it is
- `senses.personal` and `false_friend[0]`, `use_note.not_for[0]` and `[2]`: not named; left.

## Held claims
None.

## Confidence
None changed.

## Removed body (verbatim)
```
Imported from the old system's richer lexicon (alexlex017, "Sin / Hamartia") at Mark's direction, as a
draft, not a final version. Origen's speculative pre-cosmic account of the fall is left out - the old
record itself carries that stratum as contested (see the Fall/Descent and Nous entries), and this stays
with the broadly attested core.
```

## Not settled
- `senses.informational` (sin as an arrow turned toward lesser goods) and `senses.evidential` ("Genesis 3 and Romans 3:23 read sin as falling short of the mark; Clement's Paedagogus treats it as the soul's turning from wisdom toward lesser goods") were not named and not checked against Paedagogus I in this pass. "Lesser goods" in the rewritten fields is kept as the record's own wording; the closest located passage is De Incarnatione 5.1 ("turned to the things of corruption").


## Round 1 review fixes

Review: Build/Ministry/Operations/Audits/alx_stretch_fix_review_round1_2026-12-20.md. Each passage below was opened and read at the lines given before the change was made.

### Finding 8: applied as worded
- New `sources` entry: alx.source.athanasius-contra-gentes, Contra Gentes 3-5, cic/texts/npnf204_athanasius-select-works-letters.xml, lines 12858-12969. Passages: lines 12859-12861, "men, making light of better things, and holding back from apprehending them, began to seek in preference things nearer to themselves"; lines 12952-12953, "neither is there any cause of them at all, but only the rejection of better things"; lines 12961-12966, "so the soul too, turning from the way toward God ... has swerved from the goal of truth". This now supports the kept words "turned from God toward lesser goods" in `plain_meaning`, `quick_meaning` and `use_note.means`, which were left as they are (fair, as the review rules).

### Ruling R16: applied as worded for evidential, in other words for informational
- `senses.informational`. OLD: "The soul is like an arrow made to fly toward God; sin is the arrow turned toward lesser goods. Wrong acts are what a mis-aimed soul produces, not the condition itself." NEW: "Athanasius likened the soul to a charioteer who drives past the goal. Sin is the soul turning from the way to God, choosing things nearer to itself over better things. Wrong deeds come from this; their only cause, he said, is the rejection of better things." Class: unsupported image. The last sentence keeps the old field's point (acts flow from the condition) in the words of Contra Gentes 5, lines 12951-12953, "All of which things are a vice and sin of the soul: neither is there any cause of them at all, but only the rejection of better things."
- `senses.evidential`. OLD: "Genesis 3 and Romans 3:23 read sin as falling short of the mark; Clement's Paedagogus treats it as the soul's turning from wisdom toward lesser goods, answered by formation re-orienting desire." NEW: "Clement said whatever goes against right reason, the Word, is sin. Athanasius said the soul sins by rejecting better things and turning from the way to God." Class: stretch and misattribution. Passage: Paedagogus I.13, cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 21135-21148, "Everything that is contrary to right reason is sin ... obedience to reason—the Word—which we call faith ... whatever is done through error of reason is transgression, and is rightly called, (ἁμάρτημα) sin." New `sources` entry for Paedagogus I.13.

### Held claims (round 1)
- "answered by formation re-orienting desire" (old evidential): no passage read sets this out in Paedagogus I; dropped with the misattributed sentence.

### Confidence
None changed.

### Removed body
No body text.
