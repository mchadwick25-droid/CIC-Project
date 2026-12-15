# rzg: readability pass (regate), review round 1

- World: rzg
- Round: 1
- Reviewer: Opus
- Date: 2026-12-15
- Subject: the 26 fields listed for rzg in the readability pass, `git diff HEAD -- records/rzg`, and the "Readability pass (regate)" log in `Build/Ministry/Features/Horizon-Guard/sweep/rzg.md`.
- Verdict: **REVISE** (one blocking finding; three optional notes)

## Checks run

1. `python -m engine.m10.cli regate rzg --base origin/main` prints `regate rzg: PASS`. Its one note (`rzg.witness.why-the-children-too` positions[1]) is a field unchanged from the base.
2. `scan.py rzg` prints total 0.
3. Each of the 26 fields was read against its HEAD text.

## Judgment by field

| record id | field | judgment |
|---|---|---|
| rzg.ambient.consensus-single-page | detail | Kept. Both quoted signature lines stay. |
| rzg.contested.sign-and-the-thing-signified | claim | Kept. The quoted 1549 formula stays verbatim. |
| rzg.witness.what-we-have-not-agreed | positions[0], [1] | Kept. "substantially won ... by 1555" becomes "won, in the main, only by 1555", which keeps the hedge. Twenty-two years and both Supper texts stay. |
| rzg.force.1541-ecclesiastical-ordinances-consistory-founding | description | Kept. Our not holding the 1541 text stays. |
| rzg.force.anabaptist-schism | description | Kept. The date, Manz's house, Grebel and Blaurock stay. |
| rzg.force.augustinian-inheritance-predestination-grace | description | Kept. "influence, not identity" stays. See note 3. |
| rzg.force.bolsec-controversy | description | Kept. |
| rzg.force.consensus-tigurinus-force | description | Kept. The quote stays verbatim, and so does the open question "genuine synthesis, or diplomatic elasticity?". |
| rzg.force.counter-reformation-sustained-pressure | description | Kept. |
| rzg.force.genevas-1526-bern-alliance-1536-break-calvins-arrival | description | Kept. |
| rzg.force.genevas-refugee-inflow-bernese-dependence | description | Kept. "in real part" becomes "in part", which is a slight softening but not wrong. |
| rzg.force.late-medieval-sacramental-clerical-order | description | Kept. "propitiatory sacrifice" becomes "sacrifice for sin". Image veneration and the clergy's claim to sole mediation stay. |
| rzg.force.marburg-colloquy | description | Kept. "locally or corporeally" becomes "in a local, bodily way". |
| rzg.force.perrinist-crisis | description | Kept. |
| rzg.force.second-helvetic-confession-heidelberg-catechism | description | Kept. |
| rzg.force.synod-of-dort-international-dimension | description | Kept. "are said to have been ... Nothing we hold confirms it" keeps the hedge. |
| rzg.force.wars-of-kappel-zwinglis-death | description | Kept. See note 2. |
| rzg.force.zwinglis-1519-preaching-sausage-affair | description | Kept. |
| rzg.gravity.consistorial-church-discipline | description | Kept. Not holding the Ordinances or the registers stays. |
| rzg.gravity.council-led-authority-vs-consistorial-independence | description | Kept. |
| rzg.gravity.scripture-sole-authority-disputation-catechesis | description | Kept. "We do not deny that they read Scripture. We deny that they read it whole." stays. |
| rzg.gravity.sovereignty-of-god-predestination-election | description | **Blocking**, see finding 1. |
| rzg.gravity.spiritual-presence-rejection-of-corporeal-sacrificial-mediation | description | Kept. |
| rzg.gravity.zwinglis-remembrance-reading-vs-negotiated-consensus | description | Kept. Art. XVIII, the 9th Head, and "we cannot say with certainty" stay. |
| rzg.core.the-reformed-cities-zurich-and-geneva | formation_logic | Kept. See note 4. |

## Finding 1 (blocking): `rzg.gravity.sovereignty-of-god-predestination-election` description

HEAD: "...already has, in that faith itself, the only evidence of election anyone is given. Present in seed form in Zwingli's own 1527 election exposition, systematized fully in Calvin's Institutes..." In HEAD, "present in seed form" refers to the conviction of sovereign election.

The pass: "That evidence is the faith itself. It is present in seed form in Zwingli's own 1527 account of election. Calvin's Institutes sets it out in full system. ... it appears in Beza's sharper form."

Now "It" follows "That evidence is the faith itself". So the field reads as if Zwingli, Calvin and Beza traced *faith as the evidence of election*, not the doctrine of election itself. "Beza's sharper form" makes no sense for the assurance point. The meaning has shifted through the antecedent.

Replace `That evidence is the faith itself. It is present` with:

> That evidence is the faith itself. This teaching is present

Whole field after the change: FK 6.5, FRE 66.4. That passes.

## Optional notes

2. `rzg.force.wars-of-kappel-zwinglis-death`: "That text was fixed for a reason. The founders' oral method needed to outlive its founder." The first sentence is filler, and "founders'" does not agree with "its founder". "That text was fixed because the founding generation's oral method needed to outlive its founder." would fix both. Check its grade if applied.
3. `rzg.force.augustinian-inheritance-predestination-grace`: "It is older than our two local starts. Those are Zurich and Geneva. So our teaching..." is choppy. It is not wrong.
4. `rzg.core...` formation_logic: "binding every priest ... to preach accordingly" became "to preach the same". "In line with it" is closer. It is not wrong.
