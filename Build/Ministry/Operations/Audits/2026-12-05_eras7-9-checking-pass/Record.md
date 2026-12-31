# Eras 7 to 9 sweep: the checking pass (2026-12-05)

Mark's decision (2026-12-05, "all recommended"): use the texts the Library now holds on Open-Gaps 495 (c), (e) and (f). Method: each quotation was matched, ignoring case, punctuation, hyphenated line breaks and OCR long-s, against the vendored file; line numbers in the passes are the archive.org line, and a vendored file's line is that plus 11. No model was called. The matching scripts were run from a scratch directory and are not kept.

## (c) Laval's arrival in Quebec: 16 June 1659

Two held editors differed (12 June and 16 June). The Jesuits' own record is now held (`cic/texts/jesuit-relations_thwaites-v45-fra-eng_1896-1901.txt`) and it settles it.

- The Relation of 1659, French text, line 1197: the bishop "arriua icy heureusement le 16. iour de Iuin 1659"; English translation, lines 1243-1245: "who happily arrived here on the 16th day of June, 1659".
- The Jesuits' Journal, under JUNE in the 1659-60 section, lines 3988-3996: on the 16th "the first Ship from france arrived at quebec, bringing us a Bishop", at six in the evening; on the 17th "We received Monseigneur The bishop in procession on the bank of the river, and in the church of quebec".
- Têtu and Gagnon (1887), `quebec-bishops_mandements-lettres-pastorales-et-circulaires-v1-fra_tetu-gagnon1887.txt`, line 227: "le 16 juin, il faisait son entrée dans la ville de Québec".
- The 12 June is Richaudeau's editorial note in the 1876 edition of Marie de l'Incarnation's letters (`marie-de-l-incarnation-quebec_lettres-t2-fra_richaudeau1876.txt`, line 8772). It is not Marie's own word, and no held contemporary text supports it.

Result: his ship reached Quebec on the evening of 16 June 1659 and he was formally received on the 17th. The tree, if it dates the event, should say 16 June, or "June 1659" under Mark's rule on general dates (Decision-Log, 2026-12-04). The tree's own text was not changed here.

## (e) Line references in `passes/Pilgrims_in_Holland.md`

Held now: Bradford vols. 1 and 2 (Ford 1912), Robinson's Works vols. 1 and 3 (Ashton 1851), Winslow's Hypocrisie Unmasked (Chapin 1916), Dexter (1905), Smyth's Works vol. 2. Every quotation in the file with a cited line range was matched.

- 190 quotations matched at or within a few lines of the cited range.
- 22 were flagged by the matcher and each was read by hand. 19 are fine: the pass joins two quotations with a bracket or ellipsis, the scan has OCR damage ("hun- dred", "tiro si.xtli article", "intermaiTying", long s), or the item is the pass's own label. Three are real slips in the pass:
  1. Line 27: "their howses and habitations, and the means of their livelehood" is at B1 2868-2871, not inside the cited 2828-2840 (which holds "hunted and persecuted on every side").
  2. Line 58: the pass gives Winslow as "the difference in number was not great" (W 5021-5025). The held Winslow reads "the difference of number was not great" (W 5024-5025). The "in number" wording is how the editor Ford quotes Winslow, in a footnote at B1 7343. The words belong to Ford's quotation; the 1646 print says "of".
  3. Line 107: "of which less than half went to New England" is at B1 7377; the cited 7345-7348 is where the same editor's footnote begins.
No reading in the pass changes. The three slips are corrected in the record here, not in the pass file (it is a closed audit record).

## (f) Quotations the passes took from an online scan

The Merged Record and the five regional `candidates.md` files were scanned for a quotation on the same line as an archive.org item id: 77 quotation-and-item pairs.

- 58 pairs name an item that is held (the same scan or another edition of the same work). Of these, 4 are not quotations (matcher noise) and the quotations in 7 are not settled (next bullet); every other quotation was found, with OCR allowances, and for Alline (3018, cited 3007-3012) the lines agree. Held items checked: Bradford (the covenant at Scrooby, vol. 1 line 2764), Whitaker's Good Newes from Virginia (1613), Alline's Life and Journal (the April 1776 passage), Fahie's Galileo, Paleario's Benefit of Christ's Death, Chambers's Life of Mary Ward vol. 2 (the Bull of Suppression, line 15891; the pass cited vol. 1 for it, but the line is in vol. 2, item `lifeofmaryward1502chamuoft`), Schleiermacher (Oman 1893), the Welsh Revival eyewitnesses (3rd ed.), Hening vol. 2, Bauhofer, Krasinski vol. 2, Hodge pt. 1, Brown's Annals of the Disruption (1884 edition, not the 1877-78 the pass used).
- Not settled, because the held file is a different work or edition or the OCR is unusable: Gookin's Historical Collections (the Library holds his Doings and Sufferings, a different work), the New Jerusalem Magazine items (the held 1828 volume does not carry the quotations), and two Hening phrases ("An act declaring that baptisme of slaves doth not exempt them from bondage" and "freed from this doubt", where the OCR is garbled; the third phrase, "doth not alter the condition of the person as to his bondage or freedome", is there at line 18218 with OCR noise).
- 19 pairs rest on scans the Library does not hold: Journal of the General Convention (1910-11), Overton's Nonjurors, Theal's Records of South-Eastern Africa vol. 2, the Salem witchcraft volume (b24879642), Bolton's Spanish Borderlands, Brosset, Francis de Sales's Introduction (the `lifedevotionpar00salegoog` English), McCrum's History of the Progress, and Lea's Inquisition vol. 4. These stay unverified and are named in Open-Gaps.
- Limit of the scan: a quotation whose scan id sits on a different line from the quotation was not reached by the matcher.
