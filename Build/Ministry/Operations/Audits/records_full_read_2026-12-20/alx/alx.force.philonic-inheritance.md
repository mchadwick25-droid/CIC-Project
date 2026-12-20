# alx.force.philonic-inheritance

Sentences read: 10 | supported+fair: 6 | stretch: 1 | unsupported: 2 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 1 | changed: 4 | held: 2

## 1. Changes

- `description`, OLD: "It read allegorically through Platonic categories." NEW: "It read the law of Moses as allegory. Origen judged that Greek philosophers would have been won by such readings." Class: STRETCH ("through Platonic categories"). Passages: Contra Celsum IV.51, cic/texts/anf04_tertullian4-minucius-felix-commodian-origen1-2.xml, lines 48711-48728: "allegorical explanations of the law of Moses ... the works of Philo"; "even Grecian philosophers would have been captivated by their explanations"; HE II.18, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 12242-12260: "Allegories of the Sacred Laws".
- `description`, OLD: "It used a Logos as cosmic mediator." NEW: removed (held).
- `description`, OLD: "The words for a Word who mediates between God and the world were already given. The community put them to a use they had never had. It named the Word who had become flesh." NEW: "The community put it to a use it had never had. Clement took up Philo's reading of Hagar and Sarah. In the same passage he found in Isaac a type of Christ." Class: UNSUPPORTED (Philo's Logos), with the supported core kept. Passage: Stromata I.5, cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 27975-27986: "And Philo interprets Hagar to mean 'sojourning.' ... Sarah he interprets to mean 'my princedom.'"; "And Isaac is shown to mean 'self-taught;' wherefore also he is discovered to be a type of Christ."
- `sources`: Stromata locus given I.5 lines; source entries added for alx.source.origen-contra-celsum (IV.51) and alx.source.eusebius-historia-ecclesiastica (II.4, II.18).

## 2. Checked and left as it is

- "Philo of Alexandria ... had already made a synthesis in this same city. It joined Jewish Scripture and Greek philosophy." Supported: HE II.4, cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 10531-10541: "He was a Hebrew by birth, but was inferior to none of those who held high dignities in Alexandria. How exceedingly he labored in the Scriptures ... surpassed all his contemporaries in the study of Platonic and Pythagorean philosophy". Eusebius is a later teller; the description speaks of the community in the third person and does not voice him as our own word.
- "This was the standing setting of ideas the Christian community was born into. It was an inherited grammar. It was not an invention." Fair: Clement (Strom. I.5) and Origen (Contra Celsum IV.51, VI.21 on Jacob's ladder, anf04 lines 54900-54910: "On this subject Philo has composed a treatise") both use and praise Philo.
- `manifestations`: "Clement's demonstrated dependence on and reshaping of Philo" stands on Strom. I.5; "the allegorical habit as received practice, transformed" stands on the same.

## 3. Held claims

Philo's Logos as cosmic mediator, and "words for a Word who mediates between God and the world were already given": searched all fourteen vendored files named by records/alx/source/*.md (anf02, anf04, anf06, anf08, anf09, npnf201, npnf202, npnf203, npnf204, npnf214, origen_philocalia_lewis1911, origen_commentarii-in-epistolam-ad-romanos (Latin), palladius_lausiac-history_clarke1918, palladius_paradise-v1-syriac_budge1907) for Philo with Logos, Word and mediator. Philo's Logos appears only in Robertson's introduction to npnf204 (editor, lines 2451, 2585, 3024). No ancient text with a source record says it. Would need Philo's own works (an unvendored acquisition) or a Clement or Origen passage naming Philo's Word.

## 4. Confidence

None.

## 5. Removed body (verbatim)

```
Philo himself is NOT a source within this world (pre-horizon, Jewish;
diagnostic only - his text remains an open P3 acquisition, Yonge
1854-55). This force's grounding is the demonstrated inheritance IN the
Christian sources plus named secondary scholarship (consult-only).
Cell 1A; Layer-2 phrasing compressed from the prior build's cleared
Doc_08 1A-1, re-derived not copied.
```

## 6. Not settled

- Dates: "(c. 20 BCE-50 CE)" rests on the standard chronology; left as it is.
- `manifestations[0]` names a modern scholar (van den Hoek 1988) as the finding; the field is not voiced and the claim itself stands on Strom. I.5, so I left it for the project lead.

## Round 1 review fixes

- F7 (non-blocking, over-removal). Field `description`. Old: "It joined Jewish Scripture and Greek philosophy. It read the law of Moses as allegory." New: "It joined Jewish Scripture and Greek philosophy. Eusebius tells that Philo gave himself above all to the teaching of Plato and Pythagoras. It read the law of Moses as allegory." Applied in other words. The reviewer's "above all the teaching of Plato" ranks Plato above Pythagoras, which the passage does not; Eusebius names both together. Passage: cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml, lines 10537-10540 (HE II.4): "he is reported to have surpassed all his contemporaries in the study of Platonic and Pythagorean philosophy, to which he particularly devoted his attention." Voiced as Eusebius's telling. Eusebius locus extended with "to which he particularly devoted his attention". Jerome, De viris XI (npnf203, lines 39679-39682, "Either Plato philonized, or Philo platonized") also bears on it; not added, as the Eusebius line carries the sentence.
- F8 (blocking, gate). Field `manifestations[0]`. Old: "Clement's demonstrated dependence on and reshaping of Philo (the specialist finding: van den Hoek 1988, consult-only)". New: "Clement's use of Philo's readings, and his reshaping of them (Stromata I.5)". Applied as worded. Passage: cic/texts/anf02_hermas-tatian-athenagoras-theophilus-clement-alexandria.xml, lines 27975-27986 (Strom. I.5): "And Philo interprets Hagar to mean 'sojourning.' ... Sarah he interprets to mean 'my princedom.' ... And Isaac is shown to mean 'self-taught;' wherefore also he is discovered to be a type of Christ." The modern scholar's name and year are out of the reader field.
- Dates ("c. 20 BCE-50 CE"): left for the project lead.
- Body: already empty.

## Round 2 and round 3 recheck fixes

Applied by the build thread, 2026-12-20.

- Round 2 part 3, non-blocking: "gave himself above all to the teaching of Plato and Pythagoras" could rank philosophy over Scripture. New words: "Eusebius tells that among the Greek teachings, Philo gave himself most to those of Plato and Pythagoras." (HE II.4, npnf201 lines 10535-10541).
