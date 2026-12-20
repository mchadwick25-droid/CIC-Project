# lpc.demo.road-back-examined — full read, 2026-12-20

Sentences read: 24 | supported+fair: 22 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 2 | held: 0

## Changes
1. Field `exchange[1].text`. OLD: "Their name was set down first." NEW: "Some came to us with a confessor's certificate asking peace for them." Class: stretch (a staged scheme: it made a name being written down the first step of every return, which no passage sets out; in Epistle IX the name being "presented" comes at the end, with communion). Deciding passages: Epistle X (Oxford 15) SS4, cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 29934-29948: "designate those by name to whom you desire that peace should be granted ... certificates are so given to some"; Epistle IX (Oxford 16) SS2, lines 29769-29776: "they are admitted to communion, and their name is presented". The sentences after it, on Cyprian's request about certificates, are unchanged and now follow on directly.
2. Field `exchange[3].text`. OLD: "We asked ourselves that, and we never found the single answer that settles it without losing something true on one side." NEW: "We argued over that among ourselves, and hard." Class: stretch (it claimed the community never reached an answer; Cyprian's letters give a firm one, penance for a set time, examined, then the bishop's and clergy's hands; what the letters do show is a sharp dispute). Deciding passages: Epistle XXII (Oxford 27) SS2-3, lines 30815-30840: Lucian's letter "inflamed" the lapsed "to extort the peace granted to them", while "how moderate and cautious is Celerinus"; Epistle XI (Oxford 17) SS2, lines 29996-30002: "penitence may be fulfilled in a set time, and confession may be made with investigation of the life". Locus appended to the lpc.source.cyprian-epistles entry.

## Checked and left as it is
- "the way back was walked where everyone could see it" and "The same congregation that watched the failure received the person back, together, in the open": Epistle XI (Oxford 17) SS1, lines 29986-29988: "the wishes of each one shall be looked into in your presence, and with your judgment"; Epistle XI (Oxford 17) SS3, lines 30022-30026: "in the presence of the confessors, and with your opinion also, may be able to examine the letters and the wishes of the blessed martyrs"; public confession and the hands of bishop and clergy, lines 29769-29777. Fair synthesis.
- The certificate "with his own people" and the request to name those seen and known: Epistle X SS4, lines 29936-29948 ("Such a one with his friends ... twenty or thirty or more"; "designate by name in the certificate those whom you yourselves see, whom you have known, whose penitence you see to be very near to full satisfaction").
- The waiting, watched and weighed, not granted on request: Epistle XI SS1-2, lines 29980-30002 ("I do not think that there must be any haste"; "investigation of the life").
- Celerinus, his sister, Numeria and Candida, repentance and works: Epistle XX, lines 30570-30595. "a death of the spirit" rests on the translator's bracketed "(spiritual)", but "fallen from Christ" in the same sentence carries it; fair.
- Lucian in prison, the emperor's order of hunger and thirst, the two cells, and the condition: Epistle XXI SS2, lines 30701-30731: "by the command of the emperor we were ordered to be put to death by hunger and thirst, and were shut up in two cells"; "the case being set forth before the bishop, and confession being made".
- The confessors' claim to standing: Epistle XXI SS2, "by our letters, by mutual agreement, have given peace to all"; fair.
- The closing limit, "Whether Celerinus's sister walked the whole road home, no letter of ours tells it." Tested: searched cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml for every "Celerinus" (Epistles XX, XXI, XXII, XXXIII and line 30269); none tells of the sister's later state. True of the vendored texts.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
The participant's opening turn is `_fleet.canon.f4-i-05`'s own wording. The first representative turn answers both halves of it in its first sentence and then gives the rite's own shape from `lpc.gravity.penitential-discipline`: the name set down, the change watched and weighed, the reception in the open. It tells Cyprian's request to the confessors once, in the voice's words, not typed as a quotation: Epistle X SS4 (Oxford 15), verified against cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml lines 29936-29948 (English) and cic/texts/cyprian_epistulae-lat_hartel1871-csel3-tei.txt lines 2467-2476 (Latin).

The second turn tells the Doc_09 story `lpc.story.celerinus-writes-to-lucian` as a scene: Celerinus writing to Lucian in prison, his sister who had sacrificed, Numeria and Candida, the repentance and works he pointed to, the cell where the prisoners were left to die of hunger and thirst, and Lucian's condition that each case be set before the bishop and the sin openly confessed (Epistle XXI SS2, Oxford 22). Every detail is in that story record and its quote records (lpc.quote.grieve-with-me-for-my-sister, lpc.quote.shut-up-in-two-cells, lpc.quote.the-case-set-before-the-bishop). The confessors' claim to standing is `lpc.gravity.confessor-authority-vs-episcopal-peace` (G8); the letters are in Cyprian's corpus and are not by Cyprian, and they do not represent his own position. The turn closes on what the record does not say. relations[] carries one gravity edge (lpc.gravity.penitential-discipline, G2).

This is an authored exemplar, not an observed turn.
```

## Not settled
None.

## Round 1 review fixes

Item from round 1 part 5, finding 1 (misreading of Cyprian's Epistle IX SS4). Confirmed. In cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 29816-29828 (Epistle IX SS4, a letter headed "To the Clergy, Concerning Certain Presbyters Who Had Rashly Granted Peace to the Lapsed"), the ones who must "plead their cause both before me and before the confessors themselves and before the whole people" are "those certain ones among you who are rash and incautious and boastful", the presbyters who are to be "withheld from offering". They are not the lapsed.

- The record itself: sound. No exchange turn quotes or paraphrases Epistle IX SS4, and no locus in `sources` cites it. The sentences "the way back was walked where everyone could see it" and "The same congregation that watched the failure received the person back, together, in the open" stand on Epistle XI (Oxford 17) SS1, lines 29984-29988 ("the wishes of each one shall be looked into in your presence, and with your judgment") and SS3, lines 30022-30026 ("in the presence of the confessors, and with your opinion also, may be able to examine the letters and the wishes of the blessed martyrs"), with public confession and the hands of bishop and clergy at Epistle IX SS2, lines 29769-29777 ("come to public confession, and by imposition of the hand of the bishop and clergy receive the right of communion"). No change to the record.
- These notes: the misreading sat in "Checked and left as it is", which cited Epistle IX line 29827 ("plead their cause ... before the whole people") for the congregation receiving the person back. OLD: `Epistle IX (Oxford 16), line 29827: "plead their cause ... before the whole people";` NEW: `Epistle XI (Oxford 17) SS3, lines 30022-30026: "in the presence of the confessors, and with your opinion also, may be able to examine the letters and the wishes of the blessed martyrs";`. The same misreading also sits in lpc.force.recurring-contest-failed-member, sources[0].locus, which is not in this assignment; not touched.

Review part 7 on this record: "Both changes supported. No finding." Nothing else to apply.
