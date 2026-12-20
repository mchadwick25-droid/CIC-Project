# don.quote.donatus-quid-est-imperatori

Sentences read: 12 | supported+fair: 9 | stretch: 0 | unsupported: 0 | contradicted: 2 | false limit: 0 | rests on unvendored/editor: 0 | changed: 3 | held: 0

`text` checked: the English "What has the Emperor to do with the Church?" matches cic/texts/optatus_against-the-donatists.txt, line 1904 (Book III, ch. 3, heading at line 1894). The Latin matches cic/texts/optatus_libri-vii-lat_ziwsa1893-csel26-tei.txt, line 3357 ("quid est imperatori cum ecclesia?") save the capital Q; the critical txt at line 6557 has the OCR form "qnid est imperatori cuni ecelesia". `modern_rendering` is faithful.

## Changes

1. `modern_lens_note`. OLD: "Donatus's own context is narrower and more pointed: he said it specifically to reject the emperor's own claim to arbitrate which church was the true one, in the moment an imperial almoner arrived offering material aid -- and this same movement petitioned that identical emperor's machinery for its own advantage at three other named points across its own history, a qualification this record does not smooth away." NEW: "Donatus's own setting was narrower. Optatus says he said it when the emperor's men, Paul and Macarius, came to him. Optatus says they were first sent to give alms to the poor of the churches, not to bring about unity. And this same movement turned to imperial power for its own gain at three other named points in its history. This record does not smooth that away." Classes: contradicted ("to reject the emperor's own claim to arbitrate which church was the true one ... an imperial almoner": Optatus III.3, lines 1900-1902, "the Emperor Constans did not originally send Paul and Macarius to bring about unity, but to be his almoner, in order that the poor people in the various churches might be afforded assistance ... when they came to Donatus, your father, and told him why they had come"); contradicted ("that identical emperor": the three turns went to Constantine, Julian and the proconsuls, not to Constans). Readability: FK 8.1, FRE 63.1 (the old field failed both).
2. `confidence.divergence_note`. OLD: "No clean vendored transcription of this Latin exists in the corpus to repoint to." NEW: "A clean transcription of the clause does stand in cic/texts/optatus_libri-vii-lat_ziwsa1893-csel26-tei.txt, line 3357 ('quid est imperatori cum ecclesia?', with a lowercase q), but no source record in this world names that file as its edition, so the state stays verified-via-authority." Class: contradicted (open item in the world file). Not a spoken field.
3. `sources[0].locus` given line 1900 for the almoners. `use_note.status` reviewed to provisional. Body emptied (no sentence in it only cites the passage; quote-verbatim and quote-locus still report zero don findings).

## Checked and left as it is

- `use_note.means` ("when imperial almoners came to Carthage"): Optatus III.3 says "the whole of Carthage is the leading witness". Fair.
- `not_for` lines and `retrieval.prefer_instead`: left.
- The first sentence of `modern_lens_note`: kept.

## Held claims

None.

## Confidence

None.

## Removed body (verbatim)

```
Named directly in the Permanent Prompt's own Approved Source paragraph ('The retort Donatus himself is remembered to have given the emperor's own claim on the church'). Independently re-located this session at Optatus, Against the Donatists, Book III (line 1904) -- Optatus addresses the passage to Parmenian directly ('when they came to Donatus, your father...'), so the retort survives inside Optatus's own polemic against Donatus's own successor, not in Donatus's own hand. modern_rendering lightly modernizes Vassall-Phillips's own 1917 published translation, already close to plain modern English.
```

## Not settled

- Dates: `use_note.years` 346-348.
- The TEI file has no source record in this world; a possible new source record (or an edition line on `don.source.ziwsa-critical-edition-optatus`) would let this quote move to verified-direct.

## Round 1 review fixes

- B3 (applied as worded; MATTER 1). `modern_lens_note`: OLD "And this same movement turned to imperial power for its own gain at three other named points in its history." NEW "And this same movement turned to imperial power for its own gain more than once." Passages: Optatus I.25 (optatus_against-the-donatists.txt line 285), Answer to Petilian II.93.205 (npnf104 lines 17719-17725), Letter 185.6 (npnf104 lines 19376-19381).
- B4 (applied: sentence deleted, the review's first option). `modern_lens_note`: OLD "This record does not smooth that away." NEW (removed). Record talk in a spoken field (OG-65, OG-73). "We do not hide that." was not used because the field speaks of "this same movement" in the third person. Field after the change: FK 8.3, FRE 62.3.
- Not changed: `text`, `speaker_or_author`, `license`, `modern_rendering`. The source record for the Ziwsa TEI file is left for the lead.
