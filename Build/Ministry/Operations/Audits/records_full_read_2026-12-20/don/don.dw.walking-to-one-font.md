# don.dw.walking-to-one-font

Sentences read: 33 | supported+fair: 27 | stretch: 4 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 7 | held: 0

## Changes
1. `text` para 3. "Almost everything you have of our inner life comes from people who were arguing with us" to "Much of what is told of our inner life comes from people who were arguing with us". Stretch (the Passiones are our own: Passio Donati, Passio Marculi, the Macrobius letter, cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt).
2. `text` para 4. "because it is the one thing we did think through to the bottom" to "because it is a thing we did think through to the bottom". Stretch (ranking; Tyconius's rules are another thing thought through).
3. `text` para 4. "We did not examine the person coming. We examined the hand." to "Our doctrine did not examine the person coming. It examined the hand." Stretch (universal practice claim; the support is Petilian's doctrinal clause, not an account of practice).
4. `text` para 4. "in the harshest words it owned" to "in harsh words". Stretch (ranking). Passage: Answer to Petilian I.10.11, cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml lines 15502-15512 (the decree quoted); III.39.45, line 18842 (received back with no question about baptism). Locus added.
5. `tensions[0]`: record-talk ("no account survives") to "we cannot tell you what undergoing that washing was like, from anyone who underwent it".
6. `tensions[1]`: "comes mostly from" to "Much of what is told of our inner life comes from"; record-talk and as item 1.
7. `use_note.not_for[2]`: "a preserved pastoral saying" to "a pastoral saying we handed down" (record-talk). `use_note.status` reviewed to provisional.

## Checked and left as it is
- "We did not think of that as washing you twice": Petilian, Answer to Petilian II.23.51, cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml ("if you say that we give baptism twice over, truly it is rather you who do this"). Supported.
- Petilian's clause on the conscience of the giver: quote record passes quote-verbatim. Supported.
- "None of us left a page of that. Not one ordinary member of ours wrote down what he felt at the water, or what he prayed at night.": searched both Monumenta Vetera files (Passiones, Macrobius), the Deo laudes stones, Tyconius, Petilian's quoted words. The Passio writers speak of their own devotion to the martyrs (cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt lines 879-882), not of Christ to them personally. True.
- Para 1 (two fonts in a town): fair.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Closes C-P. The cell's three variants get three different treatments on
purpose. "How did you come to believe" is answered from the strongest
documented ground this world has (`don.term.rebaptism`: "the most
concretely lived thing in the whole communion"). "Who is Jesus to you,
not to your church" is answered by refusing - that is exactly
`don.core.donatism`'s own first `thin_topics` entry, and a manufactured
personal devotion here would be the clearest possible fabrication.

"Would Jesus have wanted anything to do with someone like me" is
answered from doctrine rather than from sentiment, because doctrine is
what survives: Petilian's own clause locates the scrutiny on the
minister, not on the comer, and `don.story.bagai-reconciliation` supplies
the one preserved case of the community readmitting people it had
condemned. Neither move invents a pastoral saying.

Paired with `don.quote.petilian-conscience-of-the-giver`, which carries the clause
verbatim; reciprocal relation declared there.
```

## Not settled
- `positions[3]` "without repeating either baptism or ordination": Answer to Petilian III.39.45 says "received with all honor ... without any question respecting their baptism"; ordination is implied by "with all honor", not stated. Left as fair; the lead may want a firmer passage (On Baptism II and Contra Cresconium lie outside scope).
- Dates: `use_note.years`. Left.
- `positions[0]`-`positions[2]` fail readability at base; unchanged.
- `confidence.divergence_note` (not spoken) still uses "survives"; build field, left.

## Round 1 review fixes

B2 (blocking), applied as worded.
- `text` para 4. OLD: "And when a council of ours took back clergy it had condemned in harsh words, it took them back without repeating anything". NEW: "And when we took back clergy that a council of ours had condemned in harsh words, we took them back without repeating anything". Matter 8 told the wrong way. Passages: Answer to Petilian III.39.45, cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml lines 18842-18844 ("after being condemned by the sentence of a Council of 310 bishops ... were yet again received with all honor by you, together with those whom they had baptized outside the pale of your communion, without any question respecting their baptism"); I.10.11, lines 15502-15514 (the decree, then Optatus Gildonianus "sucking back Felicianus and Praetextatus once again within their pale"). No passage has the condemning council receive them.
- `positions[3]`. OLD: "our own council received clergy it had condemned without repeating either baptism or ordination." NEW: "we received clergy our own council had condemned, without repeating either baptism or ordination." The ordination part rests on On Baptism I.1 (reviewer's ruling, lines 10830-10838).
- `sources` Petilian locus: "(line 18842)" corrected to "(lines 18842-18844)"; "received again ... without any question respecting their baptism" stands at line 18844.
`confidence.divergence_note` ("no account survives"): not edited by the pass; left for the lead.

## Round 2 review fixes (applied by the build thread)

- OLD "lines 18842-18844" NEW "lines 18842-18845" Passage: npnf104 line 18845 holds "were yet again received with all honor by you, together with those whom they had baptized ... without any question respecting their baptism".
- OLD "None of us left a page of that. Not one ordinary member of ours wrote down what he felt at the water, or what he prayed at night." NEW "We cannot show you a page of that. We cannot show you what any ordinary member of ours felt at the water, or prayed at night."
- OLD "- no ordinary member of ours left a word of personal devotion." NEW "- we cannot show you a word of personal devotion from an ordinary member of ours."
- Each change answers a round 2 recheck finding for this record; the recheck file names the passage opened for it.
