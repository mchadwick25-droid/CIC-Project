# Era 10 sweep, online follow-up: Africa (AF)

Method, 2026-12-11: each item was opened raw (curl to archive.org djvu.txt, journal PDFs through pdftotext, HTML stripped to text) and saved under `downloads/` in this folder, or opened in place in `cic/texts/`. Then it was checked with grep -n. Exact lines are in `vclaims.tsv`; all 40 quotes there were checked by script against their lines. No search snippet or catalogue record is counted as read. Nothing was vendored or committed, and no model API was called.

| Candidate | Item | Old state | New state | Source and location | What it changes |
|---|---|---|---|---|---|
| AF-01 | Ojo, *The End-Time Army* (2006) | [S] | [S] (found, not openable) | archive.org `endtimearmychari0000ojom`: lending only; djvu.txt returns 401 | Nothing. The book exists on a loan shelf. A person can borrow it. |
| AF-01 | Kalu, *African Pentecostalism* (2008) | [S] | [S] (found, not openable) | archive.org `africanpentecost0000kalu`: access-restricted | Nothing. |
| AF-01 | Asamoah-Gyadu, *African Charismatics* (2005) | [S] | [S] (not found open) | archive.org has only his 2013 book, on loan; JSTOR `j.ctv1ddcnfx` gives a bot check; Birmingham eTheses search did not list his 2000 thesis | Nothing. |
| AF-01 | Marshall, *Political Spiritualities* (2009) | [S] | [S] (not found) | archive.org creator search for Marshall, Ruth: no copy | Nothing. |
| AF-01 | Deeper Life founding (1973 Bible study) | [S] | V-s | DACB, "Kumuyi, Abiodun" (Ogunewu, received 2012), dacb.org, `downloads/web/dacb_kumuyi.txt` l.99: "one of the privileged fifteen people with whom the Bible Study group started in 1973" | Gives a study for one founding date. It is not an own founding text. |
| AF-01 | An own dated founding text (Deeper Life, Winners, CGM, ICGC) | [S] | [S] (not found) | dclm.org/about/ opened: own voice, but it has no dates and no founding document. Oyedepo 1986, Otabil 1991 and 2002 are on archive.org on loan only. Idahosa items are undated audio uploads. faithtabernacle.org.ng and icgcglobal.org did not answer | The "enter once" condition (two own dated founding texts) is **not met**. |
| AF-12 | Founded 1908 by Lake and Hezmalhalch | [S] | V-s | Nel 2019, *Tydskrif vir Geesteswetenskappe* 59:2, `downloads/tvg59.txt` l.56; Morton 2016, *Studia Historiae Ecclesiasticae*, `downloads/letwaba.txt` l.119 ("formed the AFM in May 1908") | The beginning is now resting on two opened studies. |
| AF-12 | Burger's Afrikaans history: title and year | [S] (in conflict) | V-s (the conflict is confirmed, not settled) | 1987 in Nel 2019 l.697 and in Nel 2014 (*In die Skriflig*) l.715, where it has a different title, "Die geskiedenis van die Apostoliese Geloof Sending…". 1988 in Horn (ICLRS paper) l.197 and in Nel 2023 (*Verbum et Ecclesia*) l.635. The publisher is Evangelie Uitgewers, Johannesburg or Braamfontein | C5's "settle Burger's title and year" is **not met**. The same author, Nel, uses both years. Only the title page can settle it. |
| AF-12 | Anderson, *Zion and Pentecost* (2000) | [S] | V-s for its citation only; [S] for its content | Kgatle 2021, SHE 47:3, `downloads/she8015.txt` l.411 (full title, Pretoria, Unisa Press) and l.51 (his use of it). No open copy was found (archive.org title search; web) | C5's "verify Anderson 2000" is met only for the bibliographic details. The book itself has not been opened. |
| AF-12 | An AFM own text of 1908 to 1930 (Lake's letters; *The Comforter*) | [S] | [S] (not found) | archive.org: no *Confidence*, *Comforter*, *Upper Room* or *Bridegroom's Messenger*. *Latter Rain Evangel*, Jan 1909, was opened and has nothing on the AFM (only "a missionary from South Africa" heard Zulu tongues, l.1687). pentecostalarchives.org returned 403. Lindsay 1972 is lending only (401) | Not met. Morton cites Lake, "Letter from Bro. J. G. Lake", *Confidence* 2:8 (1909) p.185, and Lake in *Comforter* 1:4 (1911). These are the precise wants. |
| AF-03 | A Malagasy own-voice text | [S] (none held) | **V, in translation, already held in the Library** | IRM 9 (1920), F. H. Hawkins, "The Centenary of Missions in Madagascar", `cic/texts/international-review-of-missions_v9_1920.txt` l.36591-36606: the address of "the pastors of the commune of Tananarive" to the 1913 deputations: "We want you to know that we earnestly desire our churches to become independent…" (l.36596). Same article: the LMS, Friends and Paris churches have been "united in a six-monthly meeting (Isan-enim-bolana)" since 1868 (l.36580) | The first own-voice Malagasy words of the era. They are an English extract printed by a mission writer. They are not in Malagasy. |
| AF-03 | An own-voice letter of the Fifohazana | none | V (German translation) | *Allgemeine Missions-Zeitschrift* 31 (1904), Kopp, "Eine Erweckung auf Madagaskar" (l.8765-8766). A letter of the "apostles" to Rainisoalambo and Meeg "datiert aus Molaho, 13. November 1901" (l.9075), signed "Das ſagen Rainitiaray und Jeremiaſy." (l.9136). It is translated from *Norsk Missionstidende*, Feb 1902. archive.org `allgemeinemissio0031unse`, `downloads/mg/` | The revival's own voice (two of its preachers) is now opened. It is printed 1904, inside reach. |
| AF-03 | Rainisoalambo and Soatanana, 1894 | [S] | V (outside witnesses, in conflict on the first meeting) | Lagerheim-Björck, *Den Norska Madagaskar-missionen* (Uppsala 1905) l.894-896: "år 1894 … började i Ambatoreni". Burgess, *Zanahary in South Madagascar* (Minneapolis 1932) l.6025: the first meeting was "Sunday, June 9, 1895" | Gives the beginning, with a stated conflict: 1894 for the beginning; 9 June 1895 for the anniversary meeting. |
| AF-03 | Other Malagasy own voice | none | V (English translation) | Sibree, *Fifty Years in Madagascar* (1924) l.10709-10741: a prison letter of the pastor Ravelojaona | A second own-voice Malagasy text. It is not about the revival. |
| AF-03 | LMS notice of the revival | none | V | LMS *Chronicle* 1902, l.31672-31691: a notice of a Norwegian article on "the recent revival in Madagascar" | Confirms that the LMS knew of the revival in 1902. |
| AF-03 | Holder Rich, ed., *The Fifohazana* (2008) | [S] | [S] (not found) | archive.org title search for "fifohazana" or "Madagascar's indigenous Christian" found no copy | Nothing. |
| AF-03 | Couve, "Co-operation in Madagascar" (IRM 1914), body | V (title only) | V | `international-review-of-missions_v3_1914.txt` l.19885-20100: the 1913 deputations (l.20053); Couve presided at the October conference (l.20091) | Body read. |
| AF-03 | IRM 10 (1921), l.37676, "The Centenary of Missions in Madagascar" | V (heading only) | **Corrected**: an index entry | The line is in the volume's index: "F. H. Hawkins. '20 (iv) 570-80" (l.37677). The article itself is IRM 9 (1920), l.36225 onward | The pass mislabelled it a notice. The real article holds the own-voice address above. |
| AF-04 | Bazin, *Charles de Foucauld* (1921, French) | [S] | V | archive.org `charlesdefoucau00bazi` (Plon-Nourrit 1921), l.20650: "massacré à Tamanrasset, le 1er décembre 1916". The English of 1923 also exists open (`charlesdefoucaul00bazi`, Benziger, New York) | C10's source (Bazin 1921) is now found and open, inside reach. The condition becomes met once the Library vendors it. |
| AF-07 | Bishop of Assiout's opening address | V (header only) | V | Mikhail 1911, l.1197-1214 ("Dear and Blessed Children…") | Read. |
| AF-07 | Patriarch's encyclical | V (header only) | V, with a correction | Mikhail 1911, l.1313-1351. The header puts it at 1262-1352, but 1262-1311 is the *Egyptian Gazette* leader. The encyclical objects to Assiut as the place: "absolutely confined to the place" (Mikhail, l.1354) | Telling it as "against the Congress" overstates the text. It counsels another way and blesses the promoters. |
| AF-07 | Manassa Yuhanna (1924) | V (held; not opened) | Opened; [S] for content | `manassa-yuhanna_…_1924.txt`: the lay council at l.22854 onward (Butrus Pasha); grep for مؤتمر (congress) finds nothing; the OCR is too poor to quote | Held, V by file only. It does not attest the 1911 Congress by grep. |
| AF-07 | IRM 8 (1919), "The Copts in Egypt", l.6974 | V (heading only) | V, corrected | This is a review of S. H. Leeder, *Modern Sons of the Pharaohs* (1918), not an article | Kind of item corrected. |
| AF-05 | Tucker, Mboga | V (located) | V | Tucker 1908 v.2: Apolo's arrest on a murder charge (l.6670); "while in prison he taught his fellow prisoners to read" (l.6699) | Body read. |
| AF-06 | Christian East "Braid" hits | [S] | V (false hits) | All three are "upbraid" (CE 1923 l.3309; 1926 l.3475; 1927 l.2707) | Drop them. |
| AF-16 | Le Zoute body lines | V (header only) | V | Smith 1926: Dube's words l.1839-1860; "RECOMMENDATIONS AND RESOLUTIONS" l.5372; "Rev. John Dube, Ohlange Institution, Natal." l.9624 | The story can be read from the text. |
| AF-20 | Schweitzer's two Quest files | V (held; not opened) | V (title pages) | Quest 1911 l.56; Von Reimarus 1906 l.159 (Privatdozent, Strassburg) | Held and opened. |
| AF-20 | *On the Edge of the Primeval Forest* (1922) | [S] | V | archive.org `cu31924029349788` (A. & C. Black, London 1922), l.359: "At the beginning of 1913 I graduated as M.D." Lambarene, July 1913 (l.640) | The want is now findable and inside reach. |
| AF-17 | Smith, *Aggrey of Africa* (1929) | [S] | V | archive.org `aggreyofafricast0000edwi` (Doubleday, Doran, New York; "First published May, 1929", l.177); the biographical table has "Died at New York" (l.703) and Achimota throughout | The source the Who scan waits on is open and inside reach. The death year sits in the table; it was not read off one line. |
| AF-11 | A non-opponent source for Bulhoek | [S] | V (another outside witness) | *The Round Table* 11:44 (Sept 1921), l.10668 (a commission after "the tragedy at Bulhoek"), l.10860-10869 ("the calamity of May 24") | A settler-side account. The pass's hold (victims not told only in opponents' words) is **not met**. |
| AF-21 | The 1971 Open Letter | [S] | [S] | archive.org: *Church and Liberation in Namibia*, *A Voice of the Voiceless* (1979) are lending only | Nothing. |
| AF-08 | Hastings 1994; Sundkler and Steed 2000 | [S] | [S] (found, lending) | archive.org `churchinafrica140000hast`, `bwb_p9-brj-089` (not opened) | Nothing. |

## Per candidate

**AF-01 (African charismatics).** The condition is not met. No own dated founding text was found that a script can open. Two of the four studies (Ojo 2006, Kalu 2008) are on archive.org, but only on loan. The other two were not found open. One founding date (the Bible study of 1973, with fifteen people) is now V-s from DACB. The kind stays 6 and recommendation (a) is unchanged. A person can borrow Ojo and Kalu to raise them to V-s. The wants are the founding texts, which are cite-and-link.

**AF-12 (Apostolic Faith Mission).** Partly strengthened. Founding in 1908 by Lake and Hezmalhalch is now V-s (Nel 2019; Morton 2016). Anderson 2000 is V-s for its citation only. The Burger conflict is confirmed, not settled. Opened studies give 1987 and 1988, and two titles, sometimes from the same author. So C5 is still not met. The kind stays 6 and the recommendation is unchanged. The wants are now exact: Lake's letter in *Confidence* 2:8 (1909), p.185; *Comforter* 1:4 (1911); and Burger's title page.

**AF-03 (Madagascar).** This is the main change. The Library already holds a Malagasy own-voice text: the Tananarive pastors' address of 1913, printed in IRM 1920, in English. The pass did not see it because it opened the index entry, not the article. Online, a letter of the Fifohazana's own "apostles" (Molaho, 13 November 1901) was opened in German translation (AMZ 1904), inside reach. Dated outside accounts of the beginning were also opened (1905; 1932). C6 asked for "a Malagasy own-voice source". Translated own-voice texts now exist, one held and one findable. None is in the Malagasy language. Whether translation satisfies C6 is Mark's call. The recommendation changes from (a) to a new question: enter as VIII.42's successor now on the held 1913 address, and vendor AMZ 1904? Or keep holding for a Malagasy-language print?

**AF-04 (Foucauld).** Bazin 1921 is open on archive.org (and the 1923 English). C10's sourcing step can be done by vendoring it. The Who proposal is strengthened.

**AF-07, AF-16, AF-20, AF-05.** Their "header only" items are now V from the text, with two corrections: the encyclical's line range and tenor, and the 1919 IRM item is a review. The recommendations are unchanged. For AF-07, the story should say the Patriarch objected to the place.

**AF-17.** Smith 1929 is open. The Who scan can now run on it. **AF-11.** Still held: the new witness is settler-side.

## Not reached
AF-02 (no sources sought for the eight people), AF-09 Kikuyu 1913 (Weston's pamphlet), AF-10 the 1916 Nyasaland Commission report and Shepperson and Price, AF-13, AF-14, AF-15, AF-18, AF-19, AF-22, the Church Missionary Review 1916 (AF-06).

## Not found (where looked)
- Own dated founding texts of Deeper Life, Winners' Chapel, Church of God Mission, ICGC: archive.org creator searches (Kumuyi, Idahosa, Oyedepo, Otabil); dclm.org; faithtabernacle.org.ng (404); icgcglobal.org (no answer).
- Asamoah-Gyadu 2005; Marshall 2009; Anderson 2000; Holder Rich 2008: archive.org title and creator searches; web search; JSTOR (bot check); Birmingham eTheses.
- *Confidence*, *The Comforter*, *Upper Room*, *Bridegroom's Messenger*: archive.org title searches; full-text search for Hezmalhalch and "Brother Lake" Johannesburg; pentecostalarchives.org (403).
- A Malagasy-language revival text: archive.org language:mlg 1895-1935 (dictionaries and one 1908 history only); full-text search "ny fifohazana", Rainitiaray, Ankaramalaza; Gallica SRU (browser check, 403); HathiTrust (403).
- R7 renewal check for Burgess 1932 (US): **could not check**. Stanford's renewal database answered with a bot-check page. NYPL cce-renewals on GitHub returned 403 or 404 (raw, codeload and API). Treat Burgess as cite-and-link until checked.

## Corrections to the pass
1. AF-03 evidence 3: IRM 10 (1921) l.37676 is an index entry. The article is IRM 9 (1920) l.36225 onward, and it contains the Tananarive pastors' own-voice address (l.36591-36606). So "Library lacks: any Malagasy text" should read "holds one own-voice extract in English (1913, printed 1920)".
2. AF-07 evidence 2: the encyclical is at l.1313-1351, not 1262-1352. It objects to the place, not to the Congress as such. The Library header carries the same error. Flag it for the Library thread, since this is a live file.
3. AF-07 evidence 3: IRM 1919 l.6974 is a book review (Leeder 1918).
4. AF-06 evidence 3: the Christian East "Braid" hits are "upbraid". Remove them.
5. AF-12 evidence 3: Burger's conflict is wider than "title and year": the title varies too (Nel 2014).
6. Quality_Check finding 2, corrected states: Schweitzer files, Le Zoute lines, Mikhail address and encyclical, Couve, and Tucker are now V from the text. Manassa Yuhanna stays "[S] for content; held (V by file)".

## Coordinator spot-check (2026-12-11)

The coordinating session re-opened these items itself, raw, from the host (not from the follow-up's saved copies), and found each detail at the cited line or on the cited page. Result: 7 of 7 confirmed, none wrong.

- Burgess 1932 (zanaharyinsouthm00burg), l.6025: "June 9, 1895, Rainisoalambo".
- Bazin 1921 (charlesdefoucau00bazi), l.20650: "massacré à Tamanrasset".
- *The Round Table*, Sept 1921 (sim_round-table_1921-09_11_44), l.10668: "tragedy at Bulhoek".
- *Allgemeine Missions-Zeitschrift* 31 (allgemeinemissio0031unse), l.9075: "Molaho, 13. November 1901".
- IRM 9, 1920 (Library file), l.36580 and 36591-36593: Isan-enim-bolana; the Tananarive pastors' address.
- Mikhail 1911 (Library file), l.1313 and 1351: the encyclical's opening and signature (confirms the corrected range).
- DACB, Kumuyi: "privileged fifteen people" ... 1973.
