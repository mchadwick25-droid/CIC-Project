# don.term.purity-ministerial

Sentences read: 27 | supported+fair: 23 | stretch: 2 | unsupported: 0 | contradicted: 1 | false limit: 0 | rests on unvendored/editor: 0 | changed: 3 | held: 0

## Changes

1. Field `senses.informational`. OLD: "... This is a direct sharpening of Cyprian's mid-third-century African teaching, not an innovation of 311/312, which is part of why the position felt to its holders like the older and more African one." NEW: "... This sharpens Cyprian's African teaching of the mid-third century. It was not a new thing in 311/312, and those who held it leaned on Cyprian's authority." The first two sentences were split for readability (grade 8.4, ease 60.6) with no change of claim. Class: stretch (an inner feeling, "felt ... more African", that no passage gives). Passage: cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 10811-10822 (On Baptism, Book I, ch. 1, section 1, inside the scope Book I chs. 1 and 5): "the authority of the blessed martyr Cyprian, which they endeavor to use as a prop". Cyprian's teaching: cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 37509-37513 (Epistle 67.3): "ought to separate themselves from a sinful prelate"; lines 38053-38054 (Epistle 69): "how can he cleanse and sanctify the water who is himself unclean". Loci added to the existing `cyprian-epistles` and `augustine-on-baptism-against-the-donatists` entries.

2. Field `senses.evidential`. OLD: "Documented in existence, cross-voice attested: the clause is Petilian's own and was checked directly against the vendored text, and the Maximianist affair presupposes the doctrine independently of anything Augustine says about it. Augustine-mediated in texture -- the full chain of reasoning as it can now be reconstructed comes through the refutation that preserved it." NEW: "Petilian, bishop of Constantina, teaches it in his own words. We hear most of his letter as Augustine quotes it, clause by clause, in order to answer it." Class: record talk (barred in `senses.evidential`), and a stretch: the Maximianist affair is told only by Augustine in the texts this world holds (On Baptism I.1.2, I.5.7; Answer to Petilian I.10-12), so it is not independent of him. Passage: npnf104 line 15788 (Answer to Petilian, Book II, ch. 3, section 6): Petilianus said: "For what we look to is the conscience of the giver, to cleanse that of the recipient."; Book II title, line 15751: "Augustin replies to all the several statements in the letter of Petilianus".

3. Field `senses.translational`. OLD: "That answer became the mainstream one later, and it is exactly what was denied here." NEW: "That is the answer our opponents gave, Augustine among them, and it is exactly what was denied here." Class: contradicted horizon (the answer was already given inside the window, by our opponents). Passage: npnf104 line 18775 (Answer to Petilian, Book III, ch. 34, section 39): "the baptism of Christ, whether administered by an unrighteous or a righteous man, is nothing but the baptism of Christ"; On Baptism I.1.2 (lines 10826-10832). Locus added to the existing `augustine-answer-to-petilian` entry.

## Checked and left as it is

- `plain_meaning`, including the quoted span "What we look for is the conscience of the giver, to cleanse that of the recipient." (npnf104 line 18537, Book III; quote-verbatim gate passes). "A hand that was not clean had nothing to give away": Optatus I.10 (cic/texts/optatus_against-the-donatists.txt, line 153), Parmenian's words that one who is unclean cannot cleanse.
- `false_friend` and `use_note.not_for` line on Cyprian: fair, on the Cyprian passages above.
- `senses.personal`: fair. On Baptism I.5.6 (npnf104 line 10898) shows a person choosing where to receive baptism; Optatus I.4 (line 71) says the Donatists forbid their people to come to us.
- `senses.translational` rest: fair synthesis of the Petilian passages.

## Held claims

None.

## Confidence

None.

## Removed body (verbatim)

```
Built from Doc_06 SS1 entry 004 (Tier 2 -- doctrinal ground shared with Traditor/Traditio, which carries the Tier-1 depth). No deployment chunk built this cycle (Doc_06 SS3). Confidence split carried from Doc_04 SS3.1.
```

## Not settled

- Dates: `senses.informational` "311/312"; `false_friend` "311". Standard chronology; left.
- `false_friend` first line and `senses.translational` use the word "modern" ("modern devotional sense"); the horizon gate passes them; left.

## Round 1 review fixes

Review: don_full_read_review_round1_part6_2026-12-20.md.

- Blocking finding 1 (applied as worded, second sentence; first sentence unchanged). Field `senses.evidential`.
  OLD: "We hear most of his letter as Augustine quotes it, clause by clause, in order to answer it."
  NEW: "He wrote it in a letter to his clergy, and Augustine answered that letter clause by clause."
  Class: false limit (the voice said it lacked what it held; OG-65, OG-73; set wording of Matter 18).
  Passage: cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, line 15364, Answer to Petilian Book I,
  ch. 1 (1): "the brethren brought before my notice a letter, which they said that a bishop of the said schism had
  addressed to his presbyters". Heading confirmed at line 15356 ("Chapter 1.").
- Sources: no entry added or removed. The existing `don.source.augustine-answer-to-petilian` locus gained
  "Book I, ch. 1 (1): the letter a bishop of the schism addressed to his presbyters".
- Readability of the changed field: FK 7.6, FRE 64.7.
- Matters several records tell: Matter 18 now agrees. Nothing else in this record touches the list.
- Left for the project lead: "modern" in `false_friend` (open question named by the review).
