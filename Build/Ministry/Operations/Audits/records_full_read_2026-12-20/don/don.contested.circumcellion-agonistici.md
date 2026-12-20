# don.contested.circumcellion-agonistici

Sentences read: 24 | supported+fair: 16 | stretch: 0 | unsupported: 0 | contradicted: 0 | false limit: 4 | rests on unvendored/editor: 2 | changed: 6 | held: 2

Fields read: claim (1), held_against (5 items, 13 sentences), concedes (5), use_note.means and not_for (4), sources loci. divergence_partners describe other worlds' records and were not graded against this world's texts.

## Changes
1. held_against item 2. OLD: "The self-designation itself is not independently attested. Agonistici reaches this record only through Augustine's own report of it, is confirmed ABSENT from the Theodosian Code, and its source passage in Augustine remains unidentified - so even the claim that they called themselves this is single-channel reportage from an opponent (don.term.agonistici; don.core.donatism caution 4)". NEW: "The self-designation itself is not independently attested. The name agonistici is confirmed ABSENT from the Theodosian Code. In the texts this world holds it stands in Optatus's Latin (Against the Donatists III.4), where Donatus, bishop of Bagai, sends heralds to the fairs and summons the circumcelliones, naming them agonistici; no vendored passage of Augustine gives the name. So even the claim that they called themselves this rests on single-channel reportage from an opponent, though that report puts the name in a Donatist bishop's summons (don.term.agonistici; don.core.donatism caution 4)". Class: false limit ("only through Augustine"). Passage: cic/texts/optatus_libri-vii-critical_ziwsa1893.txt, lines 7025-7039 (Book III, ch. 4, which opens at line 7017): "tunc alter Donatus ... euisdem ciuitatis episcopus ... praecones per uicina loca et per omnes nundinas misit, circumcelliones agonisticos nuncupans, ad praedictum locum ut concurrerent inuitauit" (OCR reads "^SOniflticos"; the same words read cleanly in optatus_libri-vii-lat_ziwsa1893-csel26-tei.txt, lines 3683-3688, a file with no source record; the editor's index in the Ziwsa file, line 20189, gives "agonisticos circumcelliones 81, 19"). English: optatus_against-the-donatists.txt, line 2000 ("called upon his fighting dervishes"), translator's note 115 at line 2578 giving the Latin. Search for the limit: grep -i "agonist" over every file named by a don source record (npnf101, npnf102, npnf104, Petschenig, Boyd, Mommsen-Meyer, Monumenta, pl11, Optatus English and Ziwsa, Monceaux 4-6, Tyconius, Gregory, CIL): no Augustine passage gives the group's name (Petschenig line 5320 is "agonisticis certaminibus", athletic contests); Optatus III.4 and its Migne reprint (pl11, line 91053) do; Monceaux tome 4 (lines 12433, 31985) quotes it, but tome 4 is licensed for chapter headings only. The tracker's lead (Enarr. in Ps. 132.6) is not in any vendored file of this world.
2. held_against item 4. OLD: "Frend's older reading treats more of the hostile portrait as evidentiary and ties it to a native-social-protest thesis about rural Numidia's Punic- and Libyan-speaking substrate, itself contested; Shaw's Sacred Violence is the standard corrective, reading the same portrait as considerably overstated; Boyd (1905) restates ..." NEW: "Frend's and Shaw's books are named among this world's sources but are not held, so what each argues is not set out here; Boyd (1905) restates ..." Class: rests only on unvendored texts (don.source.frend-the-donatist-church and don.source.shaw-sacred-violence are kind unvendored; FULL.md item 7 lets an etic record name a scholar's position only where a vendored text carries it). Held; see Held claims.
3. held_against item 5. OLD: "The phenomenon is regionally concentrated in Numidia on this world's own boundary-document terms, with no attested reach to Carthage, Cirta or Hippo - which is why the gravity itself is classified Supporting and scope-qualified rather than ecology-wide". NEW: "This world's own boundary documents scope the phenomenon to Numidia, which is why the gravity itself is classified Supporting and scope-qualified rather than ecology-wide". Class: false limit ("no attested reach to ... Hippo"). Passage that contradicts it: npnf101_augustine-confessions-letters.xml, lines 36493-36503 (Letter 88, heading and section 1, from the Catholic clergy of the district of Hippo to Januarius: "Your clergy and your Circumcelliones are venting against us their rage"). Letter 88 is in the work line of don.source.augustine-donatist-correspondence but outside the world file's scope ("only 43 and 87 read"), so per FULL_ADD (sixth world, a) the limit is taken out and no positive sentence or locus is added. See Possible widening.
4. sources, augustine-correction-of-the-donatists locus. OLD: "Augustine's own report of the group - the sole channel for the agonistici self-designation and for the character claims". NEW: "Augustine's own report of the group's conduct (Letter 185, chapter 3, section 12, npnf104_augustine-anti-manichaean-anti-donatist.xml, lines 19451-19456); it does not give the name agonistici". Class: false limit in a locus. Passage: lines 19451-19456 (Letter 185.12, the processions to pagan feasts, the demand to be killed, "their daily sport to kill themselves"); grep finds no "agonist" in npnf104 outside non-Donatist contexts.
5. sources, new entry don.source.ziwsa-critical-edition-optatus (kind vendored), Book III ch. 4, lines 7025-7039, license public-domain copied from its existing entries (don.witness.refusal-and-recourse, don.quote.donatus-quid-est-imperatori).
6. use_note.not_for line 1. OLD: "a claim that anyone but Augustine gives agonistici as their own name for themselves". NEW: "a claim that any text this world holds gives agonistici as the group's own name for itself". Class: false limit (implied Augustine gives it in this world's texts; he does not, and Optatus gives the name in a Donatist bishop's summons, not as the group's own word). Passage: as change 1. use_note.status set from reviewed to provisional.

## Checked and left as it is
- claim: the contested position; left.
- held_against item 1: cic/texts/theodosianus-16_mommsen-meyer1905.txt, lines 87872-87882 (CTh 16.5.52, 412 Jan. 30): nine ranks fined in gold, "circumcelliones argenti pondo decem". Ten ranks; the circumcelliones alone in silver. Supported.
- held_against item 3: no Donatist-voiced text held speaks to the group's character. Searched Petilian's quoted words in npnf104 Book II (109 "Petilianus said" passages; none names the Circumcelliones), the Passiones and Macrobius's letter (monumenta file, lines 716 and 2168 are Mabillon's notes and Optatus). Optatus III.4, line 2006, reports that Donatist bishops wrote to Taurinus asking that such men be punished; that letter is reported, not held. True as stated.
- held_against item 4, Boyd: boyd_ecclesiastical-edicts-theodosian-code_1905.txt, lines 6748-6753 ("The Circumcellions, a mendicant, socialist sect ... religious fanatics, escaped slaves"). Supported.
- concedes: fair; "single-channel" still holds (Optatus alone gives the name in the texts held). "the sharpest divergence in this world's whole gravity discovery" ranks the build's own finding, not the texts; left.
- use_note.means: fair.

## Held claims
- "Frend's older reading treats more of the hostile portrait as evidentiary and ties it to a native-social-protest thesis about rural Numidia's Punic- and Libyan-speaking substrate, itself contested". Needs a vendored text (or a vendored report) of Frend, The Donatist Church; don.source.frend-the-donatist-church is kind unvendored.
- "Shaw's Sacred Violence is the standard corrective, reading the same portrait as considerably overstated". Needs a vendored text of Shaw, Sacred Violence; don.source.shaw-sacred-violence is kind unvendored.
Searched before holding: all files named by this world's source records (list in change 1); none carries either scholar's reading. The sources entries for frend and shaw, and their loci, are left as they are.

## Confidence
None changed.

## Removed body (verbatim)
```
Built for the Table Readiness Round from the cleared Doc_04 SS3.5 (candidate D-A, classified Supporting
and scope-qualified to the Numidian regional sub-ecology at SS3.5's own Disposition and at SS4) and
from Doc_06 SS2, which is the direct source this step's own instruction points at: this world's
lexicon roster carries exactly ONE [CT]-tagged term, donlex018 Agonistici, and its specified Contest
Type is "Meaning + Historical scope" - whether the group's hostile literary characterization
substantially reflects its actual character and scale, or is substantially a polemical construction of
its Catholic and imperial opponents. That is the contest carried here, in the record type built for
it.

DOC_06 IS OTHERWISE A TIER-CONFIRMATION INDEX, and this step found the same thing the B-2/B-3 pass
found: its substantive contested-claim content is the single CT table at SS2, one row wide. A sweep
for "CT-" tags across all nine Doc_0X files and the Review-Artifacts returns that one table, its
companion-index check sheet, and review notes about it - no per-gravity CT-tag apparatus exists in
this world's construction record. The other seven records in this set are therefore built from Doc_04's
own per-gravity sections and Doc_07's synthesis, as this step's own instruction anticipated, rather
than from tags that are not there. This record is the one built from the CT tag itself.

THE THREE-TIER SPLIT IS THE POINT AND IS NOT FLATTENED. don.gravity.circumcellion-agonistici carries
it at full strength and this record repeats the discipline: bare existence, self-designation, and
character are three different evidentiary tiers, and the formation_confidence recorded on the gravity
is the third tier's because that is the tier a formation claim would actually rest on. The same logic
governs concedes above.

FREND IS NAMED, NOT USED. don.core.donatism caution 3 flags the native-social-protest thesis as the
most contested single argument this world's Registry draws on, with Shaw, Brown and Tengstrom as named
counterpoints, and flags it for priority second-opinion review before it supports any specific claim.
It supports no claim here; it appears in held_against as one of the readings between which this build
does not choose. canon_cells left empty, matching this world's records generally.
```

## Possible widening for the project lead
- npnf101_augustine-confessions-letters.xml, lines 36493-36503 (Letter 88.1, Catholic clergy of the district of Hippo): the Donatist clergy and Circumcelliones of their district attack them. Outside the scope line "Donatist letters: only 43 and 87 read".
- npnf101_augustine-confessions-letters.xml, lines 45916-45925 (Letter 133.1, Augustine to Marcellinus): "the Circumcelliones and clergy of the Donatist faction belonging to the district of Hippo" tried for the death of the presbyter Restitutus. Letter 133 is in no don source record's work line.

## Not settled
- Dates: use_note.years 311 to 439 and "Boyd (1905)": left (dates rule).
- The frend and shaw sources entries keep loci that describe their readings ("the standard corrective reading", "the older native-social-protest reading"); loci are not spoken, and removing entries changes waiver-tracked citation counts elsewhere, so they were left.

## Round 1 review fixes

- Finding 1 (blocking), held_against item 2. Applied as worded. OLD: "naming them agonistici; no vendored passage of Augustine gives the name. So even the claim that they called themselves this rests on single-channel reportage from an opponent, though". NEW: "naming them agonistici. So even the claim that they called themselves this rests on reportage from opponents, though". Class: false limit. Passage: cic/texts/augustine_enarrationes-in-psalmos-lat_migne-pl36-37.txt, lines 123416-123446 (Enarr. in Ps. 132.6), line 123420 "Agonisticos eos vocant", lines 123425-123427 "Sic eos, inquiunt, appellamus propter agonem ... milites Christi agonistici appellantur". The file is vendored but no don source record names it, so no sentence rests on it and no entry was added. Optatus III.4 still carries the name: optatus_libri-vii-critical_ziwsa1893.txt, lines 7025-7039, "circumcelliones agonisticos nuncupans".
- Finding 3 (non-blocking), use_note.not_for line 1. Applied as worded. OLD: "a claim that any text this world holds gives agonistici as the group's own name for itself". NEW: "a claim that any text gives agonistici as the group's own name for itself". Passage: Enarr. 132.6 has the Donatist party say "Sic eos ... appellamus" (the party's name for the men, lines 123425-123426), not the men's name for themselves. use_note.status was already provisional.
- Finding 3, concedes "single-channel": left for the project lead, as the reviewer rules (build wording).
- Possible widening for the project lead: Enarr. in Ps. 132.6 (augustine_enarrationes-in-psalmos-lat_migne-pl36-37.txt, lines 123416-123446), Donatists give and explain the name agonistici.
- Ruling 5 (Frend and Shaw loci describe readings): for the lead; no change.
- Sources: none added or removed. Gates: records don PASS; regate names no record of this set; m1_world checks show no line for this record. YAML parses.
