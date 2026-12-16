# Review round 3: E10S-4, E10S-3 and the Library open item (2026-12-16)

Independent Opus review, round 3. This is the last round under the three-round cap, and it is a targeted recheck. It covers only the points that round 2 left open (`Review_Round2_E10S-4_and_Library.md`, `Review_Round2_E10S-3.md`). No model API was called. The kind label (E10S-3 round 1 finding 1) is with Mark and is not raised again here.

Files read: `E10S-4_Draft_Table.md`, `E10S-4_rows.json`; `Build/Ministry/Operations/Audits/2026-12-10_era10-sweep/Merged_Record.md` (lines 76, 93, 2404, 2413, 2505, 2518); `E10S-3_Draft_Table.md`, `E10S-3_rows.json`; `cic-website/data/world-census.json` (IX.6 and `the-church-struggle-against-apartheid`); `cic-website/data/search-names.json`; `Build/Ministry/Features/Church-Family-Tree/Open-Gaps.md` 539 and 549; `Who_Scan_Era10_Supplement.md` lines 64, 105, 112, 279; the headers and cited lines of `cic/texts/bazin_charles-de-foucauld-fra_1921.txt` and `cic/texts/international-review-of-missions_v18_1929.txt`; Source-Library `Decision-Log.md` lines 1162-1165.

## Part A: E10S-4

**A1, E-108. Resolved.** The name is now "Black-majority churches in Britain before the African diaspora churches". The record's item is "Black-majority churches in Britain before the 'reverse mission'" (Merged_Record line 2404). The new name keeps the record's limit and puts "the reverse mission" in plain words. Those words point to the census row "African Diaspora & Reverse-Mission Churches in Europe". It adds no date, place or fact that the record lacks. The wanted line, "one congregation's own record, and a study", is the record's want ("one congregation's own record; a study"). The note gives the ruling and the later census entry.

**A2, E-117. Resolved.** The name is now "Latino Christians in the United States". This is the first half of the record's name (line 2413), with "Chávez at Forty Acres" removed. sourceHeld stays false. The wanted line, "any Latino church's own text", is the record's own want. The note says that the Forty Acres story has a held, checked source and goes to E10S-5. That source is Day, *Catholic Worker*, June 1969, and the file `cic/texts/catholic-worker_v37-no2-june-1969.txt` exists. This matches the record's own "Library holds: Day 1969" (line 2518). The page sentence "we hold no source that we have opened and read" is now true of the name.

**Mechanics.** The JSON has 66 rows and 66 unique ids. Every row has only the five allowed fields (`id`, `name`, `loggedIn`, `sourceHeld`, `wanted`). For both rows, the JSON name and wanted line match the table exactly, and both rows have `sourceHeld: false`. The E-108 id is cut at eight words, as the table's rule says.

**Minor, not blocking.** In the table's Counts notes, line 84 still says "E-108 loses 'before the reverse mission' (needs a gloss the record does not give)". That is no longer true. It is a working note, not public text. Delete it or update it when the file is next touched.

**Verdict, Part A: approved to proceed.**

## Part B: E10S-3

**Round 2 finding A, row 26. Resolved.** The row is "German Church Struggle" → IX.6 `the-confessing-church` again. The basis is `longDescription`, and a script found its text word for word in the census: "Its own record refuses to flatter it: the church struggle was largely about the church's own freedom, …". The JSON row carries the same name, entry, field and text. The same `longDescription` places the struggle in Germany ("moved to reorganize the German Protestant churches in 1933"). The note says so honestly: "German" is not in the basis sentence itself. The name is not ambiguous with `the-church-struggle-against-apartheid`. That entry's names are "The Church Struggle against Apartheid", "Church Struggle" and "The church struggle in South Africa". No census name, short name or informal name contains "German Church Struggle". `search-names.json` has no "struggle" name, and E10S-3 has no other row that uses the phrase. A search for "church struggle" will show both entries, and "German" tells them apart.

**Round 2 finding B, the "True other name?" rule. Resolved.** The table head (line 5) now gives one rule: "yes" only where the name names the whole entry. It then lists every exception class. I tallied the column over all 94 rows:

| Value | Rows |
|---|---|
| yes | 2 (Religious Right, Underground church (Ukraine)) |
| no (part of a combined entry) | 6 |
| no (member body) | 6 |
| no (the entry's spine, not the whole entry) | 2 (Kyodan, United Church of Christ in Japan) |
| no | 78 |

Every "no" row I checked names a part, a person, an event or a body told inside its entry, not the whole entry. So the rule is applied consistently. Some plain "no" rows are also bodies inside their entries, with no "(member body)" tag. Examples are Three-Self, Faith and Order and the Catholicosate of Cilicia. That is a difference in labelling only. The yes/no value is still right, and the head's count of "six member bodies" describes the tagged rows.

**Round 2 finding 12, the citation. Resolved.** The "Not search names" table (line 163) now cites names only: Patriarchate of Constantinople, Catholicosate of Cilicia, Redeemed Christian Church of God. It cites no row numbers.

**Minor, not blocking: a truncated cell.** In row 26, the "Round 1 change" cell reads "alled it not wrong". It has lost its opening words, probably "… round 1 c". Fix it to a whole phrase, for example "restored (round 2 finding A); round 1 called it not wrong". It is a working column, not a search name, and the row's name, basis and note are whole and correct. Still, check the fix by two methods, as CLAUDE.md asks for truncation.

**Verdict, Part B: approved to proceed**, subject to Mark's answer on the kind label. Fix the truncated cell when the file is next touched. It needs no review round.

## Part C: Open-Gaps 549

I checked every claim in entry 549 against the files:

- **"Nouveau tirage 1947" on the colophon.** True: Bazin file line 20764, and header line 4.
- **462 lines removed.** True: the chapter "De 1920 à 1931" and the Appendix's last two paragraphs. Host lines 20411-20857 are 447 lines and host lines 20918-20932 are 15, which makes 462. The header says the same (line 8). The file has 20,800 lines.
- **The Decision-Log citation.** Its title is "The Bazin French life is the printing of 1947". The Source-Library Decision-Log cites back to "CFT Open-Gaps, 'The Bazin French file is corrected', 2026-12-16" (line 1165), which is 549's own title. The citation now resolves, so round 2 finding 10 is closed.
- **539 (b), "Édition illustrée".** 549 says that the supplement's line 112 is a heading in the list of Bazin's other works. That is covered.
- **539 (c), IRM.** 549 says the header was right: OCR 35978 is file line 35990. The header now gives both numbers (35978, "lines 35990-35994 of this file"; 36467 / 36479), and file lines 35990-35994 hold "LIVING FORCES BEHIND MASS MOVEMENTS … BISHOP OF DORNAKAL". That is covered.
- **The dangling citations.** The supplement's Foucauld row (line 105) cites BAZF 20560-20566 and 20661-20662 and "added section to 1931". In the corrected file those lines now hold the source list (Fontbriand, the Clarisses of Nazareth, Hanoteau's grammar), so they do dangle, as 549 says. 549 names E10S-5 as owner and says the removed lines may not be cited. That is covered.

**Minor, not blocking: the list of unaffected lines is incomplete.** 549 says "Its main-text lines (194-195, 19914-19915) are unchanged." That is true, but the Foucauld row also cites 4031, 7038-7040, 13293-13297 and 19397. I read all four in the corrected file. Each still holds the cited text: the conversion prayer, the retreat note, the Tamanrasset diary, and the letter of 28 November 1916. Round 2 asked for these to be named. Leaving them out says nothing false, but an E10S-5 reader could take the two ranges as the full list. The flag lines 64 and 279 also cite BAZF 20698, 20736 and 20933, which were in the removed matter. Those lines are the flag that 549 resolves, not citations for a card, so they mislead no one. Either point can go in a later appended entry. Entry 549 itself is merged, and its number does not change.

**Verdict, Part C: approved to proceed.**

## Blocking findings

None. Nothing checked here is wrong, unsupported or misleading.

## Summary

- E10S-4: **approved to proceed.** E-108 and E-117 are true to the record. They are plain, they add nothing, and the JSON matches the table (66 rows, unique ids, allowed fields only). One minor point: a stale working note at line 84.
- E10S-3: **approved to proceed**, subject to Mark on the kind label. Row 26 has its basis word for word and no clash with the apartheid entry. The rule is stated and applied to both "yes" rows. Finding 12 now cites names. One minor point: row 26's "Round 1 change" cell is truncated.
- Part C: **approved to proceed.** Open-Gaps 549 is true to the files and covers the dangling BAZF citations (owner E10S-5), 539 (b) and 539 (c). One minor point: it does not list the other main-text lines that were checked and are unchanged.
