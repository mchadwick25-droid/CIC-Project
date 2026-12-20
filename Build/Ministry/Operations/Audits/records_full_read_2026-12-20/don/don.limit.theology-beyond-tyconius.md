# don.limit.theology-beyond-tyconius

Sentences read: 16 | supported+fair: 12 | stretch: 4 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 4 | held: 1

## Changes
1. `statement`. OLD: "One of our own, Tyconius, wrote seven rules for reading scripture rightly, and it is the strongest theological writing of ours that we can show." NEW: "One of our own, Tyconius, wrote seven rules for reading scripture rightly." Class: stretch (ranking). No passage ranks the Book of Rules against our other writings. Held; see below. The seven rules: cic/texts/tyconius_liber-regularum_burkitt1894.txt, lines 6732-6754 ("NECESSARIVM duxi ... libellum regularem scribere, et secretorum legis ueluti claues ... Sunt autem regulae istae", then rules I-VII).
2. `statement`. OLD: "It is reported that a council of ours condemned him for it." NEW: "It is reported that a council of ours condemned him." Class: stretch (added cause; open item OG-23 item 10). The report says the quarrel was over his preaching that the church is spread through the whole world, not over the rules: Augustine, Contra Epistulam Parmeniani I.1, Petschenig file (cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt), lines 2172-2187: "Parmenianus quidem primo eura [eum] per epistulam uelut corrigendum putauit; postea uero etiam concilio eorum perhibent esse damnatum. epistulae itaque Parmeniani quam scripsit ad Tychonium reprehendens eum, quod ecclesiam .praedicaret toto orbe diffusam" (OCR as printed). The hedge "It is reported" (perhibent) stays (OG-31).
3. `statement`. OLD: "What we argued, and argued well, was one question." NEW: "What we argued at length was one question." Class: stretch (our own verdict on our arguing; open item OG-31). Now matches `use_note.means` ("what we argued at length was one question").
4. `why_sources_cannot_answer`, last sentence (outside the quoted build documents). OLD: "his own work and its condemnation are well attested and fully carried elsewhere in this world's own record." NEW: "his own work and the reported condemnation are carried elsewhere in this world's own record." Class: stretch (unhedged condemnation, OG-31).
5. `sources`: the `don.source.tyconius-liber-regularum` locus OLD "... -- the strongest surviving Donatist theological writing, and the limit of it" NEW "... -- the prologue and the list of seven rules, keys to the hidden things of the law (cic/texts/tyconius_liber-regularum_burkitt1894.txt, lines 6732-6754)".
6. `use_note.status`: reviewed to provisional.

## Checked and left as it is
- "One of our own, Tyconius": Augustine, On Christian Doctrine III.30.42, npnf102 lines 53019-53021 ("One Tichonius, who, although a Donatist himself"). Fair; his standing beyond that is left open (OG-31).
- "Beyond that one case, we can show no school of interpretation, no settled method, and no body of teachers who argued scripture the way we argued the purity of a minister's hand.": searched the world's vendored files for another Donatist work on reading scripture: Petilian's letters (quoted in npnf104) use scripture as proof, not as a method; the Liber Genealogus is presence-only and its Donatist origin is assumed, not stated. Holds.
- "Broader scriptural reflection beyond that one man's work is not something we can show you.": holds.
- `use_note.means` and `not_for`: true and hedged.

## Held claims
- "it is the strongest theological writing of ours that we can show". Searched Burkitt, npnf102 (De Doctrina III.30-37), npnf104, the Petschenig file, the Monumenta files. Augustine praises the rules ("considerable assistance", npnf102 lines 53029-53031) but ranks them against no other Donatist writing. A text that compares our writings would be needed.

## Confidence
None.

## Removed body (verbatim)
```
Celled to F2-I ('How did you read your scriptures? What did you look for in them?') -- a direct hermeneutics-shaped question this world's own record can answer richly for exactly one figure and thinly for everyone else. Explicitly NOT a claim that Tyconius himself, his condemnation, or the Liber Regularum are thin -- all three are already well-attested and fully carried by don.figure.tyconius, don.term.liber-regularum, and don.story.tyconius-condemnation (Tier 1). The limit this record states is specifically BEYOND that one case: no broader school, method, or body of teachers, per Doc_07 SS2D/SS3B and Doc_05 SS6.5's own explicit disclosure. relations[] links to don.figure.tyconius (the one case this limit's own contrast depends on) -- reciprocal edge added directly to don.figure.tyconius.md after this script runs.
```

## Not settled
- `why_sources_cannot_answer` quotes build documents that state the condemnation without a hedge ("a figure his own party ultimately condemned"; "his own party's council condemned him"). I did not alter text inside quotation marks of a document; the project lead may want the field rewritten.
- Contra Epistulam Parmeniani is listed in the world file as presence-only ("licensed passages unread"), yet the world's standing decision OG-31 rests the reported condemnation on I.1. I added no `sources` entry for it here.
- `don.figure.tyconius` and `don.story.tyconius-condemnation` carry the Tyconius condemnation; I did not check them (outside my set).

## Round 1 review fixes
- No finding on this record. Matter 2 (Tyconius) checked: "It is reported that a council of ours condemned him" agrees; no praise, ranking or "did not recant". No change. Left for the lead (review): the why field quotes build documents that state the condemnation unhedged.
