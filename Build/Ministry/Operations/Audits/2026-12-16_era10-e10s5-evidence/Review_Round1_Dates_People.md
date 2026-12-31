# Review, round 1: E10S-5 evidence (dates S1 to S5, Foucauld, Chávez, people, Who packs E-89 to E-98)

Reviewer: independent Opus, 2026-12-16. Not the drafter. No model calls. Every line cited below was opened on the current files in `cic/texts/` and `cic-website/data/world-census.json`. Line numbers are file lines.

Scope: `Dates_S1-S5.md`, `Foucauld.md`, `Chavez.md`, `People.md` with `people_quotes.json`, and `packs/E-89.md` to `packs/E-98.md` (with `packs/quotes.json`).

Method, beyond reading each cited line:
- All 458 pack quotes for E-89 to E-98 were re-tested by script against the lines each pack names (whitespace squashed). All 458 match exactly. So the packs' "words" columns are faithful to their own line numbers; the findings on the packs are about which lines they name and which they leave out.
- All 450 entries of `people_quotes.json` were re-tested the same way: 357 exact, 92 loose (punctuation or line-end hyphen), 1 loose failure that is only the hyphen in "Rein- / hold Niebuhr" (IRM19 21397-21402), already explained in People.md.
- The pack line ranges were compared with People.md's corrected ranges, entry by entry (126 of 450 corrected ranges are not covered by any pack range).

## Findings

### Dates_S1-S5.md

**1. BLOCKING. S2: the brief wording "By 28 July 1922" and the judgment that Bell is "loose" are not supported by the held prints.**
The letter's date line reads "July 28, 1922." (CE-v3n3 1554) with no calendar mark. The Encyclical's date, as the editors give it, is marked "August 1 (O.S.), 1922" (358-359, 604-605). The Patriarchate's documents of 1922 are dated Old Style in the one place the print marks a calendar. The file itself says, as a limit, that the print "does not say whether 'July 28' is Old Style or New Style". But its brief wording then says "By 28 July 1922 his Synod had found...". A reader takes that as a modern-calendar date. If the letter is dated Old Style, 28 July is 10 August by the modern calendar. Then Bell's "in August 1922 ... in the form of a letter from the Patriarch ... to myself" (BELD 17248-17251) is right, not "loose". The verdict text calls Bell loose "beside the letter's own date of 28 July". The held lines cannot decide that, and the file's own limit says so.
Fix: the brief may say that the letter to the Archbishop of Canterbury is dated "28 July 1922" in the print (calendar not stated) and the Encyclical "1 August (Old Style) 1922". Drop "By 28 July 1922" as a statement of when the finding was reached, and drop the judgment that Bell is loose. The verdict "two documents, not one date" stands.

**2. MINOR. S2: "repeated sessions" is the Encyclical's phrase, not the letter's.**
The verdict says "the letter says only that the Synod, 'in repeated sessions', reached its finding (1747-1749 for the Encyclical)". Lines 1747-1749 are in the Encyclical: "Our Holy Synod studied this report of the committee in repeated sessions". The letter (1501-1503) says the Synod "takes under our presidency the matter ... and ... has concluded". Fix the attribution. Also: the header of CE-v3n3 places the Encyclical's English translation at 1687-1855; 1563-1686 is the heading and the Greek. "1563-1858" is loose; give 1687-1855 for the English text.

**3. MINOR. S1: the 1927 article's writer is named in the file.**
The file says CE-v8n1 1955-1956 is from "a visit to the Patriarchate by a writer the file does not name". The article opens at 1897-1898: "A VISIT TO THE G@&CUMENICAL PATRIARCHATE. / | By Rosert Byron." (OCR for Robert Byron). The library header's contents list omits the article, which is probably why. The verdict is unaffected: the December 1921 number (CE-v2n4 1917-1920, telegram of 8 December; 2062, "Ecumenical Patriarch elect") and the December 1920 number (CE-v1n4 3700-3703) do settle December 1921 from the held prints. Fix the attribution.

**4. MINOR. S1: "Metropolitan of Athens 1917 to 1920" is not what CE-v2n4 2078-2080 says, and another held print says 1918.**
CE-v2n4 2078-2080 says only that he withdrew on King Constantine's return in December 1920. CE-v6n1 1994 gives "from 1917 to 1920". CE-v4n2 4968-4969 says the synod elected him to Athens "in March, 1918". This is side matter, but the sentence should not say the two prints "say the same" about 1917.

**5. MINOR (confirmation, with one addition). S3: the weekday is right, and it also rules out an Old Style reading.**
Verified by calendar computation: 25 September 1921 was a Sunday; 20 September 1921 was a Tuesday. The eyewitness says "On Sunday, September 25" (CE-v2n4 763; inside Fynes-Clinton's article, file lines 44-830 by the header). Worth adding: the Serbian Church kept the Old Style calendar in 1921. Old Style 25 September is 8 October New Style, a Saturday. So the weekday shows the eyewitness gives a New Style date. Gorazd's memorandum (CE-v4n2 4380-4383) gives the same day. SETTLED stands.

**6. MINOR. S4: Thompson's "1918" is most likely an OCR misreading of "1913", and the file should say so rather than call it "shut out".**
IRM17 42529-42530: "Some time in the / year 1918 a man appeared on the Ivory Coast". The same article sends Harris back "in April 1915" (42738-42739) and calls the next stage "THE TEN YEARS' WAITING" (to 1924). The IRM 1917 header in this Library records that "The OCR often reads a 3 as an 8 in years" in these scans. Read as 1913, Thompson is a third print for 1913 (beside Gollock 6670). He is still a 1928 summary and not a document of the arrival, so OPEN and "Contested" stand. Fix: say the 1918 is probably an OCR misreading of 1913, to be checked on the page image (sim_international-review-of-mission_1928_17), and do not count it as a divergent print.

**7. MINOR. S5: the census gives a third wording the file leaves out.**
Confirmed in `world-census.json`: "began in March 1921" (98453), "began on 18 March 1921" (98510 and 98518), "lasts from April to September 1921" (3478, DACB). Missed: 98534, "on 6 April 1921, according to the movement's own account, he healed a sick woman". So the census holds March, 18 March, April and 6 April. None is a held line. The OPEN verdict and the wording "in 1921" are right. Also reword "The census's 18 March and its own 'April to September' cannot both stand ... They are also different things": the two sentences pull against each other. Say that the census gives several start dates, none from a held line.

Other checks that pass: every S1 to S5 quote matches its file at the cited lines. S4's "before April 1915" (IRM17 42737-42739; IRM6 2714-2716) and S5's "in 1921" (GOLL 7092-7093; IRM11 23642) are supported, and the confidence levels for S4 and S5 are right. S3's Bell line (BELD 11191-11197) is a compiler's note, as the file says.

### Foucauld.md

**8. MINOR. "The one held line on the afterlife is IRM19 3815-3820" is not quite right. The Library holds a 1917 exhumation and another witness to the death date.**
`revue-des-sciences-religieuses_t4-1924-fra_strasbourg1924.txt`, a review of Bazin: 8172 "le 1° décembre 1916" (OCR), 8174-8175 the killing, and 8176-8178 "Le 15 décembre 4917 [OCR for 1917], Laperrine le fit exhumer et procéda à une nouvelle inhumation". Also 8193: "Foucauld le 4er décembre 1916". This does not touch the file's main point: nothing held gives 18 April 1929, the 1929 exhumation, or the opening of the cause. But a later writer who sees "exhumed" in the old row could join it to the 1917 line. Add the RSR lines and say they are the 1917 reburial, not 1929.

Checked and right: every line in the section 1 table against the current BAZF (20,800 lines) and BAZE (19,245 lines). The old numbers now hold what the file says (20661-20662 Hanoteau; 20560-20566 bibliography; 20698 "Notices sur le général Laperrine"; 20736 contents; 20748 "De 1920 A 1931 473"; the file ends at 20800). A search of both Bazin files for 1929, 1930, 1931, exhum*, beatif*, cercueil and coffin finds only header lines, and "El-Goléa" appears only in the life (1880s-1900s journeys). Both Bazin files end before 1929, as claimed. The header readings (112, 161, 166) are right.

### Chavez.md

**9. MINOR. Two sentences go past the print.**
(a) "The one thing she does as an eyewitness near the fast is stand in the place where it happened and see the room (1944)." Line 1944-1946 says only "Another room was used to offer up Masses during the fast." Day does not say she saw it. Say she was at the Forty Acres (1885-1934) and reports the room.
(b) Section 5: "Day, a visitor in June 1969". Section 2 rightly says "The lines never date the visit itself". The visit is dated only by "the first anniversary of his death" (1958), which needs Robert Kennedy's death date from outside the file. Say "Day, writing in the June 1969 issue" (masthead; the column was finished as a 13 June UPI release came in, 2909-2912).
Also small: the list of other "fast" hits omits 1229 ("breakfast"), 2039 ("faster") and 2823 ("fasted", the bulletin, which the table does cover).

Checked and right: the passages are read correctly. She saw the Forty Acres, the trees, the buildings, the office with Chávez "flat on his back", the memorial Mass and Coachella. She reports, without seeing it, the twenty-five-day fast "here at Forty Acres" (1936-1937), the Masses during it (1944-1946), and Kennedy breaking bread "as he ended his fast" (1959-1962). No date of the fast is given. The "CREATIVE NONVIOLENCE" piece (1778-1806) does not mention the fast, and its credit line (1806) is garbled.

### People.md and people_quotes.json

**10. MINOR. Two corrected ranges are too narrow or point at the wrong thing.**
(a) Dorothy Day: the corrected range "CW69 3500-3501" holds "eighteen people who have swam upstream". But the line that names Day is 3503 ("her and Dorothy Day as the only liv- / ing people I write about"). The range that carries the row's claim is 3499-3504.
(b) Erasmo Braga: "Pan-Americanismo: aspecto religioso" is corrected to BRAP 23-24. Those lines are the library catalogue card in the scan ("Braga, Erasmo. / Pan-Americanismo : aspecto / religioso"), not the book. The title page is 32-33 ("PAN-AMERICANlM / ASPECTO RELIGIOSO", OCR), with the author at 44. Cite 32-33 and 44, and note that 23-24 is a cataloguer's card.

Sample checked (31 of the 106 "outside the cited lines" corrections, opened at both ranges): Rauschenbusch RSC 75; Bryan SCOP 122-123 and 41537; Pius XI AAS18 3932 (4364-4368 is the dating line), 24434-24436, AAS20 108-109 and 589, AAS21 6220-6221 and 6307-6310; Day 3500-3501 (see 10a); Michel BEAU 42 ("19x6") and OF2 24995-24997; Tyrrell TYSC 13991; Sundar Singh SUND2 219; Loisy SCH11 16121; Farský STOCK 2828; Boddy CONF1 2172; Braga LAUS 28877-28878 and BRAP 23-24 (see 10b); Mercier BELD 18313-18314; Kagawa KAGA 497-501; Kimbangu IRM11 23661-23663; Söderblom IRM11 21085-21086 (byline at 21089); Florovsky CE-v10n3 532; Oldham IRM13 20-21 and EDIN9 565-566; Barth BARE 205-209; Zankov STOCK 19771-19772 and 19775-19776. All right apart from 10a and 10b.
All 15 "not found as written" entries were checked. Each explanation is right: BEAU 157 (no "States."), BARD 1553, LOSR 149-151, OLDW 232, EDIN9 555-561, MART 548-555, GOLL 6159-6165, NCC 16896-16901, CONF2 5588-5593, `velimirovic_christianity-and-war_1915.txt` 27, CE-v4n2 4483 ("r1th"), BELD 11194-11197, STOCK 26317 ("Farsxy"), ZAN-DEU 86-88 (long s), ZAN-ENG 376-387.
Verdicts: no person loses the only held line for a claim. The corrections move ranges by one to a few lines, or to a nearby line in the same file. The one claim that lost its line, the Foucauld coffin inscription, is not in People.md's row and is handled in Foucauld.md. Counts (46 rows; 40 WHO, 2 STORY, 1 WANTED, 3 LISTED) match the supplement's table (lines 78-123).

### Who packs E-89 to E-98

**11. BLOCKING. E-95 (Foucauld) still cites the removed lines and states words that are not there.**
E-95 "Dates": "A second line only: BAZF 20661-20662 ('massacré à Tamanrasset, le 1er décembre 1916', OCR 'i«''), the coffin inscription inside the 1929 exhumation record". Lines 20661-20662 now read "Général Hanoteau : Essai de grammaire de la langue tamO' / chek. Paris, Chaliamel, 1896 (réédition)". The quoted words are not in the file. E-95 "Cautions" also says the file "is a later printing with matter to 1931". That is out of date: the matter was removed on 2026-12-16 (header lines 4-9; Open-Gaps 549). This contradicts Foucauld.md. Fix: drop the inscription line, and replace the caution with Foucauld.md's state of the file. Also bring 19397 to 19397-19398 and BAZE 18304 to 18304-18305 (the quoted words run on).

**12. BLOCKING. The packs leave out cited lines from the supplement rows, including the own-work lines that carry two WHO verdicts.**
The packs say "The held lines below are copied from the row's evidence column". They are not all copied.
(a) E-98 has no line from any Velimirović book (VEL-AGONY 26-28, 66-67, 71-91, 135-136; VEL-REL 94-98; VEL-SOUL 53-55; VEL-SERB 270-278; the "Letters of a Serbian" title) and no line from either Zankov book (ZAN-DEU 44-50, 86-88; ZAN-ENG 137-140, 368-385, 6278-6280). These are the "Own work" in both rows' routes (supplement lines 113 and 116). `packs/quotes.json` holds no `velimirovic_*` or `zankov_*` entry at all. A reader of E-98 would think both men are held only through witnesses. The parser appears to drop codes with a hyphen in the name. (ZAN-DEU 4220-4222 for Bulgakov is also missing from E-89.)
(b) Where a row writes "X and Y", the packs keep X and drop Y. Examples, each checked against the supplement row: Oldham EDIN9 4958 (supplement line 91, "EDIN9 566-567 and 4958"; the appointment as Secretary); Florovsky PUT09 7779-8435 (his signed review; line 93); Michel OF1 1542 (his signed article; line 86); Temple LAUS 12463-12464 (line 111); Pius XI AAS21 6243 and 6307-6309 (the Lateran address; line 118); Bell BELD 2419.
Fix: regenerate the packs from the rows with a parser that keeps hyphenated codes and every range in an "and" list, then re-run the quote check.

**13. BLOCKING. The packs do not carry People.md's corrected lines, so some pack rows name lines that do not hold the claim beside them.**
The words column is faithful to the pack's lines, but the claim column then asks for words those lines do not hold. Examples:
- E-89 Bryan: claim "Bible for about fifty years", lines 41530-41536, words "A—Yes, I have; I have studied the SEVENTH DAY'S PROCEEDINGS" (the words are at 41537).
- E-89 Bryan: claim "his last court speech", lines 102-119 (the phrase is at 122-123).
- E-89 Pius XI: claim "quanti intersit, indigenas in clerum cooptari", lines 4364-4368, words the encyclical's dating line (the phrase is at 3932).
- E-89 Day: claim includes "eighteen people who have swam upstream", lines 3503-3505 (see 10a; that phrase is at 3500-3501).
- E-89 Tyrrell: claim "'Semper Eadem,' which caused a certain flutter", lines 13992-13993 (the title is at 13991).
- E-93 Sundar Singh: "from my Urdu MSS" at 220-222 (it is at 219), and Streeter's "He left England in May 1920" at 189-200 (it is at 200-202).

Smaller differences that do not break the claim beside them (MINOR): E-96 Braga cites only 44 for a claim that also names the title (title page 32-33; see 10b); E-91 Meletios cites CE-v6n1 1997-2000 where People.md has 1997-2001 (the pack's own words still carry "in July, 1922").
In all, 126 of People.md's 450 corrected ranges are not covered by any range in packs E-89 to E-98. Fix: build the packs from `people_quotes.json`'s corrected ranges, or state in each pack that People.md's lines govern and change every row they correct.

**14. MINOR. E-91 and E-98 still say S1, S2 and S3 are "not settled here", but Dates_S1-S5.md settles them.**
E-91 (Dates and Cautions) and E-98 (Gorazd's Dates; Cautions) repeat the supplement's "the prints differ and ... not settled". Once finding 1 is fixed, each pack should point to Dates_S1-S5.md for the verdict and the wording a brief may use. E-89's S4 and S5 cautions ("Not settled here") agree with the Dates file's OPEN.

**15. MINOR. E-94: SMIT 13720 is a telegram saying Aggrey was ill, not his death.**
"The day: SMIT 13720 ('Saturday afternoon, July 30th')": the line reads "at five / o'clock on Saturday afternoon, July 30th, came a tele- / gram to say that he was ill, and soon afterwards another". The death day rests on SMIT 13900 ("the death at New York, on the 30th July"). Cite 13719-13721 as the news reaching the family, and 13900 for the day.

Sample checked (at least 3 per pack, all opened): E-89 Bryan (153, 156), Day (213), Tyrrell (287), Pius XI (571, 573), Harris and Kimbangu cautions; E-90 SCH06 159-161, 284, SCH11 22014-22016; E-91 CE-v3n4 253-254, 264-265, 299-321, CE-v7n3 408-416, CE-v11n2 1734-1740, plus the dates CE-v4n2 4968-4975, CE-v4n4 2360-2365, CE-v5n4 663-664, CE-v8n4 224-226 (all right); E-92 KAGA 492-499, 514-520, 524, 575, 509-511; E-93 SUND1 137-148, SUND2 178-186, 220-222 (see 13), SUND1 289; E-94 SMIT 188, 4588, 8886, 4041-4046, 1327-1329, 13720 and 13900 (see 15); E-95 (see 11); E-96 BRAP 44, 63-70, 98-110, 111-113; E-97 BARR 5666, 5669-5670, TYML 110-113, 119-123, STOCK 3257-3258, 3263-3265, BARR 7442-7443, CONF1 50, LAUS 28424-28425, 27904, BELD 26-33, 57-60, ACTA10 32316, 32368-32369; E-98 CE-v1n3 1590-1593, CE-v1n2 4241-4243, CE-v4n2 4375-4383, 4482-4484, BELD 11194-11199, STOCK 19772-19775, 19880-19883, CE-v10n1 3289-3300. Apart from findings 11 to 15, each carries what the pack says.

## Verdicts

| File | Verdict | Blocking findings |
|---|---|---|
| Dates_S1-S5.md | revise | 1 (S2 wording and the Bell judgment). Minor: 2-7 |
| Foucauld.md | approved to proceed | none. Minor: 8 |
| Chavez.md | approved to proceed | none. Minor: 9 |
| People.md, people_quotes.json | approved to proceed | none. Minor: 10 |
| packs/E-89.md | revise | 12, 13 |
| packs/E-90.md | approved to proceed | none |
| packs/E-91.md | approved to proceed | none. Minor: 13 (one range), 14 |
| packs/E-92.md | approved to proceed | none |
| packs/E-93.md | revise | 13 |
| packs/E-94.md | approved to proceed | none. Minor: 15 |
| packs/E-95.md | revise | 11 |
| packs/E-96.md | approved to proceed | none. Minor: 13 (title line) |
| packs/E-97.md | revise | 12 (Temple LAUS 12463-12464, Bell BELD 2419), 13 |
| packs/E-98.md | revise | 12 (Velimirović's and Zankov's own works missing). Minor: 14 |

Under the project's rule, the blocking findings need independent re-confirmation after revision, not self-certification. A targeted recheck of findings 1 and 11 to 13 is enough for round 2.
