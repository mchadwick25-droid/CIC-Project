# Applied: river Greek East card, checker's 38 findings (2026-11-29)

Source: `/tmp/s2/Check_river-greek-east.new.md`. Files changed: `river-greek-east.new.layout.json` and `River_GreekEast_Draft_Notes.md` (this folder). Nothing committed. The 22 flags for Mark were not acted on. The title, the lane and the unresolved rulings were not touched.

Result: 36 findings applied as written (including 4 with a note); 2 applied in part, with one piece each not applied (finding 18 `reference`, finding 26 `note`). 0 not applied in full.

## Finding 12: Hefele

Applied the default; waiting for Mark's ruling on Hefele, alternative text kept in the report. Deleted P4.3 and P5.1 (the two Hefele lines), `influential.people` maximus-the-confessor, the Hefele vol. 5 `briefSources` entry, the sentence "Hefele was a Catholic bishop" in `uncertain[1]`, and the "Volume 5 is held in the Library" sentence in `modernWorks[2].note`; `influential.traditions[5]` `years` and `why` were rewritten as the report words them, and P5 `when` and headline (finding 29) took the default wording. The `modernWorks` entry for Hefele stays, as the report says. The bracketed "if kept" text was not used anywhere (including finding 33's "restore the years 648 and 655").

## Checks run after applying

1. The layout JSON parses, and its layout (indent 2, key order) matches the file as it was. Only the changed fields differ.
2. Held files opened at the stated lines before any quote was kept (tags stripped, line-end hyphens joined, whitespace collapsed). Confirmed word for word: Fedotoff 553-577, 571-572 ("dated January 19, 1919"), 611-613 ("published on January 23, 1918"), 631-636 (article 12); Emhardt 1530-1557, 1609-1610, 1624-1665; Eusebius 21180-21183 and 21222-21225; Socrates 17045-17047, 17109-17115, 18287-18296, 20526, 20551, 20701-20716; NPNF 14 at 16311-16318, 22217-22232, 23903-23905, 39206-39211, 39743-39748; John of Damascus (npnf209) 36231-36242; Procopius 398-424; Mirbt 9938-9990 (including "abusive dictum patriarcham" and "sint anathema Maranatha"); Fortescue 11702-11703 and 14796-14861; Stanley 22663-22666; Platon 146-149 and 5765-5767; Robertson 146-150 and 4406-4419; Schaff 38371-38379; Bell, Documents on Christian Unity 3112-3121 and 3315-3335 (eleven metropolitans counted); Stockholm report 131 and 2838-2852; Macrina line 136. The new fragments in the notes rows were checked the same way. The Fedotoff and Emhardt quotes and line numbers match, so Emhardt was replaced by Fedotoff as the report says.
3. Reading level (`engine.m1.profile_readability.grade_profile_text`, datesNote, shortDescription, headlines, line texts and notes, influential `why`, `legacy`, `uncertain`, 4,536 words): grade 9.5, names out 7.5, reading ease (names out) 69.0, 15.5 words a sentence, longest sentence 45 words. Both hard limits hold (names-out grade under 10, ease over 60). Before: grade 9.2, names out 7.2, ease 69.6. Changed strings alone: grade 9.8, names out 8.2, ease 66.8. Several single lines score high alone because of names and quotations (P3.3, P9.2, P5.5, P4.1); they are the checker's wording, kept as written.
4. Counts after the changes: 10 periods; 45 timeline lines (was 47); influential entries 24 (18 traditions, 6 people; was 18 and 8); `briefSources` 19 (was 18: Hefele removed, Fedotoff and Bell added); `modernWorks` 15.

## The 38 findings

| # | Finding | Status | Note |
|---|---|---|---|
| 1 | River start: `dates`, `datesNote`, P1 `when`, P1.1 `when` and `reference`, `uncertain[0]`, traditions[0] `years` | Applied | E 21180-21183, 21222-21225 confirmed. |
| 2 | P1.2 text and reference | Applied | |
| 3 | P1.3 text | Applied | |
| 4 | "Philosophy": P2.3 text, traditions[2] `why`, people[0] `why` | Applied | Line 136 holds "despised fame gained by speaking ... one toils with one's hands". |
| 5 | P3.1 `note` | Applied with a note | Words applied as given. The consuls Caesarius and Atticus are at S2 17045-17047; Honorius and Eutychian at 17114-17115. The card's `reference` ends at 17114 and the report does not extend it, so Eutychian's name sits one line past the stated range. |
| 6 | P3.2 text | Applied | S2 18287-18296 hold "enemies", "general council", "without assigning any other cause". |
| 7 | P3.3 text and reference | Applied with a note | Quoted words confirmed; the scan has the translator's footnotes between the three phrases, so they are not contiguous in the file. Lines 20526 and 20551 show Nestorius brought from Antioch to the church of Constantinople; "the new bishop of Constantinople" rests on the report's words and those lines read in their chapter. |
| 8 | P3.5 text and note | Applied | N14 16311-16318 holds both curses and "mother of God the Word". |
| 9 | P3.7 text and note | Applied | |
| 10 | P4.1 text (two edits) | Applied | Walford's text reads "Huty-ches" at the line break. |
| 11 | P4.2 text | Applied | |
| 12 | Hefele not approved | Applied the default; waiting for Mark's ruling on Hefele, alternative text kept in the report | See above. |
| 13 | P4.4 text | Applied | |
| 14 | P5.3 text and reference | Applied | |
| 15 | P5.4 text, note, reference | Applied | N14 39208-39210 hold the translator's note. |
| 16 | P5.5 text | Applied | |
| 17 | P6.4 text | Applied | |
| 18 | P7.2 text and reference | Applied in part | Text applied (Fortescue 11702-11703 holds "a bitter enemy of the union"). `reference` NOT applied: the report adds "p. 218 ... lines 10632-10642", but in the scan those lines sit above the page head "218" (line 10651), so they are on p. 217. Left the old reference ("pp. 241-242, lines 11680-11716"). The old reference is itself off by a page (the head "242" is at 11722), so the report's finding stands in substance; the page number needs the checker's or Mark's word. |
| 19 | P8.3 text | Applied | |
| 20 | P8.5 text, note, reference | Applied | Title page 146-150 holds the Cyril Lucar words. |
| 21 | P9.2 text and reference | Applied | The scan breaks "patri-arch" (a footnote number sits in the word); the quoted words begin at "the substitution". |
| 22 | P9.3 `when`, text, confidence | Applied | `confidence` changed to Documented; Pinkerton's line reads "first pubhshed in 1765" (the scan's misprint). |
| 23 | P9.4 text and reference | Applied | |
| 24 | P9.5 `when`, text, reference, note; traditions[15] `why` | Applied with a note | Schaff 38374-38377 hold "Examined and Approved by the Most Holy Governing Synod ... (Moscow, at the Synodical Press, 1839.)". The scan garbles the heading above it ("THE LOXGER CATECHISM OF THE OKTHODOX, CxVTHOLIC, EASTERN CHURCH"); "Orthodox, Catholic, Eastern Church" is the report's reading of it. |
| 25 | P10.1, Emhardt removed as authority | Applied | Fedotoff 611-613 and 631-636 confirmed; Emhardt 1530-1557 and 1609-1610 confirmed. |
| 26 | P10.2 and `uncertain[7]`, `briefSources` Fedotoff | Applied in part | `when`, text, `reference`, `uncertain[7]` and the new `briefSources` entry applied. `note` NOT applied: the report says Fedotoff dates the message 19 January "before the decree was published", but Fedotoff prints "January 19, 1919" (lines 571-572), a year after the decree of 23 January 1918 (checker's flag 14 notes the possible misprint). I will not guess; the old note stays (it still names Emhardt and says he gives no date, which now reads oddly beside the new `when`). Needs the checker's or Mark's word. |
| 27 | P10.3 reference and note | Applied | Line 131 holds "Stockholm, 19-30 August, 1925". |
| 28 | P10.4 `when`, reference, note, confidence; `briefSources` Bell | Applied | Bell 3121 "(January 1920)"; 3315-3320 hold the date and Dorotheus; eleven metropolitans at 3322-3335. |
| 29 | P5 `when` and headline | Applied | Default (no Hefele) wording. |
| 30 | P8 and P9 headlines | Applied | |
| 31 | Delete Humbert | Applied | |
| 32 | Process words: `uncertain[2]`, `[8]`, `[9]`, `modernWorks` notes | Applied | |
| 33 | `uncertain[3]` and `[4]` | Applied | Default wording (no Hefele years). |
| 34 | `legacy[5]` | Applied | |
| 35 | `modernWorks` replacements and field deletions | Applied with a note | Meyendorff (1989) and Runciman (1955) entries replaced exactly as given; I did not re-open the candidates page, so the "page's work" claim rests on the report. |
| 36 | `shortDescription` (craft) | Applied | |
| 37 | `uncertain[1]` "and writes mainly of Russia" (craft) | Applied | |
| 38 | Church words glossed (eight places) | Applied | |

## Not applied, for Mark or the checker

1. Finding 18 `reference` (page 218 and lines 10632-10642): the lines are on p. 217.
2. Finding 26 P10.2 `note`: Fedotoff's printed year is 1919, so "before the decree was published" does not match the held words.

## Notes file

`River_GreekEast_Draft_Notes.md` now matches the card: the period headings, every timeline row (date, short text, lines, fragments, file for the Fedotoff and Bell additions), every line note, the counts, the reading level, the influential table (Maximus and Humbert removed; two `years` updated), the modern-historians section (Hefele out, Fedotoff and Bell in), the left-out list (843), the open questions (4 and 5) and the unverified list. The P10.2 note row is unchanged because the note was not applied.
