# hal.figure.pammachius

Sentences read: 3 | supported+fair: 2 | stretch: 1 | unsupported: 1 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 2 | held: 0

Spoken field read: `bridge_line` (three sentences; the second carries two claims). `names` and `dates` read but not changed (code-like fields).

## Changes
1. `bridge_line`, sentence 1. OLD: "the senator who became a monk." NEW: "the senator who set his rank aside to serve Christ." Class: unsupported specific ("monk"). The word "monk" for Pammachius stands only in Ep. 66 (npnf206 line 15337, "the monk Pammachius"), which has no source record in this world. The registered passages give the milder form. Rufinus, Apology Book I.1 (cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 46470-46472): "a distinguished member of the Senate, Pammachius". Rufinus, Apology Book II.44 (lines 50761-50763): "he has counted his rank as nothing worth, and has made himself equal to the humble". Jerome, Ep. 77 sec. 10 (cic/texts/npnf206_jerome-principal-works.xml, lines 17691-17694): "she has gone before her husband that he remaining behind may be Christ's servant". New `sources` entry added for hal.source.rufinus-apology (kind vendored; div vi.xi is its registered scope; license copied from the entry in hal.figure.rufinus).
2. `bridge_line`, sentence 2. OLD: "the Roman friend to whom Jerome addressed his fiercest defenses". NEW: "the Roman friend to whom Jerome addressed his defenses". Class: stretch (ranking). No passage ranks these defenses as his fiercest. Ep. 57 sec. 1 (lines 13190-13200): "I send this letter to inform you ... of the true order of the facts"; sec. 13 (lines 13770-13780): "I am satisfied to have instructed one of my dearest friends". Jerome's Apology Book I sec. 3 (npnf203 lines 51135-51144) answers "your letter"; sec. 6 (lines 51282-51286): "Your letters, my brother Pammachius".
3. Loci for the three existing entries rewritten with exact lines (Ep. 57, Ep. 77 sec. 10, Apology I secs. 3 and 6). The old Apology locus "addressed to Pammachius and Marcella" rested on the NPNF heading (npnf203 line 50877), which is the editor's.

## Checked and left as it is
- "Paula's son-in-law": Ep. 108 sec. 4 (npnf206 lines 20920-20923): "Paulina, who has left the reverend and admirable Pammachius to inherit both her vows and property". Supported (Ep. 108 is not cited in this record; the sentence is unchanged, so no entry was added).
- "Fabiola's partner in founding the hospice at the harbor of Portus": Ep. 77 sec. 10 (lines 17696-17718): "He and Fabiola contended for the privilege of setting up a tent like that of Abraham at Portus ... A house was purchased to serve as a shelter ... a home for strangers has been established at Portus". Supported.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
The network's chief MALE Roman node - useful as structural proof that the
Rome pole was not only the women's households, while the record's weight
stays where the evidence puts it (the women's households remain the
pole's centers). His attempted withdrawal of Against Jovinianus from
circulation (Ep. 48-50 context) is direct evidence the community's own
allies balked at Jerome's severity. Dates are modern reconstruction;
Paulina's death year is approximate (Jerome's Ep. 66 commemorates her).
```

## Not settled
- Dates: `names[1]` "(c. 340s - c. 409/410)"; `dates.died` "c. 409/410, Rome"; `dates.floruit` "after Paulina's death (c. 396/397)". Modern reconstruction; no ancient passage read. Left as they are.
- `dates.floruit` says he "took the monk's profession while remaining in Rome". "Monk" rests only on unregistered Ep. 66 (line 15337). Code-like field, not changed.
- Possible widening for the project lead: Ep. 66 (npnf206 div v.LXVI, from line 15217) calls him "the monk Pammachius" (line 15337); Ep. 48-50 (unregistered) carry the Against Jovinianus withdrawal; Rufinus's Apology II.44 (lines 50741-50748, inside registered vi.xi) does tell that Pammachius withdrew the books against Jovinian from readers, which the removed body note mentioned.

## Round 1 review fixes
1. Finding 1 (part 9, blocking), applied as worded. `hal.source.rufinus-apology` locus: "50761-50763" -> "50761-50764". cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 50761-50764: "Pammachius, however, must be held in honour for his excellent deeds ... for he has counted his rank as nothing worth" ("nothing worth" opens line 50764).
2. Finding 2 (part 9, non-blocking), applied as worded. `bridge_line`: "the senator who set his rank aside to serve Christ." -> "the senator who gave his inheritance to the poor to serve Christ." Jerome's own word, Ep. 77 sec. 10 (cic/texts/npnf206_jerome-principal-works.xml, lines 17692-17695): "that he remaining behind may be Christ's servant. Although he was his wife's heir, others, I mean the poor, are now in possession of his inheritance" (the file has dashes around "I mean the poor"). "Senator" stands on cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 46470-46472: "a distinguished member of the Senate, Pammachius". The Ep. 77 locus now also says "the poor now hold his inheritance"; its lines (17691-17718) hold the words.

Left for the project lead: `dates.floruit` ("took the monk's profession"; "most consequential defenses").
