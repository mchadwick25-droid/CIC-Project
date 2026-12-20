Sentences read: 13 | supported+fair: 7 | stretch: 1 | unsupported: 2 | contradicted: 0 | false limit: 2 | rests on unvendored/editor: 0 | changed: 6 | held: 0

## Changes
1. `modern_lens_note`, OLD: "Asked how to forgive someone who is not sorry, this world's answer is that it did not, and would not claim God does either." NEW: "Asked how to forgive someone who is not sorry, this letter answers that sin is put away only by tears and repentance. It does not claim that God forgives without them." Class: STRETCH (universal: one letter made the whole world's practice). Passage: Letter LI sec. 11, cic/texts/npnf210_ambrose-select-works-letters.xml, lines 44159-44166, "Sin is not done away but by tears and penitence ... does not forgive any but those who repent."
2. `modern_lens_note`, OLD: "The man addressed had ordered thousands killed in a stadium and was not yet repentant," NEW: "The man addressed had given the orders at Thessalonica in which so many perished, and he had not yet repented." Class: UNSUPPORTED SPECIFIC ("in a stadium" is in no vendored text of this world; "thousands" is only Theodoret's hearsay figure, "It is said that seven thousand perished", npnf203 lines 16525-16526, a later teller). Passages: Letter LI sec. 6, lines 44074-44080, "There was that done in the city of the Thessalonians ... that which you yourself show by revoking it too late"; sec. 3, line 44045, "that which I feared in your commands, namely, lest some deed of blood should be committed"; sec. 12, lines 44168-44172, "should not mourn that so many have perished".
3. `modern_lens_note`, OLD: "and Ambrose - who owed him his position and says in the same letter that he loves him - closed the altar and waited." NEW: "Ambrose says in the same letter that he is in debt to the emperor's kindness, and that he bore much for love of him. Even so, he would not offer the sacrifice with the emperor present, and he waited." Class: UNSUPPORTED SPECIFIC ("owed him his position": the letter says only that Ambrose is "a debtor to your kindness"; nothing in it or in any ijc text read says Theodosius gave Ambrose his see). Passages: sec. 13, lines 44179-44183, "I, indeed, though a debtor to your kindness ... I dare not offer the sacrifice if you intend to be present"; sec. 14, lines 44194-44196, "but I bore them for love of you".
4. `modern_lens_note`, OLD: "not even the Lord 'forgives any but those who repent.'" NEW: "the Lord does not 'forgive any but those who repent.'" Class: quoted span did not match the file character for character ("forgives" against the file's "forgive"). Passage: lines 44164-44166, "does not forgive any but those who repent".
5. `modern_lens_note`, OLD: "It says what the sinner owes; it does not say what the wronged person is supposed to do while waiting, and this world's record does not contain that page." NEW: "It says what the sinner owes. This letter does not say what the wronged person should do while waiting." Class: FALSE LIMIT, and archivist wording barred by the 2026-12-16 ruling ("this world's record"). Chrysostom, Homily XXII on Romans (on Rom. 12:20-21), cic/texts/npnf111_chrysostom-homilies-acts-romans.xml, lines 53760-53790, tells the injured man what to do toward the one who wronged him: "If thine enemy hunger, feed him ... For he that is wronged, when he is feeble, is not so much taken with any goods of his own as with the vengeance". The new limit is true of Letter LI, which was read whole at lines 44030-44210.
6. `use_note.not_for`, OLD: "a claim that anything we wrote says what the wronged should do while awaiting repentance" NEW: "a claim that this letter says what the wronged should do while awaiting repentance" Class: FALSE LIMIT (same passage as change 5).
7. `use_note.status`: reviewed to provisional (spoken field changed).
8. `sources`: added a second entry for ijc.source.ambrose-epistles, Letter LI secs. 6 and 12-14, lines 44074-44080 and 44168-44196. License `public-domain` copied from the existing entry for the same source. The quoted lines stay first in the first locus.

## Checked and left as it is
- `text` matches the file verbatim at lines 44159-44166 (sec. 11).
- `modern_rendering` renders sec. 11 faithfully.
- `modern_lens_note`: "The hard clause is the last one", "That is a real answer and a limited one", "It says what the sinner owes": fair.
- `use_note.means`: supported by sec. 11.
- `use_note.not_for` line 1: a claim guard; the letter's own sec. 13-14 show it is also a personal and public act.

## Held claims
None. Searched before rewording: npnf210 (Ambrose letters), npnf203 (Theodoret V.17), npnf202 (Sozomen VII.25, lines 42155-42200), cic/texts/paulinus-milan_vita-ambrosii_kaniecka1928.txt, for "stadium", "circus", "hippodrome", "seven thousand", "Thessalonica". Sozomen names the hippodrome only as where the races were to be held, not as the place of the killing.

## Confidence
None.

## Removed body (verbatim)
```
Opened for F4-P, which the rewritten classifier moved out of LIMIT-ONLY: ijc.limit.inner-life
cites Ep. LI specifically, so the limit can be voiced by the passage it points at.

The limit's own statement paraphrases this - 'forgiveness came as the end of repentance, not in place
of it' - and could not show it. Chosen over ijc.quote.ambrose-dare-not-offer, which stands in F4-I and
quotes the same letter at ch. 13: that one is the act, this one is the reason, and F4-P asks why.
```

## Not settled
- Not settled: dates. `use_note.years` 390 and the speaker line rest on the standard chronology; left as they are.
- `confidence.divergence_note` ("Documented as ... read directly at the section cited") uses record-talk; it is a confidence field, not changed here.

## Round 1 review fixes

Review: `Build/Ministry/Operations/Audits/ijc_full_read_review_round1_part16_2026-12-20.md`.

- Finding 5, applied as worded. `modern_lens_note`: OLD "and that he bore much for love of him." NEW "and that he bore other things for love of him." Passage: `cic/texts/npnf210_ambrose-select-works-letters.xml`, Letter LI sec. 14, lines 44194-44196, "I pass over other things, which I could have avoided, but I bore them for love of you, as I believe." The letter gives no measure. Readability of the sentence: FK 8.8, FRE 76.6.
- Duplicate entry (round 1 part 10, "For the build thread"; brief: never a second entry for a source already cited): the pass's second `ijc.source.ambrose-epistles` entry folded into the first entry's locus. OLD second entry locus "Letter LI to the Emperor Theodosius, secs. 6 and 12-14 (...; cic/texts/npnf210_ambrose-select-works-letters.xml, lines 44074-44080 and 44168-44196)". NEW first entry locus: "Letter LI to the Emperor Theodosius, sec. 11 (cic/texts/npnf210_ambrose-select-works-letters.xml, lines 44159-44166); secs. 6 and 12-14 (the deed at Thessalonica done on the emperor's orders; so many perished and he does not mourn; Ambrose a debtor to his kindness, dare not offer the sacrifice if he is present; things borne for love of him; lines 44074-44080 and 44168-44196)". All passages lie in Letter LI, which the source record lists. Quoted lines stay first; license line kept as it was. No clause removed.
- Rule (a) check: the corrected limit ("This letter does not say what the wronged person should do while waiting") stays; it is true of Letter LI (lines 44030-44210) and replaces a false limit. Chrysostom's Homily XXII on Romans is not cited by any entry or sentence.

### Possible widening for the project lead
- Chrysostom, Homily XXII on Romans, `cic/texts/npnf111_chrysostom-homilies-acts-romans.xml`, about lines 53760-53790 ("If thine enemy hunger, feed him"; "For he that is wronged, when he is feeble..."): what the wronged should do. Outside `ijc.source.chrysostom-homilies-romans` (Homilies V and XXIII). Used only to show the old limit false.

### Left for the lead
- `use_note.years` (390) and `divergence_note`, unchanged.

Gates: as for the other records of this set, all PASS / 0 failures; PyYAML loads.
