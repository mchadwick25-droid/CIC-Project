# Review, round 1 of 3: the twelve LINK items on the tree (2026-12-17)

Reviewer: independent Opus, round 1. Scope: `Lines.md`, `Placements.md`, `Record.md`, `Contested_Claims.json` in this folder; the packs under `2026-12-16_era10-e10s5-evidence/packs/` and `2026-12-17_era10-e10s6-evidence/packs/`; `Successors.md`; `git diff main` of `cic-website/data/world-census.json`, `cft-website/index.html` and `Build/tools/generate_tree_pages.test.mjs`.

## How the pages were checked

A Bash `curl` of all the pages was refused by the session's permission layer, so every page was re-read with the session's web fetch tool on 2026-12-17. That is a second, independent read: the hand used `curl` and saved copies; this review used a separate fetch. Two PDFs (Vlček and the Murphy overview) were fetched by the tool and turned into text here with `pdftotext`. Every line below was checked against what came back. For the Maronite preface sentence used as the edge quote, the tool returned the first 120 characters. The rest of the sentence was matched against the hand's saved page, so that one quote has a single full read plus a partial one.

Commands run:
- `node tools/validate-census.mjs --skip-quotes cic-website/data/world-census.json`: 631 movements, 738 edges, 0 errors, 4 warnings (the four existing shortName warnings).
- `node --test Build/tools/generate_tree_pages.test.mjs`: 68 tests, 68 pass, 0 fail.

## Line-by-line fidelity

| Item | Result |
|---|---|
| E-49, both lines | Holds. Para. 3 (1933 talks, Reich proposal, "many and grave misgivings", sparing the faithful) and para. 8 ("Whoever exalts race...", "divinizes them to an idolatrous level", "far from the true faith in God") and "Given at the Vatican on Passion Sunday, March 14, 1937" are on the page. |
| E-50 | Holds. "HL Deb 09 February 1944 vol 130 cc737-55", the notice, the Berlin sentence and "The policy is obliteration, openly acknowledged. That is not a justifiable act of war." are on the page. The page never names Bell; it uses only "THE LORD BISHOP OF CHICHESTER". The visible line and headline say "the Bishop of Chichester". Bell appears only in the note, and there as an inference from the see. The flagged call holds (wording point at M4). |
| E-58 | Holds. The fetch tool returned the title, "[5th November 1993]", the long title and s. 1(1)-(2), exactly as quoted. The line is now confirmed by two separate reads. The bot check on `curl` affects only how the page was reached, not what it says, so it is no reason to drop the line. |
| E-57 | Holds (addressees, para. 14, "Given at St. Peter's, Rome, on the 25th day of July ... 1968"). |
| E-62 | Holds on the date. The Date field reads "November 14, 1956 ?", with the "?" linked to the editors' method page. The line claims nothing about 5 December 1955, and its note says the 1955 start is not in the line. The flagged call holds. The headnote also supports the note's "after the Supreme Court's ruling": a reporter told King on 13 November that the Court had affirmed Browder v. Gayle. One loose paraphrase is at M3. |
| E-30, Gerardi line | Holds. Vol. 1: "El 26 de abril pasado, dos días después de haber presentado en la Catedral Metropolitana ... monseñor Juan Gerardi, fue brutalmente asesinado"; "La impunidad que, hasta ahora, ha rodeado el asesinato"; "en su discurso del 24 de abril de 1998". The note says the year comes from the speech date. The translation is marked ours. |
| E-30, genocide line | Holds as to words. Vol. 4: "tienen ciertas características genocidas", "El análisis de la intencionalidad ...", "No obstante lo limitado de esta definición". The Amnesty footnote reads "no tenían una política de arrasar la tierra, sino de arrasar comunistas". The line is marked Contested. See M2 and M5 for wording. |
| E-06, Acerrimo moerore | Holds. The Latin opening, "hoc contra Ecclesiae iura facinus" and "die II mensis Ianuarii" are on the page. The Italian page title, quoted in the note, matches the Italian page: "Lettera agli Arcivescovi e Vescovi dell'Ungheria in occasione dell'arresto del Cardinale Mindszenty, Arcivescovo di Strigonia, da parte delle autorità ungheresi (2 gennaio 1949)". The English is marked ours. |
| E-06, Vlček, 13-14 April 1950 | Holds. In pdftotext lines 8-11: the KSČ central committee, the night of 13 to 14 April 1950, StB, SNB and the People's Militia, deportation "do soustřeďovacích táborů". At line 270: "219 klášterů a dotkla se 2376 řeholníků". The PDF metadata gives "Securitas Imperii 19 (02/2011)". |
| E-06, Vlček, 8 June 1950 | Holds as a line (pdftotext lines 450-454): about 1,000 religious, men and women, the "tajným příkazem" of the interior minister, police and militia in southern Hungary, "První etapa". The headline above it does not hold (B1). |
| E-34, Hoyek | Holds. The archive.org full text (freely downloadable, not lending-only) has "A Monsieur Clemenceau / President du Conseil", "Je suis Patriarche du Liban", the populations sending him to Paris, the signature "Elie Hoyek / Patriarche du Liban", and the title page "President de la Delegation Libanaise au Congres de la Paix a Paris 1919". The letter carries no date, and the note says so. |
| E-34, synod lines | Hold. Fatqa, June 2003, Sfeir presiding, other churches and "Muslim sects", "some three-hundred persons"; October 2004 reading and vote; September 2005, three texts revised and voted by correspondence, approval by Patriarch and Synod; "The concluding synodal Mass of June 11, 2006"; "twenty-three texts"; Bechara signs as Secretary General on 10 May 2006. |
| E-59 | Holds. From the Murphy mirror PDF: 1975 to 2004 (l. 11), the Commission's function (l. 40), Ferns "published in October 2005" (l. 1527), "a learning curve" (l. 183), "pre-occupations ... maintenance of secrecy ..." and "subordinated" (l. 189-194). Benedict XVI, para. 6, "Your trust has been betrayed and your dignity has been violated", is addressed to victims and families; the date line is 19 March 2010. On the flagged year 2009: neither document prints it, and the letter names no Murphy or Dublin report. The year rests only on the mirror's address (`2009_11_26_Murphy_Report`) and on the pack ("Murphy Report (November 2009)"). The year is correct, but the basis is thin and not shown to the visitor (M6). |
| E-83 | Holds. In the 1971 statement the issuing body is the 總會常置委員會, and the text has "我們代表廿萬基督徒", "人權既是上帝所賜予，人民自有權利決定他們自己的命運", the 全面改選 sentence, and 一九七一年十二月廿九日. In 1975, 「我們的呼籲」 was adopted by the 常置委員會 on 一九七五年十一月十八日, and the text has the seizure and the request to return the 新譯白話字聖經. In 1977 the text has 一千七百萬住民 and "我們促請政府 ... 使台灣成為一個新而獨立的國家"; the government is urged, as the card says. The English is marked ours in the caveat. Lines.md has "所賜" where the page has "所賜予". This is a small transcription slip in the audit file only, not on the card. |
| E-84 | Holds. The heading gives Chambésy, 23-28 September 1990, "Introduction Omitted"; the text has Anba Bishoy 20-24 June 1989, point 9, point 10 and recommendations A-C. |

## Findings

### B1. BLOCKING: the E-06 1950 headline says more than its lines, and part of it is wrong.
IX.74, timeline period "1950", headline: "The men's orders are closed in Czechoslovakia and Hungary". The Hungarian line under it, from Vlček, is about monks **and nuns**: "tisícovce řeholníků a řeholních sester", and the first stage struck "320 řeholníků a 600–700 řeholnic". The line also tells only the first stage, a removal and resettlement order, not a closing of the orders. So for Hungary the headline is wrong (not only men) and goes beyond the line ("closed"). The row's `why` has the same reach: "In 1950 the communist governments of Czechoslovakia and Hungary closed monasteries". For Czechoslovakia, Vlček gives the decision to the KSČ central committee, carried out by the StB, the SNB and the militia. Fix: a headline that says only what the two lines hold, for example "Raids on the religious orders in Czechoslovakia and Hungary". In `why`, say "raided monasteries and convents and removed monks and nuns". Change nothing else.

### B2. BLOCKING: two frozen era 9 rows now say something false about the tree.
This change adds the successors, but each predecessor's `livingEvidence.basis` still denies one:
- VIII.60 `vietnamese-catholicism-1815-1906`: "The tree has no Vietnamese Catholic entry after 1906."
- VIII.55 `maronite-church-1815-1906`: "The tree has no entry for it after 1906."
Both rows were edited in this change (`continuesAs` added), and both sentences are now false in the public census file. Fix: remove the stale clause from each basis, or replace it with the new entry's name. This is part of the same change order. VIII.52 (Melkite, "The tree has no entry for it after 1911") is still true and should stay.

### M1. MINOR: the Maronite and Vietnam `continued as` edges are graded Inferential-Thin, and the census itself documents more.
Placements.md grades both edges by how little this pass opened. But the census already holds that both churches are alive today: VIII.55's livingEvidence cites a dated Maronite patriarchal statement of April 2025, and VIII.60 says "The Catholic Church in Vietnam is alive today". To a visitor, "Inferential-Thin" on these links suggests real doubt that the church went on after 1906, and no such doubt exists. The low grade is conservative and is explained in the notes, so this is not blocking. It is a point for the coordinator to settle with Mark: should the grade rate the claim, or the evidence opened in this pass? Each edge's support is otherwise sound. E-34 is VIII.55's successor (Maronite), and VIII.52 (Melkite) is only named in the text and has no edge, as `Successors.md` and the pack set out. The type and direction are right.

### M2. MINOR: the E-30 `uncertain` entry adds a role the source does not give.
The `uncertain` entry reads: "the army's leader answered that the army had no policy of razing the land". The REMHI footnote names "el general Ríos Montt", and the same chapter calls his time "el corto período de facto del general Ríos Montt". "The army's leader" is our gloss. Use the source's own name, "General Ríos Montt", and keep "as Amnesty International (1987) reports". The record's fourth side already does this correctly.

### M3. MINOR: E-62's last sentence goes beyond the address.
The line says "once the Supreme Court's order reached Montgomery". The address says "until the mandate from the United States Supreme Court is turned over to the federal district court". Fix: "once the Supreme Court's mandate was turned over to the federal district court".

### M4. MINOR: wording on E-50.
(a) The line says "Hansard is the record of the House of Lords". Hansard records both Houses; say "Hansard, the official record of Parliament, says ...". (b) The note, "Reading him as Bishop Bell rests on his holding that see", is hard to read, and it states Bell's tenure without a source. Plainer: "Hansard names the office, not the man. George Bell was Bishop of Chichester at the time, so the speaker is taken to be him; the record itself does not name him."

### M5. MINOR: E-30's second line says "the report's first edition", but the copy read is a reprint.
The vol. 1 copy carries "Este segundo tiraje" in the foreword and "Primera reimpresión 1999" on the copyright page. The vol. 4 passage was read in that reprint, so its presence in the 1998 first edition is assumed, not seen. Fix: `when` "1998", and a note that the passage was read in the reprint, in which the foreword dates the first edition to April 1998.

### M6. MINOR: E-59's map year rests on a mirror's address.
The year 2009 is correct, but neither opened page prints it; it comes from the mirror's file path and the pack. Say so in the Murphy source note, for example: "The chapter prints no date; the mirror files the report under 26 November 2009." Or open a page that dates the report. The flagged call is acceptable once the basis is stated.

### M7. MINOR: E-59 plain English.
The story's first sentence says "complaints against clerics" and does not say what the complaints were. A reader meets "abuse" only in the teaser. Fix: "complaints of child sexual abuse against clerics", which is the overview's own subject.

### M8. MINOR: the Taiwan story's `relationsSummary` calls two tradition entries "stories".
"Nearby on the map are two other East Asian stories ..." But `relatedIds` are movements (the Chinese church, Japanese Christianity). Say "two other East Asian entries" or "traditions".

### M9. MINOR: the contested_claim record's "sides" are four parts of one report.
All four sides come from REMHI, including its quotation of Amnesty. The record settles nothing, and `not_opened` honestly lists what is missing, so it meets the ruling. It would read more truly with a one-line `scope`: no source arguing for or against the word, apart from REMHI, has been opened yet; the Contested grade rests on Q12's naming of the dispute. The Gerardi card stays inside the record. The only exception is the gloss at M2.

### M10. MINOR, carried for Mark: VIII.52 still ends with nothing on its own card.
Q11 (a) asks that "no line ends in mid-story without a word". The Melkites are now named on IX.76, but VIII.52's own card shows nothing that points forward. The hand flagged that no edge type fits. Leave it as an open gap; do not invent an edge.

## Checked and found sound

- **New rows: every field supported or left general.** E-06's name is the ruled option's own words. Yugoslavia stays in `region` and `statusDescription` only ("named and has no line yet"). No country and no sentence on Stepinac or Tiso, which is right without the contested_claim records. Apart from B1, its text claims no more than its two sources. E-34's fields all trace to the two read sources, with the era-wide "1906-c. 2010" left general. E-34 names the Melkites in text only.
- **E-08 is thin but not unsupported.** Its existence and its edge are the ruling's own words: "a new era 10 Catholic row now, the successor of VII.45 ... and VIII.60" (pack E-08). Lane 5, Greater Asia and the era-wide dates follow VIII.60 and the convention: 50 era 10 rows read "-c. 2010". `living` follows VIII.60's own statement that the church is alive today. Every prose field states what has not been opened. It says nothing that a source would need to carry, beyond naming the Evangelical Church and the Hmong churches as the ruling directs. Keith (2012) is named and flagged as not reopened. No quotation rests on it.
- **E-58.** The second read confirms every quoted phrase. No veto is needed.
- **No recording.** `STORIES_WITHOUT_RECORDING` holds exactly the three new story ids, and none has an mp3 in `cft-website/audio/stories/`. `openPanelStory` shows the text in an open fold ("Read the story") and no player for them. Every other story is unchanged. The other audio paths (the brief playlist and `docStoryAudioCurrent`) read `documentedStories` and `audio/docstories/`, not map stories, so no player appears elsewhere. The new test checks both ways (has an mp3, or is listed, never both, never neither) and checks that each listed id is in the census. It passes.
- **Translations.** The Latin, Czech, French, Spanish and Chinese renderings are each marked "ours" in the line's note or the story's caveat.
- **Confidence.** Every online, unheld source is graded Widely Accepted, never Documented. The REMHI genocide line is Contested. E-62 shows the editors' query.
- **Plain English.** Apart from M4, M7 and M8, the visitor-facing strings are short, active and concrete, and I found no assistant-voice tells.

## Verdict

**Not yet approved to proceed: two BLOCKING findings (B1, B2).** Both are small, contained edits to the census, followed by the usual regeneration. The ten MINOR findings should be fixed in the same pass where they are wording (M2-M8). M1, M9 and M10 are for the coordinator to log or put to Mark. A round 2 recheck needs only the changed strings, the two `livingEvidence.basis` fields, and a fresh run of the validator and the tree test.
