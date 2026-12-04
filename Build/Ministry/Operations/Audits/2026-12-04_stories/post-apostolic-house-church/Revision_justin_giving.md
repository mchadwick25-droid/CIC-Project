# Revision: Justin's giving told in his Sunday account (part one)

Ruling (Mark): "If the source holds (never let my question override the truth), taking two diologes from similar or same source to get a full picture is ok".

## Source check

`cic/texts/justin-martyr_first-apology-grc_rauschen1911.txt`, First Apology 67, lines 1754-1784 (S23). The giving comes inside the one Sunday account, straight after the deacons carry the share to the absent (lines 1770-1771) and before Justin's reason for Sunday (lines 1777-1781). The source holds.

## Old

Part one, paragraph 1, ended: "... while deacons, the church's helpers, carried a share to the absent."

Part one, paragraph 5, first sentence (removed): "Justin wrote that the well-off gave as each chose, and from it the leader cared for orphans and widows, the sick, prisoners and strangers."

## New

Added to paragraph 1, after the deacons sentence: "The well-off and willing, Justin wrote, gave as each chose, and what was gathered was left with the leader, who cared for orphans and widows, the sick, prisoners and strangers."

Paragraph 5 now opens "Ignatius told Polycarp, ...". Every other sentence of part one is unchanged word for word.

## Each clause and its source line

| Clause | Greek, First Apology 67 (Rauschen 1911) | Line |
|---|---|---|
| told within the Sunday account, after the share sent to the absent | καὶ τοῖς οὐ παροῦσι διὰ τῶν διακόνων πέμπεται. Οἱ εὐποροῦντες δὲ ... | 1771 |
| The well-off and willing | Οἱ εὐποροῦντες δὲ καὶ βουλόμενοι | 1771 |
| Justin wrote | the chapter is Justin's own words to the emperor (S23, S23a) | 1754 |
| gave as each chose | κατὰ προαίρεσιν ἕκαστος τὴν ἑαυτοῦ ὃ βούλεται δίδωσι | 1772 |
| what was gathered was left with the leader | καὶ τὸ συλλεγόμενον παρὰ τῷ προεστῶτι ἀποτίθεται | 1773 |
| who cared for orphans and widows | καὶ αὐτὸς ἐπικουρεῖ ὀρφανοῖς τε καὶ χήραις | 1774 |
| the sick | καὶ τοῖς διὰ νόσον ἢ δι᾿ ἄλλην αἰτίαν λειπομένοις | 1774-1775 |
| prisoners | καὶ τοῖς ἐν δεσμοῖς οὖσι | 1775 |
| strangers | καὶ τοῖς παρεπιδήμοις οὖσι ξένοις | 1775-1776 |

"Leader" for ὁ προεστώς and the list of those cared for follow the outline's beat 1.4. No clause goes past the source or the outline.

## Counts and checks

- Part one: 567 words before, 573 after by `wc -w` (+6). `profile_readability`: 574 words, grade 8.2 (names out 7.9), reading ease 73.8, pass (was 568, 8.1, 73.8).
- Brief (the three parts joined by one blank line): 1,654 words by `wc -w`. `profile_readability`: 1,655 words, grade 9.4 (names out 8.9), reading ease 68.7, pass.
- New sentence: 30 words. Longest sentence in part one is still the unchanged 35-word deacons sentence.
- `check_brief_craft.py`: part one flags only the unchanged "To form newcomers" sentence (already flagged in v2); the brief adds only the unchanged part three Irenaeus sentence. Nothing new.
- Do not say list: unchanged; the new sentence uses none of its phrases.

## Files

- Backup: `post-apostolic-house-church.part1.v2.txt`
- Changed: `post-apostolic-house-church.part1.txt`, `post-apostolic-house-church.brief.txt`
