Sentences read: 16 | supported+fair: 13 | stretch: 1 | unsupported: 0 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 1 | changed: 3 | held: 1

# desert.story.kellia-day

## Changes
1. `text`. OLD: "The cell itself might be a single room, or a larger dwelling with several rooms, each with its own attached place of prayer." NEW: "The cell itself might be a single room, or a dwelling of two or three rooms, sometimes with one room kept for prayer." Class: rests only on an unvendored source (desert.source.kellia-excavations, kind unvendored, excavation reports). Milder form kept from Palladius, Lausiac History (cic/texts/palladius_lausiac-history_clarke1918.txt): ch. VIII, line 231, Amoun "made himself two round cells"; ch. XXXV, line 421, John of Lycopolis "made himself three cells ... One chamber was for his bodily needs, and another where he worked and ate, and the third where he prayed."
2. `text`. OLD: "Once a week, on the turn from Saturday to Sunday, we left the cell and went to the church for the synaxis: a vigil, worship, and a meal eaten together." NEW: "Each week, on Saturday and Sunday, we left the cell and went to the church for the synaxis: a vigil, worship, and a meal eaten together." Class: stretch (a narrower timing than the passages give). Passages: Palladius ch. VII, line 225, "They occupy the church only on Saturday and Sunday"; Cassian, Institutes III.2 (npnf211, lines 17794-17816), "no public services among them in the day except on Saturday and Sunday, when they meet together at the third hour for the purpose of Holy Communion"; III.8 (lines 18270-18300), the vigils "celebrated every week on the evening at the commencing the Sabbath" (Friday night into Saturday, not Saturday into Sunday); III.12 (lines 18468-18512), "on Saturday and Sunday ... it is usual for both dinner and supper to be provided"; Budge, Syriac Sayings sec. 85 (line 226), "a congregation on the Sabbath, or on Sunday" with cups of wine.
3. `absent_detail`. OLD: "No passage we have supports a general note about spare or limited meals, so none is given." NEW: sentence removed. Class: false limit. Budge, Syriac Sayings sec. 527 (cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt, line 2442), of the men in the cells: "after that they prepared the small quantity of food which they ate"; sec. 71 (line 198), the old men at Scete "did not usually eat, and never satisfied themselves". The matching `use_note.not_for` line "Adding details such as spare meals, which no passage of ours supports" was removed for the same reason, and the clause in `narrative_tier_justification` saying a diet clause was removed for want of a source was cut. No meal sentence was added to `text` (scope).
4. `sources`: apophthegmata locus no longer says constancy rests on the wider tradition, and adds sec. 85; Palladius locus adds the exact lines for ch. VII, VIII and XXXV; new entry desert.source.cassian-institutes (kind vendored) with III.2, III.8, III.12 and X.24.
5. `use_note.status`: reviewed to provisional.

## Checked and left as it is
- "the Psalms were recited constantly, or nearly so, alongside manual work": fair, from Cassian, Institutes III.2 (npnf211, lines 17808-17810): "manual labour is incessantly practised by them in their cells in such a way that meditation on the Psalms and the rest of the Scriptures is never entirely omitted." Locus now given.
- "handwork done both to make a living and as a discipline in its own right": Palladius ch. VII (line 225) "All these men work with their hands at linen-manufacture, so that all are self-supporting"; Cassian, Institutes X.24 (lines 24215-24245), Abbot Paul burned a year's work, "he performed it simply for the sake of purifying his heart, and strengthening his thoughts, and persisting in his cell".
- "as Antony did from the start of his withdrawal": Life of Antony sec. 3 (cic/texts/npnf204_athanasius-select-works-letters.xml, lines 31288-31291), "He worked, however, with his hands, having heard, 'he who is idle let him not eat,' and part he spent on bread and part he gave to the needy."
- "Not every cell held one person living entirely alone": Palladius ch. VII (line 225), "it is allowed to live alone, or with another, or with a number of others".
- "Then we returned to the week's own solitude"; `tellable_as`; `use_note.means`; the remaining `not_for` lines; `modern_contrast` (labor as discipline, Cassian X.24). The `absent_detail` limit "no text of ours tells one specific day this way" is true: Budge sec. 527 gives the general rule of the men in the cells ("In this way they filled up their day"), not one man's day.

## Held claims
- "each with its own attached place of prayer" (an oratory attached to every cell). Searched every vendored file named by desert source records (grep for oratory, cells, place of prayer); only Palladius ch. XXXV (John of Lycopolis, a cell where he prayed) gives a milder form, which is kept. Needed: a vendored text describing Kellia's cells, or a vendored excavation report.

## Confidence
None.

## Removed body (verbatim)
```
The unsourced diet element is not included.

The weekly synaxis element is sourced to desert.term.synaxis, a
registered, verified-direct term record anchored to vendored Palladius
ch. VII ("They occupy the church only on Saturday and Sunday"), cited
directly in relations[] and sources[]. The manual-labor element is
sourced to Vita SS3 and Palladius ch. VII. The text states both
configurations desert.source.kellia-excavations attests ("single cells
to multi-room hermitages"), rather than a household of one alone. This
record's relations are limited to what its own text actually
illustrates.

The compiled text names the manual-labor discipline itself, as
desert.gravity.manual-labor's own description states it ("hand-work
done both to live and as a discipline in its own right"), rather than a
specific craft ("weaving," "rope," "basket") that occurs zero times in
ch. VII, which names only "linen-manufacture." Ch. VII describes
Nitria, not Kellia; the locus states this explicitly rather than
implying the same settlement.

Formation significance: synthesizes desert.gravity.withdrawal and
desert.gravity.manual-labor, together with desert.term.synaxis's own
weekly rhythm, into one reconstructed day - the architectural and the
practiced day read as one account.
```

## Not settled
- The desert.source.kellia-excavations entry (kind unvendored) stays as it was; its locus still names "each with an attached oratory". Not settled: source record kind.
- `modern_contrast` says "This world's own record frames" and names a record id; wording, not a factual fault, left as it is.

## Round 1 review fixes

Review: desert_full_read_review_round1_part10_2026-12-20.md.

- Finding 1 (blocking), applied in other words (kept "for the synaxis" to tie the line to the term). `text` OLD: "Each week, on Saturday and Sunday, we left the cell and went to the church for the synaxis: a vigil, worship, and a meal eaten together." NEW: "Each week, on Saturday and Sunday, we left the cell and went to the church for the synaxis. We gathered for Communion and ate a meal together." Passages: Cassian, Institutes III.2 (cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, lines 17794-17816), among the Egyptians "there are no public services among them in the day except on Saturday and Sunday, when they meet together at the third hour for the purpose of Holy Communion"; Sozomen VI.31 (cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 39702-39711), at Cellia "They assemble together on the first and last days of each week"; Budge vol. 2 sec. 103 (anan-isho_paradise-v2-sayings_budge1907.txt, line 262), a brother in the Cells "when the brethren were assembled in the evening he used to flee to his cell in order that he might eat nothing in the church"; sec. 85 (line 226), "a congregation on the Sabbath, or on Sunday" and cups of wine. Confirmed the place fault: Institutes III opens on "the monasteries of Palestine and Mesopotamia" (line 17781). The vigil is held: no Egyptian passage found (searched as the reviewer lists).
  `sources`: III.8 and III.12 dropped from the Cassian locus; added a desert.source.sozomen-historia-ecclesiastica entry (VI.31, lines 39702-39711, kind vendored); added sec. 103 to the apophthegmata locus.
- Ruling on `modern_contrast` ("This world's own record frames ..."), applied in other words. OLD: "This world's own record frames the same rhythm (Psalms, manual work, the cell) as formation, not efficiency: the labor was itself a discipline as much as a livelihood (desert.gravity.manual-labor), not a productivity technique borrowed from elsewhere." NEW: "We held the same rhythm of Psalms, work, and the cell as a way of being formed, not a way to get more done. The work was a discipline as much as a living." (the reviewer's wording failed reading ease, FRE 55.8). Passage: Cassian, Institutes X.24 (lines 24215-24245), Paul burned his year's work, doing it to purify his heart. The first sentence with "modern" is left (world rule). Whether `modern_contrast` is spoken is left for the project lead.
- License slip check: the apophthegmata entry had no `license` line; added `license: public-domain` (Budge 1907, rights_status public domain by date). The desert.source.kellia-excavations entry has no license line and its source record gives none (unvendored, consult-only); left as it is, for the lead. No Praktikos entry in this record.
- Body: already empty; no body text.

## Round 2 review fixes (applied by the lead)
- part 10 finding 1: the sec. 103 locus now says it is the evening of the Great Sabbath and adds sec. 499 (line 1072).
