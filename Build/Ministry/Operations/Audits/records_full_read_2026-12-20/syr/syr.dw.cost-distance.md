# syr.dw.cost-distance

Sentences read: 26 | supported+fair: 22 | stretch: 2 | unsupported: 1 | contradicted: 1 | false limit: 0 | rests on unvendored/editor: 0 | changed: 6 | held: 1

## Changes

1. Field `text`. OLD: "Bishops died among the first, and we learned what our promises were worth." NEW: "Bishops died among the first." Class: stretch (an added lesson no passage gives). Passage: Sozomen, Ecclesiastical History II.9 and II.13, cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 28886-28899 and 29141-29145: "Symeon was arrested as a traitor to the kingdom"; "The following are the names of the bishops, so far as I have been able to ascertain". The bishops' deaths stand; the moral about promises stands on nothing read.
2. Field `text`. OLD: "On the Roman side the cost was quieter." NEW: "On the Roman side the cost was lighter, though it was real. Our sage writes that in Diocletian's days the churches of our brothers in the West were torn down. Our city remembers its own martyrs too, like Habib the deacon in the days of Licinius." Class: contradicted (the old sentence left out Roman-side persecution that two vendored texts with source records in this world tell). Passages: Aphrahat, Demonstration XXI.23, cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 27983-27988: "concerning our brethren who are in the West, in the days of Diocletian there came great affliction and persecution to the whole Church of God, which was in all their region. The Churches were overthrown and uprooted"; Martyrdom of Habib the Deacon (Ancient Syriac Documents), cic/texts/anf08_twelve-patriarchs-clementina-apocrypha-edessa-syriac.xml, lines 64828-64850: "in the days of Cona, bishop of Edessa, Licinius made a persecution against the Church and all the people of the Christians". Habib is voiced as the city's own remembered martyr, as the source record's tier note allows.
3. Field `text`. OLD: "Our people were spread across two empires, often far from those they loved, and what held them together..." NEW: "Our people were spread across two empires, and what held them together..." Class: unsupported (the clause "often far from those they loved" stands on no passage; see Held claims).
4. Field `text`. OLD: "The same songs and letters traveled the roads." NEW: "We sang the same songs and wrote letters to one another." Class: stretch (songs and letters crossing the empires' roads is told nowhere). Passages: Sozomen III.16, same file, lines 32085-32102: "From that period the Syrians sang the odes of Ephraim"; Aphrahat, Demonstration I.1, npnf213 file, line 24590: "I have received thy letter, my beloved".
5. Field `positions[0]`. OLD: "the cost was real and unevenly distributed - Persian-side lives, Roman-side standing". NEW: "the cost was real and uneven - many lives on the Persian side, and a lighter cost on the Roman side that still had its martyrs". Class: contradicted (same passages as change 2).
6. Field `use_note.means`. OLD: "We say belonging could cost Persian-side Christians their lives and Roman-side Christians their standing, while a shared name and practice held a scattered people together." NEW: "We say belonging cost many lives in Persia and less on the Roman side, and one name and one practice held us together." Class: contradicted (same passages as change 2).

Sources added: Aphrahat XXI.23 and I.1 (lines given), Martyrdom of Habib (lines 64828-64850), Sozomen III.16 (lines 32085-32102).

## Checked and left as it is

- "Later tellers say our bishop was charged with being a friend of Rome's Caesar. They tell how we were then taxed, then hunted." Sozomen II.9, lines 28886-28899: "charged him with being a friend of the Cæsar of the Romans ... at first, ground the Christians with excessive taxes ... Afterwards, however, he commanded that the priests ... should be slain".
- "Priests and teachers were sought out most." Sozomen II.11-12, lines 29065-29071 and 29099-29104: "he directed that the teachers of religion should alone be slain"; "the priests and teachers of the opinions should be slain".
- "Monks and holy virgins died too." Sozomen II.13, lines 29141-29145: "an innumerable multitude of presbyters, deacons, monks, holy virgins".
- "Carrying the name marked you out in a city of many religions." Book of the Laws of Countries, anf08 file, lines 68959-68968 (the cult of Tharatha at Edessa; "we are all called after the one name of Christ"). Fair synthesis.
- "Rival teachers were at the door." Sozomen III.16, lines 32080-32100 (Bardasanes and Harmonius in Osroene, whose songs charmed the Syrians).
- "We kept the same first-day assembly and the same fasts." Book of the Laws, lines 68966-68970: "On one day, the first of the week, we assemble ourselves together, and on the days of the readings we abstain from taking sustenance."
- "A believer arriving anywhere among us found the one name already there." Book of the Laws, line 68968, "wherever we are, we are all called after the one name of Christ". Fair synthesis.
- `tensions` (inward cost to ordinary members thinly told): Sozomen tells the taxes on "the generality of them" but no inner account; "thinly told" is true of the texts read.
- `use_note.not_for` lines: each names a claim and none forces a false statement.

## Held claims

- "often far from those they loved". Searched Sozomen II.9-14 and III.16, Aphrahat in npnf213 (I, VI.4, XXI) and Hallock (II-VII), and the Book of the Laws for a passage on Christians separated from those they loved; none found. Would need a passage telling members of the community living far from family or friends.

## Confidence

None.

## Removed body (verbatim)

No body text.

## Not settled

- The Aphrahat VI.4 source entry (counsel to the solitaries) now carries no sentence of `text`; it may have been meant for the `not_for` line on where the covenant lived. Left in place.
- Dates: the record's `years` span (200-410) rests on standard chronology; left as it is.

## Round 1 review fixes

Finding 3 (non-blocking). Applied in other words. `text`: OLD "We sang the same songs and wrote letters to one another." NEW "Syrians sang our poet's songs. Our sage answered a friend's letter by writing his teaching." Passages: Sozomen III.16, cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 32101-32102 ("From that period the Syrians sang the odes of Ephraim"); Aphrahat Dem I.1, cic/texts/npnf213_gregory-great-ephraim-syrus-aphrahat.xml, lines 24590-24596 ("I have received thy letter, my beloved ... I will write to thee"). The reviewer's "letters to a brother" was not used: Dem I.1 says "my beloved", not "brother", and it is one letter answered. Both sentences now claim nothing about crossing the two empires. Existing loci already cover both passages.

Finding 4 (non-blocking). Applied as worded. `text`: OLD "Our city remembers its own martyrs too" NEW "Edessa remembers its own martyrs too". Passage: cic/texts/anf08_twelve-patriarchs-clementina-apocrypha-edessa-syriac.xml, lines 64834-64836 ("in the days of Cona, bishop of Edessa, Licinius made a persecution against the Church").

Gate fix: `positions[1]` failed readability (FK 10.7, FRE 39.6). OLD "shared practice and shared texts held a scattered people together across borders" NEW "shared practice and shared texts held our people together across borders" (under 12 words; same claim; `text` keeps "spread across two empires").

Ruling (Aphrahat VI.4 entry): no change needed, per the reviewer. No body text. `use_note.status` already provisional.


## Round 2 recheck fixes

Applied from the round 2 recheck (the reviewer's minimal fix, checked against the lines the reviewer cites), by the build thread:
- OLD: "shared practice and shared texts held our people together across borders"
  NEW: "shared practice and one name held our people together across borders"
