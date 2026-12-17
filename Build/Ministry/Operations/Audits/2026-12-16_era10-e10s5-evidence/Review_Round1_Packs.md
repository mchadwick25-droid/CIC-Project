# E10S-5 evidence packs: review round 1 (story and gap-story packs)

2026-12-16. Independent Opus review. No model API calls. Scope: the 43 packs of kind "Story inside a tradition" and "Gap story" (E-24, E-26, E-47 to E-78, E-80 to E-85, E-87, E-88, E-102). E-89 to E-98 are another reviewer's. The scripts have already matched every quote to its file word for word, so this review checks what they cannot check: each item's state, whether the cited lines support each claim, dates, the drafter's corrections, and anything invented.

Read against: `Outcomes.json`, `Merged_Record.md` (sections 3 B and C, section 5, Q5 to Q7), `E10S-1_Intake_Record.md`, `Handover.md`, the region follow-ups (`passes/*/Online_Followup.md`), `Engine/steps/research.md`, `cic-website/data/world-census.json`, the eras 7-9 sweep's `Outcomes.json`, and the Library files at the lines each pack cites.

**Packs checked: 43.** Every pack's ruled option and state was checked against `Outcomes.json` and the merged record. For each ENTER pack, at least three held lines were opened in their files, with the lines around them, or every line where a pack holds five or fewer. The packs in scope hold 172 lines in all; no total of lines opened was kept. All four corrections the drafter makes to the merged record were re-opened.

## Blocking findings

**B1. The seven items whose sources are cite-and-link only are marked WAIT. That turns Mark's "now" into "never", and Q6 (b) does not support it.** Packs: E-50, E-57, E-58, E-59, E-62, E-83, E-84 (the drafter's open point).
- What was ruled. `Outcomes.json`: E-62 "(a) Add the story now, cite-and-link"; E-83 "(a) A gap story now, cite-and-link."; E-84 "(a) A gap story now." The merged record shows that Mark ruled knowing the sources were link-only. Its "Online follow-up" lines read "Condition met (cite-and-link)" (E-62, Merged_Record.md line 174), "Ready as a gap story, cite-and-link" (E-83, line 200), "Condition met" (E-50 and E-84) and "Sourced" (E-59). It recommends "Add as cite-and-link" for E-57 and E-58.
- Why Q6 (b) does not cover these items. Q6 (Merged_Record.md lines 2707-2711) is about "conditions met only once vendored", and its reason is "vendoring first keeps that step whole". E10S-1 has since recorded every one of these sources as "Named by the follow-ups and not vendored … 'Cite and link' means the Library's rights rules do not let it be held" (E10S-1_Intake_Record.md lines 87-109). No future intake can clear the wait. Each pack's line "Wanted before the ruling can be carried out" (for example E-62.md line 25, E-83.md line 25, E-84.md line 21) sets a condition that the ruling did not set and that cannot be met. Q5's ruling also accepts cite-and-link as meeting a condition ("LA-02 is met, as cite-and-link (E-22)", Merged_Record.md line 2705). Changing a ruled "now" into a hold is a change order, so Mark has to make it; a pack's state cannot.
- The rule is not applied the same way everywhere. E-49 is ruled the same way ("one story, cite-and-link, limits said", E-49.md line 8), and its 1937 half rests on cite-and-link sources only (E-49.md lines 27-37). Yet it is marked ENTER, because one poor-OCR file carries its 1941 half.
- ENTER is not simply right either. The research step copies "the source's own lines word for word, with the file and lines" (`Engine/steps/research.md` step 3), and CLAUDE.md requires every quote to be re-verified against the vendored file. Four of these packs (E-50, E-58, E-59, E-84) hold no line at all.
- Fix: give these items their own state in `index.md` (line 3 defines only ENTER, WAIT and NOT E10S-5), for example "RULED NOW, cite-and-link, nothing held". Apply it to E-49's 1937 half too. Put one question to Mark: how does the Brief Engine tell a story whose sources the Library may not hold, and how are its quotes verified? This is a methodology question, so it goes to Mark under CLAUDE.md. Neither the packs nor the research step should settle it.

**B2. E-87 says the follow-up opened Strate (2011). It did not.** E-87.md lines 30-32 list "Strate, An Uncivil State of Affairs, JSEAS 42.1 (2011) 59-87" under "Cite-and-link sources the follow-up opened". The AP follow-up says "AP-11: Strate 2011 (JSEAS, behind a paywall; not tried further)" (`passes/AP/Online_Followup.md` line 61), and the merged record's E-87 entry says "Not reached by the follow-up". The pack reports an opening that never happened, and the ruling ("gap story after one study") depends on exactly that study. Fix: move Strate under "Not held", as named and not opened (paywalled).

**B3. E-69's caution misreads the Coptic Patriarch's encyclical.** E-69.md line 36 says "the encyclical objects to the place, not the Congress, and blesses its promoters", and that the pass's reading is "superseded". At lines 1323-1343 the Patriarch is uneasy that "a Council as aforesaid held by a portion of the Coptic people, in a town such as is Assiout" might be misread. He counsels his sons "to take thought about the things of the Copts in some other way than this, whereby a great assemblage of persons will be drawn to such a town". That counsel is against the assembly as planned, not only against its place. "Not the Congress" goes beyond the words and would lead a brief to say the Patriarch did not oppose the Congress. Fix: say only what the lines say. He is glad to see his sons drawn together for the common weal (lines 1320-1322). He is uneasy at a council of part of the people held in a town like Assiut (1323-1328). He counsels another way (1331-1338). He asks God to help them (1347-1349). Neither the pass's reading nor the drafter's should be written as settled.

## Minor findings

**M1. E-49, row 1 (E-49.md line 15).** Line 62 is the OSS editor's framing ("In the third of his series of sermons, … on August … said:"), not Galen's words. The witness column should read "OSS editorial note", not "an English translation of his own voice".

**M2. In three rows the claim says more than the quote shows.** The cited lines carry the claim, but the quote stops short. E-53 row 6 (E-53.md line 20): the quote ends "réponse de Votre Eminence" (line 21398); "au groupe des jeunes catholiques qui l'ont interrogée au sujet de VAction Francaise" is at line 21399. E-54 row 5 (E-54.md line 19): the quote ends at "passé la Manche" (17589); the "atmosphere d'agitation factice" is at 17592-17593 and "Je vous dirai les faits, a l'effet de les rétablir" at 17596-17597. E-61 row 1 and Dates (E-61.md lines 15 and 22): "28 April" is given at lines 7440-7451, but line 7451 ends "28th day of" and "April, 1933" is at line 7452. Extend each quote or line range.

**M3. E-47, Dates (E-47.md line 26).** "30 January 1925 (… lines 305-312)": lines 311-312 print "January 30th" with no year. As the pack already does for Smyrna, say that 1925 comes from the March 1925 issue.

**M4. E-70, Dates (E-70.md line 22).** "June 1913": the held lines say only "in June". The year is in the same file, in "A Missionary Survey of the Year 1913" (line 87) and in "held at Kikuyu in June, 1913" (line 52071). Cite those lines.

**M5. E-56, Caution (E-56.md line 34).** "…the beginning of 1928 …, not 1927": the held line also places the conference "between the English and Russian Christmas festivals" (lines 3511-3513), that is, between 25 December and 7 January. "The beginning of this year" points to January 1928, but the lines do not rule out a start in late December 1927. Give the words and leave the record's 1927-28 span as it is.

**M6. E-63, two points.**
- The held lines differ on how many were sentenced to death: "Eleven persons … have been sentenced to death" (lines 9204-9208) against "six of the ten death sentences" (line 3247). The pack does not flag this.
- The pack calls the Riga Courier report and Mr Ch.'s report contradictory (E-63.md lines 17 and 34). On the lines, they are not: one says he was alive on 2 September, the other gives the execution. Call them two reports.

**M7. E-64, witness (E-64.md line 15).** "Protodeacon-priest A. Vvedensky": the Library header reads "Прот. А. Введенский", an archpriest, and the title leaf styles him deputy chairman of the Высшее церковное управление (header line 2). Correct the title.

**M8. E-60 (E-60.md lines 8 and 35). The S-20 row is not on the tree.** `cic-website/data/world-census.json` has no Welsh nonconformity row. Its Welsh rows are british-welsh-christianity (era 3), medieval-welsh-christianity (era 4), the-welsh-revival-tradition (era 8, 1735-1815) and the 1904-07 revival family (era 10). S-20 was ruled a row on 2026-12-04 (eras 7-9 sweep `Outcomes.json`, S-20, "(a) Inside the row") but has not been built. E-60 therefore waits on two things, a Welsh chapel voice and the S-20 row itself, and the pack should name both instead of "check before entry". The WAIT state itself is right.

**M9. E-83 (E-83.md line 25)** says "the church site refused scripts". That was the pass's state. The follow-up read the PCT texts on pct.org.tw (`passes/AP/Online_Followup.md` lines 28-31 and 70: "Not needed, since the PCT texts were read on the church's own site"). Handover caution: use the follow-up's states.

**M10. E-67's corrections are right on the file, but the wording blames the record.** E-67.md lines 15-16 say the record's lines "19-20" and "152" are 30-32 and 162. That is correct for the Library file. But the record cites the archive.org item's own lines ("archive.org ldpd_10987318_000"), and the file header says "A host line number plus 11 gives this file's line". So 19-20 against 30-32 is the offset, not an error. 152 against 162 is the offset less one. Word these as offsets.

**M11. E-61, Caution (E-61.md line 34).** "Whether this story sits on VIII.15 or on the E-23 row should be agreed with E10S-6." The ruled placement is VIII.15. Moving it would be a change order for Mark, not something two threads agree between them. ENTER under (a) is right: Q4 is ruled (b), which meets the record's condition "once the register question (Q4) is ruled".

**M12. E-62, row 1 witness (E-62.md line 17).** John Hope is named in the file as "President of Morehouse College, Atlanta, Georgia" (lines 245-246). "An outside-written report" is the wrong description for a Black educator writing on the Black church. Call it "John Hope, 1928, a report for the IMC".

**M13. E-70 understates what the file holds (E-70.md lines 18, 27 and 32).** The pack says that Weston's charge "was not found in the lines read" and that "the 'controversy' rests here on the Archbishop's reference and a bibliography". The file holds more:
- Row 3's own sentence begins two lines before its quote. Lines 22599-22602 read: "The Times of February 10th contains the text of the Archbishop of Canterbury's reply to the formal charges brought by the Bishop of Zanzibar against the Bishops of Uganda and Mombasa for their action at Kikuyu."
- Footnote 2 of the survey reads: "The Bishop of Zanzibar has issued a pamphlet entitled Ecclesia Anglicana : For what does she stand? (Longmans), in which he maintains that the conference has brought the Church of England to the parting of the ways" (lines 3423-3426). It also gives the Bishop of Winchester's challenge in the Scotsman of 28 August 1913 (lines 3420-3422).
- The word "heresy" is not on these lines. The charges and the pamphlet are.

Fix: quote 22599-22604 and 3420-3426, and correct the caution and the "Not held" entry.

## What was confirmed

- **States.** Every other state agrees with the ruled option and the held files. WAIT is right for E-60 (ruling (a) placed it on a row, S-20, not yet on the tree, and the record's condition "Add once one Welsh chapel voice is opened" is unmet; see M8), E-66 ("wait"), E-72 ("later … 1916 Commission report first"), E-73 ("hold for the 1925 Commission report"), E-87 ("after one study"; see B2) and E-88 ("hold with EM-06"). ENTER is right for E-61 (Q4 ruled) and E-102 (Q7 (a), and the NYPL check run in E10S-1, intake record line 23).
- **Support.** In the sampled rows, the words carry the claims, apart from M1, M2 and B3. Witness descriptions are right, apart from M1, M7 and M12. The short quotes are each backed by their line: E-60 line 28 holds the whole of section 1, so "shall cease to be established by law" stands with "six months … not being more than twelve months" on the same line. E-51 line 1173, E-52 line 658, E-53 line 33146, E-74 line 231, E-80 line 29773 and E-85 line 750 are headings, date lines or divisions that show exactly what their claims say. E-68 line 6951 is noted as an OCR reading.
- **Dates.** No pack settles a disagreement from D1 to D12: D1 (E-74), D8 (E-49), D11 (E-47) and D12 (E-88) are each left open. The only dates stated beyond what the held lines give are those in M2 to M5.
- **Corrections.**
  - E-48: line 7222 is the Diarium note, and the treaty text begins at 12876-12879. Confirmed.
  - E-65: line 1477 of the June 1927 issue is on the Valaam monastery, and line 1560 of the October 1922 issue is Meletios's sign-off. Confirmed.
  - E-73: the Round Table names "Bulhoek" (lines 10811, 10845, 10879), "Enoch" (10828), "Empire Day" (10811) and "May 24" (10880); "Mgijima" is not in the file. Confirmed.
  - E-67: confirmed as file lines (see M10).
  - E-69: the encyclical is at lines 1313-1351. Confirmed.
- **Nothing invented** beyond B2. The cite-and-link details given for E-49, E-50, E-57, E-58, E-59, E-62, E-83 and E-84 match the WE, NA, AP and EM follow-ups line for line. The absence statement in E-50 holds: the two Bell volumes mention "bomb" only as "Bombay", plus one general line at 16079.

## Verdict

**Revise.** B1 needs a decision from Mark, so it should go to him as one question, not be settled in the revision. B2 and B3 are text fixes in E-87 and E-69. The minor findings can be fixed in the same pass, and a targeted recheck of the changed packs is enough after that.
