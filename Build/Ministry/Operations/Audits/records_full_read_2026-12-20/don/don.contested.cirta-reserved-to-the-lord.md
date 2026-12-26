# don.contested.cirta-reserved-to-the-lord

Sentences read: 13 | supported+fair: 10 | stretch: 0 | unsupported: 1 | contradicted: 0 | false limit: 1 | rests on unvendored/editor: 1 | changed: 3 | held: 0

Fields read: claim (1), held_against (3 items, 5 sentences), concedes (5), use_note.means and not_for (3), sources loci.

## Changes
1. held_against item 3. OLD: "The only surviving account of this council is Optatus's own (Against the Donatists I.14) -- this world's own later opponent, telling the story specifically to argue that the movement's founders were traditores absolving one another. No Donatist-authored or Donatist-voiced account of this specific council survives to confirm any alternative reading of the ruling's own meaning directly." NEW: "Every account of this council in this world's texts comes from the movement's later opponents. They are Optatus's narration (Against the Donatists I.14), the Acts he says he subjoined as proof (printed in his Appendix), and Augustine's retelling in Letter 43 (sections 3, 10-11), each brought forward to argue that the movement's founders were traditores absolving one another. No Donatist-authored or Donatist-voiced account of this specific council is held to confirm any alternative reading of the ruling's own meaning directly." Class: false limit ("the only surviving account ... is Optatus's own"; the tracker's open item). Passages: npnf101_augustine-confessions-letters.xml, lines 27601-27626 (Letter 43.3: "we have other ecclesiastical Acts, according to which Secundus of Tigisis, who was for the time Primate of Numidia, left those who, being there present, confessed themselves traditors to the judgment of God"); lines 27823-27886 (43.10-11: "the very men who had confessed their own guilt as traditors, and had obtained the remission of their case to the divine tribunal"; "Secundus, therefore, was not acting in the interests of peace and unity when he remitted to the divine tribunal the crimes which these men confessed"); optatus_against-the-donatists.txt, line 183 (I.14: "in the Appendix to these books I have subjoined the whole number of these documents") and lines 7228-7328 (Appendix XI, Acta Concilii Cirtensis). Letter 43 is in scope ("only 43 and 87 read"). Limit tested: searched npnf101, npnf104, the monumenta files and pl11 for "Cirta", "Purpurius", "Secundus"; no Donatist-voiced account of the council is held.
2. concedes, quotation. OLD: "Secundus's 'Sit down, all'". NEW: "Secundus's 'Sit down all'". Class: unsupported specific (a quoted span that did not match the vendored file character for character). Passage: optatus_against-the-donatists.txt, line 183: "Then said Secundus 'Sit down all.'"
3. sources: new entry don.source.augustine-donatist-correspondence (kind vendored; its body licenses "the broader Donatist-Caecilianist exchange"; Letter XLIII is in its work line and read), Letter XLIII sections 3, 10 and 11, lines 27601-27626 and 27823-27886, license public-domain copied from its existing entries (don.force.conference-of-411-verdict, don.story.gesta-apud-zenophilum). The twin id don.source.augustine-donatist-correspondence-eleven-letters is cited by no record, so the cited twin was used.

## Checked and left as it is
- claim: the contested position; left. Optatus I.14 (line 183): Secundus "fearing their temper" took advice "to remit an affair of this character to God".
- held_against item 2: line 183 ("The others, who had not been accused, that is to say, Victor of Garba, Felix of Rotarium and Nabor of Centurio, were then consulted. They said that a case of this kind ought to be reserved to the Lord."). Supported; the alternative reading is the record's own, marked as such.
- held_against item 1: rests on a build document (Story-Chunks/donstory007) and is marked "plausibly". A peace reading of the ruling was current enough that Augustine argues against it (Letter 43.11, lines 27851-27853, and Letter 43.6, line 27706, "by a regard for peace, but by fear for himself"). Left as it is.
- concedes, the bare sequence: Optatus I.14 (line 183) and Appendix XI (lines 7238-7328: Purpurius's taunt, Secundus the Less's advice, the three bishops' "They have God, to whom they must render their account", "Sit down", "Thanks be to God"). Supported.
- use_note: fair.

## Held claims
None.

## Confidence
None changed. use_note.status left at reviewed: no use_note field changed; held_against and concedes of contested records are not compiled (engine/m1/gates.py, line 896).

## Removed body (verbatim)
```
Re-derived from Story-Chunks/donstory007_council-of-cirta.md, read in full this session -- its own Formation Ecology Connection section already ties this material directly to G1 ('Ministerial Purity / Traditor-Free Sacramental Validity... but as a complicating case rather than a simple illustration'), and its own Usage Guidance already states this exact contest ('Optatus's own characterization... should not be adopted uncritically... while being honest that no surviving Donatist-authored account of this specific council exists to confirm that alternative reading directly') -- this record gives that already-argued contest its own dedicated contested_claim treatment rather than leaving it inside a story chunk's own Usage Guidance prose, per this step's own launch brief. relations[] carries one gravity edge (G1) named in this script's own docstring under RECIPROCITY. Distinct from don.contested.circumcellion-character: a different council, a different sole source (Optatus alone, no CTh 16.5.52 or Registry-row-24 material involved), and a different kind of contest (what a specific ruling MEANT, not a group's own character and scale) -- not a duplicate treatment of the same underlying material. Does not touch Article 29 Limb 2: Optatus is not one of the two figures (Cyprian, Augustine) that gate names, and the ruling's own meaning is not a present-day-tradition-mediation question.
```

## Possible widening for the project lead
- Augustine, Contra Cresconium III.27 (Petschenig, cic/texts/augustini_scripta-contra-donatistas-pars-i-iii_petschenig1908-1910.txt): the Vassall-Phillips introduction to Appendix XI (optatus_against-the-donatists.txt, lines 7231-7234, an editor's note) says the Acts are given "almost in its entirety in con. Cresc, iii, 27". Contra Cresconium is licensed in this world for presence or dating only, so no sentence or locus rests on it.

## Not settled
- Dates: the claim's "(305)" and use_note "305": the Acts as printed open "When Diocletian was Consul for the eighth and Maximinian for the seventh time, on March 4" (line 7238), and Optatus I.14 says "the thirteenth of May"; the world file keeps the Cirta date disputed. Left as it is (dates rule).

## Round 1 review fixes

- Finding 5 (non-blocking), held_against item 3. Applied as worded. OLD: "Every account of this council in this world's texts comes from the movement's later opponents." NEW: "Every account of this council in this world's texts is brought forward by the movement's later opponents." Reason: the Acts are the council's own minutes, which Optatus says he subjoined (optatus_against-the-donatists.txt line 183, I.14, "in the Appendix to these books I have subjoined"); Augustine retells in Letter 43.3 and 43.10-11 (npnf101_augustine-confessions-letters.xml, lines 27601-27626 and 27823-27886).
- Part 13 review (matter 7, "only through Optatus"): this record already names Optatus and Letter 43; nothing says "only through Optatus". No change.
- Matter 20: concedes "no surviving Donatist-authored account" is etic build wording in an unspoken field; not rewritten into the voice's "we cannot show you" form (etic fields stay etic). Listed in the return message.
- Sources: none added or removed. Gates pass for this record. YAML parses.
