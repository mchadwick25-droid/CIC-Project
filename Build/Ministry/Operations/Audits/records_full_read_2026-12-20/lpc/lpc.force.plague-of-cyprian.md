# lpc.force.plague-of-cyprian

Sentences read: 11 | supported+fair: 3 | stretch: 4 | unsupported: 1 | contradicted: 3 | false limit: 0 | rests on unvendored/editor: 0 | changed: 8 | held: 1

Register etic. Fields read: `name` (not changed by rule), `description`, `manifestations`.

## Changes
1. `description`, paragraph 2. OLD: "It was a pressure no discipline could sort. Persecution at least asked a question a person could answer rightly or wrongly, but the plague asked nothing -- it took the faithful and the lapsed alike." NEW: "It struck without sorting anyone. The righteous died as well as the unrighteous. Yet Cyprian taught that it still searched each heart. It showed whether the healthy would tend the sick, and whether kin would love their kin." Class: CONTRADICTED ("the plague asked nothing" denies Cyprian's own reading of it) and UNSUPPORTED ("the lapsed" alike; the passage says righteous and unrighteous). Decided by On the Mortality (Treatise VII), chs. 15-16, cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 47027-47029 and 47050-47056: "without any difference made between one and another, the righteous die as well as the unrighteous" and "that pestilence and plague which seems horrible and deadly, searches out the righteousness of each one, and examines the minds of the human race, to see whether they who are in health tend the sick; whether relations affectionately love their kindred".
2. `description`, paragraphs 3-4. OLD: "This is the clearest case in this world of a pressure that produced teaching rather than structure. It created no lasting concern the world organizes around, and no practice. It produced a treatise. That makes it the sharpest example of how this world typically responded to crisis: by turning it into teaching, through preaching and catechesis. / It is the clearest case of a pressure that shaped what was taught without shaping how the church was built." NEW: "It created no lasting concern the world organizes around. It left its mark on teaching and on care. Cyprian answered it with a treatise and with preaching. Pontius, who wrote his life, tells that he gathered the people and urged mercy even toward enemies. Then each served as his means allowed, and good was done to all, not only to the household of faith." Classes: STRETCH (ranking: "clearest case" twice, "sharpest example"; universal: "typically responded"), CONTRADICTED ("and no practice"; "It produced a treatise" as its only product). Decided by Pontius, Life and Passion of Cyprian, chs. 9-10, same file, lines 27961-27994: "On the people assembled together in one place he first of all urged the benefits of mercy ... loved even his enemies" and "Thus the ministrations are constantly distributed according to the quality of the men and their degrees ... what is good was done in the liberality of overflowing works to all men, not to those only who are of the household of faith." Pontius is voiced as a teller ("Pontius, who wrote his life, tells"), not as the community's own word.
3. `manifestations[0]`. OLD: "... addressing the plague of c. 249-262". NEW: "... addressing the plague". Class: UNSUPPORTED SPECIFIC (no vendored passage with a source record in this world dates the plague).
4. `sources`: locus of lpc.source.cyprian-minor-pastoral-treatises set to On the Mortality chs. 15-16, lines 47024-47058; lpc.source.pontius-life-and-passion-of-cyprian added with locus chs. 9-10, lines 27938-27994.

## Checked and left as it is
- "A severe plague ran through Carthage while Cyprian was bishop. He addressed it directly in his treatise De Mortalitate." Pontius ch. 9, lines 27939-27950 ("a dreadful plague ... over the whole city"); On the Mortality throughout (e.g. ch. 15, "Many of our people die in this mortality").
- "It created no lasting concern the world organizes around." Kept as the build's own analytic statement about its concern list (it matches the record's relations); it is not a claim about the texts.

## Held claims
- The date range "c. 249-262" (manifestation) was taken out. Needed: a vendored text with a source record in this world that dates the plague. The same range remains in the `name` field, which this pass may not change (see Not settled).

## Confidence
None.

## Removed body (verbatim)
```
Taken from Doc_08 §3 Force 2A-2 (Cell 2A, Ongoing/External). relations[] carries only the gravity<->force edges (G1, G4) named above -- deliberately NO force<->force edge, per Doc_08 §4's own explicit 'deliberately isolated' finding for this force, named rather than silently applied, matching don's own F3A-2/2A-2-equivalent precedent for a disclosed non-connection.
```

## Not settled
- `name` reads "Epidemic Disease -- the Plague of c. 249-262". The date range rests on no vendored passage with a source record in this world. `name` may not be changed in this pass; the project lead may want to drop the range.
- Pontius's source record lists its licensed content as Cyprian's election and the Curubis exile; this record now also uses Pontius chs. 9-10 (the plague), which I read directly in the vendored file.

## Round 1 review fixes

Review: lpc_full_read_review_round1_part2_2026-12-20.md.

### Finding 4 (non-blocking): applied as worded
- Field: `description` paragraph 2.
- OLD: "It struck without sorting anyone. The righteous died as well as the unrighteous. Yet Cyprian taught that it still searched each heart."
- NEW: "It struck the righteous and the unrighteous alike. Yet Cyprian taught that their deaths were not the same. He said it searched each heart."
- Passage: On the Mortality ch. 15, cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 47028-47033: "without any difference made between one and another, the righteous die as well as the unrighteous, is no reason for you to suppose that it is a common death for the good and evil alike. The righteous are called to their place of refreshing, the unrighteous are snatched away to punishment". Ch. 16, lines 47050-47052: "searches out the righteousness of each one". The existing locus (lines 47024-47058) covers both.
- Readability: new words FK 2.3, FRE 93.0; whole `description` FK 5.6, FRE 75.1.

### Date restored
- `manifestations[0]`: OLD (pass) "De Mortalitate, Cyprian's own treatise directly addressing the plague"; NEW (as at ff184f9a) "De Mortalitate, Cyprian's own treatise directly addressing the plague of c. 249-262". The line now matches the base exactly. No vendored text read contradicts it; whether it may be voiced waits on the lead.

### Rulings
- Pontius chs. 9-10 sentences: ruled SUPPORTED; no change. Widening the source record's licensed scope is left for the lead.
- `name` "c. 249-262": code-like field; left for the lead.
