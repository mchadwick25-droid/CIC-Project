# don.term.traditor-traditio

Sentences read: 33 | supported+fair: 28 | stretch: 2 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 0 | changed: 2 fields | held: 0

## Changes

1. Field `senses.informational`. OLD last sentence: "The Acta Purgationis Felicis (314), Felix's own hearing, is the founding documentary record of the charge." NEW: "Felix's own hearing on the charge, in 314, is told in the Acta Purgationis Felicis." Class: stretch (ranking, "founding") and record talk ("documentary record"). The hearing found nothing against Felix: cic/texts/optatus_against-the-donatists.txt, lines 295-301 (Book I, ch. 27): "By the evidence of all it was ascertained that there was nothing that could disgrace the life of Felix the Bishop." The rest of the field was split into shorter sentences for readability (grade 6.9, ease 64.1) with no change of claim: "demanded the surrender of scriptures and sacred vessels" became "demanded the scriptures and the sacred vessels"; "complied" became "gave them up"; "consecrated bishop" became "made bishop"; "held defective at its root" became "held faulty at its root". The charge against Felix as consecrator: optatus file lines 231-237 (Book I, ch. 20, the letter of the Numidian bishops against Felix, the consecrator of Caecilian).

2. Field `senses.evidential`. OLD: "Documented at its core on cross-voice grounds, not on Augustine's characterization alone: Petilian of Constantina argues the doctrine in his own quoted words, and the Maximianist affair presupposes it independently. What is Augustine-mediated is the argumentative texture -- the step-by-step reasoning as this record can now reconstruct it. Optatus's Appendix supplies the Felix documents, and Doc_02 SS1 places even those inside the Author-Gravity concentration, since Optatus chose what to include and how to frame it." NEW: "Petilian of Constantina argues the doctrine in his own words. He says the traditor is dead while yet alive, and that his water works pollution. We hear his letter mostly as Augustine quotes it in order to answer it. The papers on Felix are the ones Optatus set in the appendix to his books." Classes: record talk barred in `senses.evidential`; stretch ("the Maximianist affair presupposes it independently": the affair is told only by Augustine in this world's texts); "Optatus chose what to include" is a build judgment, and Optatus himself says he set out "the whole number" of the Cirta papers (line 183), so it is not voiced. Passages: cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml, line 15883 (Answer to Petilian, Book II, ch. 8, section 17): "how far the treacherous traditor is to be accounted dead while yet in life"; line 16569 (Book II, ch. 36, section 83): "the water of the traditor ... does but work pollution"; optatus file line 183 (Book I, ch. 14): "in the Appendix to these books I have subjoined the whole number of these documents". Loci added to the existing `augustine-answer-to-petilian` and `optatus-against-the-donatists` entries.

## Checked and left as it is

- `plain_meaning`: "handed the scriptures over to be burned", "We called such a man a traditor", "his hand was no longer clean ... could not ordain, baptize, or bless". Petilian II.8.17 (line 15883: "having spiritually lost the office"), II.36.83 (line 16569); Parmenian in Optatus I.10 (line 153: one who is unclean cannot cleanse, one condemned cannot absolve); "bless" is fair on Cyprian, Epistle 69 (cic/texts/anf05_hippolytus-cyprian-caius-novatian.xml, lines 38053-38054: "how can he cleanse and sanctify the water who is himself unclean").
- `senses.personal`: fair. Petilian II.11.25 (npnf104 line 15971): "Any one is the son of that man whose deeds he imitates", the charge was about the line, not a grudge.
- `senses.translational`, `prior_sense`, `false_friend`, `use_note`: fair.

## Held claims

None.

## Confidence

None.

## Removed body (verbatim)

```
Built from Doc_06 SS1 entry 001 (Tier 1, confirmed) and the deployment chunk `Lexicon-Chunks/donlex001_traditor-traditio.md`. Confidence split (core Documented / argumentative texture Augustine-mediated) carried from Doc_04 SS3.1 rather than flattened. Tags AS/DR/TC/RT per `Lexicon_Deployment_Index.xlsx`.
```

## Not settled

- Dates: "303", "311/312", "314", "a whole century". Left.
- `senses.translational` opens "A modern hearer asks"; the horizon gate passes it; left.
- The OG-72/73 decision (the charge falls on Felix, not on Caecilian) is kept; the record already says so.

## Round 1 review fixes

Review: don_full_read_review_round1_part6_2026-12-20.md.

- Blocking finding 2 (applied as worded). Field `senses.evidential`.
  OLD: "We hear his letter mostly as Augustine quotes it in order to answer it."
  NEW: "Augustine answered his letter clause by clause."
  Class: false limit (OG-65, OG-73; Matter 18). Passage: cic/texts/npnf104_augustine-anti-manichaean-anti-donatist.xml,
  line 15364, Answer to Petilian I.1.1: "a letter, which they said that a bishop of the said schism had addressed
  to his presbyters".
- Non-blocking finding 2 (applied as worded). Field `senses.evidential`.
  OLD: "The papers on Felix are the ones Optatus set in the appendix to his books."
  NEW: "Optatus, who wrote against us, tells of Felix's hearing and says its acts were kept."
  Class: unsupported specific (Optatus I.14 speaks of the Cirta papers, not Felix's). Passage:
  cic/texts/optatus_against-the-donatists.txt, lines 295-301, Book I, ch. XXVII "The clearing of Felix, the
  Consecrator of Caecilian": "The Volume of Acts is in existence in which are recorded the names of those who had
  been present at the trial". Optatus I.14 at lines 181-183 checked: it names the Cirta documents.
- Sources: no entry added or removed. `don.source.optatus-against-the-donatists` locus: "Book I, ch. 14: the
  documents set in the Appendix to these books" replaced by "Book I, ch. 27: the clearing of Felix and the volume
  of acts". `don.source.augustine-answer-to-petilian` locus gained "Book I, ch. 1 (1): the letter a bishop of the
  schism addressed to his presbyters".
- Readability of the changed field: FK 6.8, FRE 67.1.
- Left for the project lead: "A modern hearer asks" in `senses.translational` (open question named by the review).
