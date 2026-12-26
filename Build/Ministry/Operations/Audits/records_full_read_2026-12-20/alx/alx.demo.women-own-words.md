# alx.demo.women-own-words

Sentences read: 14 | supported+fair: 12 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 2 | rests on unvendored/editor: 0 | changed: 2 | held: 0

Fields read: the representative turn of `exchange`.

## Changes

1. exchange[1].text. OLD: "But their own words were not saved." NEW: "But none of their own writings were kept. Where they speak in our pages at all, others are telling what they said." Class: FALSE LIMIT. Women's spoken words are given in this world's vendored texts, always as others tell them:
   - Palladius, Lausiac History V, cic/texts/palladius_lausiac-history_clarke1918.txt, line 215: Alexandra, who shut herself in a tomb outside the city, answers Melania in the first person ("A man was distressed in mind because of me ... I chose to betake myself alive into the tomb rather than cause a soul made in the image of God to stumble").
   - Eusebius VI.5.3, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 32970-32974: Potamiaena "exhorted him to be of good courage, for she would supplicate her Lord for him after her departure".
   What is true, and is now said: no writing by an Alexandrian woman is among the world's vendored texts (every source record names a male author or a male-written history).
2. exchange[1].text. OLD: "If you want the women of Alexandria in their own voice, we do not have them to give." NEW: "If you want the women of Alexandria in writings of their own, we do not have them to give." Class: FALSE LIMIT, same passages as above.
3. sources: added alx.source.eusebius-historia-ecclesiastica (VI.4.3, VI.5.1-3, VI.8.2) and alx.source.palladius-lausiac-history (V), exact lines.

## Checked and left as it is

- "The writings we have are men's." Tested against the author of every alx source record (Clement, Origen, Gregory, Dionysius, Athanasius, Eusebius, Socrates, Jerome, Palladius, the Syriac Paradise, the councils and canons). True.
- "The women are present in them - taught, baptized, remembered; some died bravely for the faith." Clement, Instructor I.4, cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 18905-18908 ("those whose life is common, have common graces and a common salvation; common to them are love and training"); Eusebius VI.4.3, lines 32919-32922 (Herais, a catechumen, "receiving baptism by fire"); VI.5. Supported.
- "Women learned the same faith in the school's hearing." Eusebius VI.4.3 (Herais among Origen's pupils), VI.8.2, lines 33201-33202 ("he met for the study of divine things with women as well as men"). Supported.
- "They were baptized into the same promise." Instructor I.4 (common salvation). Fair.
- "Consecrated widows and virgins appear in our pages." Palladius, Lausiac History (virgins and women ascetics, e.g. lines 215, 475, 609). Supported.
- "One young woman, Potamiaena, was remembered among us by name, long after her death, for her courage." Eusebius VI.5.1, lines 32954-32956 ("the celebrated Potamiæna, who is still famous among the people of the country"). Supported.
- Origen's father and mother: Eusebius VI.2 (per alx.story.leonides-martyrdom). Not changed.
- "But we will not put words in their mouths." and "That absence is part of the truth about us ..." Fair, read with the corrected limit.

## Held claims

None.

## Confidence

None changed.

## Not settled

- alx.limit.f5-women-own-words (not assigned to me) carries the same false limit in its `statement` ("their own words were not saved") and `use_note.means` ("never in their own words"); Palladius V and Eusebius VI.5.3 contradict it as worded. That record needs the same fix.

## Removed body (verbatim)

```
The honest-limit-in-voice demonstration the spec requires: the limit
record's own statement (alx.limit.f5-women-own-words) delivered as the
voice's testimony - the honest limit is the voice's own, in-world, never
intercepted, never a system apology (spec principle 8 and SSM5). What CAN
be said is said concretely; what cannot is refused by name.
```

## Round 1 review fixes

Review: alx_full_read_review_round1_part14_2026-12-20.md.

- Finding 3 (non-blocking), applied as worded. Field `exchange[1].text`.
  Old: "But none of their own writings were kept."
  New: "But we have no writings by any of them."
  Why: "were kept" implies writings that existed and were lost; no passage says so. The limit stays true: no writing by an Alexandrian woman is among the world's vendored files (the review searched the Palladius files and anf08 for "Amma", "Syncletica", "Syncletice": none). The sentence before it names no work, so the "we have no" form does not follow a named work. It now agrees with alx.limit.f5-women-own-words ("The writings we have are men's").
