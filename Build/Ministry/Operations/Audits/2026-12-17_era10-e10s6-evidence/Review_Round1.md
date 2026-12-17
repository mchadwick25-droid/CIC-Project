# E10S-6 evidence packs: review round 1

2026-12-17. Independent Opus review. No model API calls. Scope: the 35 packs (`packs/E-*.md`, `packs/index.md`), `Successors.md`, `WE-H5_Pass.md` and `Handover.md`. The scripts have already matched all 161 quotes to their files word for word. This review checks what they cannot: each item's state, whether the held lines carry the claims, the "own finds" of disagreements, the census work behind `Successors.md`, the WE H-5 pass, and anything invented.

Read against: the era 10 sweep `Outcomes.json`; `Merged_Record.md` (section 3 A, section 5 D1-D12, section 6 Q2, Q4, Q11, Q12, and the group F rows); `E10S-1_Intake_Record.md`; the eras 7-9 `Outcomes.json`; `cic-website/data/world-census.json` (release 65); the E10S-5 packs and `Review_Round1_Packs.md` (the bar applied); and the Library files at the lines cited.

**What was checked.**
- **States.** All 35 states were checked against the ruled option, the record's recommendation and condition, and the E10S-1 intake.
- **Support.** For the ENTER packs, held lines were opened in their files with the lines around them: E-02 (3 of 5), E-05 (3), E-10 (3 of 4), E-13 (2, plus the Basis heading), E-15 (4), E-16 (3), E-17 (2), E-18 (the decree and the serial heading), E-20 (2), E-21 (3), E-22 (1, plus the file header), E-23 (7), E-12 (2, plus the signature). The Latin and Russian lines of E-11, E-12 and E-14 were read for their claims only.
- **WE H-5 pass.** All 18 lines were checked, along with each body's census row.
- **Q11 list.** The census edge table was recomputed from scratch.

## Blocking findings

**B1. WE-H5_Pass.md: the confessional Lutheran free churches have no own-voice or signatory text among the held lines. The pass counts them as having one.**
- **What VIII.41 is.** The row (`confessional-lutheran-revival-emigrations`) is the Old Lutherans who would not enter the Prussian Union, the Saxon emigrants who formed the Missouri Synod in 1847, and the South Australian Lutherans (census longDescription).
- **What the three held lines are.**
  - Stockholm 1925, lines 2185-2190: a delegate list naming the Augustana Synod and the "Lutheran Free Church". The pass itself calls the latter "the Norwegian-American body". That church is a different body, and its "Free" means something other than the free churches of VIII.41.
  - Lausanne 1927, lines 28754-28760: a membership list of the United Lutheran Church in America, the Lutheran Free Church of America, the Norwegian Lutheran Church of America and the Evangelical Lutheran Church of Bavaria. None of these is a body of VIII.41.
  - Lausanne 1927, lines 10098-10102: a speaker the pass itself marks "not a free-church delegate".
- **Why the lists are not own voice.** A delegate list or a membership list records that someone attended. It is not the body's own words. The same pass does not count the Stockholm list that names the Salvation Army's delegate ("Salvation Army / Commissioner G. Mitchell", lines 2918-2920) as Army voice. That is right, and the Lutheran rows should be read the same way.
- **Where the error is repeated.** The pass's one-line result (line 7) and its Counts (line 104) carry it. So do `Successors.md` section 3 (line 74) and `Handover.md` ("own-voice or signatory text held for ... the Lutheran free churches").
- **Fix.** Mark the Lutheran free churches as "nothing held for the VIII.41 bodies". The lists show other Lutheran bodies, as witnesses only. Change the counts to three bodies with own text, three with witnesses or less, and one with none, and correct the three files that repeat the claim.

**B2. E-18 is marked ENTER, but half of the ruled condition is not met.**
- **The ruling.** Option (a) reads: "Enter as a row once Maryawita is vendored and Section A read." The record's Section A line says "not yet assessable. Only a hostile text is held." The recommendation says: "Section A is read on the vendored text."
- **What the pack holds.** The one own-text line is a heading, "HISTORYA MARYAWITÓW" (line 1305). The pack says the serial's content was "not read in this pack" (E-18.md section 3). Nothing in the pack shows that Section A has been read, and no line about the Mariavites' own faith is held.
- **The own find has no support.** Section 4 says that "the decree and the paper describe the same break differently". The paper's account was not read, so no held line supports that sentence.
- **Fix.**
  - Read Section A on the vendored serial from line 1305 on, and cite the lines.
  - Until then, show the state as waiting on Section A, as the index does for other unmet halves. ENTER would then be 15.
  - Remove the "describe differently" sentence, or support it with quoted lines from the serial.

**B3. Successors.md and Handover.md say S-20 has no era 10 successor. The Q2 ruling names one.**
- **What Q2 says.** The text Mark ruled on (Merged_Record.md, Q2) says: "For the five era 9 rows, the passes propose an era 10 chapter: E-15 (S-02), E-01 (S-11), E-14 (S-13), E-05 (S-14), E-60 (S-20)". Option (a) reads: "Each of the five gets an era 10 successor row (or, for Wales, a story) once its own condition is met".
- **What the files say instead.** `Successors.md` (row S-20, and line 19: "S-20 has no era 10 candidate in the sweep: it needs a named successor under Q11 (a)") and `Handover.md` ("no E-item continues it past 1906") replace the ruled successor with "none yet". They move S-20 under Q11.
- **Fix.** Record E-60 (the Church in Wales disestablished, 1920; E10S-5, WAIT) as S-20's ruled era 10 successor, a story. It waits on two things: a Welsh chapel voice, and the S-20 row itself, which is not yet on the tree (E10S-5 Review_Round1_Packs M8).
- **If the drafter disagrees.** A story about the Anglican church's disestablishment may be thought a poor continuation of Welsh nonconformity. If so, that is a change-order question for Mark, put as a question. It is not a "none yet".

**B4. Successors.md, Q11: every `gave rise to` edge is counted as a successor, so rows whose story stops at 1906 are left off.**
- **What holds.** I recomputed the list from the census. There are 62 era 9 entries with no kind. The edge types are as stated: continued as 122, gave rise to 101, influenced 207, argued against 174, in contact with 97, broke with 32, member of 3. No edge of any type runs from an era 10 row back into the 24 rows, and none of the 24 has a `broke with` edge to an era 10 row. The drafter missed no edge type, and the 24 rows are exactly what the stated rule gives.
- **Where the rule fails.** A `gave rise to` edge to an offshoot in another tradition is not a continuation of the row's own story. Q11 (a) aims at rows that "stop at 1906 with nothing after", "so no line ends in mid-story without a word". Two rows clearly fall under it:
  - VIII.34 `nineteenth-century-methodism` (1815-1906). Its only era 10 edge is "gave rise to" IX.4 `african-initiated-churches-harrist-aladura-zioni`. Methodism after 1906 has no row. E-116 names "Methodists" as one of the five Protestant families.
  - VIII.4 `the-holiness-movement` (1835-1906). Its only edge is "gave rise to" IX.1 Azusa (1906-1920s). The holiness churches after 1906 have no row.
- **Rows that should be judged and stated.**
  - VIII.51 `russian-evangelicals-stundists`: "gave rise to" IX.12, which starts in 1945. E-33 is the natural successor.
  - VIII.47 `alaskan-mission-herman-veniaminov`: "gave rise to" IX.48, which starts in 1970.
  - VIII.7, the missionary movement: "gave rise to" IX.5 and IX.26.
- **Fix.** Add VIII.34 (E-116) and VIII.4 (named, group F) to the list. Then check each `gave rise to`-only row and say whether it continues the row's story or only an offshoot. The disclaimer in section 4 of the file does not make up for a list that leaves out a major church family.

## Minor findings

**M1. E-17 dates the Melanesian synod meeting to the wrong year.**
- **The problem.** The pack says "25 October (year not on the line; the file is 1926)". The held line gives "Tuesday, October 25th". 25 October 1926 was a Monday. It was a Tuesday in 1921 and in 1927.
- **What the file shows.** Line 182 of the same file reads "MADE AT SIOTA, OCTOBER-NOVEMBER, 1921." The file's own Rights line also dates its closing note to 1924.
- **Fix.** Say the meeting was not in 1926. Give line 182 and the weekday as pointing to 1921, not settled.

**M2. E-17, section 4: the "two founding dates" are two events, not a disagreement.**
- The 1928 book says the promise of 1925 "has been taken as the date of the Foundation". The 1926 Log gives the formal constitution of the Brotherhood for work among the heathen on 23 May 1926. Both are Steward's.
- Call them a promise and a formal constitution, as E10S-5 M6 did for two reports.

**M3. E-21, section 4: the 1894 against 1895 point is framed wrongly.**
- **Burgess also gives 1894.** Burgess dates Rainisoalambo's conversion to 1894 himself: "This took place in 1894, within a short distance of the Soatanana mission station" (lines 6001-6002). His "Sunday, June 9, 1895" is "that first meeting" (6036-6040).
- **Where the sources actually differ.** Lagerheim-Björck has the small home meetings beginning in 1894 at Ambatoreni. So the sources agree on 1894 as the start, and differ only on when the first meeting took place.
- **A place is attached to the wrong line.** "At Soatanana" comes from the file's header note, not from line 6036.
- **Fix.** Cite 6001-6002 and restate the point.

**M4. Some "own finds" in section 4 are not disagreements (Q12).**
- E-22 (the pamphlet is partisan), E-32 (the 1914 article's land-hunger reading) and E-39 (one outside folklorist) are cautions about who is speaking, not two sources that disagree. Move them to section 5.
- E-35's Synod dates are a real difference. Both readings are [S], and both are listed in the record's evidence at line 1020.
- E-11's sentence "The married-priests dispute is a sourced point ..., not a contested claim" decides something the research step should decide. Drop it.
- No pack settles any of D1 to D12. D2, D6, D7 and D10 are carried as the record resolves or leaves them.

**M5. Some claims go beyond their quotes. The line range covers the words, but the quote stops short, so the word-for-word check does not reach the claim.**
- E-10 row 2: "Hutterites 49" is at line 9327, outside 9308-9326. Extend the range to 9327.
- E-10 row 3: "republished it as a household book" ("zum Hausbuche", line 102) is past the quote, which ends at line 96.
- E-13 row 2: "427 to 129" is at line 12028, after the quote's "(by".
- E-13 row 5: 1872, 1884 and 1906 are at lines 25662-25666, after the quote. Moore's dates should also be given as his.

**M6. E-15 row 4: the quote starts in the middle of a heading.**
- "FREE CHURCH OF SCOTLAND." is the end of "THE CHURCH OF SCOTLAND AND THE UNITED FREE CHURCH OF SCOTLAND" (lines 611-612). Quoted from line 612, it reads as the Free Church, not the United Free Church, which was the partner in 1929.
- Start the quote at 611.

**M7. E-16: the dating line is in the held file.**
- Romani Pontifices is dated at line 11454: "anno Domini millesimo nongentesimo vigesimo tertio, die vigesima prima mensis decembris".
- Cite it, and drop "the date is in the Library header, not on these lines".

**M8. E-06, section 3: two details are out of date or too strong.**
- "R7 unchecked at the time" is out of date. E10S-1 ran the NYPL check for Němec (1953) and Fabian (1949) and found no renewal. Both are lending-only, so there is nothing to vendor.
- "The rights rules do not let the Library hold the sources" is too strong for those two: they are out of reach, not barred.
- LINK still stands.

**M9. E-01, E-02 and E-117: the pack reopens a ruled placement.**
- E-117 is ruled (a), "Lines and one story inside the two church rows". The record names those rows as E-01 and E-02 (Merged_Record.md line 2413). The story's ruled home is therefore E-01.
- Naming IX.7 as an open alternative (E-01.md lines 8 and 53, Handover) turns a ruled placement back into an open one. Moving it would be a change order for Mark, as in E10S-5 M11.
- E-02 should also note that E-117's Latino Pentecostal lines are ruled into it, with nothing held.

**M10. Successors.md: two table rows need correcting, and the method text contradicts itself.**
- VIII.16 Christian Science: the State column reads "E-23: ENTER, 7 held lines". Christian Science has no row and no held line. Q4 (b) makes it a line, so name that line as its successor under Q11 (a).
- VIII.53: E-129 (the Apostolic Faith Mission, a Pentecostal body from 1908) does not continue the mission-founded churches. Keep E-130 and call E-129 a neighbour.
- The method text says rows "with an end before 1900 are left out". Yet VIII.18 (which ends in 1901) is called "Ended before 1906, left out". It is in fact left out because `living` is false. Make the two statements agree.

**M11. Handover.md: E-39 is ruled as a gap story, outside any row.**
- The Handover says E-30 and E-39 are each "a story under an existing row". E-39's ruled option is a gap story outside any row ("(a) A gap story on Beckwith 1929"). E-39.md says this correctly.

**M12. WE-H5_Pass.md: some witness descriptions need care.**
- **Jensen.** He gives the first of the addresses at the closing service ("I. Jesus Christ—Yesterday"), not "the closing address".
- **The Bohemian speaker.** He is named by the page head "270 | DR. SOUCEK" at line 14619, just before the cited range.
- **The Lausanne statement.** It is a joint statement of delegates from six churches, read by Prof. Choisy. Say "joint", not the Waldensian Church's own act.
- **The ECU Declaration.** Bell's lines name the English Church Union, not "Anglo-Catholics". Linking the ECU to the Anglo-Catholics is the pass's own step, so say so.
- **Salvation Army.** The Stockholm delegate line (2918-2920) can be added as a witness.

**M13. E-22 row 5: "by a member of the youth association" is not supported.**
- The file header says "Unnamed author". The prologue speaks as "nosotros" from the Catholic side. Nothing shows the writer was an A.C.J.M. member.
- Say "an unnamed writer of the Catholic side".

## What was confirmed

**States**

All other states agree with the ruled option, the record's condition and the held files:
- **ENTER.** These conditions are met by vendoring (E10S-1):
  - E-02: the 1916 minutes.
  - E-11: Ea semper in ASS 41.
  - E-12: the 1910 congress.
  - E-14: the 1906 pastoral in the 1913 volume.
  - E-16: Romani Pontifices in AAS 16. Koonammakkal (V-s) is the slight study, and the pack says it is slight.
  - E-17: Steward 1928.
  - E-39: Beckwith 1929, for the gap story only.

  E-05, E-10, E-13, E-15, E-20, E-21, E-22 and E-23 are ENTER under rulings with no unmet condition. E-05 rests on a held CC BY study, with its own text cite-and-link, and the pack says so.
- **LINK.** E-06, E-08 (Catholic row only), E-30 and E-34 meet the E10S-5 bar: ruled now, with every source of the ruled part cite-and-link.
- **WAIT.**
  - E-01 waits for one study. Its Chávez lines are carried with Chavez.md's limits.
  - E-03 and E-07 wait for a study.
  - E-04, E-09, E-19, E-27, E-28, E-29, E-32, E-33, E-35 and E-36 wait as ruled.
  - E-25 waits because the record's condition asks for sources "opened", and none is opened yet. Once opened they would make it LINK.
  - E-31's question was only whether Marshall counts as the study. Its statement of faith is still wanted, as the record says.
- **No held line.** E-04, E-06 and E-28 hold none, and each pack says so and what is wanted.

**Support**

Apart from M5, M6, M12 and M13, the opened lines carry their claims, and the witness descriptions are right. In particular:
- E-23: the First Presidency's 1909 statement, Rutherford's 1925 lines, and the Year Book's own voice ("the enemy").
- E-21: the Tananarive address, a translation of a text of the era.
- E-13: Bell's heading and his editorial note, kept apart from the Basis text.
- E-12: the invitation, signed "Смиренный Иннокентий", bishop of Nizhny Novgorod and Kostroma, at lines 101-102.

**Q2 census check**

No row for S-02, S-11, S-13, S-14 or S-20 is in release 65:
- VI.5 says "The tree has no Scottish church entry after 1650".
- VIII.29 names "the Catholic immigrant church in the United States" in one phrase.
- The Welsh rows stop at VII.10 (to 1815), with IX.2 the revival family.

The successors E-15, E-01, E-14 and E-05 are right. S-14's ruling (b) is Catholic Ireland rows, which matches E-05. For S-20, see B3.

**Q11 spot-checks**

The proposed successors for these rows are right or reasonable:
- VIII.5: E-115.
- VIII.22: E-27, whose overlaps name VIII.22.
- VIII.33: E-55 and E-121.
- VIII.52 and VIII.55: E-34. Its recommendation says "name the Melkites after 1911 so VIII.52 has a named successor".
- VIII.57: E-12, recommended "as the successor of VIII.57".
- VIII.61: E-35.

VIII.40's Chaldean side going to E-154 is right.

**Waldensians**

The census has IV.8, then V.16, then VI.10, linked by `continued as`. VI.10 is the era 7 row, 1532-1655, with no `continuesAs`. There is no era 8 or era 9 Waldensian row, so E-115's listing of them among "era 9 rows" rests on a row that does not exist. The drafter's finding is correct.

**Other bodies in the WE H-5 pass**

- Christadelphians: the only Library hits are Robert Roberts, 1876-1883.
- Moravians: the British Provincial Synod resolutions of 1921 and 1923 (Bell 6514-6549) are the church's own acts.
- Anglo-Catholics: the ECU Declaration (Bell 5322-5361) is a signed own text. Bell's note does give "3,715" signatories, at line 5331.

**Q12 and invention**

- No pack builds or settles a contested_claim record. The named records are carried as needed: Stepinac and Tiso, Spain, Iran 1994, REMHI, D2, D10 and D12.
- Nothing else is invented, apart from B2's unsupported sentence and M13. The Brousa trial's "1928" is the record's own date (Merged_Record.md line 1023).
- quotes.json holds 161 entries, and the per-item counts match the index (143 in the packs, plus 18 for E-115).

## Verdict

**Revise.**
- **B1 to B3** are text fixes in WE-H5_Pass.md, E-18, Successors.md and Handover.md.
- **B2** also needs Section A read on the vendored Maryawita serial before E-18 can stand as ENTER.
- **B4** is an extension of the Q11 list.
- **The minor findings** can be fixed in the same pass.

After the revision, a targeted recheck of the changed files is enough.
