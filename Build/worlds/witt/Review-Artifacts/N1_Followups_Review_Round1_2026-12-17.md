# N1 follow-ups 5 and 6 (witt): independent Opus 5.5 adversarial review, round 1

- Date: 2026-12-17
- Reviewer: Opus 5.5, independent (did not draft the work). No model or API calls; no record edited.
- Commit reviewed: f229ad127e on claude/project-thread-fgwhws, against origin/main.
- Brief: ledger `Build/Ministry/Operations/Audits/2026-12-16_N1_absence-statements-ledger.md`, "Listed for Mark" items 5 and 6 and "Ruled by Mark"; finding N3-1 in `Build/Ministry/Operations/Audits/2026-12-16_N1_Review_Round3.md`.
- Records reviewed: `witt.force.the-turk`, `witt.force.absent-inputs-1525-and-1555`, `witt.force.imperial-force-ongoing`, `witt.force.popular-insurrectionary-force`, `witt.gravity.two-governments`, `witt.contested.two-governments-historical-scope`, `witt.demo.record-thinnest`, `witt.term.the-turk`, `witt.source.luther-letters-currie`, `witt.source.peace-of-augsburg-1555`, `witt.source.twelve-articles-of-the-peasants`; witt `Open_Gaps_Tracking.md` OG-110. Also read for conflicts: `witt.core.witt`, `witt.voice.craft`, `witt.demo.what-he-wrote-in-1525`, `witt.demo.who-held-authority`, `witt.force.confessional-territorial-transformation`, `witt.term.insurrection`, `witt.limit.1543-treatise-not-held`.

**Overall verdict: FAIL** (5 BLOCKING, 9 NON-BLOCKING).

## What was checked and holds

- Every quote in the changed fields was opened at its cited lines. All are verbatim (whitespace and hyphenation normalised): Twelve Articles v4 9957-9961, 10060-10063, 10269-10274; Admonition v4 10312-10315, 10419-10420, 10814-10816, 11476-11478, 11533-11535, 11568-11571, 11758-11761; Against the Hordes v4 11892-11900, 11945-11948, 12155-12157; Open Letter v4 12778-12781, 12840; Currie 9700-9707, 11887, 12209, 12228, 12816-12821, 21370-21375, 21392, 23368-23370, 23726-23749; Kidd 20570-20638; AC 48-54; LC 2959-2961, 3186-3196, 3501-3504; TT 3133-3134.
- Peace of Augsburg: Kidd prints No. 149 sections 15-20 and 23-24 (file lines 20568-20638); the records' section list and paraphrases of 15, 16, 17, 23 and 24 are correct.
- Letter addressees and dates match Currie's headings (Hausmann 5 Aug. 1528, 15 Feb. 1529, 3 Mar. 1529; Myconius 7 Nov. 1529; circular to the clergy 2 Feb. 1539; Katherine 18 Sept. 1541; Elector John Frederick 26 Mar. 1542; Rühel 15 May 1525, "Luther's brother-in-law, a lawyer in Mansfeld").
- "No text of it is in the Library" for the 1528-29 writing on the Turkish war is true: WA 30.III names it (file line 968) but does not print it; Philadelphia vol. V is not vendored.
- Removal of "no Turkish army reaching Saxony", "nothing bodily", "the world gives none", "Not Attested in this library", Blickle and "several steps removed" is correct; a grep of `records/witt` finds no remaining voiced absence about 1525, 1555 or the Turk that the Library contradicts, other than findings 2 and 5 below.
- Wiring: the three new source records resolve to real shelf rows (`engine.m9` `gate_source_kind` and `gate_shelf_row` report nothing for them). The M1 gates (`run_all`) report nothing for the changed records beyond pre-existing `cells-required` findings. Voiced fields score FK 5.2-9.3, FRE 64-82 (`grade_text`). `voice: analytic` keeps `witt.force.absent-inputs-1525-and-1555` out of the compiled voice (`engine/m1/loader.py:118-124`).

## Findings

### 1. BLOCKING. `witt.gravity.two-governments` `description` claims the voice gives the Twelve Articles; it does not, and the claim contradicts `witt.voice.craft`

- Current (voiced): "For 1525 we give the peasants' twelve articles and our founder's answers to them." and "For 1525 and for 1555 we give the texts of each event, but not how our parishes lived through them."
- No voiced record carries any wording of the Articles. The only record that quotes them, `witt.force.absent-inputs-1525-and-1555`, is `voice: analytic` and never reaches the compiled voice (`engine/m1/loader.py:118-124`). The tested `witt.voice.craft` `voice_and_stance` says "We tell that year through his writings, not through the peasants' own words." The gravity claims to carry what the voice does not hold, and the two voiced fields contradict each other.
- Replace with: "For 1525 we name the peasants' twelve articles and give our founder's answers to them." and "For 1525 we give our founder's writings, and for 1555 the words of the peace. We do not tell how our parishes lived through them."

### 2. BLOCKING. `witt.contested.two-governments-historical-scope` `held_against[0]` now states what the Library contradicts, and contradicts `held_against[1]`

- Current: "The founder's own two pairings are not one term in his own usage." ... "Nothing in this library's vendored text calls both pairings by one name or states that they are the same doctrine viewed twice."
- The commit adds the Open Letter (v4 12778-12780: "There are two kingdoms, one the kingdom of God, the other the kingdom of the world"), the same kingdom of God / kingdom of the world pairing this record assigns to Secular Authority. Bondage of the Will calls Christ against Satan "two kingdoms" (Co 14747-14759). The founder therefore does call both pairings by one name, in different writings; the record's own revised `held_against[1]` says so ("stand over each pairing separately"). Bullet 0 was left unrevised.
- Replace the first sentence with: "The founder's own two pairings are not one doctrine in his own usage." Replace the last sentence with: "He calls each pairing "two kingdoms" in a different writing (v4 12778-12780; Co 14747-14759), but nothing in this library's vendored text joins the two or states that they are the same doctrine viewed twice."
- Consequential, same record, `concedes`: "Both pairings use similar English words ("kingdom(s)," "govern-")" -> "The founder calls both pairings "two kingdoms," in different writings, and both use other shared English words ("govern-")".

### 3. BLOCKING. `witt.force.absent-inputs-1525-and-1555` `description`: the Admonition's address to the lords is cut to a warning, dropping its charge

- Current: "He warned the princes and lords, "The sword is at your throats," though they thought themselves firm in the saddle." ... "His counsel was that counts, lords and city councilmen settle the matter in a friendly way."
- Source: the address to the lords opens "We have no one on earth to thank for this mischievous rebellion, except you princes and lords ... you do nothing but flay and rob your subjects" (v4 10396-10404). The counsel is two-sided: the lords "give up a little of your tyranny and oppression," the peasants "let go some of the articles that grasp too far and too high" (v4 11761-11766). The record keeps every rebuke of the peasants ("their own judges", "carnal", "nothing but lies", death "a second time") and drops his charge against the lords and their half of the counsel. That tilts a Documented, load-bearing account of what the text says. (`witt.voice.craft` itself carries the charge: "they were the cause of God's anger".)
- Replace with: "He told the princes and lords that they had no one to thank for the rising but themselves, for they did "nothing but flay and rob" their subjects. "The sword is at your throats," he warned them." and "His counsel was that counts, lords and city councilmen settle the matter in a friendly way. The lords should give up "a little of your tyranny and oppression," and the peasants let go the articles that "grasp too far and too high.""
- Also in the same paragraph, "and so deserved death a second time" -> "and so deserved death in body and soul a second time" (v4 11947-11948).

### 4. BLOCKING. `witt.force.absent-inputs-1525-and-1555` `description`: the first article's condition is dropped

- Current: "They asked that a whole community should choose its pastor, with the right to depose him."
- Source: "a whole community should choose and appoint a pastor, and also have the right to depose him, if he should conduct himself improperly" (v4 9959-9961). Dropping the condition makes the demand an unconditional right of deposition.
- Replace with: "They asked that a whole community should choose its pastor, and depose him if he conducted himself improperly."

### 5. BLOCKING. The voiced 1555 lines contradict the voiced horizon in `witt.core.witt`

- Voiced now: `witt.demo.record-thinnest` `exchange[1]` ("In 1555 a peace made at Augsburg forbade harm ... We can give its words."), `witt.gravity.two-governments` and `witt.force.imperial-force-ongoing` `description` (the Peace's section 15 quoted).
- `witt.core.witt` `horizon` (compiled into the system prompt): "The years after our founder's life closed are told here through the book's gathering of what had already been taught." `thin_topics` "after 1546" `note`: "The years after our founder's own life closed are told here through the confession's book, gathered by 1580". The Representative is told both that post-1546 years come only through the Book of Concord and to quote the Peace's own words. OG-110 item 4 logs it unedited. Mark's ruling (items 5 and 6) is that the Peace lines rest on what the Library holds, so the horizon line, one of those lines, follows.
- Replace `horizon` last two sentences with: "The years after our founder's life closed are told here through the book's gathering of what had already been taught. Of the peace made at Augsburg in 1555 we give its own words. We did not witness those years being lived."
- Replace the "after 1546" note with: "The years after our founder's own life closed are told here through the confession's book, gathered by 1580, and the peace of 1555 through its own words. We do not narrate those years as though we had lived them."
- If the lead prefers not to touch the horizon, the alternative is to take the Peace's words out of the three voiced fields. Either way the two must agree.

### 6. NON-BLOCKING. `witt.force.absent-inputs-1525-and-1555` `description`: the third article is given without its own limit

- Current: "They said it had been the custom "to hold us as their own property", though Christ had redeemed them all."
- Source: the article asks "that we be free and will to be so. Not that we would be entirely free ... to our chosen and appointed rulers ... we are willingly obedient in all proper and Christian matters" (v4 10064-10076). The record then gives Luther's "utterly carnal" verdict on it. Suggested addition after the current sentence: "They asked to be free, yet not "entirely free"; they would obey their rulers "in all proper and Christian matters.""

### 7. NON-BLOCKING. The Müntzer letter: date and selection

- `witt.force.absent-inputs-1525-and-1555` `sources` locus and `manifestations` say "dated May 15, 1525". Kidd gives Frankenhausen as "15 May 1525" (kidd 10404), and the letter thanks Rühel for news of Müntzer's capture (Currie 9699-9701). The hedge "dated as Currie dates it" sits only in the divergence note. Suggested: "dated by Currie May 15, 1525" in both places.
- The description's "That the poor creature should be so treated is pitiable." / "Yet he added, "It is the judgment of God."" leaves out the sentence between them, "it is God's will that fear should be instilled into the people" (Currie 9703-9704). Suggested: "He added that "it is God's will that fear should be instilled into the people," and "It is the judgment of God.""

### 8. NON-BLOCKING. `witt.force.the-turk` `description`: the 1539 circular's admonition is about two plagues, not the Turk alone

- Current: "He begged them "faithfully to admonish their people," and he called on all to arm themselves through prayer."
- Source: the clergy are to admonish "holding up before them these two plagues" (Currie 21392-21393): the Turk and a war the papists might start (21380-21390), both as God's visitation for "our" sins too. The call to prayer comes first in the letter (21375). Suggested: "He called on all to arm themselves through prayer. He begged the clergy "faithfully to admonish their people," setting before them two plagues: the Turk, and a war the papists might start."

### 9. NON-BLOCKING. The Peace's selection and attribution

- Voiced lines give only section 15. Kidd prints section 18, the reservation for spiritual princes who leave the old religion (kidd 20594-20609), and calls the Peace "a maimed victory, for territorialism not for toleration" (20558-20559). The analytic record names 15-17, 20, 23-24 but not 18. Suggested sentence for the analytic record: "A bishop or prelate who left the old religion was to give up his see and its income."
- `witt.source.peace-of-augsburg-1555` `edition`: Kidd's headnote cites the German in Brandi and an English translation in Emil Reich, Select Documents (kidd 20555-20557); it does not say whose English it prints. The record names no translator. Suggested: add "Kidd's headnote cites Brandi for the text and Emil Reich for a translation".
- The analytic divergence note tags "1555 protected the confession in the Empire's law" Inferential-Thin because "no text ... says so". Kidd's headnote says "By it Lutheranism obtained legal recognition" (20557-20558). An editor's frame is in the Library; Widely Accepted with that citation is the more honest tag.

### 10. NON-BLOCKING. Locus line slips

- `witt.force.the-turk` `sources`: "12208-12209" -> 12209; manifestations "Currie 21370-21374" for "let us arm ourselves through prayer" -> 21370-21375; "Currie 23370-23371" -> 23369-23370; "Currie 23747-23748" -> 23748-23749. `witt.term.the-turk` `sources` carries the same three slips.
- `witt.force.absent-inputs-1525-and-1555`: section 24 "20633-20640" -> 20633-20638; "11757-11764" -> 11758-11768.

### 11. NON-BLOCKING. Voiced sentences over 25 words

- `witt.gravity.two-governments` (33): "In 1555, after our founder's life had closed, the peace made at Augsburg forbade harm to any estate "on account of the Augsburg Confession," and let such estates keep their belief in peace." -> "In 1555, after our founder's life had closed, the peace made at Augsburg forbade harm to any estate "on account of the Augsburg Confession." Such estates could keep their belief in peace."
- `witt.demo.record-thinnest` (27): same split.
- `witt.force.the-turk` (27): "In 1542 the Elector did not wish him taxed on his house, yet he asked to "pay my mite towards the Turkish war expenses" all the same." -> "In 1542 the Elector did not wish him taxed on his house. He asked to "pay my mite towards the Turkish war expenses" all the same."
- `witt.force.popular-insurrectionary-force` (28): "In that year's open letter the founder answered from the same teaching: "There are two kingdoms, ..."" -> "In that year's open letter he answered from the same teaching. "There are two kingdoms," he wrote, "one the kingdom of God, the other the kingdom of the world.""

### 12. NON-BLOCKING. 1525 quote scope now inconsistent across records

- `witt.force.popular-insurrectionary-force` (voiced) quotes the Open Letter's "There are two kingdoms ..." (v4 12778-12780), a seventh 1525 passage outside the six quote records. `witt.demo.what-he-wrote-in-1525` `use_note.not_for` still bars "any wording beyond the six passages of his 1525 writings we give"; `witt.voice.craft` says "quote only those" checked lines. Either add a quote record for v4 12778-12781 or state the scope in one place.

### 13. NON-BLOCKING. Live-surface narration

- `witt.contested.two-governments-historical-scope` `held_against[3]`: "That is no longer so." narrates change history in a canonical record. Suggested: "The Library holds both." The record's body ("A correction to this task's own framing ...", "Sourcing honesty ...") and the body notes of `witt.term.the-turk` and `witt.force.popular-insurrectionary-force` are process narration in files this commit edited (CLAUDE.md, live/canonical surfaces); `tools/check_live_commentary.py` does not flag them.
- Doc_04 §6.3 gives the 1525/1555 coverage gap as the reason G6 is Supporting; that reason no longer holds. A reclassification is a cross-document decision for the lead (OG-110 item 3 covers the documents, not the classification).

### 14. NON-BLOCKING. Housekeeping

- The witt package was not rebuilt or repinned in this commit (latest `packages/witt/2026-12-17T05-02-17Z`).
- OG-110 justifies dropping "our texts say nothing of what Muslims themselves believed" with the Christian Nobility (v2 4555-4557), which speaks of Turkish rule and the Koran as law. The stronger ground is LC 2959-2962: Turks "believe in, and worship, only one true God". The removal is right; the cited ground is weak.

## The voice_craft line

`witt.voice.craft` `voice_and_stance`: "We tell that year through his writings, not through the peasants' own words."

- It is a stance, not an absence claim, so the N1 rule does not require changing it. The Library's holding of the Articles does not make it false.
- It conflicts today with one voiced line: `witt.gravity.two-governments` "For 1525 we give the peasants' twelve articles" (finding 1). Once finding 1's wording is applied, no voiced field quotes or claims to give the Articles. The only quoting record is analytic and never reaches the voice. The voice_craft line then matches the compiled voice and needs no edit.
- If the lead wants the Articles voiced (moving their wording into a voiced record), the voice_craft line must change at the same time. That choice is the lead's (OG-110 item 1).
