# don.contested.circumcellion-character

Sentences read: 15 | supported+fair: 10 | stretch: 0 | unsupported: 1 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 3 | changed: 5 | held: 2

Fields read: claim (3), held_against (3 items, 5 sentences), concedes (4), use_note.means and not_for (5), sources loci.

## Changes
1. held_against item 1. OLD: "Shaw's *Sacred Violence* (Registry row 24), this world's own standard corrective, reads the same hostile portrait as considerably overstated against the group's own genuinely independent core: its bare existence, attested directly in imperial legislation (CTh 16.5.52) by name and by a distinct silver-denominated fine no other listed rank carries." NEW: "The group's own genuinely independent core is its bare existence, attested directly in imperial legislation (CTh 16.5.52) by name and by a distinct silver-denominated fine no other listed rank carries. Shaw's *Sacred Violence* (Registry row 24), named in this world's build as its standard corrective, is not held, so its reading of the hostile portrait is not set out here." Class: rests only on an unvendored text (Shaw's reading; don.source.shaw-sacred-violence is kind unvendored). The CTh half is kept: cic/texts/theodosianus-16_mommsen-meyer1905.txt, lines 87872-87882 (16.5.52: nine ranks in gold, "circumcelliones argenti pondo decem").
2. held_against item 2. OLD: "The group's own reported self-designation, *agonistici* ('contestants'), reaches this world's record only through Augustine's own report of it -- reliable reportage per this world's own build documents (Doc_02 SS6), but not evidentially on par with the independently-attested bare-existence claim, and confirming nothing on its own about the group's typical conduct." NEW: "The name *agonistici* ('contestants'), which this world's build treats as the group's own self-designation, reaches this world's texts only through an opponent. Optatus (Against the Donatists III.4) has Donatus, bishop of Bagai, summon the circumcelliones by that name, and no vendored passage of Augustine gives it. It is reliable reportage per this world's own build documents (Doc_02 SS6), but not evidentially on par with the independently-attested bare-existence claim, and confirms nothing on its own about the group's typical conduct." Class: false limit ("only through Augustine"). Passage: optatus_libri-vii-critical_ziwsa1893.txt, lines 7025-7039 (III.4: "praecones per uicina loca et per omnes nundinas misit, circumcelliones agonisticos nuncupans"); English optatus_against-the-donatists.txt, line 2000. Search: grep -i "agonist" over every file named by a don source record; no Augustine passage gives the group's name (details in the notes for don.contested.circumcellion-agonistici).
3. concedes. OLD: "this record does not adopt Frend's fuller acceptance of the hostile portrait as settled, and does not resolve the contest in Shaw's favor either". NEW: "this record does not adopt the hostile portrait as settled, and does not resolve the contest against it either". Class: rests only on unvendored texts (Frend's and Shaw's readings).
4. concedes, the reserved Axido and Fasir question. OLD: "(whether the movement's own petition material naming them 'leaders of the saints' constitutes deployable mediation through a figure of contested standing)". NEW: "(whether the letters Optatus reports, from men who boasted they were 'Captains of the Saints', constitute deployable mediation through a figure of contested standing)". Class: unsupported specific (no petition in the texts; the quoted 'leaders of the saints' matches no vendored file; the tracker names the "petition" wording as an open item). Passage: optatus_against-the-donatists.txt, line 2002 (III.4: "in their insanity called Axido and Fasir 'Captains of the Saints' ... all were terrified by the letters of these fellows, who boasted that they were 'Captains of the Saints.'"); Latin optatus_libri-vii-lat_ziwsa1893-csel26-tei.txt, lines 3716-3720 ("sanctorum duces appellarentur ... terrebantur omnes litteris eorum, qui se sanctorum duces fuisse iactabant"). The record still neither names nor narrates them beyond this reserved-question note (OG-20).
5. sources: the Optatus (English) locus now gives III.4, lines 2000-2002; new entry don.source.ziwsa-critical-edition-optatus (kind vendored), III.4, lines 7025-7039, license public-domain copied from its existing entries. The record is etic.

## Checked and left as it is
- claim: "Our opponents drew the Circumcellions ... as wandering, outcast and prone to violence": Optatus III.4, lines 2002-2016 ("wandering about in every place", "mad vagrants", the attacks on creditors); Augustine Letter 185.12, npnf104 lines 19451-19456. "No writing of ours that we hold speaks to it": tested by searching Petilian's quoted words (npnf104 Book II), the Passiones and Macrobius's letter (monumenta file), and the Gesta in pl11 for "circumcell"; none is a Donatist writing on the group's character. Optatus III.4, line 2006, reports a letter of Donatist bishops to Taurinus about such men, but it is not held. True.
- held_against item 3: as above. True.
- concedes, CTh 16.5.52: supported (lines 87872-87882).
- use_note: fair.

## Held claims
- "Shaw's Sacred Violence ... reads the same hostile portrait as considerably overstated". Needs a vendored text of Shaw; source record kind unvendored.
- "Frend's fuller acceptance of the hostile portrait". Needs a vendored text of Frend; source record kind unvendored.
Searched before holding: every file named by a don source record; none carries either reading.

## Confidence
None changed. use_note.status left at reviewed: no use_note field changed; held_against and concedes of contested records are not compiled (engine/m1/gates.py, line 896).

## Removed body (verbatim)
```
Re-derived from Doc_03_Lexicon_Candidate_List.md SS4 (the one [CT]-tagged term in this world's 21-term roster) and Doc_04_Gravity_Discovery.md SS3.5 (D-A), both read in full this session. relations[] carries the one gravity edge (D-A, don.gravity.circumcellion-agonistici) named in this script's own docstring under RECIPROCITY -- not to G5, per this script's own docstring, PRIMARY-GRAVITY COVERAGE (the Frend/Shaw contest bears on D-A's own character, not on G5's own extent, dating, or character directly). **Axido/Fasir handling:** see this script's own docstring, THE TWO RESERVED QUESTIONS, item 1, in full -- this record was deliberately scoped at the group level throughout specifically so it would not need to touch that reserved question, and it does not.
```

## Not settled
- Dates: use_note.years 311 to 439, left (dates rule).

## Round 1 review fixes

- Finding 2 (blocking), held_against item 2. Applied as worded. OLD: "summon the circumcelliones by that name, and no vendored passage of Augustine gives it. It is". NEW: "summon the circumcelliones by that name. It is". Class: false limit. Passage: cic/texts/augustine_enarrationes-in-psalmos-lat_migne-pl36-37.txt, lines 123416-123446 (Enarr. in Ps. 132.6), line 123420 "Agonisticos eos vocant". The preceding words "reaches this world's texts only through an opponent" stay: Augustine is an opponent too.
- Part 11 review ("the movement's own petition material naming them" in concedes): already fixed by the pass (now "the letters Optatus reports, from men who boasted they were 'Captains of the Saints'"); optatus_against-the-donatists.txt line 2002 bears it out. No further change.
- use_note.status stays reviewed: only held_against (not compiled) changed.
- Sources: none added or removed. Gates: records don PASS; regate and m1_world name no line for this record. YAML parses.
