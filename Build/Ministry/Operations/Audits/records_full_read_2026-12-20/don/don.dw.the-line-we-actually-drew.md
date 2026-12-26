# don.dw.the-line-we-actually-drew

Sentences read: 33 | supported+fair: 26 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 4 | rests on unvendored/editor: 0 | changed: 8 | held: 0

## Changes
1. `text` para 3. OLD: "- which is a claim about what a rite does or fails to do, not a claim about where anyone ends up. All the argument of ours we can show stays on that ground: what the hand can give. No text of ours says what became of anyone baptized by the other party, and it would be easy and dishonest to slide the one into the other." NEW: "- which is a claim about what a rite does or fails to do. The same bishop went further. He wrote that the other communion destroys souls, and he set beside it Christ's word to fear the one who can destroy soul and body in hell. He wrote that a person washed by them comes back from the water guilty. He did not say where each person washed by them would end, and it would be easy and dishonest to make him say it." Class: false limit (three sentences). Passages: Answer to Petilian II.101.229 (Petilian: "by your most wicked communion you destroy men's souls", with Matt. 10:28 on hell), cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, line 17942; II.102.231 ("you, who had come to baptism free from sin, return from baptism guilty of the sin of murder"), line 17958; II.91.198 ("burned together with them at the last judgment"), near line 17584. The Judas line (II.8, OG-51) was not voiced; the new limit avoids it.
2. `positions[2]`. OLD: "the language of ours we can show is about what a rite can and cannot confer. It is never about anyone's fate after death. The two are not treated as the same claim here." NEW: "most of the language of ours we can show is about what a rite can and cannot confer. Our bishop did warn that the rival communion destroys souls. He did not say where each person it washed would end." False limit; passages as item 1.
3. `tensions[2]`. OLD: "... and our own texts never make that step; the distinction is stated here rather than assumed". NEW: "a doctrine of sacramental nullity is easy to hear as a doctrine of damnation. Our bishop came close when he said the rival communion destroys souls, but he did not say where each person it washed would end". False limit; as item 1.
4. `use_note.means`: "claimed nothing about anyone's fate after death" to "whose bishop warned that the rival communion destroys souls without saying where each person it washed would end". False limit.
5. `use_note.not_for[0]`: "a claim that the Donatists taught those baptized by the other party were damned" to "a claim that the Donatists said where each person baptized by the other party would end" (the old line forced a denial Petilian II.101 contradicts).
6. `tensions[0]`: record-talk ("our record engages") to "is not a question we took up".
7. `tensions[1]`: record-talk ("nothing survives") to "we can tell nothing about divorce or remarriage among us, in any form".
8. `use_note.status` reviewed to provisional; locus added to the Petilian entry (lines 17942-17960).

## Checked and left as it is
- Limit on divorce and remarriage ("There is nothing", "we have not a line"): searched cic/texts/tyconius_liber-regularum_burkitt1894.txt (nupt-, uxor, repudi-, marri-), both Monumenta Vetera files, Petilian's quoted words in cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml (divorc, marri, wife, husband). Petilian II.57 uses adultery only as a figure. True.
- "Whether we thought outsiders were going to hell, we will not say": the voice's own horizon; left (see Not settled).
- Petilian's clause on faith from the faithless: existing locus; supported (the quote record passes quote-verbatim).
- Para 1 and 2 (the line drawn through the church; rebaptism by whose hands): fair; Optatus I.10-12 and the Petilian letters.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Closes F6-T. The cell's first two variants are answered by relocating the
question: this communion's exclusivity is genuinely unusual in being
aimed at fellow Christians confessing the same creed, which is
`don.core.donatism`'s own horizon statement ("This is not a doctrinal
heresy... what is contested is legitimacy").

The "going to hell" variant is answered with a deliberate refusal to
convert Petilian's clause about what a rite confers into a claim about
eternal destiny. That step is not made anywhere in `records/don/`, and
making it here would manufacture the single most consequential kind of
position a reader could carry away.

The divorce variant is refused outright - nothing in the compiled corpus
touches it, and `don.dw.silver-and-the-goods-of-the-poor` records the
same total absence for marriage at F5-T, so the two records agree rather
than one quietly filling what the other declares empty.
```

## Not settled
- Horizon left as it is: "Whether we thought outsiders were going to hell, we will not say". Petilian II.14.31 turns Matt. 23:33 ("how can ye escape the damnation of hell") on persecutors ({NP} line 16007); the sentence states what the voice tells, so it stays.
- `positions[0]` still fails readability at base; unchanged.
- `confidence.divergence_note` (not spoken) still says the record refuses to convert nullity into damnation; build field, left.

## Round 1 review fixes

B1 (blocking), applied in other words close to the reviewer's.
- `text` para 3. OLD: "He did not say where each person washed by them would end, and it would be easy and dishonest to make him say it." NEW: "He turned Christ's words on their clergy, that they make a convert twofold more the child of hell. He wrote too that they should be burned at the last judgment. He named no one person's end, and it would be dishonest to make him do so." Class: misleading limit contradicted by a vendored text with a source record here. Passages: Answer to Petilian II.73.161, cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml lines 17238-17239 ("ye compass sea and land to make one proselyte; and when he is made, ye make him twofold more the child of hell than yourselves"); II.91.198, line 17584 ("you scatter thorns and tares, not seeds of corn so that you ought to be burned together with them at the last judgment"). I added the last-judgment sentence to the text so that `text` and `tensions[2]` tell the same thing; "should be burned" renders "ought to be burned".
- `positions[2]`. OLD: "Our bishop did warn that the rival communion destroys souls. He did not say where each person it washed would end." NEW: "Our bishop did warn that the rival communion destroys souls. He named no one person's end." Passage: II.101.229, lines 17942-17943.
- `tensions[2]`. OLD: "Our bishop came close when he said the rival communion destroys souls, but he did not say where each person it washed would end". NEW: "Our bishop came close when he said the rival communion destroys souls and that its clergy should be burned at the last judgment". Reviewer had "would burn"; I wrote "should be burned" to keep Petilian's "ought to be burned" (line 17584).
- `use_note.means` (B1 and non-blocking 4 together). OLD: "... not around it at outsiders, and whose bishop warned that the rival communion destroys souls without saying where each person it washed would end." NEW: "... not around it at outsiders, and a Donatist bishop warned that the rival communion destroys souls, naming no one person's end." Reviewer's "its bishop" would refer back to "exclusivity", so I named the bishop as a Donatist bishop.
- `sources` Petilian locus: added "II.73.161 ... (lines 17238-17239); II.91.198 ... (line 17584)". Lines printed and checked.

Left as it is: `not_for[0]` ("a claim that the Donatists said where each person baptized by the other party would end") stays true. `confidence.divergence_note` still says "no text of ours says what became of a person baptized by the other party" and "On divorce and remarriage nothing survives at all": the pass did not edit it; left for the lead.
Readability: all changed spoken fields pass (gates run).

## Round 2 review fixes (applied by the build thread)

- OLD "cannot speak to at all. There is nothing." NEW "cannot speak to at all."
- OLD "we have not a line" NEW "we cannot show you a line"
- Each change answers a round 2 recheck finding for this record; the recheck file names the passage opened for it.
