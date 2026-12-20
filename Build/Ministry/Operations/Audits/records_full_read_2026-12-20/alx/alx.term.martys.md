# alx.term.martys: full read

Sentences read: 13 | supported+fair: 9 | stretch: 1 | unsupported: 1 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 2 | held: 0

Two further sentences used forbidden record-talk ("evidence", "documented"); they are counted under stretch and unsupported above where their content also failed, and fixed with them.

## Changes

1. `senses.informational`. OLD: "The one whose testimony under trial - to prison, to death - was the community's most public evidence of what it believed; remembered by name, honored yearly." NEW: "The one who held to the faith under trial, in prison or to death, showed in public what the community believed. Such ones were remembered by name, like Leonides, the father of Origen. Later tellers speak of a day when the church kept the memory of Peter, its bishop who died a martyr."
   - "the community's most public evidence": stretch (ranking "most"; "evidence" is record-talk). Now "showed in public".
   - "remembered by name": supported; now pinned. Eusebius, Church History VI.1 ("The Persecution under Severus"), cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 32428-32433: "glorious testimonies were given everywhere by the athletes of religion. This was especially the case in Alexandria ... Among these was Leonides, who was called the father of Origen". Voiced as Eusebius's naming; Leonides is the community's own martyr.
   - "honored yearly": unsupported specific as a general claim. Searched npnf201 (Eusebius), anf02 (Clement), anf06 (Dionysius), npnf204 (Athanasius), npnf202 (Socrates), palladius_lausiac-history_clarke1918.txt for anniversary, birthday, commemoration and festival of martyrs. The only Alexandrian hit in a work with a source record here is Socrates, Church History I.15, cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 4006-4008: "The children engaged in this sport on the day in which the memory of the martyr and bishop Peter was celebrated" (Socrates telling Rufinus). Kept in that milder form, voiced as later tellers. (Sozomen II.17 in the same file says "annual festival", but Sozomen has no source record in this world; not used.)
2. `senses.evidential`. OLD: "The persecutions are documented events; the community's own discipline censured rushing on death (Clement, Stromateis IV) - witness was faithfulness under trial, not volunteering." NEW: "Persecution was real among us, and later tellers name those who died for Christ in our city. Our own teacher blamed those who rushed on death (Clement, Stromateis IV). Witness was holding fast under trial. It was not going out to seek death."
   - "documented events": record-talk; replaced with the same claim in the community's words, standing on Eusebius VI.1 above.
   - "the community's own discipline censured rushing on death": supported; now pinned. Stromateis IV.10 ("Chapter X.—Those Who Offered Themselves for Martyrdom Reproved"), anf02 lines 38881-38886: "he also who presents himself before the judgment-seat becomes guilty of his death. And such is also the case with him who does not avoid persecution, but out of daring presents himself for capture."
3. `sources`: added Stromateis IV.10, Eusebius VI.1 and `alx.source.socrates-historia-ecclesiastica` I.15 entries with exact lines.
4. `use_note.status`: reviewed to provisional.

## Checked and left as it is
- `plain_meaning`, `quick_meaning`, `use_note.means`: supported. Stromateis IV.4 ("The Praises of Martyrdom"), anf02 lines 37790-37792: one who keeps the commandments "is a witness both by life and word, in whatever way it may be released from the body".
- `senses.personal`: fair synthesis of the same IV.4 passage ("shedding faith as blood along its whole life").
- `senses.translational`: supported; the quoted span matches anf02 lines 37823-37824, and the passage is said of those "not belonging to us ... dying through hatred to the Creator" (lines 37819-37822).
- `use_note.not_for[2]` ("martyrs' interior experience, which our writings tell only thinly"): true of what was read; Eusebius VI.1-5 and Clement IV tell deeds and teaching with little of the martyrs' inner life.

## Held claims
None (the "honored yearly" claim is kept in a milder form; see change 1).

## Confidence
None.

## Removed body (verbatim)
```
Modern hearing: 'martyr complex', victimhood. World hearing: testimony.
The one formation mode attested across every stratum (the T4 gravity's
bridge), with its interior honestly thin.
```

## Not settled
None.

## Round 1 review fixes

Review: alx_full_read_review_round1_part4_2026-12-20.md.

- Finding 7 (Peter's memory outside `use_note.years` 180-215): not changed. The sentence is true (cic/texts/npnf202, Socrates I.15, lines 4006-4007, "on the day in which the memory of the martyr and bishop Peter was celebrated"); the fix the reviewer offers is widening `use_note.years` or a choice to drop it, which the reviewer sends to the project lead. Left for the lead.
