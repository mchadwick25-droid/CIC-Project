Sentences read: 12 | supported+fair: 11 | stretch: 1 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 1 | held: 0

Quote `text` checked against cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 194-203 (Article II: Of Original Sin, heading at 192). It matches character for character. Fields graded: modern_lens_note, modern_rendering, use_note.means, use_note.not_for.

## Changes
- modern_lens_note. OLD: "and a disordered desire turned toward the self instead." NEW: "and a disordered desire instead." Class: stretch (added specific). The article names only "concupiscence" (cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 194-196, Article II: "without the fear of God, without trust in God, and with concupiscence"). The Apology's own gloss is concupiscence "which seeks carnal things contrary to God's Word, i.e., seeks not only the pleasure of the body, but also carnal wisdom and righteousness" (cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt, lines 344-349, Article II). Neither says "turned toward the self". "Disordered desire" is a fair rendering of concupiscence by that gloss.
- use_note.status: reviewed to provisional, because a spoken field changed.

## Checked and left as it is
- "The condition named here is not an act; it is a state we are born into": fair; "born with sin", "this disease, or vice of origin" (lines 194-197).
- "the remedy named in the same breath is not effort but a new birth, through baptism and the Holy Spirit": fair; "not born again through Baptism and the Holy Ghost" (198) and the condemnation of those who "argue that man can be justified before God by his own strength and reason" (200-203).
- modern_rendering renders lines 194-203 faithfully ("concupiscence" as "evil desire", "original depravity" as "inborn corruption").
- use_note.means and the three not_for lines are true of the article.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
No sentence of the body only cited the passage (each carried pass talk), so the body was emptied whole. The quote check resolves the file from the source record's edition and passes.
```
Verified verbatim at this step (Answer-the-Canon pass, inserted between B-7a and B-8) directly against
the vendored cic/texts/melanchthon_augsburg-confession_anon-pg275.txt. `grep -n "Article II: Of Original
Sin\|bringing eternal death upon those not born again\|They Condemn the Pelagians"` returns the article
heading at line 192, "of origin, is truly sin, even now condemning and bringing eternal death" at line
197, and "They Condemn the Pelagians and others who deny that original depravity" at line 200. `sed -n
'192,203p'` confirms the whole span: heading at 192, the article's own definition at 194-198 (opening
"Also they teach that since the fall of Adam" at 194, closing "the Holy Ghost." at 198), and the full
condemnation clause at 200-203 ("They Condemn the Pelagians and others who deny that original depravity /
is sin, and who, to obscure the glory of Christ's merit and benefits, / argue that man can be justified
before God by his own strength and reason."). The `text` field quotes the condemnation clause to the
sentence's own actual end. No word added, dropped, substituted, or reordered within the quoted span.

This is the fuller span behind witt.term.sin's own informational sense, which already carries "born with
sin, that is, without the fear of God, without trust in God, and with concupiscence" from this same
article (F1-I) but whose own divergence_note discloses "the Apology's own Article II... remains unread by
this build" and that the confessional definition's own condemnation clause was not separately verified at
that authoring pass. This record verifies that fuller clause directly and grounds it as its own record,
without editing witt.term.sin. Ground for witt.dw.born-in-sin-fed-at-the-table (F1-T: original sin,
alongside faith alone and the bread and cup) and, via the baptism/new-birth clause in the same sentence,
for witt.dw.a-death-begun-that-a-child-receives (F4-T: infant baptism and being "born again"). Reciprocal
associated-with declared on both.
```

## Not settled
- Dates: use_note.means "(1530)" and speaker_or_author "the 1530 Diet of Augsburg" rest on the confession's setting; left as they are.

## Round 1 review fixes

Review: witt_full_read_review_round1_part16-17_2026-12-20.md.

- Finding 5, applied in other words. Field `modern_lens_note`. Old: "no fear of God, no trust in God, and a disordered desire instead." New: "no fear of God, no trust in God, and a desire that, as our Apology explains, seeks fleshly things against God's Word and trusts in them instead of God." Why other words: Article II itself says only "with concupiscence" (cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 194-196); the fuller gloss is the Apology's, so the sentence names the Apology rather than putting it in the article's mouth. Passage: cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt, Article II (heading line 150), lines 347-350, "the having concupiscence, which seeks carnal things contrary to God's Word, i.e., seeks not only the pleasure of the body, but also carnal wisdom and righteousness, and, contemning God, trusts in these as god things". Added `sources` entry: witt.source.melanchthon-apology-of-the-augsburg-confession, locus lines 344-350, license public-domain.
- Ruling (dates "(1530)", "the 1530 Diet of Augsburg"): policy, left for the lead; unchanged.
