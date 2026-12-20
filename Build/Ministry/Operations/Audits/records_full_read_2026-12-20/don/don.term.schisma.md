# don.term.schisma

Sentences read: 27 | supported+fair: 21 | stretch: 1 | unsupported: 0 | contradicted: 2 | false limit: 1 | rests on unvendored/editor: 0 | changed: 3 fields | held: 0

## Changes

1. Field `senses.informational`. OLD: "A word of accusation, not of self-description. Both African hierarchies hold the same Trinitarian and Christological confession, so neither can call the other heretical; schism is the available charge, and it is made in both directions. Which body departed depends entirely on which consecration one holds to be valid." NEW: "A word of accusation, not of self-description. Both African hierarchies held the same faith and shared the same sacraments. So for a long time the charge each made was schism, and it ran in both directions. By about 400 Augustine was calling us heretics too, but for our separation, not for our creed. Which body departed turns on which consecration one holds to be valid." Classes: CONTRADICTED ("neither can call the other heretical", the open item in WORLD_don.md); stretch ("depends entirely": Optatus also judges by communion with the whole Church and the Chair of Peter, Book I ch. 10, line 153). The new wording follows the standing decision OG-25 (for most of a century the charge was schism; Augustine said "heretics" by about 400, and it rested on separation) and OG-46 (the creed was not the quarrel). Passages: cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 16569-16580 (Answer to Petilian, Book II, ch. 36, section 83): "And yet we are Catholics ... but you are heretics, who, on account of charges, whether true or false, which you have brought against certain men, are unwilling to maintain Christian charity"; cic/texts/optatus_against-the-donatists.txt, line 143 (Book I, ch. 10: "the Sacraments which you and we alike possess"), line 169 (Book I, ch. 12: "you have shared true Sacraments with us"), and line 31 (Book I, ch. 1: "One Faith ... commends us all"). New sources entry `don.source.augustine-answer-to-petilian` (license public-domain, copied); locus added to the existing `optatus-against-the-donatists` entry.

2. Field `senses.evidential`. OLD: "Widely Accepted background rather than a checked citation in this build. The construction record develops it in a single line and does not quote a passage where either party uses the word of the other." NEW: "Optatus, writing against us, calls us schismatics and not heretics. He answers Parmenian, who wrote that schismatics are cut off from the Vine like dry branches." Classes: record talk; FALSE LIMIT. Optatus I.10-12 is a passage where both parties use the word of the other: optatus file line 149 (Book I, ch. 10): "Amongst other things you have said that schismatics have been cut off, like branches, from the Vine, and that they have been reserved, marked off for punishment, like dried wood"; line 153: "seeing that you are yourself a schismatic"; line 171 (Book I, ch. 12): "who clearly are schismatics, for you have gone outside".

3. Field `senses.translational`. OLD: "'The Donatist schism' is the name the later church settled on, which already awards the argument to one party." NEW: "'The Donatist schism' is the name our opponents gave us, and it already awards the argument to one party." Class: stretch (horizon: the name was already in use against us inside the window). Passage: Optatus, whose work the source record names De schismate Donatistarum; optatus file line 187 (Book I, ch. 15): "made the Schism by consecrating Majorinus"; line 241 (Book I, ch. 21): "Betrayal and Schism proved against your chiefs".

## Checked and left as it is

- `plain_meaning`: "Each side used the word of the other. We never accepted it of our own act. We did not leave the church. We stayed in it, and watched a tainted line walk out." Fair on Optatus I.10 (line 149, Parmenian's schismatics) and I.10 (line 153, Optatus answering that it was Majorinus who left Caecilian, the claim he contests).
- `false_friend`, `quick_meaning`, `senses.personal`, `use_note`: fair.

## Held claims

None.

## Confidence

None. The `confidence.divergence_note` still says no vendored passage is cited for the contested usage. That is now out of date; it is a build field and I left it (style rewrites of build fields do not stand, per WORLD_don.md OG-35/36).

## Removed body (verbatim)

```
Built from Doc_06 SS1 entry 009 (Tier 3, 'No change'). FLAGGED AS THIN: development is Doc_03's one line plus Doc_05 SS6.1; no vendored passage is cited for the term's own contested usage.
```

## Not settled

- "By about 400" is a dating (Answer to Petilian, Book II, c. 401 on the NPNF prolegomena's dating, npnf104 line 10280 area). Left under the dates rule; it follows the set wording of OG-25.
- `confidence.divergence_note` (see Confidence).

## Round 1 review fixes

Review: don_full_read_review_round1_part6_2026-12-20.md.

- Non-blocking finding 1 (applied as worded). Sources, `don.source.augustine-answer-to-petilian` locus.
  OLD: "Book II, ch. 36 (83): you are heretics, ..."
  NEW: "Book II, ch. 36 (84): you are heretics, ..."
  Passage: cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, line 16569 opens section 83 (Petilian
  said); line 16572 opens section 84 ("Augustin answered"); line 16579: "but you are heretics, who, on account of
  charges, whether true or false, which you have brought against certain men, are unwilling to maintain Christian
  charity". No spoken field changed.
- World file open item ("neither can call the other heretical"): the current informational sense no longer carries
  it; checked, nothing to change.
- divergence_note out of step (review, For the project lead): left by rule.
