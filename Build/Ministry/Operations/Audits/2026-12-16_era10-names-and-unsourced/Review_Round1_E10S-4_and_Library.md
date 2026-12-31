# Review round 1: E10S-4 draft, the era 10 page change, and the Library fixes (2026-12-16)

Independent Opus review. The reviewer wrote none of the work under review. No model API was called. Files read: the draft table and rows, `Merged_Record.md` section 3 F and section 5, `Outcomes.json`, the passes (NA, LA, EM, WE candidates), `E10S-1_Intake_Record.md`, `cic/texts/REGISTRY.yaml`, `CFT-Wants.md`, the precedent `2026-12-05_e79-4-named-no-source/Record.md`, the branch diff against `main`, and both archive.org texts of Bazin (fetched; the 1947 host text is 1,137,592 bytes, as the header says).

## Part A: E10S-4, the 66 group F rows

What holds:

- All 66 ids are present (E-37, E-38, E-40 to E-46, E-79, E-86, E-103 to E-157), none extra. The JSON matches the table row for row. Ids are unique, are slugs, and none clashes with the 48 in `cic-website/data/named-no-source.json`. Fields are the allowed five.
- No kept date touches a disputed date (D1 to D12). E-129's wanted line names Burger without a year, which respects D9.
- The three flagged additions are grounded. ICAB is the LA pass's own "the Brazilian Catholic Apostolic Church" (`passes/LA/candidates.md` lines 38, 64). "The Council" is the Second Vatican Council: NA's own gloss is "the Council in America (John Courtney Murray, the 1960s)" (`passes/NA/candidates.md` line 66). "Quakers" follows the record's "the era 9 Quaker row" (Merged_Record F, E-123). The E-139 gloss "Indigenous theology" is a fair plain rendering, and it adds no fact.
- sourceHeld: no file vendored by E10S-1 is recorded against any group F pass id except AF-04 (E-137) and NA-06 (E-157). The spot-checks found nothing missed that would count under the precedent's rule. AP-03's Steward files (1926, 1928) are on the Brotherhood's founding, not 2003. LA-12's Beckwith (1929) is an outside study of Jamaican folk religion. EM-27's Andreasian is recorded against E-67. None of them is recorded against these items.
- **E-157, borderline, ruled: not held, as drafted.** The record split the schools story (E-24) from the row (E-157). It names Bryce and Meriam as outside witnesses that source E-24. It says the row "waits for a Native own text" (Merged_Record F, E-157 brief entry). The files do not bear on this item as the record defines it.

Findings:

1. **BLOCKING, E-86, wrong sense.** The draft name "The Dutch churches' protest against the arrest of the Catholic Jews" turns the record's two events into one, and that one is wrong. The record reads "The Dutch churches' protest of July 1942 and the arrest of the Catholic Jews" (Merged_Record F, E-86). The draft makes the arrest the thing protested. The record does not say that. Historically the arrests came after the protest, not before it. Fix: "The Dutch churches' protest and the arrest of the Catholic Jews" (or keep "of 1942"; see Part B).
2. **BLOCKING, E-107, the wanted line claims something the record does not.** "the Vatican texts that declared their saints and blessed, and an account of the Mozambique peace talks of Sant'Egidio". The beatification and canonization texts and the Rome talks are AF-14's wants for E-131's African figures, merged into E-107's cell. The record itself places "the Mozambique peace of 1992 is in E-131" (Merged_Record F, E-107, "Where it would sit"). "Their saints" claims that these movements have declared saints and blessed. Nothing in the record says so. Fix: "texts of the movements themselves, or a study of them". Leave the beatification texts and the Rome talks with E-131, which already carries both.
3. **BLOCKING, E-116, the region is dropped, so the name over-claims.** NA-10's span is "the United States and Canada" (`passes/NA/candidates.md` line 208). As drafted, "The Protestant church families after 1906: Baptists, Methodists, Lutherans, Presbyterians and Episcopalians" tells the public that the tree has no source for these families anywhere after 1906. Fix: add "in the United States and Canada" (or "in North America"). MINOR, the same pattern: E-123 (NA H-5, the American Friends) and E-115 (WE H-5, Western Europe) also drop their region.
4. **BLOCKING, E-137, the borderline is ruled "not held", but only with a narrower name.** The ruling is "(a) Foucauld as a Who once Bazin is held; Tibhirine named with no source; no row" (Outcomes.json, E-137). Bazin is now held under AF-04, this item's own pass, and E10S-2 has scored Foucauld as a Who. Under the precedent's rule, a file recorded against the item's pass that bears on it makes the item held. Bazin bears on "the church of the Maghreb", so the name as drafted would count as held. What the ruling leaves with no source is Tibhirine. Fix: keep sourceHeld false, name the row "The monks of Tibhirine", and make the wanted line "any source on the monks of Tibhirine". Foucauld's Écrits spirituels serve the Foucauld Who, not this row.
5. **BLOCKING, E-154, "and Baghdad" names nothing and joins two items the record keeps apart.** The record: "the Chaldean line, which is this item, has no source". Baghdad 2010 "is a Syriac Catholic story, not a Chaldean one", and it is V, opened (Merged_Record F, E-154). With its date dropped, "Baghdad" means nothing to a reader. Fix: "The Chaldean Church after 1906". The ruling (b) "name it" is met by the Chaldean line, and the record says the Chaldean line is the item.
6. MINOR, plain-English bar. Bare surnames and unexplained terms read as notes, not public text: "Carter 2006" (E-142, wanted); "Stoll's study" (E-79); "Deeper Life" (E-128); "Mita" (E-141); "Sourozh" and "Oriental churches" (E-110); "Forty Acres" (E-117); "'reverse mission'" (E-108); "Lewis", "Stein", "Kato" (E-156). E-142's name, "The seven Melanesian Brothers, 2003", does not say what the item is. E-131's "untold" is the project's word for "not yet told in the tree". The public may read it as "unknown". Prefer the record's own words where they are plainer, for example "the Brazilian Catholic Apostolic Church" for the Portuguese form in E-141.
7. MINOR, E-40. The name says "after 1906" and the wanted line says "from after 1907". Both are true, but side by side they look like a slip. Use one year, or give the wanted line as "church texts or studies from the twentieth century".
8. MINOR, E-156. The bundle includes NA-15 and EM-18, whose people mostly do have held files (`passes/NA/candidates.md` lines 280-296; `passes/EM/candidates.md` lines 301-312). It also includes Kopuria (AP-29), whose Steward 1928 is now vendored. The drafted name correctly lists only people with nothing held. The note column should say that it left them out on purpose.

**Verdict, Part A: revise** (findings 1 to 5).

## Part B: the "era 10" code and page change

- The code is right. `namedEarlierCount` and `namedEra10Count` split on `loggedIn`. The era 10 heading uses the census's era 10 dates. "this era" or "these eras" is now chosen by key. The validator accepts "era 10" and rejects "era 11". The node test passes (0 failures).
- Paragraph 3 is true and plain once the 66 go in: 48 earlier, 66 more, texts held for 47 "of them" (of the 114). The 2026-12-05 wording said "Since then the project's library has gathered texts for N of them". The new wording, "now holds texts for", says less, not more. It drops a "since then" that would be false for era 10. It adds nothing the approved wording did not say. No finding.

Finding:

9. **BLOCKING, the unchanged paragraph 2 becomes untrue on the page.** "A name on this list has no date, no place and no claim." (`Build/tools/tree_site_pages.json` line 251). Until now the only open item shown had no date. With the 66, the visible list carries dates in names: "after 1906" (seven rows), "twentieth century", "2002", "2003". Most names also carry places. The page would contradict itself one paragraph above the list. Mark approved this paragraph on 2026-12-05, so the fix is his call. Either (a) take every date out of the era 10 names, which costs E-38, E-40, E-123, E-157 and E-142 their way of being told apart, or (b) change the sentence. A minimal change would be "A name on this list makes no claim beyond the name itself." Recommended: (b), put to Mark as a change order.

**Verdict, Part B: revise** (finding 9 only; the code itself is approved to proceed).

## Part C: Library fixes

### C1, Bazin

What holds:

- The cut is exact. The kept body (file line 13 on) against the 1947 host djvu.txt differs only by host lines 20411-20857 (447 lines) and 20918-20932 (15 lines), 462 in all, with no other line changed.
- The kept text matches the true 1921 printing (`charlesdefoucaul1921bazi`). A 4-word-shingle comparison finds no body section absent from 1921. Only the front matter (scanner notice, list of other works, title page) and the end matter (TOC, colophon, library card) differ. The 1921 TOC has the same twelve chapters on the same pages. The 1921 Appendix ends with the footnote naming Le Roy as "président provisoire" and the rue Lhomond address. The 1947 printing replaced it with the 1931 paragraph and the rue Grillon address, so removing both is right.
- Nothing after 1930 is kept as authored text. The only post-1930 strings kept are the TOC line "De 1920 A 1931 473" and the colophon "Nouveau tirage 1947", which are printing facts. The header names both.
- The rights reasoning is sound. The 1921 text is pd-us-by-date, and a reprint adds no copyright to unchanged text. The 1931 matter is first printed in France by an author who died in 1932, and it is conservatively taken as URAA-restored, in line with INTAKE §2's rule for foreign 1931+ matter.
- The header's line numbers are right: 166 for the notice ("Copyright 1921 by Pion Nourrit et Cl»"); 194-195 for the birth; 19914-19915 for "l'attentat du i^r dé- / cembre 1916"; "up to line 20422, host plus 12" (file 20422 is host 20410).
- The "Édition illustrée" note is wrong. Line 112 is a subheading inside the list of Bazin's other works ("Édition illustrée / Les Oberlé. Un volume in-8° Jésus, aquarelles et dessins de Charles Spindler", lines 112-115). It does not describe this book. The new header rightly does not repeat it.

Findings:

10. **BLOCKING, the cut leaves citations pointing at the wrong text.** `Who_Scan_Era10_Supplement.md` line 105 (Foucauld's row) cites BAZF 20560-20566 (the 1929 exhumation) and BAZF 20661-20662 (the coffin inscription, "second line only"). Its cell also says the file "holds an added section to 1931". After the cut, 20560-20566 is the Sources list ("Vie d'Armand de Foucauld...") and 20661-20662 is "Général Hanoteau...". Lines 64 and 279 of the same file, and `Opus_Check_Notes.md` lines 418-422 and 536, cite 20698, 20736 and 20933, which are gone. Those notes record the flag and can stand as history. The row at line 105 is live evidence, though, and is now wrong. The supplement belongs to E10S-2, so this thread flags it rather than editing it. Fix: log it in Open-Gaps against 539 (b), with the owner E10S-2. The row should drop the two removed-matter citations and the "added section" sentence; its main-text citations (194-195, 19914-19915, 4031, 7038-7040, 13293-13297, 19397) are unaffected. No census, record or package cites the file (grep for the filename and BAZF).
11. MINOR. The header and the REGISTRY note call the second removed block "the last paragraph of the Appendix". It is two paragraphs: the 1931 note on the Association, and the rue Grillon address. The line range given (host 20918-20932) is right.
12. MINOR. The header gives the offset only up to line 20422. Stating the other two would save the next reader the arithmetic: host minus 435 for file lines 20423-20482, and host minus 450 after that.
13. MINOR. The record of the fix should say that the flag's "Édition illustrée" reading was wrong, so that Open-Gaps 539 (b) does not stand uncorrected. Open-Gaps is append-only, so this means a new entry or a resolution line, not an edit.

Note, not a finding: if the removed chapter was first printed in 1931, it becomes public domain in the US on 1 January 2027 (95 years). It could then be put back from the host text the header names. CFT-Wants already keeps a "Waits for 1 January 2027" list.

### C2, IRM v18

14. MINOR, the flag was a misreading, and the fix should say so. The header's own rule is "Line numbers cited in this header are lines of the host OCR; add 12". OCR 35978 + 12 = file 35990, where "LIVING FORCES BEHIND MASS" stands. OCR 36467 + 12 = file 36479, "V. S. AZARIAR". The old header was right, and the batch 2b recheck had confirmed it (`2026-11-16_library-era10-b2b-periodicals/R2_recheck.md` line 79). The new wording gives both OCR and file lines and is correct. It is clearer than "signed V. S. Azariah at 36467 (35978)", so it can stand. But the change should be recorded as a clarification of a correct header, not as the correction of an error.

**Verdict, Part C: revise** (finding 10 must be logged with its owner before this lands; the file edits themselves are correct and approved to proceed).

## Summary

- Part A: revise. Blocking: E-86 (wrong sense), E-107 (wanted line claims saints for the movements), E-116 (region dropped), E-137 (not held, but rename to Tibhirine), E-154 (drop "and Baghdad"). E-157: not held, as drafted.
- Part B: revise. Paragraph 2, "no date, no place and no claim", is contradicted by the era 10 names. Mark decides whether to change the sentence or take the dates out. The code and paragraph 3 are approved to proceed.
- Part C: revise. The Bazin cut is exact and the rights are sound, but it leaves BAZF 20560-20566 and 20661-20662 in the Who-scan supplement's Foucauld row pointing at the Sources list. That needs logging for E10S-2. The IRM fix is correct, but the original header was not wrong.
