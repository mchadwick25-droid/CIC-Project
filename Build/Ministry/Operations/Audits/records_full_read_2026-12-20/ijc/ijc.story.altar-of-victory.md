# ijc.story.altar-of-victory

Sentences read: 33 | supported+fair: 26 | stretch: 4 | unsupported: 0 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 2 | changed: 9 | held: 1

(Changed also counts two sound sentences reworded only for the record-talk rule: "survives".)

## Changes
1. `text` and `telling`. OLD (text): "Constantius had it removed, Julian put it back, and Gratian removed it again." NEW: "Constantius had it removed, it was later put back, and Gratian removed it again." OLD (telling): "Constantius had it removed and Julian put it back, and then Gratian removed it again." NEW: "Constantius had it removed and it was put back, and then Gratian removed it again." Class: rests on editor's text. That Julian restored the altar is said only in de Romestin's introduction (cic/texts/npnf210_ambrose-select-works-letters.xml, lines 40400-40403: "first removed by Constantius ... but were restored by Julian"). The ancient texts say Constantius removed it, that his act did not last, and that the emperor's brother (Gratian) took it away again: Symmachus, Memorial 5 and 7, lines 40728-40756 ("Justly did the act of the divine Constantius last but for a short time"; "the divine Constantius is said to have done the same"); Ambrose Ep. XVIII.32, lines 41350-41354 ("He commanded it to be removed, he did not command it to be replaced"); Memorial 18, lines 40904-40910 ("Amend also for your divine brother that which he did by the counsel of others"); Ep. XVIII.1, lines 40926-40929 ("the altar, which was taken away from the Senate House"). The Memorial's "a late one practised the ceremonies of his ancestors" (line 40705) is glossed "Julian" only by the editor's note.
2. `text`, `telling`, `tellable_as`. OLD: "the old religion's most eloquent voice" (text, telling); "the old religion's most eloquent plea" (tellable_as). NEW: "an eloquent voice of the old religion"; "an eloquent plea for the old religion". Class: stretch (ranking). Ambrose grants the eloquence but ranks no one: Ep. XVIII.2, lines 40936-40949 ("the tongue of wise and studious men is golden ... their utterances, sound, weighty, and grand"). "most eloquent" / "leading man of the day" is the editor's (line 40376).
3. `text`. OLD: "His plea survives, grave and moving:" NEW: "His plea is grave and moving:" Class: record-talk wording ("survives"); the claim is fair (Ep. XVIII.2 as above; XVIII.4, line 40957, "sad and tearful words").
4. `text`. OLD: "Ambrose answered him twice, in writing, and the answers survive beside the plea." NEW: "Ambrose answered him twice, in writing, and we read the answers beside the plea." Class: record-talk wording. Ep. XVII (from line 40413) and Ep. XVIII (from line 40913); Ep. LVII.2, lines 44272-44283 ("I presented two petitions to the Emperors").
5. `text`. OLD: "The exchange is our establishment speaking at its most confident." NEW: "The exchange is our establishment speaking with confidence." Class: stretch (superlative ranking). Ep. XVIII.2, lines 40938-40940 ("you will not expect elegance of language but the force of facts").
6. `text`. OLD: "It is also the rare place in our record where the defeated side is heard making its own case, in its own words, at full strength." NEW: "It is also a rare place where we hear the defeated side making its own case, in its own words, at full strength." Class: stretch ("the rare place", near-uniqueness) and archivist phrasing ("our record", ruled out 2026-12-16). The Memorial is printed in full in the same volume (lines 40656-40910).
7. `absent_detail`. OLD: "and we know the emperor's own deliberation only as its outcome." NEW: "Of the emperor's own deliberation we tell only what Ambrose later wrote. His letters were read before the council, and the emperor heeded them." Class: false limit. Ep. LVII.3 (to Eugenius), lines 44294-44300: "My letters were read in the consistory. Count Bauto ... was present, and Rumoridus ... Valentinian at that time listened to my suggestion, and did nothing but what the rule of our faith required." Locus added to the `ijc.source.ambrose-epistles` entry.
8. `use_note.status` reviewed to provisional (spoken fields changed).
9. `sources` loci given exact lines for the passages above (no entry added or removed).

## Telling changed
- OLD: "Constantius had it removed and Julian put it back, and then Gratian removed it again." NEW: "Constantius had it removed and it was put back, and then Gratian removed it again." Passage: Memorial 5, lines 40728-40731; Ep. XVIII.32, lines 41350-41354.
- OLD: "He was prefect of Rome and the old religion's most eloquent voice." NEW: "He was prefect of Rome and an eloquent voice of the old religion." Passage: Ep. XVIII.2, lines 40936-40949; Memorial 2, line 40688 ("as your Prefect").

## Checked and left as it is
- "The altar of Victory stood in the Senate house." Ep. XVIII.1, lines 40926-40929.
- "petitioned the young emperor": Ep. XVIII.1, line 40929 ("although still young in years and experience").
- "Rome's ancient worship had guarded Rome's ancient greatness": fair, Memorial 9, lines 40779-40786 ("This worship subdued the world to my laws, these sacred rites repelled Hannibal from the walls").
- "so great a secret could not be reached by one road alone": Memorial 10, lines 40794-40795.
- "The emperor is a Christian, he argued. The state may not fund what the faith knows to be false.": Ep. XVII.3, lines 40449-40455; Ep. LVII.2, lines 44283-44286 ("a Christian man could not contribute to the cost of the sacrifices").
- "what Symmachus called reverence for the past was the past's own long error": fair, Ep. XVIII.7, lines 40980-41020 ("I do not blush to be converted with the whole world in my old age ... There is no shame in passing to better things").
- "The altar stayed removed." Fair for 384: Ep. XVIII.1 (the emperor "did not approve the prayer of the heathen") and Ep. LVII.3 as above. A later restoration under Eugenius is told only in the editor's introduction (lines 40390-40393).
- `absent_detail` rest: Theodoret on Marcellus of Apamea and Socrates/Sozomen on the Serapeum (decided, entry 57-59).
- `modern_contrast`: fair; Memorial 11, lines 40798-40805 (the Vestals' prerogatives and the treasury), Ep. XVII.3.
- `use_note.means`, `not_for`: sound.

## Held claims
- "Julian put it back" (text, telling): taken out as the named restorer. Searched every vendored file of this world's source records for the altar's restoration by Julian ("Victory", "altar" near "Julian"): only the editor's introduction in npnf210 says it.

## Confidence
None.

## Removed body (verbatim)
```
A registry-append story closing a flagged gap in this world's own
Registry (no row for the Altar of Victory
controversy despite Doc_05 SS5 naming it real and central): the
vendored npnf210 prints Symmachus's Memorial with Ambrose's replies,
so the episode enters this build fully sourced. Symmachus's Memorial
has its own source record, separate from ijc.source.ambrose-epistles - Symmachus is a
distinct, non-Christian author, not Ambrose, even though both texts
share one vendored file. This story carries F3-E (did Constantine
corrupt the church - did the empire change
what you were), which this episode answers directly: a pagan senator's
petition loses because the church now commands the emperor's ear.
canon_cells: F3-E, F6-T ("isn't Christianity too
narrow - one way, out of all the world's ways": Symmachus's own "we
cannot attain to so great a secret by one road" is that very question
asked FROM the other side, in the world's own record, and the world's
answer is on the record beside it).

The text is written at the register bar: short sentences, everyday words; every claim, name, quote, and reviewed constraint holds.
```

## Not settled
- Dates: "In the year 384" (text, telling), "debate of 384" (tellable_as), "In 384" (use_note.means), `years` 384. The year rests on the editor's introduction and chronology (npnf210 lines 694 and 40382-40384: "In 384 the attempt was repeated"); no ancient passage read gives it. Left as is.
- `narrative_tier_justification` keeps "both sides' own documents survive" and "The rare episode where the opposing voice speaks in its own words inside this world's own record" (unvoiced field, archivist phrasing and "The rare episode"). Not changed; the spoken fields now say "a rare place".
- `absent_detail` keeps "is carried only as far as we wrote of it" (wording close to archivist talk; claim not false). Not changed.

## Round 1 review fixes
Review: ijc_full_read_review_round1_part7_2026-12-20.md.

- Finding 1 (blocking), applied as worded. Field `absent_detail`. Old: "Of the emperor's own deliberation we tell only what Ambrose later wrote. His letters were read before the council, and the emperor heeded them." New: "Of the emperor's own deliberation we tell little beyond its outcome." The softened limit stays (rule a: Ep. LVII.3 names where the letters were read and who was present). The positive sentence came out: it rested on Ep. LVII, outside the `work` line of `ijc.source.ambrose-epistles` (Ep. 17-18, 20-22, 40-41, 51, 61-63). Ground of the new limit, in scope: cic/texts/npnf210_ambrose-select-works-letters.xml, lines 40926-40933, Ep. XVIII.1: "you, O Emperor, although still young in years and experience, yet a veteran in the power of faith, did not approve the prayer of the heathen".
- `sources` locus clause removed from the `ijc.source.ambrose-epistles` entry: "Ep. LVII.2-3 (the two petitions read in the consistory, and Valentinian heeded them, lines 44272-44302)". Put in its place: "Ep. XVIII.1 (the emperor did not approve the prayer of the heathen, lines 40926-40933)". License line untouched.
- No telling changed. No date changed (review: none to restore).

### Possible widening for the project lead
- cic/texts/npnf210_ambrose-select-works-letters.xml, lines 44272-44302, Ambrose Ep. LVII.2-3 (to Eugenius): his two petitions on Symmachus's memorial "were read in the consistory", Bauto and Rumoridus present, and "Valentinian at that time listened to my suggestion". Outside the `work` line of `ijc.source.ambrose-epistles`. If widened, the removed sentence could return (saying "consistory", the emperor's council, not "council").

### Left for the lead
- `use_note.years` (384) and the year 384 in `text`, `telling`, `tellable_as` (dates rule).
- "modern" in `modern_contrast` ("A modern reader ...").
- `narrative_tier_justification` "both sides' own documents survive" and "inside this world's own record" (archivist wording, unvoiced field).
