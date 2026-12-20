# witt.quote.second-article-of-the-creed

Sentences read: 14 | supported+fair: 12 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 2 | held: 0

Quote `text` checked against cic/texts/luther_small-catechism_smith1994.txt, lines 195-211 (heading "The Second Article" / "On Redemption" at lines 192-193): matches word for word. The `sources` locus (lines 195-211) is right. The old body named lines 186-205; those numbers were wrong for the file as it stands now (see Not settled).

## Changes
1. `modern_lens_note`. OLD: "The point of naming a price at all is to name what it was not: not gold, not silver, nothing we could ourselves have paid." NEW: "The price is named first by what it was not: not gold, not silver, nothing we could ourselves have paid." Class: stretch (added purpose link). The text names the price both ways, what it was not and what it was: "It did not cost Him gold or silver, but His holy, precious blood, His innocent body--His death!" (cic/texts/luther_small-catechism_smith1994.txt, lines 207-209, Creed, Second Article). "Nothing we could ourselves have paid" stands on the Large Catechism, Creed, Article II: "There was no counsel, help, or comfort until this only and eternal Son of God in His unfathomable goodness had compassion upon our misery" (cic/texts/luther_large-catechism_bente-dau1921.txt, lines 2714-2716).
2. `modern_lens_note`. OLD: "...is not a philosophical puzzle to us; it is why the price could be paid at all." NEW: "...is not a philosophical puzzle to us. The eternal Son of God became man, and suffered and died, so that he might pay what we owe." Class: stretch (added causal link: the two natures as the reason the price could be paid; neither catechism says it in that form). The milder form stands on the Large Catechism, Creed, Article II: "namely, that He became man, conceived and born without [any stain of] sin ... that He suffered, died and was buried, that He might make satisfaction for me and pay what I owe, not with silver nor gold, but with His own precious blood" (cic/texts/luther_large-catechism_bente-dau1921.txt, lines 2732-2737).
3. `sources`: added witt.source.luther-large-catechism with locus lines 2711-2737 for the two changed sentences.
4. `use_note.status`: reviewed to provisional (spoken field changed).

## Checked and left as it is
- "bought and won me" as commercial language, and "The price was a person, given.": fair (Small Catechism lines 205-209, "bought and won me ... His innocent body--His death!").
- "'personal Lord and Savior,' which we do not use": limit tested. Searched every vendored file named by a witt source record (luther_small-catechism, luther_large-catechism, luther_works v1-v4 and v6, luther_letters, luther_table-talk, luther_hymns, luther_bondage-of-the-will, luther_werke bd 30 abt 3, melanchthon augsburg-confession and apology, corpus-reformatorum v27, kidd documents) for "personal Lord", "personal Saviour/Savior" and "persönliche(n) Heiland": no hit. The limit holds.
- "we are not describing a private feeling we each produce": fair; Large Catechism, Article III: "For neither you nor I could ever know anything of Christ, or believe on Him, and obtain Him for our Lord, unless it were offered to us and granted to our hearts by the Holy Ghost" (lines 2781-2783, Article III).
- "we are a household reciting, together": supported; Small Catechism heading "The Simple Way a Father Should Present it to His Household" (line 172), and Large Catechism Short Preface: "which our children should be accustomed to recite daily ... every head of a household is obliged to do the same with respect to his domestics" (lines 330-336).
- `modern_rendering`: faithful to `text`; only sentence splits and "righteously, innocently and blessedly" rendered as "in righteousness, innocence and blessedness".
- `use_note.means` and all four `not_for` lines: supported or true.

## Held claims
None.

## Confidence
None.

## Not settled
- Dates: `use_note.means` "(1529)" rests on the source record's edition line, not on the vendored Smith translation's own text (which carries no 1529 date); left as it is per the addendum.
- The old body cited lines 186-205 for the passage; the file now has it at 192-211 (the `sources` locus already said 195-211). The new body gives the right lines.
- The new body is one citation sentence written fresh, since no sentence of the old body cited the passage without build talk.
- `confidence.divergence_note` (unvoiced) calls the Second Article "the household's weekly confession"; the Large Catechism's "at least once a week" (lines 241-242) is about the father examining the household, and lines 330-336 say "recite daily". Not changed (not a spoken field).

## Removed body (verbatim)
```
Verified verbatim at this step (Answer-the-Canon pass, inserted between B-7a and B-8) directly against
the vendored cic/texts/luther_small-catechism_smith1994.txt. `grep -n "The Second Article\|born of the
Virgin Mary, suffered\|rose again from the dead\|is risen from death, lives and reigns forever. Yes,
this is true."` returns hits at line 186 ("The Second Article"), line 190 ("Holy Spirit, born of the
Virgin Mary, suffered under Pontius Pilate,"), line 192 ("rose again from the dead, ascended to Heaven
and sat down at the right"), and line 205 ("is risen from death, lives and reigns forever. Yes, this is
true."). `sed -n '186,205p'` confirms the whole span read as one continuous unit: heading at 186-187
("The Second Article" / "On Redemption"), the creed's own wording at 189-194 (opening "And in Jesus
Christ" at 189, closing "living and the dead." at 194), "What does this mean?" at 196, and the household's
own explanation at 198-205 (opening "I believe that Jesus Christ is truly God" at 198, closing "Yes, this
is true." at 205). No word added, dropped, substituted, or reordered; blank lines in the source (188,
195, 197) are the file's own paragraph breaks, preserved here as the paragraph breaks in `text`.

This is the same passage witt.core.witt's own formation_logic and witt.voice.craft's own body note (the
"QUOTE / DOCTRINAL_WITNESS GAP" section) named as the natural ground for a future C-cell pass: "His own
word stands behind bread, behind water, behind the sentence of absolution spoken over a frightened
conscience" (witt.core.witt.formation_logic) is this same Second Article's own content, restated there in
the founder's telos language rather than the catechism's own words. It had no term, story, quote, or
doctrinal_witness record behind its own exact wording anywhere in this world's store before this record.
Ground for witt.dw.truly-god-and-truly-man (C-T: was Jesus God, did he die for our sins, is he a personal
Lord) and witt.dw.how-the-promise-reached-us (C-E: what did we have of Jesus, how did it reach us, how do
we know the resurrection happened) -- reciprocal associated-with declared on both.

speaker_or_author names the Small Catechism's own Second Article rather than a person: this is recited,
confessional text, not a remembered individual saying, and per Doc_10's own household-catechism ecology
these same words were prescribed for every household's weekly use under this program; how far households took
them up is Contested (witt.contested.household-catechism-reception) -- the household's
own "I" is deliberately corporate, not an invented individual's biography, matching this world's own
guard against any invented personal history.
```

## Round 1 review fixes

Review: witt_full_read_review_round1_part16-17_2026-12-20.md.

- Finding 6, applied as worded. Field `sources[1].locus`. Old: "lines 2711-2737". New: "lines 2709-2737". Passage: cic/texts/luther_large-catechism_bente-dau1921.txt, line 2709 opens the sentence "For when we had been created by God the Father"; line 2711 starts mid-sentence.
- Ruling on `divergence_note` "the household's weekly confession": LEFT FOR THE LEAD (not changed). The reviewer's proposed wording: "the household's daily confession, which the father was to examine at least once a week" (Large Catechism lines 241-242, "at least once a week"; lines 330-332, recite daily).
- Ruling (date "(1529)"): policy, left for the lead; unchanged.
