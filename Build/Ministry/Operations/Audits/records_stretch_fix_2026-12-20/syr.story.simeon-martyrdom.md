# Notes: syr.story.simeon-martyrdom

Sibling pass against the revised records of 2026-12-19 (assignment type B).

## 1. Changes
- `text`. OLD "War with Rome made Persia's Christians suspect, and a crushing double tax was laid on them. Simeon, bishop of Seleucia-Ctesiphon, refused to be its collector. He was denounced as a friend of the Roman emperor, arrested, and brought before Shapur the king." NEW "The tradition tells that the Magi and the Jews accused Simeon, bishop of Seleucia-Ctesiphon, before the king. They said he was a friend of the Roman emperor. Shapur laid heavy taxes on the Christians, then ordered their priests killed and their churches pulled down. Simeon was arrested and brought before Shapur the king." Classes: added causal link ("War with Rome made ... suspect", held in the revised syr.dw.outsiders-empire, where the link stands only in Braun's Acts of Simon, which has no syr source record); unsupported specifics ("double tax", "refused to be its collector": not in Sozomen). Passage: cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 28883-28899 (II.9: "brought accusations before Sapor ... against Symeon ... and charged him with being a friend of the Cæsar of the Romans"; "ground the Christians with excessive taxes"; "the priests and conductors of the worship of God should be slain with the sword. The churches were demolished"; "Symeon was arrested as a traitor").
- `text`. OLD "He was put to death with his clergy, and the church counted him the first of the great persecution's bishops to die for the name." NEW "He was put to death with his clergy, last of all, after he had urged them on." Class: unsupported ranking ("the first"), replaced with what the passage says. Passage: cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 28990-29030 (II.10: "Symeon beheld their execution, and last of all he was put to death"; "Symeon, standing by those who were to be slain, exhorted them to constancy").
- `absent_detail`. OLD sentence "The framing of the persecution as provoked by Rome's conversion is itself partly the tradition's construction." NEW: removed, since no field now voices that framing.
- `use_note.means`. OLD "...refusing to collect Shapur II's double tax or worship the sun before his execution." NEW "...charged as a friend of Rome's emperor, refusing to worship the sun before his execution." Same finding (tax collector, held).
- `sources[0].locus`. OLD "II.9-10". NEW gives the passage and lines (28873-29030).
- `use_note.status`: reviewed -> provisional.

## 2. Checked and left as it is
- Usthazanes's rising to honor Simeon, the rebuke, his confession and his beheading before the bishop: II.9 (lines 28910-28978). Left.
- "offered gifts, then threatened with the destruction of all the Christians"; "in defense of godliness": II.9. Left.
- `telling` already followed Sozomen and carries no removed claim. Left.
- `narrative_tier_justification` ("tied to a fiscal-political dispute ... per modern scholarship") is a build field, not spoken; Sozomen does give taxes and the charge. Left.
- Spelling "Simeon" left (Bar Hebraeus's Latin has it; not a claim).

## 3. Held claims
- "War with Rome made Persia's Christians suspect": stands only in the Syriac Acts of Simon in Braun's translation (cic/texts/persian-martyr-acts_ausgewahlte-akten-persischer-martyrer-bkv22-deu_braun1915.txt, per the syr.dw.outsiders-empire notes), which has no syr source record. Needs that source record and a ruling on its date.
- "a crushing double tax" and "refused to be its collector": no passage in Sozomen. Likely the same Acts; same need.
- "the first of the great persecution's bishops to die": no passage.

## 4. Confidence
None.

## 5. Removed body (verbatim)
```
Re-derived from syrstory005 (Tier 3), re-anchored to the vendored
Sozomen II.9-10 (verified: the accusation of Roman sympathy, the
sun-worship refusal, Usthazanes's repentance and prior execution).
The unvendored Syriac acts (Smith's edition, in copyright) are the
fuller tradition behind it - named in the legacy chunk, consultable,
never quoted. The legacy guard is carried: the other named martyrs
(Shahdost, Barba'shmin, Milles and the rest) have NO comparable
narratives available - no scenes may be improvised for them by
analogy.

The text is at the approved register level: short sentences, everyday words; every claim, name, quote, and hedge is kept.
```

## 6. Not settled
- `telling` gives the year as "disputed, 341 or about 344". Neither year stands in a vendored passage I read (Sozomen's editor notes 343; Bar Hebraeus's editors cite a codex giving year 655 of the Greeks). Not part of the revision; left.

## Round 1 review fixes
Review file: syr_stretch_fix_review_round1_part2_2026-12-20.md. 
- R13, applied (sentence dropped). telling. OLD: "The year of what followed is disputed, 341 or about 344." NEW: (removed). Class: unsupported specific; 341 stands only in the Bar Hebraeus editors' note (cic/texts/barhebraeus_chronicon-ecclesiasticum-vol3-lat_abbeloos-lamy1877.txt lines 2300-2304), and the dispute is modern scholarship.
- R13, same fault repeated. absent_detail. OLD: "and even the year is disputed (341 against about 344)." NEW: "and the year is not settled." I did not use "Tellers do not agree on the year": no vendored teller with a syr source record gives a year for me to set against another. not_for[2] "a claim that the martyrdom's date is settled" already guards it. use_note.years (341-344) is not spoken and left.
- N7, applied as the reviewer suggested. modern_contrast. OLD: "This world's own record frames the refusal differently" NEW: "Our own telling frames the refusal differently". Class: record-talk.
- N6, declined. The double tax, Simon's refusal to collect it, and "first in the East" stand only in Braun's Acts (persian-martyr-acts..._braun1915.txt lines 1146-1148, 1313-1314, 1345-1367), which have no syr source record. The task message says to voice only sources that have one. This waits on the lead's decision about Braun.
