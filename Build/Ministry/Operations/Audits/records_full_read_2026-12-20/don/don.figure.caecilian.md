Sentences read: 7 | supported+fair: 6 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 0 | changed: 1 | held: 0

# don.figure.caecilian

## Changes
- `confidence.divergence_note` (not a spoken field; fixed because it is a false limit that the record's own cited source contradicts). OLD: "His own conduct and character reach us almost entirely through writers on his own side, and the accusations against him reach us only inside those same writers' refutations of them." NEW: "His own conduct and character reach us almost entirely through writers on his own side. The accusations against him reach us mostly inside those same writers' refutations of them, though our own Passio Donati sermon also names him as pressing on the seizure." Class: false limit. Passage: cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, lines 326-349, Passio Donati ch. II-IV: "Res apud Carthaginem gesta est Caeciliano Eudinepiso tunc instante, assentiente Leontio comite, duce Ursatio" (lines 326-328); "Basilica in popinam ... conversa est" (lines 344-347). This is a Donatist sermon (source record don.source.passio-donati-sermon, already cited by this record), not a refutation.
- `sources[2].locus` (Passio Donati): lines added "(cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, lines 326-349)". Printed and checked; line 326 opens ch. II.

## Checked and left as it is
- `bridge_line` s1 "The archdeacon who rebuked a wealthy woman for kissing a martyr's bone": cic/texts/optatus_against-the-donatists.txt, lines 197-199, Book I ch. XVI: "the rebuke which she received from the archdeacon Caecilian. It was said that she kissed a bone of some martyr or other". "Wealthy" is fair: "that influential, mischief-making woman, ... together with all her retainers" (line 207) and "the four hundred pieces of money, that were given by the noble woman Lucilla" (line 6198, Gesta apud Zenophilum in the appendix).
- s2 "He was elected bishop of Carthage, and we never accepted him, because of who laid hands on him": line 207, ch. XVIII, "by the vote of the whole people, Caecilian was chosen, and was consecrated Bishop, Felix of Autumna laying his hand upon him"; lines 215-219, ch. XIX, "they imagined ... that he might be blackened by his Consecrator being falsely alleged to have been a Betrayer ... since ... Felix had bestowed nothing upon him". Supported (and in line with OG-72/73: the charge falls on Felix).
- `names[0]` in-world "the bishop we would not receive": same passages; fair.
- `divergence_note` remaining sentences ("Documented for the office, the contested election, and the consecration by Felix"; "No text of his survives"): Optatus I.16-20 as above; a few spoken words of his are quoted by Optatus (line 215), but no writing of his is held. Left.
- Also searched: cic/texts/monumenta-vetera-donatistarum_303-340_migne-pl8.txt (Acta Saturnini appendix, lines 2101-2147) carries a further charge against "diaconum suum Caecilianum" with whips at the prison door; that file's source record is contested in transmission, so it is not named in the note. See Possible widening.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
THE RIVAL, AND THEREFORE INSIDE OUR OWN STORY RATHER THAN OUTSIDE IT.
Caecilian is not a member of this communion and never was; he is the
bishop against whom Majorinus was consecrated. He is marked emic
nonetheless, on the same reasoning that puts a hostile emperor inside a
sibling world's own figure set: he is an actor in the narrative this
world tells about itself, not an outside witness whose text is the
evidence. The genuinely outside voices in this world's record are marked
etic instead - see don.figure.optatus-of-milevis,
don.figure.augustine and don.figure.constantine.

WHAT IS AND IS NOT CHARGED. The accusation that mattered was never that
Caecilian himself handed over the scriptures; it was that Felix of
Aptungi, who consecrated him, had done so, which on our own doctrine
would void the consecration and everything flowing from it. A
Representative must keep that distinction, because collapsing it makes
the founding argument look like a personal charge rather than a
sacramental one. See don.figure.felix-of-aptungi and
don.story.acta-purgationis-felicis.

NOT ALFIUS CAECILIANUS, the deponent named in that same inquiry. The two
names stand within a few lines of each other in the transcript.
```

## Not settled
- Dates: `names[1]` and `dates.display` ("311 or 312", "died shortly after 325", "still alive and polemicized against in the 320s"): rest on the standard chronology and editors; left under the dates rule.
- Possible widening for the project lead: cic/texts/monumenta-vetera-donatistarum-303-340_migne-pl8.txt, lines 2101-2147 (Acta Saturnini appendix, "Accusatio Donatistarum in Mensurium et Caecilianum": Mensurius chose his deacon Caecilian, who set whips and armed men before the prison door to keep food from the confessors). Source record don.source.acta-saturnini-abitinian-martyrs exists but is marked contested and named-not-rechecked; I added nothing from it.

## Round 1 review fixes
- Finding 3 (non-blocking), `sources[2].locus`. Applied as worded.
  - OLD: "lines 326-349"  NEW: "lines 326-350"
  - Passage: cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt, lines 326-327 "Res apud Carthaginem gesta est Czeciliano Eu- dinepiso tunc instante"; lines 341-344 the houses surrounded, "profanantur sacramenta", "conventicula sacra fiunt, luculenta convivia"; lines 349-350 "Basilica in / popinam, ne turpius dicam, cunversa ost."
  - Correction to these notes above: the basilica turned into an eating house stands at lines 349-350, not "344-347".
