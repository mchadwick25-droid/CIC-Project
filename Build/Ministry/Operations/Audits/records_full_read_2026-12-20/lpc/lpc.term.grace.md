# lpc.term.grace

Sentences read: 23 | supported+fair: 14 | stretch: 4 | unsupported: 2 | contradicted: 1 | false limit: 1 | rests on unvendored/editor: 1 | changed: 9 | held: 0

Read in full against the vendored texts on 2026-12-20. Limits tested by grep over the vendored files named below.

## Changes
- senses.informational. OLD: "We argue this against a real opponent who is not a fool: God commanded it, therefore it can be done; a person who tries can obey." NEW: "We argue this against a real opponent with an ardent zeal against those who excuse their sins by human weakness. His book takes grace to be the power our nature has, as God created it with a free will." Class: contradicted. Augustine himself holds that "God therefore does not command impossibilities" (On Nature and Grace 50, cic/texts/npnf105_augustine-anti-pelagian-writings.xml, line 7677), so voicing "God commanded it, therefore it can be done" as the opponent's view he refuses made him deny his own words. Passages for the new wording: On Nature and Grace 7, the zeal of the book's author "against those who find a defence for their sins in the infirmity of human nature" (line 6992); On the Proceedings of Pelagius 30, grace as "the capability possessed by nature as created by God with a free will, as it is understood in that book which I received as his" (line 9996).
- senses.informational. OLD: "We refuse that, at length, again and again, because the alternative makes all of pastoral work a matter of exhorting people to try harder." NEW: "We refuse that, at length, again and again. If righteousness came by nature, then Christ died in vain. God does not command what cannot be done, but in His command He bids us do what we can and ask His help for what we cannot." Class: stretch (added causal link; Augustine's stated reason is different). Passages: On Nature and Grace 2, "If righteousness come by nature, then Christ died in vain" (lines 6929-6932); 50, "in His command He counsels you both to do what you can for yourself, and to ask His aid in what you cannot do" (line 7677).
- senses.informational. Removed: "Grace is the one gravity in our own ecology that is formation content rather than formation medium -- a sustained catechetical and polemical project, propagated through preaching and catechesis, structurally like penitential discipline in addressing the compromised believer, but in a different register. It is also freestanding: nothing else in our ecology depends on it resolving one way or the other." Class: stretch (ranking, project scheme with no passage).
- senses.informational. Removed: "This term's formational centrality is exceptionally well evidenced -- the highest raw frequency in this lexicon, across thirteen dedicated works --". Class: stretch (frequency in polemical works offered as proof of formational centrality). Kept the reported-as disclaimer and "What this status covers ..." sentence.
- senses.evidential. OLD: "No Pelagian first-person answer survives in our own Native record." NEW: "Pelagius speaks in his own words in our writings where Augustine quotes him, as in his answers to the bishops at the synod that heard him." Class: false limit. On the Proceedings of Pelagius 16: "Pelagius answered: 'I anathematize them as fools, not as heretics, for there is no dogma.'" (line 9740); 29, "To this Pelagius replied" (line 9963).
- senses.evidential. OLD: "but the controversy postdates Cyprian by over a century." NEW: "but the controversy came after Cyprian's death." Class: rests on editor's dates (no ancient vendored text gives the interval). Passage: On the Predestination of the Saints 8, "the martyr Cyprian ... 'That we must boast in nothing, since nothing is our own'" (line 20975).
- senses.translational and meant_here. OLD: "argued against a named opponent over roughly a decade". NEW: "argued at length against named opponents". Class: unsupported specific (span of years from editors only; the work list runs 412-429 in the source record itself, so "a decade" also undercounts) and singular for several opponents (Pelagius, Caelestius, Proceedings 30 lines 9979-9996).
- Loci added for all of these. use_note.status: reviewed to provisional.

## Checked and left as it is
- use_note.means, plain_meaning, quick_meaning: supported by On the Proceedings of Pelagius 34, "we certainly do not deserve by any faith that we should have faith itself" (cic/texts/npnf105_augustine-anti-pelagian-writings.xml, line 10082).
- "not a boost to an effort already under way, but the beginning of the effort": supported, same passage, "faith is the beginning whence good works first proceed" (line 10078).
- "And it lands in the congregation ... the recovery will not be their own achievement": fair synthesis; left.
- Testimonies III.4 "That we must boast in nothing, since nothing is our own": verified (cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, line 53423), and Augustine quotes it against the Pelagians (lines 18089, 20912, 20975, 22251).
- evidential count 1,798: my count from line 2146 to the end gives 1,828 raw / 1,695 stripped with indexes included; consistent with the stated scope; left.

## Held claims
None.

## Confidence
none changed.

## Removed body (verbatim)
```
Derived from Doc_06 §2.1 and Lexicon-Chunks/lpclex007_grace.md. The Reported-Experience Status paragraph is carried in senses.informational.
```

## Not settled
- Pelagius's own Letter to Demetrias is vendored (cic/texts/pelagius_epistula-ad-demetriadem-lat_migne.txt) but has no source record in lpc. A possible new source record for the project lead; nothing here rests on it.
- confidence.divergence_note (not spoken) still says "No Pelagian first-person answer survives in our own record"; untrue for the same reasons as the evidential fix. Left, not a spoken field.

## Round 1 review fixes
- Finding 2, senses.informational. Old: "His book takes grace to be the power our nature has, as God created it with a free will." New: "As we read the book we received as his, it takes grace to be the power our nature has, as God created it with a free will." Applied as worded. Passage: cic/texts/npnf105_augustine-anti-pelagian-writings.xml, On the Proceedings of Pelagius 30, line 9996: "he perhaps meant by the term “grace” the capability possessed by nature as created by God with a free will, as it is understood in that book which I received as his and to which I replied". FK 9.36, FRE 76.0.
- Finding 3 (confidence.divergence_note): not applied. FIX_FULL.md item 4 bars changes to a divergence_note; left for the project lead.
- Date 2, senses.evidential. Old (pass): "the controversy came after Cyprian's death." New (restored from ff184f9a): "the controversy postdates Cyprian by over a century."
- Date 3, senses.translational. Old (pass): "argued at length against named opponents". New: "argued against named opponents over roughly a decade". The span "over roughly a decade" is restored from ff184f9a; the pass's supported change from "a named opponent" to "named opponents" (Caelestius beside Pelagius, npnf105 line 9979) is kept.
- Date 4, senses.meant_here. Same old and new words as date 3.
- No vendored ancient text contradicts these spans; whether they may be voiced is left for the project lead.
