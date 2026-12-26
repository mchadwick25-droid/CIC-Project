# desert.figure.evagrius

Sentences read: 3 | supported+fair: 1 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 2 | held: 0

Spoken field: `bridge_line` (three sentences). Body emptied (pasted below).

## 1. Changes

1. `bridge_line`, sentence 1.
   OLD: "the most formally educated man our desert produced."
   NEW: "a deacon of the great city, skilled in argument against every heresy, who left it for our desert."
   Class: STRETCH (ranking, "most formally educated"; and "our desert produced" misplaces a man who came from Pontus and Constantinople). Decided by Palladius, Lausiac History XXXVIII.2, cic/texts/palladius_lausiac-history_clarke1918.txt, line 457: "he left him to the blessed Nectarius the bishop, since he was skilled in argument against all heresies. And he flourished in the great city"; XXXVIII.9, same line 457: he "went away and exiled himself in the mount of Nitria". No vendored text ranks him above every other monk in schooling.
2. `bridge_line`, sentence 2.
   OLD: "He took its raw wisdom about tempting thoughts and built it into the fullest scheme it ever wrote down."
   NEW: "He wrote for us on tempting thoughts, naming eight kinds that hold all the rest, and he taught the arts to use against the demons."
   Class: STRETCH (ranking, "fullest scheme it ever wrote down"; Cassian's Institutes V-XII and Conference V also set out the eight faults at length, npnf211). Decided by Praktikos 6, cic/texts/evagrius_praktikos_dysinger.txt, lines 187-197: "There are eight generic [tempting-] thoughts (logismoi), that contain within themselves every [tempting-]thought"; and Palladius XXXVIII.10, line 459: "he composed three holy books for monks, called Antirrhetica, in which he taught the arts to be used against demons."
   Loci added to the existing `sources` entries for desert.source.palladius-lausiac-history and desert.source.evagrius-praktikos.

## 2. Checked and left as it is

- "His own circle was scattered in a controversy that broke open only after he died." FAIR for the scattering: Palladius names Ammonius and Dioscorus with Evagrius as companions (X.6, XI.5, XII.1, XXIV.2; lines 243, 251, 257, 365: "the holy Ammonius and Evagrius and their companions"), and Socrates VI.7 (cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 17563-17690) tells how Theophilus armed the monks against "Dioscorus and his brethren" in the quarrel over Origen, and they "made their escape with great difficulty". The ordering "only after he died" is a chronology question; see Not settled.

## 3. Held claims

None.

## 4. Confidence

None changed.

## 6. Not settled

- Dates: "broke open only after he died" (bridge_line) rests on the standard chronology (Evagrius d. 399; Theophilus's action c. 400); no vendored ancient text sets the two in order. Left as it stands. `names[1]` "c. 345-399" and the whole `dates` block likewise.
- `dates.floruit` (code-like, not changed) still says "this world's most systematic participant-author and, by education, its most atypical": the same ranking taken out of `bridge_line`. Also "Kellia c. 385".
- `confidence.divergence_note` (not spoken) still says no vendored edition of the Praktikos exists; the Praktikos is now vendored (cic/texts/evagrius_praktikos_dysinger.txt). Not a spoken field; left for the project lead.
- Vendored but no source record in this world: cic/texts/palladius_dialogue-life-of-chrysostom_moore1921.txt, which may bear on the Origenist quarrel and Evagrius's circle; a possible new source record.

## 5. Removed body (verbatim)

```
Formation significance: this record's dates and biographical detail are
desert.gravity.evagrian-systematization's own generating evidence - the
eight-logismoi taxonomy, the praktike-apatheia-theoria scheme, and
antirrhesis as its applied technique are that gravity's own subject,
not restated here. What this record adds is the man behind the scheme:
uniquely educated relative to this world's own norm (Doc_01 SS4;
Doc_07 SS2), which is this build's own working explanation for why a
systematic conceptual structure emerged specifically in his writing and
nowhere else at comparable scale in this world's own c. 320s-c. 430
span.

Transmission caution, carried from desert.source.evagrius-praktikos's
own standing note: his Greek transmission is partly pseudonymous - the
Praktikos generally transmits under his own name, but Chapters on
Prayer transmits mostly under the name of Nilus of Ancyra, following the
553 condemnation well outside this world's own horizon. This record
does not treat that later condemnation, or the 399-400 Origenist
controversy his death narrowly preceded, as deciding anything about his
own standing within this world's own span - within this world's
horizon his standing is inheritance-and-unease, not condemnation, per
desert.gravity.evagrian-systematization's own honest notation, and the
full forces-level treatment of both episodes is reserved for Doc_08,
not resolved here.

Palladius ch. XXXVIII quotes his own reported speech seven times: four
in the trance-dialogue at SS5-7, three in the post-withdrawal
self-reports at SS12-13.

Doc_08: desert.force.evagrian-intensification added as a reciprocal
relation - this record's own biography is that force's own generating
evidence, per Doc_08's Transmission Specificity treatment of this
force.
```

## Round 1 review fixes

Review: desert_full_read_review_round1_part13_2026-12-20.md; part 1 names this record (Praktikos entry without a license).

- Part 1 / world brief sources check: the evagrius-praktikos entry had no `license` line. Added `license: cc-by-4.0`, as its source record gives (Dysinger's English under CC BY 4.0, rights_status line 28). No spoken field changed.
- Finding 8: `dates.floruit` ranking ("most systematic ... most atypical") left for the lead (`dates` field).
- Ruling on "His own circle was scattered in a controversy that broke open only after he died": reviewer rules leave; left as it is.
- `divergence_note` (says no vendored Praktikos exists) left for the lead. The evagrius-praktikos locus still says "consult-only"; locus not spoken, left as it is.
- Body: already empty.
