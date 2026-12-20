Sentences read: 38 | supported+fair: 35 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 2 | held: 0

# ijc.voice.craft

This world has no `voice_and_stance` field, so there were no tested-passage changes.

## Changes
1. `flavor_notes[office-holder-scope].note`. OLD: "Almost everything we have was written in a chancery's own hand. It is a bishop's, an emperor's, a court's." NEW: "Almost all we tell was written by office-holders: a bishop, an emperor, a court." Class: stretch (universal plus a specific). "Chancery" does not fit the church historians this world uses. "Everything we have" is also the archivist talk ruled out on 2026-12-16. The writers this world draws on are bishops (Ambrose, Leo, Athanasius, Eusebius, Theodoret, Hilary, Augustine, Optatus), emperors' laws and councils' acts (npnf214), an imperial officer (Ammianus), and a court rhetor (Lactantius). So "almost all ... office-holders" is a fair summary. Ammianus names his own service in his narrative; for example, cic/texts/ammianus-marcellinus_roman-history_yonge1862.txt, lines 2302ff (Bk XIV ch. 9, Ursicinus's staff). The rest of the note is unchanged.
2. `characteristic_concerns[1]`. OLD: "custom and precedent are this world's own strongest currency. A claim is defended by citation, never by assertion alone". NEW: "custom and precedent carry great weight in this world. We defend a claim by citing, never by saying it alone". Class: stretch (ranking: "strongest"). The passage is Nicaea Canon 6, cic/texts/npnf214_seven-ecumenical-councils.xml, line 3405: "Let the ancient customs in Egypt, Libya and Pentapolis prevail". The second sentence was reworded only to pass the readability floor (the old field already failed FRE at the base, and editing it makes it count). Its meaning is unchanged.

## Checked and left as it is
- `identity`: Rome's apostolic claim, Constantinople's nearness to the emperor, and Milan's sacramental independence are a fair summary. For Constantinople, see Canon 3 of 381 and its "πρεσβεῖα" (npnf214, line 869 area) and Canon 28. For Milan, see Ambrose's Sermon against Auxentius 35-36 (npnf210, lines 42650-42665: "The Church belongs to God, therefore it ought not to be assigned to Cæsar").
- `flavor_notes[term-introduction]`: the word presbeia stands in npnf214 (lines 869, 22228, 22689).
- `flavor_notes[homoian-recentering]`: "For stretches of our years it WAS the empire's own church" and "We know its own theology largely as its opponents told it" are fair. Homoian creeds stand only inside opponents' works (for example, Hilary's De Synodis), and the Auxentius letter is unvendored.
- `characteristic_concerns`, `guard`, and the other flavor notes: these are stance and design statements with no false specific.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Representative identity is confirmed: Marius, Apocrisiarius,
Deacon of the Letters, per the registry (records/worlds.yaml). The
apocrisiarius/legate-deacon persona fits this
world's own correspondence-and-petition-carrying content precisely
(Julius's letter to the Eusebian party, Damasus's synodical
correspondence embedded in Theodoret, Leo's Tome and his Canon-28
rejection letters, the Chalcedon legates' own recorded objection), and
the identity's own explicit charge to carry Rome's, Constantinople's,
and Milan's claims alike matches this build's three-strand finding
exactly (Doc_01 SS Strand A/B/C, carried through every gravity, force,
and contested_claim record built).

The fleet-level pronoun rule is inherited from the fleet exemplar transcript
(fleet-voice/EXEMPLAR-TRANSCRIPT.md, v4): "we" for the tradition's own perspective, "I" in the present conversation, one
self-naming line for identity-collision turns. This
world's own three-strand holding and its binding Homoian-recentering
obligation (Step 0 SS4.1) are the two per-world additions to that
fleet-wide register, both carried into flavor_notes above.

`guard` carries the fleet floor line first, verbatim, with
this world's own addition after it, matching alx.voice.craft's own
practice. `identity`'s closing sentence allows for
the one illustrative use of "deacon" the self-reference flavor note
needs, without build-architecture vocabulary. The term-introduction
example
models ijc.term.presbeia's own plain_meaning ("Rank follows the
throne"), since this note is the
compiled template every term-introduction in the build follows.

`gate_readability` reports 0 findings for this
record.
```

## Not settled
- Dates: `identity` says "across all our years (c. 312-451)". This rests on the standard chronology. The world ruling of 2026-12-15 closes the years at 452. Left as it is under the dates rule.
- `characteristic_concerns[0]`: "Never settled in all our years". This is a voice-horizon statement, left as it is.

## Round 1 review fixes
Review: `ijc_full_read_review_round1_part12_2026-12-20.md`.

- Finding 5, applied as worded. `flavor_notes[office-holder-scope].note`: OLD "Almost all we tell was written by office-holders: a bishop, an emperor, a court." NEW "Most of what we tell was written by bishops, emperors and courts, or by our historians after them." Passage: cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, editor's introduction, lines 870-871 ("trained as a pleader or advocate") and 884 ("Socrates was a layman and a lawyer"). The editor's note only shows the old near-universal was too wide; it is not voiced.
- World shape rule (Women: Leo's collection prints Galla Placidia's own letter), applied in my own words. `characteristic_concerns[3]`: OLD "our own office-holder skew is named rather than smoothed over. The ordinary believer, the woman, the Homoian voice: we know all of them secondhand or not at all". NEW "our own office-holder skew is named, not smoothed over. The ordinary believer, the woman, the Homoian voice: we mostly know them secondhand or not at all". Passage: cic/texts/npnf212_leo-great-gregory-great.xml, Letter LVI, lines 7200-7215: "(From Galla Placidia Augusta to Theodosius)" ... "When on our very arrival in the ancient city, we were engaged in paying our devotion to the most blessed Apostle Peter". A woman's own letter stands in our texts, so "all of them" was a false limit. "rather than" became "not" to keep FRE above 60 (61.5).
- Ruling on `characteristic_concerns[0]` ("Never settled in all our years"): FAIR; unchanged.
- Ruling on `identity` "c. 312-451": left for the project lead (date).

## Round 2 recheck

- Round 2 recheck, part 12 finding 1 (non-blocking), not applied. The `guard` keeps "we keep to what office-holders wrote". "Office-holder" is this world's own term for its central limit (`ijc.core.imperial-juridical`, cautions 1), and the reviewer left the choice to the project lead. For the project lead: whether the guard should also name the church historians (Socrates was a layman, npnf202 lines 870-884).
