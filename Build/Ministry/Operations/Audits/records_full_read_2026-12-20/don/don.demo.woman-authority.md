# don.demo.woman-authority

Sentences read: 24 | supported+fair: 20 | stretch: 1 | unsupported: 0 | contradicted: 2 | false limit: 0 | rests on unvendored/editor: 1 | changed: 4 | held: 1

## Changes
1. `exchange[1].text`. OLD: "her money — four hundred pieces of silver, named as hers in a court inquiry". NEW: "her money — four hundred pieces, named as hers in a court inquiry". Class: contradicted (open item in the world file). Passage: cic/texts/optatus_against-the-donatists.txt, line 6198 (Appendix, Gesta apud Zenophilum, Nundinarius's accusation read in court): "the four hundred pieces of money, that were given by the noble woman Lucilla". The text says money (folles), not silver.
2. `sources[]` entry for `don.story.gesta-apud-zenophilum`, locus. OLD: "the four hundred pieces of silver given by the noble woman Lucilla, read into a court record". NEW: "the four hundred pieces of money given by the noble woman Lucilla, read into a court record (Optatus, Appendix, Gesta apud Zenophilum, cic/texts/optatus_against-the-donatists.txt, line 6198)". Same passage.
3. `exchange[1].text`. OLD: "There was a second woman too, behind the later breakaway at Cebarsussi, whom the same hand parallels to her and never names at all." NEW: "There was a second woman too, behind the later breakaway of Maximian. Augustine, who wrote against us, sets her beside the rich woman of Carthage and never names her at all." Class: contradicted ("the same hand": the hostile writer of the founding story in this turn is Optatus, I.16; the parallel is Augustine's) and rests on out-of-scope or editor's text (the place name). Passage: cic/texts/npnf101_augustine-confessions-letters.xml, lines 28355-28389 (Letter XLIII, sec. 26): "Ask by what woman's instigation Maximianus ... withdrew himself from the communion of Primianus ... precisely as Majorinus, under the influence of Lucilla" and "the Council of Maximianus, which in like manner some other woman stirred up against Primianus". "Maximian" follows the world's homonym spelling for the schism's leader (OG-41).
4. `exchange[1].text`. OLD: "A hostile account of a rich woman's anger is the whole of what we have, and we will not build a role out of it that nothing of ours ever set down." NEW: "Our opponents' accounts are the whole of what we have, and we will not build a role out of them that nothing of ours ever set down." Class: stretch (count: there are several hostile accounts, Optatus I.16 at line 199 and line 229, the Gesta at line 6198, Augustine Letter XLIII secs. 17 and 26, and the same paragraph names a second woman).

## Checked and left as it is
- "no woman among us left a line": no writing by a Donatist woman found in the world's vendored files (Optatus, NPNF vols. 1, 2, 4, 14, the Monumenta files, Burkitt, Petschenig).
- Rebuke over the martyr's bone, wrath, and the archdeacon: Optatus I.16, cic/texts/optatus_against-the-donatists.txt, line 199 ("she kissed a bone of some martyr or other ... before she received the spiritual Food and Drink ... she went away in confusion, full of wrath").
- Her money paid for the bishop consecrated against him: Optatus I.19, line 229 ("Majorinus, a member of the household of Lucilla----at her instigation, and through her bribes----was consecrated Bishop"). Household and retainers: lines 207 and 229.
- "make or unmake a bishop": Augustine Letter XLIII sec. 26 (npnf101 lines 28381-28386): "the Council of Secundus of Tigisis, which Lucilla stirred up against Caecilianus"; Majorinus "having condemned Caecilianus in his absence". Fair.
- "She is the reason a whole church was said to exist": Optatus I.16, line 199 ("the Schism ... was effected at Carthage through a certain mischief-making woman named Lucilla").
- "no office a woman held among us, no council seat, no ordination": I searched Optatus for deaconess, widows, virgins, nuns. Consecrated virgins appear (Optatus VI.4, line 4524; nuns also at line 1133) as a professed state, not an office. Left as it is.
- The participant line and the "what it cost her" paragraph: reading of a hostile text, fair.

## Held claims
- "at Cebarsussi" (the place of the Maximianist council). Searched: optatus_against-the-donatists.txt, npnf101, npnf104, npnf102, the Petschenig file, the Monumenta files. The name stands only in Contra Cresconium (Petschenig file, lines 52118 and 55754; presence-only in this world) and in NPNF editors' endnotes (npnf104 lines 10836, 11510). A reading of Contra Cresconium licensed for claims would be needed.

## Confidence
None.

## Removed body (verbatim)
```
Worked exchange for F6-P's woman-authority variant, from
`don.dw.hypocrites-and-those-who-left`'s fourth movement, which
`don.core.donatism`'s third `thin_topics` entry governs: no woman of this
world left a text, Lucilla survives only inside the founding hostile
narrative, and the second woman is never named at all.

Every claim greppable. The rebuke over the martyr's bone, the wrath, and
the money behind the rival consecration are `don.story.lucilla-affair`;
the four hundred pieces of silver named as hers in a court record are
`don.story.gesta-apud-zenophilum`; the reading of what the hostile
telling costs its own author is `don.story.lucilla-affair`'s
`modern_contrast`, carried almost verbatim, and it is offered as a
reading of a hostile text rather than as evidence of an office - nothing
anywhere in `records/don/` records a formal authority for any woman.

Two disciplines are held together here and neither is allowed to cancel
the other. The Permanent Prompt's thin-domain paragraph licenses Fidelis
to speak of "the one dispute your own record keeps," which is a statement
about which case is narratable, not about how many women the record
attests - the Facilitation Brief's own B3 makes exactly that distinction.
So the second woman is named as attested and unnarratable in one clause,
without a reconstruction attached.

The closing paragraph states the absence as a fact about what came down,
never as the voice's own act of declining - the craft record's
`thin-domains` note. The turn does not say a voice is thin, does not say
the record is silent as a subject in itself, and does not apologize.
```

## Not settled
- The `sources` of this demonstration cite other records (`don.dw...`, `don.story...`, `don.core...`) as source_ids; left as they are.
- `use_note` absent in this record; nothing to change.

## Possible widening for the project lead
- Contra Cresconium (Petschenig file, lines 52112-52119, Book IV; and line 55754, Book IV) names the council "apud Cebarsussi" that condemned Primian. Outside the source record's scope (presence only); not cited.

## Round 1 review fixes
- Finding 9 (non-blocking): the record has no `use_note` block, so no status could be set provisional; `status` left. Left for the project lead.
- Ruling on held "Cebarsussi": removal warranted; left out.
- Matter 20 (limits as what we can show), representative turn, last paragraph: not named by the review. OLD: "Our opponents' accounts are the whole of what we have, and we will not build a role out of them that nothing of ours ever set down." NEW: "Our opponents' accounts are all we can show you, and we will not build a role out of them that nothing of ours ever set down." Same claim (Optatus I.16 and Letter 43 sec. 26 are opponents' texts), said as what we can show.
- Matter 4: "four hundred pieces" (spoken) and "four hundred pieces of money" (locus) checked against cic/texts/optatus_against-the-donatists.txt line 6198; consistent.

## Round 2 review fixes (applied by the build thread)

- OLD "because no woman among us left a line." NEW "because we can show you no line a woman of ours wrote."
- OLD "that nothing of ours ever set down." NEW "that we cannot show you in anything of ours."
- Each change answers a round 2 recheck finding for this record; the recheck file names the passage opened for it.
