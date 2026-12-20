Sentences read: 22 | supported+fair: 22 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 0 | held: 0

# desert.story.moses-leaking-jug

Read whole; no change.

## Changes
None.

## Checked and left as it is
- `text`, `telling`, `tellable_as`, `use_note.means`: checked line by line against Budge, Syriac Sayings sec. 542 (cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt, line 1160): "A certain brother committed an offence in Scete, the camp of the monks, and when a congregation was assembled on this matter, they sent after Abba. Moses, but he refused to come; then they sent the priest of the church to him ... he took a basket with a hole in it and filled it with sand, and carried it upon his shoulders ... [The sands are] my sins which are running down behind me and I cannot see them, and I, even I, have come this day to judge shortcomings which are not mine. And when they heard [this] they set free that brother and said nothing [further] to him." Quoted spans in `telling` ("Come. All the people are waiting for you.", "What does this mean, father?", "my sins, running down behind me. I cannot see them.") are near-verbatim modernizations; the gates pass them. "gathered to judge him" is fair (Moses: "come this day to judge").
- `absent_detail`, `modern_contrast`, `not_for`: sound.

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
No body text removed (record unchanged).

## Not settled
- The `telling` quotes are modernized (for example "Come. All the people are waiting for you." for "Come, for all the people are expecting thee"). They are not character-for-character. They were left because the record was otherwise sound and the gates pass; the project lead may want them made indirect.

## Round 1 review fixes

Review: desert_full_read_review_round1_part10_2026-12-20.md. This record was left unchanged by the pass; it is now edited, so the body rule applies.

- Finding 8 (non-blocking), applied as worded. `telling` OLD: "Then they sent the priest of the church to him, saying, \"Come. All the people are waiting for you.\"" NEW: "Then they sent the priest of the church to tell him that all the people were waiting for him." OLD: "Those who went out to meet him asked, \"What does this mean, father?\" He said the sand was \"my sins, running down behind me. I cannot see them.\"" NEW: "Those who went out to meet him asked what it meant. He said the sand was his sins, running down behind him where he could not see them." Passage: Budge vol. 2 sec. 542 (anan-isho_paradise-v2-sayings_budge1907.txt, line 1160): "Come, for all the people are expecting thee"; "What meaneth this, O father?"; "[The sands are] my sins which are running down behind me and I cannot see them".
- `use_note.status` reviewed to provisional (spoken field changed).
- License check: the apophthegmata entry had no `license` line; added `license: public-domain` (Budge 1907, public domain by date).
- Unvoiced `divergence_note` still says "a surviving saying"; left for the lead.

### Removed body (verbatim)

```
Re-derived from the prior build's cleared Doc_09a Story 2.1, itself
independently web-verified during that build's own drafting, and checked
against Budge's Syriac Sayings (Paradise, vol. 2), sec. 542, in
cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt (line 1160).

Formation significance: illustrates desert.gravity.diakrisis in its
self-directed register - discernment turned on one's own condition
before being turned on another's. Answers F4-P-01 ("I can't quiet my
own head. Does your way of life have anything for someone like me?")
obliquely but pointedly: the answer this story gives to a person judging
themselves harshly is not comfort but a redirection - see your own
faults first.
```

## Put back by the lead after round 3
- The whole record is back as it stood at the base (`d958f510`). Round 1, part 10, finding 8 was non-blocking: it asked to make the modernized speech in `telling` indirect, and the fix round did. An engine test (`engine/m4/tests/test_story_placement.py`, the speech inside a placed telling) pins this telling's words, and it failed. The modernized speech is a fair rendering of Budge, sec. 542 (line 1160), and the reviewer found the record's content sound. So the earlier wording stands, the record counts as read and left unchanged, and its body is where it was.
