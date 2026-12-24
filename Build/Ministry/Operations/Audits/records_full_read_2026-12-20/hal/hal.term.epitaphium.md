Sentences read: 12 | supported+fair: 8 | stretch: 1 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 2 | held: 0

# hal.term.epitaphium

Fields read: plain_meaning (2), quick_meaning, false_friend, senses.informational (2), senses.evidential (2), senses.personal, senses.translational, use_note.means, use_note.not_for (3).

## Changes
1. `senses.evidential`. OLD: "Nearly everything known of Paula, Marcella, and Fabiola survives in this genre, from one hand. The formation ideal it teaches is solid evidence; the scene-level detail and quoted words are not." NEW: "Much of what we tell of Paula, Marcella, and Fabiola comes from Jerome's memorial letters. They teach the shape of a holy life truly. Their scenes and the words they give the dead are his telling, shaped to teach." Classes: record-talk ("survives", "evidence"); STRETCH ("nearly everything", "from one hand": the letters to Marcella, Epp. 23-44, also tell of her, and Palladius, Lausiac History ch. 41, palladius_lausiac-history_clarke1918.txt line 475, speaks of Paula in another hand). Passages: Ep. 108 sec. 34, cic/texts/npnf206_jerome-principal-works.xml, lines 22188-22195 ("In this letter 'I have built' to your memory 'a monument more lasting than bronze'"); Ep. 127 sec. 1, lines 25948-25953 (a letter "to the memory of that holy woman Marcella ... for others to know and to imitate"); Ep. 77 sec. 2, lines 17364-17365 ("To-day you give me as my theme Fabiola"). The caution on scenes and words stands on the source records for Ep. 108 ("Jerome's construction") and Ep. 127.
2. `senses.personal`. OLD: "Grief carries unusual weight in what this world left behind - though that may partly be an artifact of which genre survived, rather than of what this world felt most." NEW: "Grief has a large place in our letters. We cannot be sure it weighed on us more than other things." Class: record-talk ("left behind", "artifact", "survived"); the hedge is put in the OG-26 form. Passages: the memorial and consolation letters Ep. 77 sec. 1 (lines 17347-17351: consoling Paula for Blaesilla, "the epitaph of Nepotian"), Ep. 108 sec. 33 (22180-22181, "I have felt a grief as deep as your own"), Ep. 127 sec. 1 (line 25960, "an incredible sorrow").
3. `sources`: Ep. 108 locus now gives sec. 34 with lines; added `hal.source.jerome-ep77` (secs. 1-2, lines 17347-17351, 17364-17365) for Fabiola, whom the record names, license copied from other hal entries for that source (public-domain).
4. `use_note.status`: reviewed to provisional.

## Checked and left as it is
- plain_meaning, quick_meaning, senses.informational, use_note.means: fair. Jerome himself calls such a letter "the epitaph of Nepotian" (Ep. 77 sec. 1, line 17350); Ep. 108 is both mourning (sec. 33) and lesson (sec. 3, lines 20880-20882, "it is not the possession of riches that is praiseworthy but the rejection of them for Christ's sake"). "mainly in Jerome's hand": every memorial letter in the registered texts is his.
- senses.translational, false_friend, not_for: fair.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Re-derived from cleared Doc_06 Part B entry 5, carrying its verification
caveat as reviewed: the formal title Epitaphium is confirmed for Ep. 108;
Ep. 127 is epitaph-genre in function, not confirmed as formally so titled.
```

## Not settled
- The Ep. 108 locus (unvoiced) says the letter is "formally titled Epitaphium Sanctae Paulae". The vendored edition heads it "Letter CVIII. To Eustochium." (lines 20791-20794) and nowhere uses that title. Left as it is, since loci are not spoken; the lead may want the locus reworded. The record's A / verified-direct marks were not lowered: every spoken sentence stands on passages above.
- Dates: use_note.years 404 to 412 rests on the editor's headnotes (Ep. 108 "404", line 20807; Ep. 127 "412", line 25945). Left under the dates rule.

## Round 1 review fixes
- Finding 5 and ruling 4. Field sources[0].locus (unspoken). OLD: "whole letter (formally titled Epitaphium Sanctae Paulae); sec. 34, 'In this letter I have built' a monument to her memory, with the inscription cut on her tomb (...)". NEW: "whole letter (headed 'To Eustochium' in this edition; a memorial for Paula); sec. 34, the letter built to her memory as 'a monument more lasting than bronze', with the inscription cut on her tomb (...)". Finding 5 applied in other words (the inexact quoted span is gone, and only the exact one is quoted); ruling 4 applied as worded. Passages: cic/texts/npnf206_jerome-principal-works.xml, line 20791, title "To Eustochium."; lines 22190-22191, "In this letter 'I have built' to your memory 'a monument more lasting than bronze'". Line range 22188-22195 printed and right.
- Finding 6, and shared matter 14. Field use_note.means. OLD: "The commemorative letter for the dead, which fused mourning with a lesson in holy living, and which we have mainly in Jerome's hand." NEW: "The letter for the dead, which joined grief with a lesson in holy living, and which Jerome mainly wrote." Applied in other words: the reviewer's sentence scores reading ease 59.6, under the 60 floor; this one scores 71.8. Passages: Ep. 108 sec. 34 (above); Ep. 77 sec. 1, line 17350, "the epitaph of Nepotian"; Ep. 127 sec. 1, lines 25948-25953.
- Ruling 5 (use_note.years): stays under the dates rule; no change.
