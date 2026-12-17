# E10S-3 era 10 search names: review, round 2 (Opus, targeted recheck, 2026-12-16)

Scope: what changed since round 1 (`Review_Round1_E10S-3.md`), checked against its findings. Files: `E10S-3_Draft_Table.md` (columns "True other name?" and "Round 1 change", the held list) and `E10S-3_rows.json` (94 rows). Census: `cic-website/data/world-census.json`.

Method: a script resolved all 94 bases in the census (`movements[id = entry]` → dotted field). All 94 texts are there word for word, and each basis entry matches its row's entry. The 94 rows plus the 40 in `search-names.json` give 134 name-and-target pairs with no repeat, and no name repeats inside the batch. For each changed name, the script printed every place the phrase occurs in any entry outside source credits. Search normalizes accents and case (`cft-website/search-core.js` `normalize`) and matches a row's own `name`, `shortName` and `informalName`.

## Round 1 findings

1. **Kind label.** With Mark as a question. Not re-raised here.

2. **Billy Graham → IX.24. Resolved.** Gone from the rows. Held with E-07, with the round 1 reason.

3. **Modernism → IX.47. Resolved.** Row 21 is now "Modernist crisis". Basis, `relationsSummary`, checked word for word: "The modernist crisis — condemned in the 1907 decree Lamentabili and encyclical Pascendi, and enforced by an anti-modernist oath from 1910, targeting scholars like Alfred Loisy and George Tyrrell — ran …". The phrase occurs only in IX.47 (`relationsSummary`, `teaser`, `voices.0`). No Protestant row uses it. The row tells the crisis.

4. **Welsh Revival → IX.2. Resolved.** Row 39 is now "Welsh revival of 1904–05". Basis, `voices.0`, word for word: "the public face of the Welsh revival of 1904–05" (the field reads "Evan Roberts — the public face of the Welsh revival of 1904–05"). The only other use of the dated phrase is the era 8 row's `relationsSummary`, which itself points forward to the 1904–05 revival ("may lie behind the Welsh revival of 1904-05"). So the name lands on the row that tells it, and the era 8 row still answers "Welsh revival" through its own names.

5. **Greek Catholics → IX.21 and IX.73. Resolved.** Both rows gone. Held, with the round 1 reason.

6. **House churches → IX.5. Resolved.** Row 72 is now "House churches (China)". Basis, `teaser`, word for word: "China, 1920s to 2010 — house churches carrying forward the pattern of the earliest Chinese Christianity". The qualifier is in the basis, as with "Underground church (Ukraine)". The era 1 row keeps its alias "House churches". IX.12 and IX.24 use the phrase only for China's house churches, which IX.5 tells.

7. **Rapture. Resolved.** Basis moved to IX.29 `longDescription`, word for word: "a reading of scripture divided into dispensations with a rapture ahead". The row tells the doctrine.

8. **Cristiada. Resolved.** Held, with a reason that matches the round 1 finding.

9. **German Church Struggle. Not resolved; the change made it worse. See new finding A.**

10. **United Church of Christ in Japan. Resolved.** Basis moved to IX.68 `livingEvidence.basis`, word for word: "The mark rests on dated records of the United Church of Christ in Japan." The name is used only in IX.68.

11. **Alexandria and All Africa. Resolved.** Row 94's note now says where "and All Africa" comes from. I checked the citation: `cic/texts/christian-east_v7-no3-september-1926.txt`, lines 404–416, the enthronistic letter of Meletios II, which reads "Meletios, Pope and Patriarch of Alexandria and of all Africa". The cited lines carry the words. The basis text in IX.4 `longDescription` is word for word.

12. **Same-body targets. Resolved as a record, with a small slip.** The "Not search names" table records it. But it cites "Rows 12, 96, 51". Round 1 numbered them 92, 96 and 51, and the revised table numbers them 88, 92 and 50. The names that follow in brackets are right. Fix: drop the numbers and cite the names only, as CLAUDE.md asks for cross-references.

13. **Held-list reasons. Resolved.** SSPX now says it is only in a `sources` line. CEBs says "CEB" is only in an IX.8 `sources` line. Local Church says IX.5's `floorNote` has the generic phrase "local-churches teaching". Moonies says "Moonie" is only in a `sources` line. Each reason is now true, and each hold still stands.

## New findings

A. **BLOCKING (ambiguous), row 26, "Church struggle" → IX.6.** This fault comes from my own round 1 advice. "Church struggle" is the short name of another era 10 entry, `the-church-struggle-against-apartheid`: its `shortName` is "Church Struggle", its `informalName` is "The church struggle in South Africa", and its `why` gives the phrase as that struggle's own name (de Gruchy, 1979). A visitor typing "church struggle" would see the Confessing Church labelled with "Church struggle" as its other name, next to the entry whose own name it is. That misdirects. Fix, one of:
   - (a) Put "German Church Struggle" back. Round 1 called it not wrong. It is a recognized name, and IX.6 places the struggle in Germany (`teaser` "Germany, 1933 to 1945"; `longDescription` "the German Protestant churches in 1933").
   - (b) Use a qualified form, as rows 72 and 83 do, for example "Church struggle (Germany)". Neither IX.6 basis sentence has "Germany" in it. The draft would need to say that the qualifier comes from the `teaser`.

   Recommendation: (a). It undoes the round 1 change instead of adding to it, and the name cannot be read as the apartheid entry's.

B. **MINOR, the "True other name?" column does not follow one rule.** The draft marks six bodies named in a combined entry's own name as "no (member body)". These include La Luz del Mundo and Unification Church, from "The Way, the Unification Church, and La Luz del Mundo". But it marks "yes" on names that are also one half of a combined entry name. Jesus People ("Charismatic Renewal & the Jesus Movement"), World Council of Churches and WCC ("The Ecumenical Movement & the World Council of Churches"), Neo-orthodoxy ("Liberal Protestantism & Neo-Orthodoxy"), Catacomb Church ("The Russian New Martyrs & the Catacomb Church") and Patriarchate of Constantinople ("The Greek Church and the Ecumenical Patriarchate…") all fall in this group. Kyodan and the United Church of Christ in Japan are "its spine" (IX.68 `statusDescription`), the union of Japan's Protestant churches inside an entry about all of them. Round 1 drew the same line, so this is not the drafter's slip. Clear "yes" rows are Religious Right and Underground church (Ukraine). No "no" row is truly another name for its entry. Since the column sizes the question before Mark, either mark the combined-name cases one way, or state the rule that separates them (for example, "names the entry's main subject" against "names one member among several").

## Anything else blocking?

No. Apart from A and Mark's answer on the label, nothing in the changed rows is wrong, unsupported or misleading. The removed offered file is gone, and the Coptic row is held with its reason.

## Verdict

Revise: one local fix (A, row 26). Once it is made as recommended, the batch is approved to proceed, subject to Mark's answer on the label (round 1 finding 1). Fix B and the row numbers in finding 12 at the same time. They need no further review round.
