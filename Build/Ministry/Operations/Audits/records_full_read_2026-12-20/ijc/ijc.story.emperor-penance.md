# ijc.story.emperor-penance

Sentences read: 37 | supported+fair: 32 | stretch: 1 | unsupported: 2 | contradicted: 0 | false limit: 2 | rests on unvendored/editor: 0 | changed: 5 | held: 1

## Changes
1. Field `text`. OLD: "His soldiers massacred the crowd in the circus at Thessalonica - innocent and guilty cut down together, with no trial." NEW: "His soldiers massacred the people of Thessalonica - innocent and guilty cut down together, with no trial." Class: unsupported specific ("in the circus"). Passages read: Theodoret V.17, cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml lines 16499-16527 ("slew innocent and guilty together. No trial preceded the sentence ... Multitudes were mowed down"); Sozomen VII.25, cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml lines 42146-42200 (the riot began over races at the hippodrome; the emperor "commanded that a certain number of the citizens should be put to death", line 42177). Neither puts the killing in the circus.
2. Field `telling` (recorded). See "Telling changed".
3. Field `absent_detail`. OLD: "What passed between the two men beyond the letter is not recorded by either; the penance's own liturgical form and duration come from Sozomen and Theodoret, who wrote decades afterward, not from Ambrose's letter; and Theodosius's own inward state is exactly what no account we have can give. The casualty figure is Theodoret's, carried with his own hedge (\"it is said that seven thousand perished\"); the detail that Theodosius countermanded the order too late is not in the accounts we hold, and we do not tell it." NEW: "Ambrose's letter does not tell what passed between the two men at the church door. Sozomen and Theodoret tell that, and the penance's form and length, decades afterward. Theodosius's own inward state we know only as these later tellers give it. The casualty figure is Theodoret's, carried with his own hedge (\"it is said that seven thousand perished\"). Ambrose's letter says the emperor revoked his order too late, but it does not say how or when."
   - FALSE LIMIT: "the detail that Theodosius countermanded the order too late is not in the accounts we hold". Ambrose Ep. LI.6, cic/texts/npnf210_ambrose-select-works-letters.xml line 44078: "that which you yourself show by revoking it too late you consider to be grave".
   - FALSE LIMIT: "What passed between the two men ... is not recorded by either". Theodoret V.17 gives Ambrose's words at the porch (npnf203 lines 16531-16560, "Ambrosius met him outside the outer porch and forbade him to step over the sacred threshold"); Sozomen VII.25 gives his words at the gates (npnf202 lines 42161-42166).
   - STRETCH: "no account we have can give" his inward state; Theodoret gives his tears and his words to Rufinus (npnf203, V.17, "I am groaning and lamenting at the thought of my own calamity"). Reworded to say we know it only as later tellers give it.
4. `sources` locus for Ep. LI: added "the order revoked too late, §6, line 44078".
5. `use_note.status`: reviewed to provisional.

## Telling changed
OLD: "His soldiers massacred the crowd in the circus with no trial, cutting down innocent and guilty together."
NEW: "His soldiers massacred the people of the city with no trial, cutting down innocent and guilty together."
Passage: as change 1.

## Checked and left as it is
- A riot killed one of the emperor's generals: Sozomen VII.25, npnf202 lines 42169-42175 ("When Buthericus was general of the troops in Illyria ... they rose up in sedition and finally slew Buthericus"). Theodoret's own text says magistrates were stoned; the general's name there is in the editor's note only.
- Rage, reprisal, no trial, innocent and guilty, "It is said that seven thousand perished": Theodoret V.17, lines 16516-16527.
- Letter in his own hand for the emperor alone; private words over public: Ep. LI.14 ("I am writing with my own hand that which you alone may read") and LI.5 ("This vehemence of yours I preferred to commend privately").
- The quoted lines: Ep. LI.13 ("I, I say, have no cause for a charge of contumacy against you, but have cause for fear; I dare not offer the sacrifice if you intend to be present. Is that which is not allowed after shedding the blood of one innocent person, allowed after shedding the blood of many?").
- Sozomen and Theodoret say he did penance; purple laid aside; weeping in church at Milan: Sozomen VII.25 ("Theodosius publicly confessed his sin in the church, and during the time set apart for penance, refrained from wearing his imperial ornaments"); Theodoret V.18 ("lying prone upon the ground ... he besprinkled the ground with drops of tears").
- "Neither one copies only the other": fair; their details differ (Sozomen's Buthericus and the merchant; Theodoret's eight months and Rufinus).

## Held claims
- "in the circus" (text and telling). Searched Theodoret V.17-18 (npnf203), Sozomen VII.25 (npnf202), Ambrose Ep. LI (npnf210) and Paulinus, Life of Ambrose 24 (paulinus-milan_vita-ambrosii_kaniecka1928.txt, lines 4278-4300). None places the killing in the circus. Rufinus would be needed, and he is not vendored.

## Confidence
None.

## Removed body (verbatim)
```
A registry-grounded EXTENSION of the legacy Doc_09 inventory (which
carried six stories and named no story for this episode): Ep. 51 was
already a Native, licensed source (legacy Registry row 5, "Licensed
For: Strand C"), and the episode is load-bearing for two canon cells
no other story serves as directly - F4-I (discipline: how wrong was
handled and the way back), F3-P (the church confronting its own side's
power). The extension is recorded in ijc.core.imperial-juridical's
Absent Stories note. The two source layers (contemporary letter vs.
later dramatization) are held apart per this build's tier discipline.
F6-P is covered instead by
ijc.story.callinicum-synagogue (hypocrisy in the record's own hero)
and ijc.dw.women-authority-cost (a woman's authority and its
cost).

The text is written at the register bar: short sentences, everyday words; every claim, name, quote, and reviewed constraint holds.
```

## Not settled
- Dates: `text`/`telling` "In the year 390" and `use_note.means` "the 390 massacre" rest on editors' notes (npnf203 line 16515, "This was in 390"); "decades later" and "decades afterward" are spans from the standard chronology.
- The telling's first quotation, "I, I say, have no reason to charge you with defiance, but I have reason to fear," is a modernized rendering of Ep. LI.13 ("no cause for a charge of contumacy against you, but have cause for fear"). It renders the passage fairly, so under the recorded-tellings rule I left it. It does not match the vendored file word for word.
- `modern_contrast` "This world's own contemporary record is quieter" and `narrative_tier_justification` ("corroborated", "attested in the scholarship"): archivist wording; left.

## Round 1 review fixes
Review: `ijc_full_read_review_round1_part8_2026-12-20.md`.

- Finding 3 (blocking), applied as worded. `absent_detail` old: "Theodosius's own inward state we know only as these later tellers give it." New: "Theodosius's own inward state we know only through what others wrote of him." The old words named only Sozomen and Theodoret, but two other texts speak to his mind: Ambrose Ep. LI.6, cic/texts/npnf210_ambrose-select-works-letters.xml lines 44077-44079, "that which you yourself show by revoking it too late you consider to be grave"; Paulinus, Life of Ambrose 24, cic/texts/paulinus-milan_vita-ambrosii_kaniecka1928.txt lines 4369-4371, "When the most merciful emperor heard this he so took it to heart that he did not scorn public penance". Grade 8.0, FRE 64.5.
- Finding 5 (non-blocking, called optional by the reviewer): declined. It would add a new `sources` entry and a new claim (Paulinus as a teller of the exchange). FULL_ADD.md, "Optional points": do not add. No sentence of the record says "only" Sozomen and Theodoret, so none denies Paulinus (Life 24, lines 4359-4371) or Augustine (City of God V.26).

### Not settled
- Finding 5: adding Paulinus, Life 24 (lines 4359-4371), and "Paulinus, Sozomen and Theodoret tell that" in `absent_detail`, for the lead or the build thread.

### Left for the project lead
- Dates (390, "decades later", "decades afterward"); `modern_contrast` "This world's own contemporary record is quieter" and "earliest evidence" (archivist wording; the reviewer ruled it for the lead); `narrative_tier_justification` "corroborated", "attested in the scholarship"; `use_note.years`.
