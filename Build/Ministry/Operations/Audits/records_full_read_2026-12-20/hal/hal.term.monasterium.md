# hal.term.monasterium

Sentences read: 17 | supported+fair: 10 | stretch: 2 | unsupported: 2 | contradicted: 1 | false limit: 2 | rests on unvendored/editor: 0 | changed: 7 | held: 1

## Changes
- senses.informational. OLD: "Two households, under one project, sharing a place but not a roof: the men directed by the scholar, the women by the widow and then her daughter, with a hospice for travelers alongside - all raised and sustained from Paula's fortune." NEW: "Two households under one project shared a place but not a roof. Paula founded the men's house and left it in the charge of men, and Jerome lived there. The women were led by Paula and then by her daughter. A hospice for travelers stood alongside. Paula built it all from her fortune." Class: contradicted ("men directed by the scholar"; tracker open item OG-20). Passage: cic/texts/npnf206_jerome-principal-works.xml, lines 21696-21697, Ep. 108 sec. 20: "Besides establishing a monastery for men, the charge of which she left to men". Jerome living in "our monastery": cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 55229-55230, Jerome's Apology Book III ch. 18: "Our duties in our monastery are those of hospitality". Eustochium after Paula: npnf206 lines 22142-22146, Ep. 108 sec. 31: Paula left her daughter "a crowd of brothers and sisters whom it is hard for her to support but whom it would be undutiful to cast off". Building from her fortune: lines 21406-21410, sec. 14: "till she could build the requisite cells and monastic buildings, to say nothing of a guest house for passing travellers".
- senses.evidential. OLD: "The general arrangement is well attested; specific daily-life and schedule details are modern reconstruction from one letter plus analogy, and are never to be presented as documented." NEW: "Jerome sets out the order of Paula's monastery in his letter on her death. He tells of the three companies, the hours of the psalms, the daily learning of scripture, and the making of garments. We give no daily detail beyond what he tells." Class: false limit (the schedule is in the letter) and record-talk ("attested", "documented"). Passage: npnf206 lines 21691-21719, Ep. 108 sec. 20: "At dawn, at the third, sixth, and ninth hours, at evening, and at midnight they recited the psalter each in turn" ... "all had every day to learn a certain portion of the holy scriptures" ... "made garments either for themselves or else for others".
- senses.translational. OLD: "Not an order with a written rule: a household discipline under a founder, on the pattern the founders had seen in Egypt, adapted into something Latin and literary." NEW: "Not an order with a written rule. It was a household discipline under its founder, Paula, as Jerome tells it." Class: stretch (added causal link: modeled on Egypt; "Latin and literary"). Ep. 108 sec. 14 (lines 21386-21404) tells the visit to Nitria and Paula's wish to live there, never that Bethlehem copied it.
- false_friend[0]. OLD: "(that label belongs to later medieval arrangements; here it is modern shorthand for two households sharing a place, a purpose, and a funder - not one institution)" NEW: "(here it means two households sharing a place, a purpose, and a funder, not one institution)". Class: unsupported specific (a history of the label no vendored text gives). Kept the supported part (sec. 20).
- claim_guards[0]. OLD: "we must not supply schedule-level daily detail" NEW: "we must not add daily detail to what Jerome tells of Paula's rule". use_note.not_for[1]. OLD: "supplying schedule-level daily detail" NEW: "adding daily detail to what Jerome tells of the hours and tasks". Class: false limit (forbade the hours that sec. 20 gives, lines 21710-21712).
- use_note.means. OLD: "At Bethlehem, two linked households under one project, the men led by Jerome and the women by Paula and then Eustochium, funded from Paula's fortune." NEW: "Two linked households Paula paid for at Bethlehem, the men in the charge of men and the women led by her and then her daughter." Class: contradicted (as informational; WORLD_hal open item, sec. 20 lines 21696-21697). "two linked households" kept (see Not settled).
- use_note.status: reviewed to provisional (spoken fields changed).
- sources: Ep. 108 locus widened to secs. 10, 14, 19-20, 28, 31 with exact lines. NEW entry: hal.source.jerome-apology-rufinus, Book III ch. 18, npnf203 lines 55229-55231 (license public-domain, copied from other entries for this source).

## Checked and left as it is
- plain_meaning, including "Paula, then Eustochium, led the women": sec. 20 (Paula's rule, lines 21708-21710) and sec. 31 (lines 22142-22146). Palladius ch. 41 (palladius_lausiac-history_clarke1918.txt line 475) also says Eustochium "has a convent of fifty virgins", hostile and hearsay; not cited.
- senses.personal: monastery near the cave: Ep. 108 sec. 28, lines 22064-22066 (Eustochium "ran to and fro between her prostrate mother and the cave of the Lord"); sec. 20 line 21716 ("the church beside which they lived"); Jerome prayed in the cave: sec. 10, lines 21194-21197.
- quick_meaning; not_for[0], not_for[2]. "Not an order with a written rule": searched npnf206 for "rule" and "Pachomius"; only the editor's prolegomena (lines 1862, 3222) and Ep. 127 on Marcella (line 26094) mention Pachomius; nothing gives Bethlehem a written rule.
- Sulpitius I.8 locus: "The presbyter Jerome rules the church of this place" (npnf211 lines 2889-2891) concerns the parish church, not the men's monastery; left as it is.

## Held claims
- "the men directed by the scholar" / "the men led by Jerome": searched npnf206 Ep. 108, Ep. 57, Epp. 135-139; npnf203 Rufinus's Apology (vi.xi) and Jerome's Apology (vi.xii); npnf211 Sulpitius I.8-9; npnf101 Augustine letters; Palladius. None says Jerome led the men's monastery; Rufinus (npnf203 lines 49303-49306) says only that he "settled in the monastery at Bethlehem" and taught boys. Kept the milder form "Jerome lived there".

## Confidence
None.

## Removed body (verbatim)
```
Replaces the prior build's 'monasterium duplex' entry (Doc_06 Part B entry
1): the reviewed anachronism caveat there ('double monastery' is later
medieval vocabulary, not this world's own) is here promoted into the record
structure itself - world_word is the attested monasterium, and the modern
label is a flagged false_friend rather than the headword.
```

## Not settled
- "two linked households" in use_note.means: WORLD_hal lists OG-20's "two linked houses" as waiting on the project lead; left as it is.
- Dates: use_note.years from 386 (unchanged; rests on the standard chronology).

## Round 1 review fixes
- Finding 3 (part 4), sources, hal.source.jerome-apology-rufinus locus. OLD: "Book III, ch. 18" NEW: "Book III, ch. 17". Passage: cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 55229-55231: "Our duties in our monastery are those of hospitality". Chapter 17 opens at line 55195 ("17. Now,") and chapter 18 at line 55247 ("18. I"). Applied as worded. The "ch. 18" in the Changes section above is wrong in the same way.
- Finding 6 (part 4), claim_guards[0]. OLD: "what Jerome tells of Paula's rule" NEW: "what Jerome tells of the order of Paula's monastery". Passage: cic/texts/npnf206_jerome-principal-works.xml, line 21691 (Ep. 108 sec. 20): "I shall now describe the order of her monastery". Applied as worded.
- Ruling on "two linked households" (use_note.means): left for the project lead (OG-20). No date to restore.
