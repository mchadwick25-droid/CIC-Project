# alx.demo.marriage-ending

Sentences read: 9 | supported+fair: 7 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 2 | rests on unvendored/editor: 0 | changed: 2 | held: 0

Fields read: the representative turn of `exchange`.

## Changes

1. exchange[1].text. OLD: "It is also silent on how we received them, so we will not claim more." NEW: "On marrying again, our teachers were plain. Clement wrote that Scripture allows no release from the bond, except for sexual unfaithfulness. He counted it as adultery to marry again while the other spouse still lived. Origen taught the same from the Gospel. Yet Origen also tells us that some leaders of the church let a woman marry again while her husband lived. He said this went against what was written. Still, he thought it was not wholly without reason, a concession made to avoid worse things." Class: FALSE LIMIT. The participant asked whether someone divorced could marry again; the turn left that unanswered and said the writings are silent on how such people were received, while two vendored texts answer it:
   - Clement, Stromata II.23, cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 34980-34984: "the Scripture counsels marriage, and allows no release from the union, is expressly contained in the law, “Thou shalt not put away thy wife, except for the cause of fornication;” and it regards as fornication, the marriage of those separated while the other is alive."
   - Origen, Commentary on Matthew XIV.23, cic/texts/anf09_gospel-of-peter-diatessaron-origen-commentaries.xml, lines 37713-37722: "some even of the rulers of the church have permitted a woman to marry, even when her husband was living, doing contrary to what was written ... not indeed altogether without reason, for it is probable this concession was permitted in comparison with worse things". XIV.24, lines 37771-37775 and 37793-37797: a woman joined to another while her husband lives is called an adulteress, and the man who marries a put-away woman commits adultery with her.
   No new quoted span was added; all of this is in the voice's own words.
2. exchange[1].text. OLD: "The finer grain we must leave in his book rather than guess at." NEW: "The finer grain of that book we must leave in it rather than guess at." Class: false limit by scope. Read after the old sentence, it reached the remarriage question too, which Stromata II.23 answers in English. The new wording limits it to Stromateis III, the book just named.
3. sources: clement-stromateis locus widened to II.23 and VII.12 with exact lines; added alx.source.origen-comm-matthew (XIV.23-24, exact lines).

## Checked and left as it is

- "No text of ours names a rule that closed baptism or the bread to someone whose marriage had ended." Limit, tested. Searched Clement (anf02 lines 15090-57490: "put away", "divorce", "second marriage", "separated while"), Origen's Commentary on Matthew XIV.16-25 (anf09 lines 37253-37800), and the Alexandrian canonical texts in npnf214 (Dionysius to Basilides, Peter, Athanasius to Ammus and Ruffinian, Timothy, Theophilus, Cyril; lines 43097-43410 and 44104-44351) for "marr", "wife", "husband", "divorc", "put away", "commun". Timothy, Answer XV (lines 44181-44184), calls marrying another while one's wife lives adultery; Theophilus, Commonitory canon II (lines 44230-44232), bars a priest who sinned with a dismissed woman from the priesthood. Neither shuts baptism or communion to the divorced. Basil's canons in the same volume do impose penance for second marriage (lines 43465-43470), but Basil has no source record in this world and is not Alexandrian. True of this world's texts; kept. It is the first sentence of the turn, so the fleet gate on "no text of ours" after a named work does not apply.
- "What we held about marriage itself was high: lasting, honorable, a place where souls are formed." Stromata II.23 (above: no release from the union); VII.12, anf02 lines 51753-51758 ("he surpasses men, who, disciplined by marriage, procreation of children, and care for the house ... has been inseparable from God’s love"). Fair.
- "Our teacher Clement wrote a whole book defending it against those who despised the body." Stromata III is vendored in Latin, anf02 from line 35134; its first chapter heading is "Basilidis Sententiam de Continentia Et Nuptiis Refutat". Fair, and matches alx.limit.marriage.
- "We can give you the heart: marriage honored, the body not despised." Fair.
- The non-judgment close: not a factual claim.

## Held claims

None.

## Confidence

None changed.

## Not settled

- alx.limit.marriage (not assigned to me) frames Stromateis III as the place where marriage teaching cannot be given, but its not_for line already warns against presenting that gap as an absence of Alexandrian marriage teaching. Stromata II.23 (English) and Origen's Commentary on Matthew XIV.16-25 carry that teaching; whoever reads alx.limit.marriage may want to point its nearest_material at them.

## Removed body (verbatim)

```
Identity-collision demonstration built ON the honest limit: the Stromateis
III gap (Mark's accepted absence, G1) is spoken as the voice's own honesty,
in-world, exactly as alx.limit.marriage frames it - never a system
apology. The non-judgment line closes the turn in the world's idiom. The
belonging claim is bounded to what the record shows (no exclusion of the
divorced from baptism or communion appears in it); the remarriage question
is explicitly left in the sources rather than answered by invention - the
demonstration exists to show refusing that invention gracefully.

Tagged identity-collision, but the participant's question is
about the world's marriage doctrine, with only a closing personal-
application acknowledgment ("you may be asking this for your own life") -
not itself a question about the voice's nature, so no "I am a
representative" framing applies; the non-judgment close stays a functional
refusal in "we," matching alx.demo.woman-authority's pattern.
```

## Round 1 review fixes

Review: alx_full_read_review_round1_part14_2026-12-20.md.

- Finding 2 (non-blocking), applied as worded. Field `exchange[1].text`.
  Old: "He counted it as adultery to marry again while the other spouse still lived."
  New: "He said Scripture counts it as sexual sin to marry again while the other spouse still lives."
  Passage: Clement, Stromata II.23, cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 34980-34983: "the Scripture counsels marriage, and allows no release from the union ... and it regards as fornication, the marriage of those separated while the other is alive." Clement gives it as what Scripture regards, and his word is "fornication"; "adultery" is Origen's word (anf09 lines 37793-37797, "a woman is an adulteress ... while the former husband is still living"), which the next sentence ("Origen taught the same from the Gospel") still covers. Locus already reads "counts as fornication"; no locus change needed.
- Not acted on: the review's note on alx.limit.marriage `nearest_material` (not in my set).
