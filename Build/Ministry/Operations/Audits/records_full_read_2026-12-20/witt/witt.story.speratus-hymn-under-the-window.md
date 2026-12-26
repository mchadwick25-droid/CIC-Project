# witt.story.speratus-hymn-under-the-window

Sentences read: 22 | supported+fair: 17 | stretch: 1 | unsupported: 0 | contradicted: 2 | false limit: 0 | rests on unvendored/editor: 2 | changed: 4 | held: 0

## Changes
1. text, second paragraph. OLD: "The tradition Bacon's Introduction relates - and relates only as tradition, in his own words, not as a thing he had witnessed or found documented - is that this same hymn was once sung beneath Luther's own window by a wanderer down from Prussia, and that the singing moved Luther deeply. Bacon points to a trace that seems to bear this out:" NEW: "Later tellers relate that this same hymn was once sung beneath Luther's own window by a wanderer down from Prussia, and that the singing moved Luther deeply. They tell it without a date, and none of them saw it. One later editor points to a trace that seems to bear this out:". Classes: contradicted ("relates only as tradition, in his own words"): the Introduction states it flatly, "the hymn Es ist das Heil, which caused Luther such delight when sung beneath his window by a wanderer from Prussia" (cic/texts/luther_hymns_bacon-allen.txt, lines 689-692); only the tune-note says "is related" (lines 105-108). Contradicted ("not ... found documented"): the Introduction cites an earlier writer for it, note 4, "Merle d'Aubigne, History of the Reformation, Vol. III." (line 872). Also a modern editor's name voiced in an emic field (horizon gate); now "later tellers" and "one later editor".
2. modern_contrast. OLD: 'A modern reader given this story as "Speratus sang under Luther's window"' NEW: "A modern reader given this story as Speratus singing under Luther's window". Class: three-plus-word quoted span matching no vendored file.
3. modern_contrast. OLD: "a hymn's felt power on one unnamed listener's account, not a meeting between two named men." NEW: "a hymn's felt power on Luther, sung by an unnamed wanderer, not a meeting between two named men." Class: contradicted by the record's own passage: the listener is Luther, named; the unnamed one is the singer (lines 105-108, 689-692).
4. sources: added exact lines to the locus (105-110, 683-692, note 4 at 872). use_note.status reviewed to provisional.

## Checked and left as it is
- 1524 hymn-book with eight hymns, four by Luther, three by Speratus, one of them "Es ist das Heil": lines 683-690. Supported ("Wittenberg's first hymn-book" is fair for "The earliest hymn-book of the Reformation ... published at Wittenberg in 1524").
- Luther's three Psalm versions in the "Eight Songs" all set to this tune: lines 105-110. Supported, as an editor's point voiced as one later editor's.
- "That shows only that Luther used the tune. It does not show that any singer stood beneath his window." Fair.
- Third paragraph and absent_detail: the text never names the singer as Speratus. Searched the file for wanderer and Prussia: only lines 691-692. True. "No date": true of both passages. "no one else tells that the scene happened at all - only the tradition itself": searched every vendored file named by witt source records for wanderer, Prussia, "Es ist das Heil"; no other telling. True.
- tellable_as, telling, use_note: supported and fair.

## Held claims
None.

## Confidence
None changed.

## Removed body (verbatim)
```
Converted at B-4 from Doc_09 witt-S10 (witt_Doc_09_Story_Inventory.md SS2), with one disclosed
refinement: Doc_09's own framing names Speratus as the wanderer under the window; this record's own
direct re-reading of the vendored text (cic/texts/luther_hymns_bacon-allen.txt, lines 100-113 and
685-696) found the wanderer named only as "a wanderer from Prussia," with Speratus named exclusively as
the hymn's author - so this record narrates the anecdote at the narrower, more cautious identification
the primary text itself supports, the same discipline the Gallic precedent applied when an editorial
place-name (Amiens) was excluded from a story's own narrated text because the primary author's own
words did not supply it. This is a narrowing of how the anecdote is narrated, not a disagreement with
Doc_09's tier or confidence assignment, both of which are carried forward unchanged. Source Registry
(Native, Secondary).

Register note: close-third-person throughout; the anecdote is repeatedly marked as "the tradition" or
"related," never narrated as settled fact.

FEC / GRAVITY LINKAGE (closed at B-5): the connection this record's own Doc_09 entry named above is now a real relations[] entry in this file's frontmatter -- associated-with to G11 (German for the people: vernacular teaching and singing, Latin retained for the learned [SUPPORTING]) -- with the reciprocal edge declared on each gravity record itself (witt.gravity.*), exactly as this note said it would when B-5 ran. No longer parked.
```

## Not settled
- The whole story rests on nineteenth-century editors (Bacon and Allen, 1883, citing Merle d'Aubigne). The record now voices them as later tellers. Whether a story resting only on later editors belongs in the voice at all is for the project lead.
- Dates: "printed in 1524" (lines 685-688, editor) and use_note.years 1524 to 1546. Left as is.

## Round 1 review fixes
Review: witt_full_read_review_round1_part15_2026-12-20.md.
- Finding 4, `narrative_tier_justification`: applied as worded. Old: "Bacon's own language marks the anecdote as related, not documented from his own witness or from a dated primary source - attributed". New: "Bacon's tune-note calls the anecdote "related"; his Introduction states it outright and cites Merle d'Aubigne. No one tells it from his own witness, and no dated text of the time tells it. It is attributed". Passage: cic/texts/luther_hymns_bacon-allen.txt, lines 105-107 (tune-note), "is related to have made so deep an impression on the Reformer"; lines 689-692 (Introduction), "the hymn _Es ist das Heil_, which caused Luther such delight when sung beneath his window by a wanderer from Prussia.4"; line 872, "4 Merle d'Aubigne, History of the Reformation, Vol. III."
- Finding 4, `confidence.divergence_note` ("the anecdote is "related" (twice, at both loci read)"): the same fault, left for the lead by rule.
- Cross-set item (part 13, line 158): checked whether this story says nothing else is known of Speratus. It does not. `text` says only that "the account" names him as the hymn's author, which is true of Bacon lines 683-692; `tellable_as` "We do not know who the singer was" is about the singer. Declined; no change.
