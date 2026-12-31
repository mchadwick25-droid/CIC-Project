# Notes: syr.term.catholicos

## Removed body commentary
Verbatim from the current record body:

> A Tier 2, flag-only corrective entry. No relations by design: not part
> of this world's own conceptual cluster. Serves F3-I correctively (the
> authority question), alongside the open authority-structure records
> (syr.contested.aphrahat-episcopacy, syr.contested.papa-primacy).

## What changed, in one line
The record's core claim ("no settled title ... until after its window closed") is contradicted by the acts of the synod of 410, the window's last year, which call Isaac catholicos and set his seat first. The term is now framed as a title that first appears in our writings in 410, absent from the sage's 344 letter, and applied to earlier heads only by later tellers.

## Held claims
- "Papa bar Aggai taking the title c. 315": no vendored passage gives a year he took the title. Bar Hebraeus calls him catholicus (BH3 1680) without a date for the title; the editors' note cites Assemani for a synod in 314 (BH3 1847-1848, etic). Needs GEDSH or the Acts of Mari / a primary chronicle that dates it.
- "the Acts of Mari, a text dated sixth to eighth century": not found in any vendored file searched. Needs GEDSH or a vendored edition of the Acts of Mari with an editor's dating.
- "Aqib-Alaha" as an opponent of Papa: not found (SYN, BH3, NPNF2, mari-ibn-sulayman file). Needs GEDSH or the Acts of Miles / a vendored source naming him.
- "a synod c. 315": not supported; BH3's own count is nine years after Nicaea (1864-1865). Not voiced.
- Miles of Susa as Papa's opponent: attested only in the 424 synod of Dadisho (SYN 18953-18960), outside the window and partisan to Papa. Not voiced in spoken fields; available to a later-accounts record (syr.contested.papa-primacy) if wanted.

## False limits corrected
- "we had no settled title for the head of the Persian church" / "no such settled titled head until after its window closed" / "Catholicos was not our title": contradicted by SYN 16083-16084, 16153, 16169-16172, 16759-16760, 17716-17717 (synod of 410: "MAR ISAAC, CATHOLICOS"; "catholicos et archevèque de tout l'Orient"; "le chef de tous les évêques").
- New limit introduced and tested: "Our sage and our poet never use the word." Tested by grep across all of Aphrahat in Parisot, the Ephrem and Aphrahat portions of NPNF13, Ephrem's prose refutations and Opera t2 (see evidence.md). It holds for the vendored texts.

## Changes forced outside spoken fields
- `sources`: GEDSH dropped. Added PAR (existing source record), Sozomen and Bar Hebraeus (existing source records, vendored), and the Synodicon Orientale under a PROPOSED id `syr.source.synodicon-orientale-chabot` (no source record exists yet; see below). Until that record is created the referential gate will fail; if it is not created, the 410 sentences must be held and the record falls back to "first appears in later writings" wording.
- `confidence.divergence_note`: null -> a short note (the 410 acts survive in the later compiled Synodicon; the title for earlier heads is only in later tellers).
- `retrieval`: unchanged. Its `prefer_instead` line "after 410, where 'Catholicos' is accurate" stays true; a lead may wish to change it to "from 410".
- `relations`: the record has none; unchanged. No `claim_guards` key.
- `use_note.not_for[0]` and `[1]` reworded (the first was contradicted as worded; the second for readability). `use_note.status`: reviewed -> provisional.
- `use_note.years`: kept at 315-410, but note that no remaining claim pins 315 (it came from the held Papa c. 315 claim). The earliest dated claim now voiced is the 344 letter; the later tellers' Papa material is undated in the draft. The project lead may want 344-410.

## Confidence
- citation_specificity: B -> A. All voiced claims were read this session at precise loci.
- verification_state: verified-via-authority -> verified-direct. GEDSH no longer used; every voiced claim checked in vendored text. (Depends on the Synodicon source record being created.)
- evidentiary_weight: corroborating -> corroborating (unchanged).
- formation_confidence: Contested -> Documented, with a non-null divergence_note. The term's voiced claims (410 use; absence in 344 and in the sage's and poet's writings) are documented; the contested part (Papa) is voiced only as later tellers who disagree. If the lead prefers the record to carry the Papa dispute's level, Contested remains defensible.

## New source record needed
- File: `cic/texts/synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt`
- Edition line (file header, line 1 and 3): "Title: Synodicon orientale ou Recueil de synodes nestoriens, publié, traduit et annoté par J. B. Chabot, d'après le ms. syriaque 332 de la Bibliothèque nationale et le ms. K. VI, 4 du Musée Borgia, à Rome (Notices et extraits des manuscrits de la Bibliothèque nationale et autres bibliothèques, tome trente-septième)"; "Publisher: Paris: Imprimerie nationale; Librairie C. Klincksieck"; "Publication Date: 1902".
- Rights line (file header, line 5): "Rights: Public Domain (pd-us-by-date: published 1902); the item record carries no rights field"
- Creator line (line 2) notes the acts are "as compiled in the ninth-century Synodicon".
- Exact lines used: 16074-16084, 16153-16172 (title, preamble, Isaac's titles, year 11 of Yazdgird), 16752-16768 (the king's word: catholicos Isaac made head of all the Christians of the East), 17637-17656 and 17716-17720 (Canon XXI). Context only (not voiced): 18551-18553 and 18953-19033 (synod of Dadisho, 424, on Papa).
- Window: the synod of Isaac is 410, the window's last year; the 424 synod is outside the window.
- Suggested id: `syr.source.synodicon-orientale-chabot`, kind vendored, license public-domain.

## Sibling records repeating a changed claim (not edited)
- records/syr/voice_craft/syr.voice.craft.md, line 101: "No one among us called any bishop Catholicos. Our churches knew real leaders and real quarrels over precedence - Papa's claim to stand first, and Miles of Susa and Aqib-Alaha who withstood it - but the single named office was not ours." (contradicted for 410; Aqib-Alaha not found)
- records/syr/contested_claim/syr.contested.papa-primacy.md, lines 33-41: "of Susa and Aqib-Alaha of Karka d'Baith Slok, at a synod c. 315", "the Acts of Mari, is dated sixth to eighth century", "fight over precedence".
- records/syr/figure/syr.figure.papa-bar-aggai.md, lines 28-32: "(fl. c. 280s-310s; primacy claim contested c. 315)", "contested by Miles of Susa and Aqib-Alaha of Karka d'Baith Slok".
- records/syr/gravity/syr.gravity.authority-ambiguity.md line 22 and records/syr/force/syr.force.authority-ambiguity-condition.md line 22: locus "s.v. Papa bar Aggai" (GEDSH).
- records/syr/doctrinal_witness/syr.dw.decides.md: "only at the very end of our years did a synod under the king's protection give the Persian church a settled order" (agrees on timing; see syr.dw.unsettled notes).

## Open questions for the project lead
- The 410 acts survive only in a compiled Synodicon (Chabot's header: "as compiled in the ninth-century Synodicon"). Do you accept their title for Isaac as the world's own 410 usage, or do you want the record to treat the title as a later compiler's word (in which case plain_meaning would say it "first appears in the acts of 410 as later copied")?
