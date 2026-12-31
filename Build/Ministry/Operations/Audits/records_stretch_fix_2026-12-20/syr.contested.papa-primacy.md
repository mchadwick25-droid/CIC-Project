# Notes: syr.contested.papa-primacy

Sibling pass against the revised records of 2026-12-19 (assignment type B).

## 1. Changes
- `held_against[0]`. OLD: "Papa's claim to primacy over other Persian bishops was fiercely contested in his own lifetime - by Miles of Susa and Aqib-Alaha of Karka d'Baith Slok, at a synod c. 315". NEW: five short sentences: later chroniclers report the contest; Bar Hebraeus tells of dissension at his election, complaints nine years after Nicaea with tellers differing on deposition, and Simeon ordained while Papa lived by bishops who had withdrawn from him; the synod of Dadisho (424), outside the window and on Papa's side, names Mar Miles among the judges who deposed him. Class: unsupported specifics (Aqib-Alaha, "a synod c. 315") and a held name; the Miles detail re-placed in its only located passage. Passages: cic/texts/barhebraeus_chronicon-ecclesiasticum-vol3-lat_abbeloos-lamy1877.txt, lines 1668-1680 (vol. III entry 10: "Oborta inter episcopos occasione electionis ejus dissensione"), lines 1864-1884 ("Novem post concilium Nicaenum annis convenerunt episcopi orientales, atque multas contra Papam istum ... congessere querelas"; "Referunt quidam eum ab episcopis ... depositum fuisse ... alii contra dicunt eum minime depositum fuisse"), lines 2058-2063 (entry 11: "Ferunt hunc Simeonem, Papa adhuc vivente, ab episcopis qui ab isto recesserant ordinatum fuisse"); cic/texts/synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt, lines 18951-18960 (synod of Dadisho, 424: "Mar Milès avec les vertueux évèques comme lui recurent les témoignages de ces rebelles en qualité de juges ... ils prononcèrent la déposiion et la destitution de Mar Papa") and 19017-19036 (all done against Papa annulled; "Mar Papa sera proclamé en tête de tous").
- `held_against[1]`. OLD tail: "; the earliest vector for the 'Catholicos' claim, the Acts of Mari, is dated sixth to eighth century". NEW: tail removed. Class: unsupported specific (held, see below).
- `held_against[2]`. OLD: "the title 'Catholicos' is anachronistic before the fifth century". NEW: "the title 'Catholicos' first appears in the window's writings in the acts of the synod of 410, for Isaac; for Papa it is the later chroniclers' word". Class: false limit (the acts of 410 use the title inside the window). Passage: cic/texts/synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt, lines 16153-16172 (synod of Isaac, 410: "PREMIER SYNODE ... DE MAR ISAAC, CATHOLICOS"; "Mar Isaac, évèque de Séleucie et Ctésiphon, catholicos et archevèque de tout l'Orient"); cic/texts/barhebraeus_chronicon-ecclesiasticum-vol3-lat_abbeloos-lamy1877.txt line 1680 ("Interfuit Papas catholicus synodo"), matching the revised syr.term.catholicos.
- `concedes`. OLD: "bishops, plural, real enough to fight over precedence". NEW: "bishops, plural, real enough that the letter of 344 rebukes clergy who asked who was senior in ordination". Class: unsupported framing re-sourced to the located passage (as in syr.dw.authority-lived). Passage: cic/texts/aphrahat_demonstrationes-1-22-syr-lat_parisot1894.txt, lines 36235-36290 (Demonstration XIV.25: "Quis est in ordinatione antiquior ?", lines 36247-36248).
- `sources`: added Bar Hebraeus entries 10 and 11 with exact lines, Parisot XIV.25, the Synodicon (424 synod, and 410 preamble with Canon XXI). GEDSH kept: it is not cited only for removed sentences (it also stands behind the claim, the Simeon date dispute and the concession).
- `use_note.status`: reviewed -> provisional.

## 2. Checked and left as it is
- `claim` (the contested claim itself) left as is; it is the claim under test.
- The vacancy in `concedes` ("about twenty years in the Acts of Barba'shmin, longer in other chroniclers' counts"): the editors' note in cic/texts/barhebraeus_chronicon-ecclesiasticum-vol3-lat_abbeloos-lamy1877.txt, lines 2513-2519 ("In Actis additur sedem Seleuciensem post illius obitum vacasse, annos circiter viginti"; Elias of Nisibis puts Tamuza in 384). This is an etic record, so naming the editors' report is in register. Bar Hebraeus's own text, lines 2485-2489, says the bishops set no head over themselves because all they had set up had been killed. Left.
- `held_against[3]` (Simeon's date 341 vs c. 344) not part of the revision; not checked here.
- The 424 synod partisan framing: the acts of Dadisho side with Papa (lines 18951-19036). The new sentence says so ("on Papa's side").

## 3. Held claims
- "Aqib-Alaha of Karka d'Baith Slok" as Papa's opponent: not found in any vendored syr file (Bar Hebraeus, Synodicon, Sozomen, Parisot); a grep of all `cic/texts` found it in no relevant file. Needs a vendored Acts of Miles or GEDSH-cited primary text.
- "a synod c. 315": no vendored passage dates such a synod. Bar Hebraeus's own count is nine years after Nicaea (cic/texts/barhebraeus_chronicon-ecclesiasticum-vol3-lat_abbeloos-lamy1877.txt 1864-1865); Assemani's 314 is only in the editors' note (lines 1846-1848). Needs a primary chronicle that dates it.
- "the Acts of Mari, dated sixth to eighth century": no vendored edition of the Acts of Mari, no editor's dating located. Needs a vendored edition with its dating.

## 4. Confidence
None. (citation_specificity C and named-not-rechecked left; not raised.)

## 5. Removed body (verbatim)
```
Grounds the F3-I answer's honesty and the tensional gravity's
Persian-side pole, with both caveats carried: the Simeon bar Sabbae
redating dispute, and the anachronism of the title "Catholicos" before
the fifth century.

This claim's `held_against` line - "the succession narratives are
chronicle-derived... (Chronicle of Seert, Bar Hebraeus tradition), not
contemporary attestation" - cites that tradition's own primary text
directly (syr.source.bar-hebraeus-chronicon-ecclesiasticum), alongside
Doc_02 SS11's secondary (Fiey-mediated) account and GEDSH's
in-copyright encyclopedia entry. This does not touch the claim's own
substance or resolve the Simeon bar Sabbae redating dispute, which the
chronicle cannot itself adjudicate. See
syr.source.bar-hebraeus-chronicon-ecclesiasticum's own trailing note
for exactly what was and was not verified.

The chronicle itself, not only the modern secondary literature,
corroborates this claim's `held_against` line "Papa's claim to
primacy... was fiercely contested in his own lifetime": entry 11
states of Simeon bar Sabbae "Ferunt hunc Simeonem, Papa adhuc vivente,
ab episcopis qui ab isto recesserant ordinatum fuisse" ("They say this
Simeon, while Papa was still alive, was ordained by bishops who had
withdrawn from him") - file line 2062, Latin, per
syr.source.bar-hebraeus-chronicon-ecclesiasticum. A rival ordination
proceeding against a sitting primate, while he still lived, is direct
primary-text evidence of contest in Papa's own lifetime, independent of
the Miles-of-Susa/Aqib-Alaha synod tradition already cited. It does not
itself date the episode or resolve the Simeon bar Sabbae redating
dispute.
```

## 6. Not settled
- The 424 acts are outside the window and later than the world's own writings; they are used only in this etic record, named as outside the window.
- `use_note.years` still starts at 315; no remaining sentence pins 315. Left for the lead (same question as in the syr.term.catholicos notes).

## Round 1 review fixes
Review file: syr_stretch_fix_review_round1_part2_2026-12-20.md. 
- N5, applied as worded. held_against[0]. OLD: "He also says Simeon was ordained, while Papa still lived, by bishops who had withdrawn from him." NEW: "He also reports a story that Simeon was ordained, while Papa still lived, by bishops who had withdrawn from him." Passage: cic/texts/barhebraeus_chronicon-ecclesiasticum-vol3-lat_abbeloos-lamy1877.txt, line 2061 ("Ferunt hunc Simeonem, Papa adhuc vivente, ab episcopis qui ab isto recesserant ordinatum fuisse").
- N5, applied as worded. sources[] locus for the 424 synod. OLD: "the synod annuls it and proclaims Papa first" NEW: "the acts report that the Fathers annulled it and ordered Papa proclaimed first". Passage: cic/texts/synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt, lines 19022-19030 ("Tout ce qui avait été fait contre Mar Papa fut détruit et annulé par les Pères"; "Les Pères ordonnèrent : « Mar Papa sera proclamé en tête de tous »").
- R1, R2: for the lead; left.
