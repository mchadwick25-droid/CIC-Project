# Review round 2: E10S-4 draft, the era 10 page change, and the Library fixes (2026-12-16)

Independent Opus review, targeted recheck. It covers only what changed against round 1 (`Review_Round1_E10S-4_and_Library.md`). No model API was called. Files read: `E10S-4_Draft_Table.md` and `E10S-4_rows.json`; `Merged_Record.md` section 3 F (from line 2382) for each changed row; `passes/WE/candidates.md` (WE-32) and `passes/NA/candidates.md` (NA-13, H-5); `Outcomes.json` (E-117); `Build/tools/tree_site_pages.json` and `generate_tree_pages.mjs` (the named list); `cic-website/data/named-no-source.json`; the Bazin, *Confidence*, 1916 minutes and IRM v18 headers; `cic/texts/REGISTRY.yaml`; the new Source-Library Decision-Log entries; `git diff main` of the census, the download queue and the changed texts; CFT `Open-Gaps.md` entry 539. The archive.org djvu.txt of `charlesdefoucau00bazi` was fetched again (1,137,592 bytes).

Coordinator calls taken as given: no dates in any name; places in names stand, as in the approved eras 7-9 list; E-137 renamed and not held; E-157 not held.

## Part A: E10S-4

Mechanics hold. The JSON has 66 rows, unique slug ids, the five allowed fields, and matches the table row for row (name and wanted line). No name carries a year or a century.

### Round 1 findings

1. **E-86, resolved.** "Two events in the Netherlands: the Dutch churches' protest, and the arrest of the Catholic Jews". It names two events, as the record does ("The Dutch churches' protest of July 1942 and the arrest of the Catholic Jews"), and no longer makes the arrest the thing protested. "The Netherlands" adds nothing that "Dutch" does not already say. It is plain enough. It is a little heavy, but the "Two events" lead-in is what stops a reader from joining them as cause and effect, so it earns its place. Minor: the wanted line "the texts of the protest, and of the arrests" is vaguer than the record's "the 1942 texts". "Texts of the arrests" could be read as police records. A plainer form would be "the texts of 1942 on both".
2. **E-107, resolved.** Wanted is now "any text of the movements themselves, or a study of them". This is the record's own want ("all; any text of the ... movements"). The saints' texts and the Rome talks stay with E-131.
3. **E-116, resolved.** "in the United States and Canada" is NA-10's span. E-115 ("in Western Europe", WE H-5) and E-123 ("in the United States and Canada") are also resolved. Minor: H-5 itself says only "The Friends after 1906". The NA pass's region is the United States and Canada, so the name is true, but "in North America" would track the source more closely.
4. **E-137, resolved.** "The monks of Tibhirine", not held, wanted "any source on the monks of Tibhirine". It matches the ruling ("Tibhirine named with no source"). The note says why the Bazin files are related but not counted.
5. **E-154, resolved.** "The Chaldean Church", wanted "a history of the Chaldean church". The record says the Chaldean line is this item.
6. Minor, plain English. Mostly resolved: Stoll, Carter, Mita, Sourozh, Deeper Life, "untold" and ICAB are handled. "Forty Acres" is still there; see the new finding A2. "Oriental" stays as the record's word, which is acceptable. E-142, "The seven Melanesian Brothers", still does not say what the item is. With no date allowed and no fact to add from the record, this is acceptable.
7. **E-40, resolved.** The wanted line is "the twentieth century" and the name has no date.
8. **E-156, resolved.** The note says the held NA-15, EM-18 and AP-29 people are left out on purpose.

### The drafter's two points, and E-86

- **E-108: dropping "before the 'reverse mission'" makes the name over-claim (new blocking finding A1, below).**
- **E-117: keeping "Chávez at Forty Acres" names, as having no source, a story the Library holds and the pass verified (new blocking finding A2, below).**
- E-86: see finding 1. It is plain and faithful.

### New findings

**A1. BLOCKING, E-108, the name now covers a row the tree already shows.** "Black-majority churches in Britain" is wider than the item. The record's item is the churches "before the 'reverse mission'": WE-32 names the Caribbean-led churches from 1948-53, the earlier Black-led congregations, and the gap before the Reverse Mission row (`passes/WE/candidates.md` lines 24, 503-512). The census already carries that row: "African Diaspora & Reverse-Mission Churches in Europe" (`african-diaspora-and-reverse-mission-churches-in`, 1960s to c. 2010, UK among its regions). On the page, the bare name tells the reader that the tree holds nothing on Black-majority churches in Britain, while a row on the tree covers the African-founded ones. This is the same over-claim as round 1's E-116 (region dropped). The era 10 heading does not fix it, because both halves fall inside era 10. Fix, with no date and no gloss needed: "Black-majority churches in Britain before the African diaspora churches". This points to the tree's own row name. Alternatively, use the pass's own words, "Caribbean-led and earlier Black-majority churches in Britain".

**A2. BLOCKING, E-117, "Chávez at Forty Acres" has a held source that has been opened and read.** NA-13 lists as item 1 Dorothy Day, "On Pilgrimage", *The Catholic Worker*, June 1969, marked **V**: "It was here at Forty Acres that Cesar conducted his twenty-five-day fast" (`passes/NA/candidates.md` line 257). It recommends "the Forty Acres story inside NA-01, told from Day with her limits stated" (line 263). The file is vendored (`cic/texts/catholic-worker_v37-no2-june-1969.txt`, REGISTRY line 24942). Merged_Record also says "Library holds: Day 1969" for E-117, although its table cell reads "Every item is [S]", so the record contradicts itself. The page says of every name on the list: "For these we hold no source that we have opened and read." That would be untrue for the Forty Acres story. The draft table's "Where recorded: none" is also wrong for this item. The ruling, (a) "Lines and one story inside the two church rows", decides where the story goes. It does not say the story has no source. Fix, following the pattern of E-137: name the row "Latino Christians in the United States", keep sourceHeld false, and keep the wanted line ("a Latino church's own text"). The note should record that the Forty Acres story has a held, verified source (Day 1969, NA-13) and waits to be written under ruling (a). If the coordinator would rather keep the record's whole name, this is a conflict between the record and its own pass, and it goes to Mark. It must not ship as it stands.

Observation, not a finding: E-132 has the same shape. Its record has "One V line (Christian East, 1926)". But Mark's ruling there is explicit ("its own century named with no source"), and one line in a periodical does not tell the Patriarchate, so the draft follows the ruling.

Minor: the table's Counts bullet on where dates remain leaves out E-38 ("after 1906", "after 1962") and E-151 ("before 1931"). It is a working note, not public text.

**Verdict, Part A: revise** (A1 and A2 only; all five round 1 blocking findings are resolved).

## Part B: paragraph 2

Round 1 finding 9 is **resolved by the coordinator's call**. No era 10 name now carries a date, so the one thing that made paragraph 2 contradict the list is gone. Places remain in names ("The church in Haiti", "Tőkés at Timișoara"). The eras 7-9 data file that Mark approved with the same sentence carries the same kind of names ("The Doukhobors' move to Canada", "The Georgian Church, 1517-1650"). So the sentence's approved sense is "the name and nothing beyond it", and it does not mislead. Wanted lines carry dates, but those date sources, not the item.

Note for Mark, not blocking: the visible list will now be mostly place-bearing names, where before it showed one. A later change order could make the sentence say literally what it means, for example "A name on this list makes no claim beyond the name itself". This is his call and does not hold the change.

**Verdict, Part B: approved to proceed.**

## Part C: Library fixes

### Round 1 findings

10. **Not yet resolved, pending.** The dangling citations in the supplement's Foucauld row (BAZF 20560-20566 and 20661-20662, and "holds an added section to 1931") are to be logged as an Open-Gaps entry owned by E10S-5. That is the right owner, since the supplement is E10S-2's closed record. The entry does not exist yet: `Open-Gaps.md` ends its era 10 items at 539. Meanwhile, the new Decision-Log entry already cites it ("CFT Open-Gaps, 'The Bazin French file is corrected', 2026-12-16"). The entry must be written before this lands, so that the citation resolves. It should name E10S-5 as owner, the two removed citations and the "added section" sentence. It should also say that the supplement's other citations (194-195, 19914-19915, 4031, 7038-7040, 13293-13297, 19397) are unaffected.
11. **Resolved.** The header and REGISTRY both say "the last two paragraphs of the Appendix". The host text bears this out: 20918-20932 holds the 1931 Association paragraph and the rue Grillon address.
12. **Resolved, and checked.** Every host line of the fetched djvu.txt was mapped to the file by the header's rule: +12 up to host 20410; host 20411-20857 and 20918-20932 removed; −435 for host 20858-20917; −450 from host 20933. All 20,789 kept lines match exactly. Host 20858 "APPENDICE" is file line 20423. Host 20917 ("legs unique, ... à ses amis. »") is file line 20482. Host 20933 is file line 20483. The file has 20,800 lines.
13. **Resolved in the Decision-Log**, which says "Édition illustrée" (line 112) is a heading in the list of other works. The Open-Gaps entry under finding 10 should say the same against 539 (b), because 539 (b) still gives it as evidence.
14. **Resolved.** The IRM entry says "This is a clarification, not the fix of an error". The header's new wording is correct (OCR 35978 is file 35990; OCR 36467 is file 36479). The same Open-Gaps entry, or a sibling, should note that 539 (c) was a misreading, so that 539 does not stand uncorrected.

### The new Decision-Log entries, checked against the files

- **iFPHC.** True as written. The Publisher and Rights lines of both *Confidence* files and of the 1916 minutes now say "scan from the Flower Pentecostal Heritage Center (iFPHC)", "credited wherever this text is cited", and record the ruling. The REGISTRY notes match. The reprint notice is at `confidence_january-1909.txt` lines 290-295 ("AND OTHERS.--Any / matter / in this Paper may be reprinted on condition that full / acknowledgment is made thus"). The census diff is exactly as stated: release 63 to 64, both in `release` and in the licence credit line, and two source lines on the one link `azusa-street-and-early-pentecostalism--oneness-pentecostalism`, each now ending "; scan from the Flower Pentecostal Heritage Center (iFPHC)". No other census change. *Confidence* is not cited in the census. The live-commentary check (`tools/check_live_commentary.py --surface cic-texts --base main`) reports nothing beyond protected dates.
- **Bazin.** True as written. The old Content note cited "line 20662" for the killing. That is host 20650, inside the removed 1931 chapter, which is the coffin-inscription passage round 1 identified. The download-queue row now gives the 1947 printing and the 2026-12-16 recheck. The one open point is the Open-Gaps citation under finding 10.
- **IRM.** True as written.
- **CORPUS-USE.** The counts stated (3,376 files, 3,254 reached by no world) are the ones the regenerated file carries (lines 3 and 3410).

**Verdict, Part C: approved to proceed once the Open-Gaps entry for finding 10 is written** (owner E10S-5, with the 539 (b) and (c) corrections). The file edits, the census change and the Decision-Log entries are correct.

## Summary

- Part A: **revise.** All five round 1 blocking findings are resolved. There are two new blocking findings on names. E-108: "Black-majority churches in Britain" now covers the Reverse-Mission row the tree shows; restore the "before" in plain words. E-117: "Chávez at Forty Acres" has a held, verified source (Day, *Catholic Worker*, June 1969, NA-13 V); drop it from the name, as was done for E-137, or take it to Mark.
- Part B: **approved to proceed.** With no dates in names, no blocking point remains. The sentence could be made literal by a change order; that is Mark's call.
- Part C: **approved to proceed once the Open-Gaps entry is written.** The Bazin offsets check exactly against the host text, and the iFPHC, IRM and CORPUS-USE entries are true. The one gap: the Decision-Log already cites an Open-Gaps entry that does not yet exist.
