# don.quote.the-shores-are-covered: full read (part 20)

Sentences read: 17 | supported+fair: 14 | stretch: 2 | unsupported: 0 | contradicted: 1 | false limit: 0 | rests on unvendored/editor: 0 | changed: 2 | held: 0

`text` checked against `cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml`, lines 15512-15513 (Answer to the Letters of Petilian, Book I, ch. 10, sect. 11): matches character for character.

## Changes
1. Field `modern_lens_note`. OLD: "The ferocity of the language and the quietness of the reversal sit in the same record, unreconciled, and that is precisely why the decree survives: the man quoting it built his central case on the gap." NEW: "The fierce words and the later return stand side by side, unreconciled. Augustine quotes the decree to press that gap against us." Classes: contradicted ("quietness of the reversal": the same passage has Optatus Gildonianus "advancing with a military force" to suck the two bishops back), stretch (an added causal link, "precisely why the decree survives", and a ranking, "his central case"; also the barred word "survives" and "the same record"). Passage: Book I, ch. 10, sect. 11, lines 15508-15514: "In such gross terms indeed, do they insult those who were guilty of schism from their body, that they call them dead and unburied; but certainly they ought to have wished that they might obtain burial, if it were only that they might not have seen Optatus Gildonianus advancing with a military force, and like a sweeping wave ... sucking back Felicianus and Prætextatus once again within their pale".
2. Field `modern_lens_note`. OLD: "Hearing it read aloud, remember also that it was drafted to be acclaimed, and was: the same source records that it "formerly called forth shouts of unreserved applause."" NEW: "Hearing it read aloud, remember also that it was cheered when it was read out to be decreed. Augustine says it "formerly called forth shouts of unreserved applause."" Class: stretch (purpose: "drafted to be acclaimed"; the passage says it was cheered when recited "for the purpose of being decreed"). Passage: lines 15508-15512: "the noble decree of that Council of theirs which formerly called forth shouts of unreserved applause when it was recited among them for the purpose of being decreed".
3. Field `sources[0].locus`: range widened from 15512-15513 to 15508-15514, naming the applause line.
4. `use_note.status`: reviewed to provisional.

## Checked and left as it is
- "This is not a description of anything that happened. Nobody drowned." and the figurative reading: fair; Augustine reads the words as calling the condemned "dead and unburied" (line 15514).
- "Felicianus of Musti and Praetextatus of Assuris, were restored to office by the same communion - with neither their baptism nor their ordination repeated": supported, though not by the passages this record cites. On Baptism I.1.2 (`cic/texts/npnf104_...xml`, lines 10830-10837): those ordained before their secession "are certainly not ordained again" and Felicianus "was not held by the Donatists themselves to have lost either the sacrament of baptism or the sacrament of conferring baptism"; Letter LI to Crispinus (`cic/texts/npnf101_augustine-confessions-letters.xml`, lines 29555-29575): "in the case of none of them has the rite of baptism been repeated" and the bishops' "renewal of ordination". Sentence not changed, so no locus added.
- "with troops that came with a bishop enforcing the reconciliation": supported, line 15514.
- `modern_rendering`: faithful.
- `use_note.means` and `not_for`: true.

## Held claims
None. Taken out as stretches and not replaced: "precisely why the decree survives", "built his central case on the gap", "drafted to be acclaimed".

## Confidence
None.

## Removed body (verbatim)
```
Verified verbatim against the vendored
`npnf104_augustine-anti-manichaean-anti-donatist.xml`, in the passage
where Augustine introduces the words as coming from "the noble decree of
that Council of theirs which formerly called forth shouts of unreserved
applause when it was recited among them for the purpose of being
decreed." No wording added, dropped, or reordered.

The same volume quotes the decree a second time in a shorter and slightly
differently worded rendering ("Even after the manner of the Egyptians,
the shores are full of the bodies of the dying, on whom the weightier
punishment falls in death itself, in that, after their life has been
wrung from them by the avenging waters, they have not found so much as
burial"). The fuller of the two is carried here; the existence of the
second is recorded in `divergence_note` rather than left for a reader to
discover as a discrepancy.

Register `emic`: the speaker is a council of this communion's own
bishops, and the words are its own decree, even though the only channel
by which they reach us is the opponent who quoted them to destroy the
argument they came from. `don.story.bagai-reconciliation` already carries
the same passage as narrative; this record carries it as attributable
speech with the transmission stated.

MODERN RENDERING re-authored: see `worlds/don/Open_Gaps_Tracking.md`
OG-18 for what changed and why. Reciprocal relation declared on
`don.dw.what-we-never-settled`.
```
No sentence of the body only cites the passage with a `cic/texts/` path, so none was kept; the quote checker resolves the file from the source record's `edition`.

## Not settled
- Dates: `speaker_or_author` and `use_note` give 394; "Within a few years" (the restoration) rests on the standard chronology. Left as they are.
- `speaker_or_author` "three hundred and ten bishops" stands in the cited NPNF volume only in the editor's endnotes (lines 10836, 10909). Augustine's own Latin gives the number in Contra epistulam Parmeniani (`cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt`, lines 3767-3769, "plenarii concilii trecentorum decem, cum ex uniuersis prouinciis Africae conuenerunt"; lines 3776-3777, "trecenti decem plenarii concilii"), a work scoped to presence only. `speaker_or_author` is never changed.
- The second source's locus (Contra Cresconium, "the same decree quoted again") rests on a presence-only source; left as it is.

## Round 1 review fixes
- Finding 4 (part 20, non-blocking). Applied as worded.
  - `modern_lens_note`. OLD: "Augustine quotes the decree to press that gap against us." NEW: "Augustine quotes the decree to press that gap against this communion."
- Finding 5 (part 20, non-blocking). Applied in other words. The brief bars a new citation of a source the record does not already cite unless a blocking finding requires it, so no `don.source.augustine-on-baptism-against-donatists` entry was added. Instead the existing `don.source.augustine-answer-to-letters-of-petilian` locus was widened to the passages in the same work that carry the claim "with neither their baptism nor their ordination repeated":
  - Locus OLD ending: "...Optatus Gildonianus advancing with a military force to bring Felicianus and Praetextatus back)". NEW ending: "...to bring Felicianus and Praetextatus back); chapter 11 (line 15521; those Praetextatus and Felicianus baptized kept in communion without being again baptized); chapter 13 (lines 15538-15541; no one rebaptizes them, and the condemned are restored again to their position)".
  - Passages: `cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml`, I.11.12, line 15521 ("those whom Prætextatus and Felicianus baptized while they were yet in communion with Maximianus are now retained among them, sharing in their communion, without being again baptized"); I.13.14, line 15538 ("no one rebaptizes those who were baptized in a wicked schism") and line 15541 ("restored again to their position after condemnation"). The reviewer's On Baptism I.1.2 (lines 10830-10831, "are certainly not ordained again") states the ordination half more directly; listed here, not cited.
- License line of the existing entry untouched.
- Left for the lead: `divergence_note` ("the reason they survive...", "Nothing independent of Augustine preserves the decree"), not edited by the pass, left by rule; `speaker_or_author` "three hundred and ten bishops" (finding 7 class).
