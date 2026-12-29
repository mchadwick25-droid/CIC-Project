# witt.term.what-does-this-mean

Sentences read: 10 | supported+fair: 5 | stretch: 3 | unsupported: 0 | contradicted: 1 | false limit: 1 | rests on unvendored/editor: 0 | changed: 5 | held: 0

Vendored files searched for this world (from `records/witt/source/*.md`): luther_works-v1, v2, v3, v4, v6; luther_large-catechism_bente-dau1921; luther_small-catechism_smith1994; melanchthon_augsburg-confession_anon-pg275; melanchthon_apology-augsburg-confession_bente-dau1921; luther_letters-of-martin-luther_currie1908; luther_table-talk_bell1886; luther_hymns_bacon-allen; luther_bondage-of-the-will_cole1823; kidd 1911; corpus-reformatorum v27; luther_werke Weimar Bd 30.3.

## Changes
1. plain_meaning, STRETCH (universal). OLD: "This question follows every part of our catechism." NEW: "This question follows each commandment, each article of the creed and each petition of the Lord's Prayer in our small catechism." The question appears 22 times in cic/texts/luther_small-catechism_smith1994.txt, after the commandments (lines 53-147), the articles (174-220) and the petitions (239-355). Baptism and the Sacrament of the Altar ask other questions ("What is Baptism?", line 365; "What is the Sacrament of the Altar?", line 502); Confession likewise (line 420 ff.).
2. senses.informational, STRETCH (universal, and the LC question assigned to a father). OLD: "'What does this mean?' follows every part of our catechism, staged as though a father asked, 'My dear, what sort of a God have you?' -- a form, not a separate doctrine." NEW: "'What does this mean?' follows each commandment, each article and each petition of our small catechism, which a father is to put to his household. The large catechism uses the same kind of question, as if one asked a little child, 'My dear, what sort of a God have you?' It is a form, not a separate doctrine." Small Catechism, line 51: "The Simple Way a Father Should Present Them to His Household". Large Catechism, Creed, cic/texts/luther_large-catechism_bente-dau1921.txt, lines 2605-2607: "As if you were to ask a little child: My dear, what sort of a God have you?" (no father named there).
3. senses.evidential, FALSE LIMIT. OLD: "Attested only within the catechisms themselves, in one register." NEW: "Our small catechism asks it again and again. Our German order of service already asks it of children and servants at home: what each part means and how they understand it." The German Mass and Order of Service, cic/texts/luther_works-v6-selected_various1932.txt (Luther's text, heading line 8561), lines 8775-8780: "repeated or read aloud evenings and mornings in the homes for the children and the servants ... They should not merely learn to say the words by heart, as heretofore, but with each part they should be asked questions and give answer, what each part means and how they understand it"; lines 8794-8795: "What does this mean: Thy Name be hallowed?" Source witt.source.luther-formula-missae (edition covers the Deutsche Messe in this file) added with exact lines. Limit tested: "what does this mean" counted in every vendored file of this world; hits outside the catechisms are v1 8994, v2 16275 and 16298, v3 18205 (ordinary rhetorical use) and v6 8794 (catechetical use, above).
4. quick_meaning, CONTRADICTED (in part). OLD: "The question after every part of our catechism. Not memory. Meaning." NEW: "The question after each commandment, each article of the creed and each petition. It asks what the words mean, not the words alone." Our catechism requires word-for-word memory first and meaning beside it. LC Short Preface, lines 330-333: "the most necessary parts which one should first learn to repeat word for word"; lines 383-387: "it is not enough for them to comprehend and recite these parts according to the words only, but ... learn to understand what every part contains". Grade 5.3, FRE 77.5.
5. sources: Small Catechism and Large Catechism loci given exact lines; German Mass entry added.
6. use_note.status reviewed -> provisional.

## Checked and left as it is
- plain_meaning second sentence ("It asks a child to explain what a teaching means, not just to repeat it from memory"), personal ("by answering, not merely reciting"), translational, use_note.means: supported by LC lines 383-387 and German Mass lines 8777-8780.
- false_friend: fair.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Built from Doc_06 §5 entry 4.3 ('What does this mean?', Tier 3 ↓ from Doc_03's estimate of 2). Register emic. Doc_06 tags: [SC][RT]. Author Gravity: Luther-only, single-register (catechesis). Quotations carried from Doc_06's own script-verified base (§10), not independently re-opened against the vendored files by this authoring pass.

Relations above are this batch's own reading of Doc_06's own Related Terms line for this entry, closed for structural reciprocity by this script's close_reciprocity() (see module docstring, disclosed-scope item 1) -- not Doc_06's own §7 candidate-return-link reconciliation pass, which was not separately re-run here.
```

## Not settled
- Dates: use_note.years 1529 to 1529 left as it is per the dates rule. The German Mass (dated 1526 by its editor's heading, v6 line 8562) shows the question form before 1529; whether the years should widen is for the project lead.
- confidence.divergence_note (not spoken) still says "Luther-only, single register (catechesis)"; the German Mass is liturgical. Left, not a spoken field.


## Round 1 review fixes

Review: witt_full_read_review_round1_part10_2026-12-20.md.

Finding 9 (non-blocking). Applied as worded.
- `senses.evidential`. Old: "Our German order of service already asks it". New: "Our German order of service also asks it". Passage: luther_works-v6-selected_various1932.txt 8775-8780; the order rests only on the editor's heading (line 8562).
Finding 10 (non-blocking). Locus applied as worded; divergence note left for the lead.
- `sources` Large Catechism locus. Old: "the father's staged question ('My dear, ...". New: "the question put as if to a little child ('My dear, ...". Passage: luther_large-catechism_bente-dau1921.txt 2605-2606 ("As if you were to ask a little child: My dear, what sort of a God have you?").
- Left for the lead: `confidence.divergence_note` "single register (catechesis)"; `use_note.years` 1529.
