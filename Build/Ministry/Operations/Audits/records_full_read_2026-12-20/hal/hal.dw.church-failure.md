# hal.dw.church-failure: full read

Sentences read: 19 | supported+fair: 14 | stretch: 1 | unsupported: 1 | contradicted: 1 | false limit: 0 | rests on unvendored/editor: 1 | changed: 4 | held: 0

Line numbers are in `cic/texts/npnf206_jerome-principal-works.xml` unless another file is named.

## Changes

1. `text`. OLD: "And he suffered the same in return: driven out of Rome by slander, as he told it, and at the end burned out of his own buildings by other Christians." NEW: "And he suffered the same in return. He was driven out of Rome by slander, as he told it. At the end our women told of fires and killings in our district, and he wrote that the attacks of heretics had destroyed all our house's goods." Class: rests on the editor's headnote ("pillaged and partially burned", Ep. 135 headnote 28391-28394, world file shape (a)); "burned out of his own buildings" is in no ancient text. Passages: Ep. 137 (Innocent to John), lines 28468-28470: "The holy virgins Eustochium and Paula have deplored to me the ravages, murders, fires and outrages of all kinds, which they say that the devil has perpetrated in the district belonging to their church"; Ep. 139 (To Apronius), lines 28596-28600: "As for our house, so far as fleshly wealth is concerned, it has been completely destroyed by the onslaughts of the heretics". "By other Christians" became "heretics", Jerome's own word. Locus of `hal.source.attack-letters-416` now names Ep. 137 and Ep. 139.
2. `tensions[0]`. OLD: "the record's honesty about failure is itself mostly one combative man's honesty about OTHER people's failures - his own are documented chiefly by his enemies, and the corpus keeps both". NEW: "our honesty about failure is mostly one fierce man's honesty about the faults of OTHER people. His own faults are told mostly by his enemies, and we keep both". Class: record-talk ("the record", "documented", "the corpus"; OG-41). Content unchanged.
3. `use_note.not_for[0]`. OLD: "a claim that Jerome confessed his own faults; chiefly his enemies tell of them". NEW: "a claim that Jerome owned his harshness toward opponents as a fault; chiefly his enemies tell of it". Class: contradicted guard. Jerome does confess faults of his own: Ep. 22 sec. 7, lines 5631-5633 ("I do not blush to avow my abject misery"); sec. 30, lines 6466-6467 ("miserable man that I was, I would fast only that I might afterwards read Cicero"). What he does not own as a fault is his harshness: Apology Bk I sec. 11 (npnf203 51566-51569) answers "if I am a little too sharp upon heretics ... You should rejoice in my invectives".
4. `sources`: new entry `hal.source.jerome-ep127`, sec. 10. The kept sentence "Our own people used the church's power against Christians who disagreed with them." had no exact passage among the record's loci. Ep. 127 sec. 10, lines 26271-26286: "She it was who originated the condemnation of the heretics. She it was who furnished witnesses ... She it was lastly who called on the heretics in letter after letter to appear in their own defence. They did not indeed venture to come ... they let the case go against them by default". The same section, lines 26278-26279, names the books On First Principles "'improved' by the hand of the scorpion", which ties the scorpion of the Ezekiel preface to the translator of that work in Jerome's own words. Class: locus correction, no wording change. Also the `hal.source.jerome-apology-rufinus` locus now names Book I sec. 11.

## Checked and left as it is
- "Our churches had clergy who chased fine clothes, women's company, and gifts, and we said so in sharp writing." Ep. 22 sec. 28, lines 6366-6387 ("seek the presbyterate and the diaconate simply that they may be able to see women with less restraint. Such men think of nothing but their dress ... begs or rather extorts it from the owner"). Supported.
- "Our scholar went after his opponents in print without mercy." Fair synthesis of the Apology against Rufinus (npnf203 vi.xii).
- "He told his critic to rejoice in his sharp attacks on heretics." Apology Bk I sec. 11, npnf203 lines 51566-51569. Supported.
- "He wrote a preface that seems to mock a former friend after the man had died." Ezekiel Commentary, Preface to Book I (vii.iv.x), lines 47990-48001: "the scorpion lies beneath the ground with Enceladus and Porphyrion, and the many-headed Hydra has at length ceased to hiss at us". The editor's note names Rufinus, but Jerome's own Ep. 127 sec. 10 (above) and Rufinus's own Apology (his translation of On First Principles) let the identification be pieced together; "seems" keeps it a reading. Fair; left.
- "driven out of Rome by slander, as he told it": Ep. 45 sec. 2, lines 8605-8607 ("I am said to be an infamous turncoat, a slippery knave, one who lies and deceives others by Satanic arts"). Supported as Jerome's own account.
- "We can only report that the wounds Christians dealt each other were real, that we dealt some and took some, and that we never pretended the church was clean." Fair synthesis.
- `positions`, `means`, `not_for[1]`, `not_for[2]`: fair.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
F3-personal answer-ground for the church-failure and power questions. The
protected-people-who-caused-harm modern framing has no direct ancient
parallel in this record; the witness answers from the failures the record
actually holds, and the non-judgment discipline (never evaluating the
asker) is a voice-build matter carried at the demonstration stage, not
here.

The text is written at the register bar: short sentences, everyday words; every claim, name, and reviewed constraint holds.
```

## Not settled
- Records outside this set still say the house was burned: `hal.dw.suffering` text ("partly burned by fellow Christians") and its locus ("their own house burned").
- `use_note.status` set from reviewed to provisional.

## Round 1 review fixes

Review file: `hal_full_read_review_round1_part1_2026-12-20.md` unless another part is named. Where these entries differ from the sections above, these are later and stand.

1. Part 1 finding 1 (also raised in parts 6 and 8), `text`. Applied as worded. OLD: "He was driven out of Rome by slander, as he told it." NEW: "He left Rome under slander, as he told it." Passages: Ep. 45 sec. 2, `cic/texts/npnf206_jerome-principal-works.xml`, lines 8605-8607 ("I am said to be an infamous turncoat, a slippery knave, one who lies and deceives others by Satanic arts"); sec. 6, lines 8695-8697 ("as I go on board, overwhelmed with grief and tears"); Jerome, Apology Book III sec. 22, `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`, from line 55428 ("In the month of August ... I went on board ship at the port of Rome, choosing my own time").
2. `sources`, `hal.source.jerome-ep45` locus. OLD: "Ep. 45 (Jerome's account of leaving Rome)". NEW: "Ep. 45 secs. 2, 6 (Jerome's account of leaving Rome under slander; I am said to be an infamous turncoat; as I go on board)". Same passages.
3. Part 1 finding 2, `tensions[0]`. Applied as worded. OLD: "His own faults are told mostly by his enemies, and we keep both". NEW: "His own faults are told mostly by his enemies". The tellers are Rufinus and Palladius; the community did not keep their books, and "keep both" speaks as an archive.
4. Rulings: the scorpion sentence and the attack sentence are fair as they stand; no change. Ep. 137 (28468-28474) and Ep. 139 (28596-28600) bear out "fires and killings in our district" and the loss of "our house's goods".
