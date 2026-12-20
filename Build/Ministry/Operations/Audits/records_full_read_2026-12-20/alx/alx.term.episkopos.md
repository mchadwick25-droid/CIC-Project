# alx.term.episkopos: full read

Sentences read: 16 | supported+fair: 10 | stretch: 0 | unsupported: 0 | contradicted: 6 | false limit: 0 | rests on unvendored/editor: 0 | changed: 7 | held: 0

The six contradicted sentences are one fault repeated: the record said the bishop's office was not about clergy or finances ("not budgets or buildings", "not a manager of clergy and finances"). Athanasius's Apologia contra Arianos shows the bishop of Alexandria deciding who served as presbyter and handling the corn given for widows.

## Changes

1. `plain_meaning`. OLD: "Not a church manager. The bishop governs..." NEW: "More than a church manager. The bishop governs..." Class: contradicted (see passages under 3).
2. `false_friend[0]`. OLD: "a diocesan executive who manages clergy and finances". NEW: "a diocesan executive whose office is only to manage clergy and finances". Class: contradicted as worded.
3. `senses.informational`. OLD: "Episkopos means overseer, but what is overseen is formation, not budgets or buildings. The bishop guards what the community received, presides at the Eucharist, and governs the community's formation life across the year." NEW: "Episkopos means overseer. The bishop guards what the community received, presides at the Eucharist, and sets the community's yearly fast and feast. He also saw to who served as presbyter, and to gifts for the poor, such as the corn given for widows. He was more than the keeper of those goods and offices."
   - "not budgets or buildings": contradicted. Apologia contra Arianos 18 (the Egyptian bishops' letter), cic/texts/npnf204_athanasius-select-works-letters.xml, lines 22753-22757: "A quantity of corn was given by the father of the Emperors for the support of certain widows, partly of Libya, and partly certain out of Egypt. They have all received it up to this time, Athanasius getting nothing therefrom, but the trouble of assisting them." Clergy: Apologia 11, lines 22506-22510: "Ischyras, who was never appointed to his office by the Church, and when Alexander admitted the Presbyters that had been ordained by Meletius, he was not even numbered amongst them."
   - "presides at the Eucharist": supported, now given its passage. Apologia 11, lines 22496-22498: "this belongs only to those who preside over the Catholic Church, for to you only it appertains to administer the Blood of Christ, and to none besides."
   - "governs the community's formation life across the year" reworded to "sets the community's yearly fast and feast" (same claim, plainer, with a passage): Festal Letter 2 (for 330), section 8, lines 65106-65113: "We begin the fast of forty days on the 13th of the month Phamenoth ... let us begin the holy Paschal week ... let us add to these the seven weeks of the great Pentecost."
4. `senses.translational`, last sentence. OLD: "He was not the manager of an institution." NEW: "He also cared for its clergy and its poor, but he was more than the manager of an institution." Class: contradicted (same passages).
5. `quick_meaning`. OLD: "Not an administrator. The bishop governs formation, not budgets." NEW: "More than an administrator. The bishop leads formation and guards the faith." Class: contradicted (same passages).
6. `use_note.means`. OLD: "The episkopos was the governor of the community's formation and guardian of what it received, not a manager of clergy and finances." NEW: "The bishop led how the people were formed and kept the faith they received, more than he ran clergy and goods." Class: contradicted (same passages); also reworded for readability.
7. `use_note.not_for[0]`. OLD: "describing the bishop as a diocesan executive". NEW: "describing the bishop as only a diocesan executive". Class: contradicted as worded (a guard that would have the voice deny the bishop's charge of clergy and goods).
8. `sources`: added `alx.source.athanasius-apologia-contra-arianos` (11 and 18) and a Festal Letter 2 entry, with exact lines.
9. `use_note.status`: reviewed to provisional.

## Checked and left as it is
- `senses.evidential`: supported. Festal Letters set the yearly fast and Easter (Letter 2, above). De Decretis guards the Nicene confession (the record's existing locus 19-20; not re-cited). Clement, Stromateis VI.13, cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 47889-47892: "the grades here in the Church, of bishops, presbyters, deacons, are imitations of the angelic glory".
- `senses.personal`: supported; the quoted span matches anf02 lines 47856-47866 once the translator's interleaved notes are set aside (it was not changed).
- `use_note.not_for` lines 2 and 3: claims, fair.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
The personal sense matches what Stromateis VI.13 argues: "Such an one is
in reality a presbyter of the Church... not as being ordained by men, nor
regarded righteous because a presbyter, but enrolled in the presbyterate
because righteous" (anf02, Book VI ch. XIII, lines 47856-47867) - said of
those who "lived perfectly and gnostically according to the Gospel"
(lines 47854-47855), and not of how church offices were filled. The associated evidential claim about "the grades here
in the Church" matches alx.quote.the-grades-here-in-the-church.
```

## Not settled
- `senses.evidential` and `senses.personal` were not changed; `senses.evidential` still fails the readability floor (FK 23.0). No content fault.
- Dates: `use_note.not_for[2]` says "fourth-century"; it rests on the standard chronology. Left as it is.

## Round 1 review fixes

Review: alx_full_read_review_round1_part4_2026-12-20.md.

- Finding 5 (consistency), `senses.informational`. Old: "He also saw to who served as presbyter, and to gifts for the poor, such as the corn given for widows." New: "In Athanasius's day the bishop also saw to who served as presbyter, and to gifts for the poor, such as the corn given for widows." Applied as worded. Passages: cic/texts/npnf204_athanasius-select-works-letters.xml, Apologia contra Arianos 11, lines 22506-22510 "when Alexander admitted the Presbyters that had been ordained by Meletius"; 18, lines 22753-22757 "Athanasius getting nothing therefrom, but the trouble of assisting them". Reason: the record's own `not_for` forbids projecting the fourth-century role onto Clement's time.
- Same fault repeated, `senses.translational`. Old: "He also cared for its clergy and its poor, but he was more than the manager of an institution." New: "In Athanasius's day he also cared for its clergy and its poor, but he was more than the manager of an institution." Same passages.
- Readability: informational FK 8.4, FRE 60.8; translational FK 7.5, FRE 62.5.
