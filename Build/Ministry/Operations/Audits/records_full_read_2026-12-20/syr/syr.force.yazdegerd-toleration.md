Sentences read: 8 | supported+fair: 1 | stretch: 4 | unsupported: 0 | contradicted: 2 | false limit: 1 | rests on unvendored/editor: 0 | changed: 7 | held: 1

# syr.force.yazdegerd-toleration

## Changes
1. description. OLD: "In 399 Yazdegerd I came to the throne, and the Persian crown's posture turned." NEW: "In 399 Yazdegerd I came to the throne. Later tellers say that at first he too troubled the Christians. Then peace was made between him and the Roman emperor, and Marutha came to his court as envoy. Through Marutha peace was given back to the Christians, and the king let him build churches wherever he wished." Class: CONTRADICTED (the turn did not come at the accession). Passages: Bar Hebraeus, Chronicon Ecclesiasticum vol. III, entry 15 (cic/texts/barhebraeus_chronicon-ecclesiasticum-vol3-lat_abbeloos-lamy1877.txt, lines 2702-2707 and 2810-2812): "inter Arcadium imperatorem Graecorum et Persarum regem Izdegerdem, qui et ipse persequebatur Christianos, pax inita fuit. Missus est ad tunc legatus Maruthas ... atque per ejus adventum pax reddita est Christianis." Socrates, HE VII.8 (cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml, lines 19135-19138 and 19174-19176): the Roman emperor sends Maruthas "on a mission to the king of the Persians"; the king "permitted Maruthas to erect churches wherever he wished".
2. description. OLD: "There had been decades of persecution and fragile quiet." NEW: "In 410 the king's men told our bishops that before there was great persecution, and they walked in secret. Now the King of Kings had given them great peace." Class: STRETCH ("fragile quiet" has no passage). Passage: Synodicon orientale, Synod of Isaac (cic/texts/synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt, lines 16755-16758): "Auparavant il y avait une grande persécution contre vous, et vous marchiez en secret; maintenant le Roi des rois vous a procuré une grande paix".
3. description. OLD: "Now the church received its first formal toleration." Removed. Class: STRETCH ("first", "formal"). See Held claims.
4. description. OLD: "That was the hinge. Without it the synod of 410 could not have met." NEW: "The synod of 410 met at the king's order." Class: STRETCH (counterfactual causal link). Passage: Synodicon, lines 16413-16419: the King of Kings "ordonna à notre honorable Père, Mar Isaac ... et à son frère, l'évèque Mar Marouta, de les réunir tous ensemble dans la grande église".
5. description. OLD: "No text of ours tells what the end of the killing meant from inside." NEW: "Our bishops said that day was like seeing the dead come to life again." Class: FALSE LIMIT. The bishops' own preface to the Synod of Isaac says what the peace meant to them. Passage: Synodicon, lines 16421-16422 and 16499-16504: "Et le mardi premier du mois de Šebat fut pour nous (le jour de) la résurrection et nous vîmes la reviviscence des morts; ce fut pour nous le salut; la paix s'accrut sur nous ... Notre bouche s'est ouverte dans la glorification, notre cœur a tressailli de joie".
6. manifestations[0]. OLD: "the succession from persecution through Qayyoma's quieter years to Isaac's patriarchate" NEW: "'a line of heads from persecution to peace: Qayyoma, who took up the office when no other bishop would, then Isaac'" Class: CONTRADICTED ("quieter years": Bar Hebraeus says Qayyoma took office because the new king was hostile and no bishop would; peace came five years after his ordination). Passage: Bar Hebraeus, entry 15 (lines 2692-2704): "episcoporum nemo sese dedere voluit ut fieret christianorum antistes, quia ... Beheram ejus filius, christianorum inimicus, in illius locum successerat. Tum ... se devovit Cajumas"; lines 2836-2841: the bishops "aliumque nomine Isaacum ordinarunt".
Loci added for Socrates VII.8 (exact lines), Bar Hebraeus entries 15-16 and the Synodicon.

## Checked and left as it is
- manifestations "royal favor toward the church, remembered through Marutha's embassies". Socrates VII.8 (npnf202, lines 19136-19137 and 19177-19179): the first mission, then "he was again sent as ambassador to the Persian court". Supported.

## Held claims
- "Now the church received its first formal toleration." No vendored passage calls the peace the first of its kind or formal. Searched the Synodicon (synod of Isaac preface), Bar Hebraeus vol. III, Socrates VII.8, Sozomen and Theodoret on Persia. The nearest supported content (the king's peace, the king making Isaac head of the Christians of the East, Synodicon lines 16759-16760) is carried in the new sentences.

## Confidence
None. (citation_specificity C / named-not-rechecked left as it is; not raised.)

## Removed body (verbatim)
```
Re-derived from Doc_08 3A-1: Widely Accepted for the policy shift;
Contested/Inferential-Thin for the exact chronicle-derived succession
dates around it. canon_cells deliberately empty: an ending-edge
political hinge with no participant-facing canon question of its own
- the 410 closure is carried to participants through the synod force
and world_core.
```

## Not settled
- Dates: description "In 399" (accession) rests on the editor's note in the Synodicon (Chabot, line 16430, "à l'avènement de Yezdegerd (399)"); "410" rests on Chabot's dating of the synod. Left under the dates rule.
- The `name` field, which I may not change, still says "Yazdegerd I's Accession and Formal Toleration (399)". "Formal toleration" is not a phrase any vendored text supports. For the project lead.

## Round 1 review fixes
Review: Build/Ministry/Operations/Audits/syr_full_read_review_round1_part3_2026-12-20.md

- Finding 8 (non-blocking), applied. The two Socrates VII.8 entries are merged into one: OLD first entry "VII.8 (the favor Marutha won at the Persian court)" folded into the exact entry, which now reads "VII.8 (the favor Marutha won at the Persian court; the Roman emperor sends Maruthas ... lines 19131-19140, 19160 and 19174-19179)". Nothing spoken changed.
- `name` "Formal Toleration (399)": left for the project lead. "399" and "410": dates rule, left.
- Gates: records syr PASS, regate PASS, m1_world names no line for this record. Front matter parses.
