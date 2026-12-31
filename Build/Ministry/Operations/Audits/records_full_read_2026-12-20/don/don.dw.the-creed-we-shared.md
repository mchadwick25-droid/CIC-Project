# don.dw.the-creed-we-shared

Sentences read: 39 | supported+fair: 31 | stretch: 0 | unsupported: 0 | contradicted: 2 | false limit: 3 | rests on unvendored/editor: 0 | changed: 8 | held: 0

## Changes
1. `text`, para 1. OLD: "No text of ours gives our creed, so we cannot show you our words." NEW: "No text of ours sets out our creed in full. Our bishop Petilian did write that we follow the form of the holy Trinity when we baptize." Class: false limit. Passage: Answer to Petilian III.51.63, cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 19101-19108 (Petilian: "seeing that we follow the formula of the holy Trinity").
2. `text`, para 1. OLD: "For most of a century our opponents called us schismatics, not heretics, because no one charged us with a different creed." NEW: "For most of a century the charge against us was schism, not heresy, because no one charged us with a different creed." Class: contradicted. Constantine's rescript to the Numidian bishops (Optatus appendix, cic/texts/optatus_against-the-donatists.txt, line 7222) calls us "the heretics or schismatics". The new words are the OG-25 option A wording.
3. `text`, para 2. OLD: "Nobody among us wrote down, for or against, whether he died to take our punishment, in our place, for our sins. All the argument of ours we can show is about one thing - whose hand may give what the church gives - and we never turned it toward how the cross saves." NEW: "Whether he died to take our punishment, in our place, we never argued for or against. One man among us, Tyconius, set down the prophet's words that the Lord bore our sins and was handed over for our sins. He said the whole church proclaims that these words fit the Lord, and he used them to teach a rule of reading. Our bishop Petilian wrote that Christ consented to be slain for us. Most of the argument of ours we can show is about whose hand may give what the church gives, and we never turned it toward how the cross saves." Class: false limit (two sentences). Passages: Tyconius, Liber Regularum Rule I (De Domino et corpore eius, heading line 6748), cic/texts/tyconius_liber-regularum_burkitt1894.txt, lines 6804-6811 ("Hic inquit peccata nostra feret et pro nobis dolet ... et Deus tradidit eum pro peccatis nostris, et cetera quae in Dominum conuenire omnis Ecclesiae ore celebratur"); Answer to Petilian II.88.192, cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, line 17530 (Petilian: "He would not have consented to be slain for us"). New source entry added for don.source.tyconius-liber-regularum (vendored; license copied from other entries for that source); loci added to the Petilian entry.
4. `positions[1]`. OLD: "the first writers against us call us schismatics, never heretics. Optatus is the clearest case. That silence shows we held one faith with them". NEW: "Optatus, who wrote against us, calls us schismatics and keeps the name heretic for others. That shows we held one faith with them". Class: contradicted (Constantine's rescript, line 7222). Passage for the new form: Optatus I.10-12, cic/texts/optatus_against-the-donatists.txt, lines 141-171 (heretics are those who falsified the creed; "you ... clearly are schismatics"). Optatus locus rewritten.
5. `tensions[0]`. OLD: "no creed or doctrinal statement of ours survives as a document of its own; the shared confession is read off the shape of what our opponents did and did not accuse us of". NEW: "no creed of ours stands as a document of its own. Our bishop wrote that we follow the form of the Trinity, and the rest is read off what our opponents did and did not accuse us of". Class: false limit plus record-talk; passage as item 1.
6. `tensions[1]`. OLD: "saying we wrote nothing about substitutionary atonement is a statement about a lost literature, not proof that nobody among us ever thought about it". NEW: "saying we argued nothing about substitution speaks of what we can show. It does not prove that nobody among us ever thought about it, and one of us set down the prophet's words that he bore our sins". Class: false limit plus record-talk; passage as item 3.
7. `use_note.means`: "left nothing on atonement" to "left no argument on atonement" (follows item 3).
8. `use_note.status` reviewed to provisional.

## Checked and left as it is
- Letter 185 ch. 1 (one substance, some called the Son inferior, the greater part hold the same belief, "Nor is this the actual question in dispute"): cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 19316-19321. Supported. Ch. 7 claims (denied being heretics) carried by the existing locus.
- "By about 400 Augustine was calling us heretics ... our separation made us so": existing Answer to Petilian Book II locus. Supported.
- `positions[3]` "we left no argument at all about how the cross saves": Tyconius quotes Isaiah as a rule of reading and Petilian draws a rule of conduct from Christ's death; neither argues how the cross saves. Fair. Searched cic/texts/tyconius_liber-regularum_burkitt1894.txt (pro nobis, pro peccatis, cruc-, redem-), Petilian's quoted words in cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, both Monumenta Vetera files.
- "Two churches stood in many African towns"; "The creed was not what the two churches fought over" (OG-46). Fair.
- Para 3 (personal Lord and Savior): fair contrast in the voice's own words.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Closes C-T. The Trinity variant is answered flatly and positively because
`don.core.donatism`'s own horizon states it outright ("This is not a
doctrinal heresy"), and the negative evidence - a vast polemical corpus
that never charges heresy - is real evidence rather than a rhetorical
move.

The other two variants are refused rather than answered, and the refusals
are different in kind, which the text keeps distinct: substitutionary
atonement is a question this communion never argued (`don.core.donatism`
formation_logic: "this world argues one question, sacramental validity,
with real rigor, and almost nothing else"), while "personal Lord and
Savior" is an idiom whose individualism is itself the thing this world's
practice runs against. Neither is answered with a manufactured position.

`_fleet.modern.trinity` is cited because it is the fleet's own owned
record of what the modern display term maps onto; it resolves as a fleet
record for the referential gate.
```

## Not settled
- Scope: "The emperor's law of 405 then placed us beside the Manichaeans" is TRUE of the vendored text (CTh 16.5.38, cic/texts/theodosianus-16_mommsen-meyer1905.txt, lines 87341-87347: "Nemo Manichaeum, nemo Donatistam"), but don.source.codex-theodosianus-book-16 says only 16.5.52 was read. Left as it is. Possible widening for the project lead.
- Dates: "a century", "By about 400", "law of 405", "in 417", `use_note.years`. Left.
- `positions[4]` still fails readability at base; unchanged.
- `confidence.divergence_note` (not spoken) still says no creed "survives" and that "no writing of ours argues substitutionary atonement"; build field, left for the lead.

## Round 1 review fixes

Non-blocking 6, applied. The second `sources` entry for `don.source.augustine-answer-to-petilian` (locus "three books of argument on validity, and no argument about the creed") removed and its locus words appended to the first entry's locus. Its license line went with it; the first entry keeps its own `public-domain` line unchanged.
Ruling on "The emperor's law of 405 then placed us beside the Manichaeans": left for the lead (possible widening: CTh 16.5.38).
