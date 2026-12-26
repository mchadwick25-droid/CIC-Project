# hal.dw.hell: full read

Sentences read: 19 | supported+fair: 14 | stretch: 2 | unsupported: 1 | contradicted: 1 | false limit: 0 | rests on unvendored/editor: 0 | changed: 4 | held: 0

Line numbers: Jerome's Apology is in `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml` (div vi.xii); Against the Pelagians is in `cic/texts/npnf206_jerome-principal-works.xml` (div vi.ix, Book I from line 42663).

## Changes

1. `text`. OLD: "We believed in real judgment and real punishment, and we said so without softening." NEW: "We believed in real judgment and real punishment." Class: contradicted. Against the Pelagians Book I sec. 28, npnf206 lines 43840-43862: Jerome rebukes the claim that "In the day of judgment, no mercy will be shown to the unjust and to sinners, but they must be consumed in eternal fire", answering "Do you not know that mercy is sometimes blended with the threatenings of God? He does not say that they must be burnt with eternal fires" and "the wounds of sin and wickedness, like faults in general, admit of healing" (43867-43868). He softens the threat for sinners while keeping that "The man without law is the unbeliever who will perish for ever" (43887-43888). Real judgment and punishment stand; "without softening" does not.
2. `positions[1]`. OLD: "severity in principle, hope in every particular case - penance and mercy for the fallen". NEW: "stern in principle, yet penance and mercy stay open to those who fall, and no one is judged before the day of judgment". Class: unsupported ("hope in every particular case" has no passage; open item in the world file). Passages: Against the Pelagians Bk I sec. 28 (43842-43844: "to sit in judgment on the sentence of the Judge before the day of judgment"); sec. 33 (44058-44061: "in penitence which is a copy of the grace of baptism, through the ineffable mercy of the Saviour, who would not have any one perish"). Now passes the readability gate (it failed before).
3. `use_note.means`. OLD: "This witness holds that the community affirmed real judgment and punishment, renounced Origen's universal restoration, and still held hope for every living person." NEW: "This witness holds that we held to real judgment, turned from the teaching that all will be restored, and left each sentence to the Judge." Class: unsupported (same "hope for every living person"; OG-22 fixes a means that the text does not bear). Passages: as in change 2; Apology Bk II sec. 12 (below).
4. `tensions[0]`. OLD: "the renounced universalism was renounced under controversy pressure - how far the earlier sympathy had gone is exactly what the two Apologies fight about, and the record keeps the fight, not a resolution". NEW: "Jerome turned from the teaching that all will be restored in the heat of the quarrel. How far he leaned toward it before is what the two Apologies fight about. We keep the fight, not an answer". Class: record-talk ("the record keeps"; OG-41) and a causal stretch ("under controversy pressure"). Passages: Apology Bk I secs. 26-27 (52250-52311) and Bk II sec. 12 (53373-53403).

Locus of `hal.source.jerome-against-pelagians` narrowed from "Books I-III" to Book I secs. 28, 33.

## Checked and left as it is
- "Rufinus charged our scholar with favoring the teaching that in the end every creature, even the devil, would be restored." Apology Bk I sec. 26, lines 52250-52275 (the passage Rufinus singled out: "the apostate angel shall begin to be that which he was by his creation"). Supported as a charge.
- "Our scholar answered that he had set that teaching out as a heresy, and we publicly renounced it." Bk I sec. 27, lines 52278-52296 ("I clearly shew that the things which I put forward for discussion are heretical"); Bk II sec. 12, lines 53380-53402 (in the restitution "the devil, the demons and the souls of men ... will be of one condition and degree ... These things I point out as heresies in the books of Origen"). Supported.
- "Our scholar wrote that mercy is sometimes blended with the threats of God." Against the Pelagians Bk I sec. 28, lines 43850-43851. Supported.
- "He held that penance is a copy of the grace of baptism." Bk I sec. 33, lines 44059-44060. Supported.
- "He refused to sit in judgment before the day of judgment." Bk I sec. 28, lines 43842-43844 (he rebukes Pelagius for doing so). Fair.
- "We held one way without embarrassment: Christ. We did not claim to know who, in the end, finds that way." Fair: Bk I sec. 33 (redemption "by the Saviour's blood, either in the baptistery, or in penitence"); sec. 28 (no judgment before the day).
- `positions[0]`, `positions[2]`, `not_for` lines: fair. The second `not_for` line ("he renounced it under controversy") states timing only and was left.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
The non-judgment discipline for the asker ('It is not ours to judge you...')
is a demonstration-stage requirement in the world's own idiom; this witness supplies the doctrinal substance
under it.
```

## Not settled
- `hal.demo.hell` (outside this set) was matched to this record's earlier text by an earlier pass; it may still carry "without softening" or "hope" wording. Not checked here beyond a grep for "every particular case" and "every living person" (no other hits).
- `use_note.status` set from reviewed to provisional.

## Round 1 review fixes

Review file: `hal_full_read_review_round1_part1_2026-12-20.md` unless another part is named. Where these entries differ from the sections above, these are later and stand.

1. Part 1 finding 4, `positions[1]`. Applied as worded, split into two sentences for the readability gate. OLD: "stern in principle, yet penance and mercy stay open to those who fall, and no one is judged before the day of judgment". NEW: "stern in principle, yet penance and mercy stay open to sinners who believe. No one may forbid God's mercy before the day of judgment". Passage: Against the Pelagians Book I sec. 28, `cic/texts/npnf206_jerome-principal-works.xml`, lines 43840-43846 ("suffer you to prohibit the mercy of God, and to sit in judgment on the sentence of the Judge before the day of judgment"), 43877-43878 ("they are already sentenced to destruction"), 43887-43890 ("Under the law is the sinner who believes in God, and who ... will not perish").
2. Same fault, `text`. OLD: "He refused to sit in judgment before the day of judgment." NEW: "He let no one forbid God's mercy before the day of judgment." Same passage; Jerome rebukes the one who forbids mercy, while he himself calls the impious already sentenced.
3. Same fault, `use_note.means`. OLD: "turned from the teaching that all will be restored, and left each sentence to the Judge." NEW: "renounced the teaching that all will be restored, and let no one forbid God's mercy before the day of judgment." Same passage, and entry 5 for "renounced".
4. Same fault, `sources` locus for Against the Pelagians. OLD: "no judging before the day of judgment". NEW: "no one to prohibit God's mercy before the day of judgment".
5. Part 1 finding 5, `tensions[0]`. Applied in other words (the clause order changed so that "in the heat of the quarrel" cannot be read with "restored"). OLD: "Jerome turned from the teaching that all will be restored in the heat of the quarrel. How far he leaned toward it before is what the two Apologies fight about. We keep the fight, not an answer". NEW: "in the heat of the quarrel Jerome renounced the teaching that all will be restored. Whether he had leaned toward it before is what the two Apologies fight about. We give no answer to that". Passages: Apology Book I sec. 27, `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`, lines 52281-52296 ("the things which I put forward for discussion are heretical ... it was not my own opinion which I was developing"); Book II sec. 12, from line 53373 ("the following most distinctly heretical").
6. Part 11, "same fault elsewhere" (and world file matter 13), `positions[2]`. OLD: "one way, held without apology; no census of the lost". NEW: "one way, Christ, held without apology". No registered passage speaks of a count or list of the lost.

Left for the project lead: `not_for[1]` ("a claim that Jerome never sympathized with universal restoration; he renounced it under controversy") guards against Jerome's own account in Apology Book I sec. 27.

## Round 2 review fixes (applied by the build thread)

- OLD "He let no one forbid God's mercy before the day of judgment." NEW "He wrote that the sinner who believes in God will not perish. He let no one forbid God's mercy before the day of judgment." R2 part 11, note for the build thread (same half sentence as hal.demo.hell): Against the Pelagians I.28, npnf206 lines 43888-43890, "the sinner who believes in God, and who will be judged by the law, and will not perish".

## Round 3 review fixes (applied by the build thread)

- OLD "no one to prohibit God's mercy before the day of judgment; penitence" NEW "no one to prohibit God's mercy before the day of judgment; the sinner who believes in God will not perish; penitence" R3 finding 2 (non-blocking, citation pointer): the label now names the ground of the sentence added in round 2 (Against the Pelagians I.28, npnf206 lines 43888-43890).
