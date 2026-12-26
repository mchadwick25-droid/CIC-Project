Sentences read: 33 | supported+fair: 29 | stretch: 0 | unsupported: 1 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 3 | changed: 4 | held: 3

# desert.story.pachomius-founding

## Changes
1. `text`. OLD: "The tradition also remembers that Pachomius was joined first by his own brother John, and then by others, at Tabennesi in the Thebaid." NEW: "The tradition also remembers that Pachomius lived at Tabennisi in the Thebaid." Class: rests only on an unvendored text (the Pachomian Lives, Veilleux, consult-only). Kept part: Palladius ch. XXXII (cic/texts/palladius_lausiac-history_clarke1918.txt, line 399), "TABENNISI is a place, so-called, in the Thebaid, in which there lived a certain Pachomius".
2. `text`. OLD: "Writing decades after Pachomius's death, Palladius found ... not a precise census. By another report, the community Pachomius left at his death in 346 stood at nine houses for men and two for women, with membership in the low thousands - likewise a rough estimate, not a precise count." NEW: "Writing decades after Pachomius's death in 346, Palladius found the community numbering some seven thousand men across its houses, thirteen hundred in the first and greatest - a witness's own rough count, not a precise census." Class: unsupported specific (the house counts and membership rest on a build document, Doc_01 SS2.1, not on a vendored text). The year 346 was moved, not removed (see Not settled: dates). Palladius ch. XXXII, line 405: "a number of these monasteries which have observed this rule, amounting to 7000 men ... the first and great monastery ... has 1300 members."
3. `absent_detail`. OLD: "The several tellings of the Lives overlap only in part, and we cannot say which version came first." NEW: removed. Class: rests only on an unvendored text (the Lives).
4. `use_note.not_for`: line "Presenting details found in only one telling of the Lives, such as the brother John, as settled" removed with the claim. `sources`: the desert.source.pachomian-corpus entry (kind vendored; its locus named only the brother John and further companions) removed, since no sentence now rests on it; Palladius locus given exact lines. `divergence_note`: the brother-John sentence and the Doc_01 death-time counts removed; it now notes that Sozomen III.14 gives the same two figures (npnf202, lines 31755-31760: "they reached to the number of seven thousand men. But the community on the island of Tabenna with which Pachomius lived, consisted of about thirteen hundred"). `use_note.status`: reviewed to provisional.

## Checked and left as it is
- The angel, the cave, the brass tablet, eating and working by strength, harder tasks for the strong, twenty-four sections by Greek letters, the private meaning "only the spiritual knowing what was meant", the stranger from another rule, three years before the sanctuary, Pachomius objecting that the prayers were few, the rule for the little ones, the perfect needing no rule: Palladius ch. XXXII, lines 399-403, each read.
- `telling` in full, against the same lines; its numbers against line 405.
- "a witness's own rough count, not a precise census": a fair caution on round figures; kept.
- `tellable_as`, `use_note.means` ("grew to thousands", line 405), `modern_contrast` (the angel's answer that the rule is pitched for the weak, line 403), `absent_detail` remaining sentences.

## Held claims
- "joined first by his own brother John, and then by others". Searched every vendored file named by desert source records for Pachomius with John and for his brother (Palladius Greek and Syriac, Sozomen III.14, Gennadius, Ethiopic Rules, Cassian, Jerome); none names him. Needed: a vendored English of the Pachomian Lives.
- "nine houses for men and two for women, with membership in the low thousands". Same search, and for nine monasteries and nunneries; none. Budge's own introduction (palladius_paradise-v1, line 495) is an editor's text and gives no such count. Needed: a vendored Lives or ancient count.
- "The several tellings of the Lives overlap only in part, and we cannot say which version came first." Needed: vendored Lives.

## Confidence
None.

## Removed body (verbatim)
```
The vision/tablet material is verified directly against the vendored
Palladius file (cic/texts/palladius_lausiac-history_clarke1918.txt,
ch. XXXII, line 397 - the same passage desert.force.formation-at-scale
cites). The tablet's own content is paraphrased rather than quoted at
length; desert.quote.pachomius-angel-tablet carries the direct
quotation of its opening clause.

The closing sentence keeps Palladius's own present-tense report (seven
thousand men, thirteen hundred at the first house, written decades after
Pachomius's death) grammatically distinct from the death-time house
count and membership estimate, which are attributed to Doc_01 SS2.1
directly (in divergence_note, matching desert.story.antony-withdrawal's
own convention for citing that document in a story record).
The text uses Palladius's own wording,
"not allowed to enter the sanctuary." Doc_01
SS2.1's own hedge on the membership figure ("should be read as an
order-of-magnitude indicator rather than a precise census") and
Palladius's own AUTHOR GRAVITY caution on his population figures are
both carried in the compiled text.

Formation significance: directly generates desert.gravity.koinonia
(Supporting) and is the founding episode desert.force.formation-at-scale
documents. At the institutional register it shows the Rule's own origin
story: authority here is given by vision and written down, not only
earned through personal relationship, the same contrast
desert.gravity.authority-tension names.
```

## Not settled
- Not settled: dates. `text`: "Pachomius's death in 346" and "Writing decades after Pachomius's death" rest on the standard chronology, not on a vendored ancient text. Kept per the dates rule; 346 was carried into the kept sentence when the held sentence was cut.

## Round 1 review fixes

Review: desert_full_read_review_round1_part10_2026-12-20.md.

- Finding 3 (non-blocking): asks to add a sentence to `divergence_note` (Palladius ch. VII, line 227, "archimandrite over 3000 men"). Not applied: `divergence_note` is left for the project lead.
- Same fault as the kellia-day ruling (record-talk "This world's own record" and a record id in `modern_contrast`), fixed for consistency. OLD: "This world's own record frames the angel and tablet as an answer to a real, specific problem this world faced (desert.force.formation-at-scale: how a formation demanding one extraordinary hermit's own intensity could work for many, not one man's ambition), and the vision itself carries Palladius's own hagiographic frame rather than neutral incident report." NEW: "Our telling frames the angel and the tablet as an answer to a real problem we faced. A way of life that asked so much of one hermit had to work for many. The rule was pitched so that even the weak could keep it. It was not one man's ambition. And the vision is told in Palladius's own frame, as a holy story, not as a plain report." Passage: Palladius ch. XXXII (palladius_lausiac-history_clarke1918.txt, line 403), "I gave this rule so as to make sure in advance that even the little ones keep the rule", and the perfect need no rule. First sentence with "modern" left (world rule).
- Cross-set: part 12 (Mark-at-Alexandria origin telling) checked: this record lists no origin tellings; no change. Part 9 (inside-versus-outside contrast) checked: this record does not set the Ethiopic text against Palladius; no change. Part 4 (nine and two houses held): still held here; consistent.
- License check: the one entry has `license: public-domain`. Sound.
- Body: already empty.
