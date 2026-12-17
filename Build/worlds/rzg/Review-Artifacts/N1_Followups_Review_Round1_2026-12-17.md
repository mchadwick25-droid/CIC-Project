# N1 follow-ups (ledger items 3 and 4), independent review round 1

Independent Opus 5.5 adversarial review, round 1, 2026-12-17, of commit f229ad127e (`git diff origin/main...HEAD -- records/rzg Build/worlds/rzg`). The reviewer did not draft any of these records.

Records reviewed: `rzg.source.calvin-marriage-ordinance-1545`, `rzg.witness.marriage-a-holy-ordinance`, `rzg.witness.using-this-worlds-goods`, `rzg.quote.marriage-a-good-and-holy-ordinance`, `rzg.quote.marriage-permitted-to-all`, `rzg.quote.the-wifes-equal-right-in-divorce`, `rzg.quote.patient-in-want-moderate-in-plenty`, `rzg.quote.rather-die-a-hundred-times`, `rzg.story.berthelier-and-the-supper`, `rzg.limit.no-teaching-on-wealth-or-marriage`, `rzg.limit.consistory-case-narrative`, and `Build/worlds/rzg/Open_Gaps_Tracking.md` entry 101.

**Overall verdict: FAIL** (2 BLOCKING, 9 NON-BLOCKING).

## Method

Every cited locus was opened in `cic/texts/`: `calvin_institutes-christian-religion-vol3_beveridge1845.txt` 23115-23140; `calvin_institutes-christian-religion-vol2_beveridge1845.txt` 13585-13830; `zwingli_selected-works_jackson1901.txt` 4585-4640; `calvin_opera-omnia-vol10-pars-prior-fra-lat_baum-cunitz-reuss1871.txt` 2318-2332, 2780-2960, 2995-3015, 3120-3135, 3245-3440, 3625-3640, 7800-7840, 7888-7898, 7968-7978, 8036-8072, 8182-8246; `calvin_letters-vol2_bonnet1858.txt` 850-860, 19715-19805; `rilliet_calvin-and-servetus_tweedie1846.txt` 6575-6710; `kidd_documents-illustrative-of-the-continental-reformation-lat-deu-fra-eng_1911.txt` 34800-34890. All five quote `text` fields match the edition verbatim (line-end hyphens joined, whitespace folded, NFC). Readability was scored with `engine/m1/fk.py`. `python -m engine.m10.cli records rzg` passes (run with no model keys set). World horizon (1519-1650), the voice-craft record and the N1 ledger ("Listed for Mark" 3 and 4, "Ruled by Mark") were read.

What holds: the quotes are verbatim; the marriage rules voiced (consent, two witnesses, banns on three Sundays, a modest church wedding before the sermon, dowry only an accessory, a wife-beater sent to the Council, the wife's equal right in divorce for adultery) all stand in the 1545 draft and again in the 1561 text at the lines the divergence note gives; the 1541 rule (marriage cases to the Seigneurie, the Consistory hearing the parties) stands at 7812-7818 and is confirmed by the editors at 2802-2807; the Berthelier telling follows letter CCCXXV closely; neither limit voices a Library gap as the tradition's own absence; relations are reciprocal (witnesses and quotes, witnesses and the wealth limit, story and quote, story and the consistory limit, the limit and the G4 gravity and Consistory term).

## Findings

**1. BLOCKING.** `records/rzg/story/rzg.story.berthelier-and-the-supper.md`, `absent_detail`, with `claim_guards[1]` and `use_note.not_for[1]`.
- Current: "It ends before the Sunday it looks toward, so it does not tell how the case was settled." / "must not say how the Sunday after Calvin's letter went, or how the case ended" / "a claim about how the Sunday after the letter went, or how the case was settled"
- Source: the letter (calvin_letters-vol2_bonnet1858.txt:19738-19800) names no coming Sunday and looks toward none. It says "I need not record what I said yesterday in both assemblies, as you will get an oral account of it from many" (19786-19787). The record's own `narrative_tier_justification` says Rilliet places Berthelier's absence from the Table on Sunday 3 September and that this "dates Calvin's letter to the next day", i.e. after that Sunday (rilliet:6697-6700; Council of Saturday 2 September at 6598-6648). The printed date is "ith Septonber 1553" (19724). The field contradicts the record's own dating and states something the letter does not say. `absent_detail` reaches the voice as "NOT KNOWN: ..." (`engine/m4/evidence.py:1666`), so the voice would be told the letter looked ahead to a Sunday.
- Replace `absent_detail`: "Calvin's letter does not say what Berthelier had done to be barred from the Supper. It does not tell how the case was settled."
- Replace `claim_guards[1]`: "must not say whether Berthelier came to the Supper, or how the case ended"
- Replace `use_note.not_for[1]`: "a claim about whether Berthelier came to the Supper, or how the case was settled"
- In `narrative_tier_justification` (unvoiced), replace "which also dates Calvin's letter to the next day" with "which, if the printed 'ith' is read '4th', dates Calvin's letter to the day after that Sunday; the letter itself does not mention it".

**2. BLOCKING.** `records/rzg/doctrinal_witness/rzg.witness.using-this-worlds-goods.md`, `tensions[0]`, last two sentences.
- Current: "Calvin knew that some people used this freedom as a cover for excess. Even so, he would not bind the conscience with a rule of his own."
- Source: Calvin says those who claim this liberty "is not to be restrained by any modification" assume "what I by no means concede" (vol2:13670-13677). And at III.10.4: "while the liberty of the Christian in external matters is not to be tied down to a strict rule, it is, however, subject to this law -- he must indulge as little as possible; on the other hand, it must be his constant aim, not only to curb luxury, but to cut off all show of superfluous abundance" (13788-13794). Calvin refuses fixed quantitative laws but does bind the conscience with "this law". The sentence is contradicted by the cited text, and the record nowhere carries Calvin's "indulge as little as possible", so the witness as a whole leans more permissive than III.10.
- Replace with: "Some people said this freedom had no limit at all. Calvin would not grant that. He set one law over it. A believer should indulge as little as possible, and cut off all show of more than enough."
- Add to `use_note.not_for`: "a claim that Calvin left the use of goods wholly to each person's own judgment".

**3. NON-BLOCKING.** `rzg.witness.marriage-a-holy-ordinance`, `text`, sentence 8 (27 words, over the ~25 limit, and overstated).
- Current: "Young people needed their father's consent to marry until they reached a set age, but no father could force a child into a marriage against their will."
- Source: past the set age a child could marry without the father only after asking him and being ignored (Opera X.1:2843-2852; 1561 at 7831-7840, which also requires the Consistory to know of it). "until they reached a set age" implies consent was then simply not needed.
- Replace: "Young people below a set age needed their father's consent to marry. Even so, no father could force a child into a marriage against their will."

**4. NON-BLOCKING.** `rzg.witness.marriage-a-holy-ordinance`, `text` sentence 3 and `positions[0]`.
- Current: "Calvin set it beside farming and shoemaking, which are lawful callings from God and are not sacraments either." / "as he set up farming and every other lawful calling."
- Source: "agriculture, architecture, shoemaking, and shaving, are lawful ordinances of God ; but they are not sacraments" (vol3:23127-23130). Calvin says "ordinances", not "callings" (a different Reformed doctrine), and names four examples, not "every other".
- Replace text sentence: "Calvin set it beside farming, building, shoemaking and even shaving. These too are lawful orders of God, and they are not sacraments either." Replace in positions[0]: "as he set up farming and shoemaking."

**5. NON-BLOCKING.** `rzg.witness.marriage-a-holy-ordinance`, `text` sentence 6.
- Current: "The Council held back for years, and the law entered our church order only in 1561."
- Source: the editors hedge ("Le Conseil paraît avoir longtemps hésité", 2819-2821). What they document is the Council's registers of 20 January 1550 ("encore ny a riens de faict") and 1 May 1551, and the 1561 insertion (2821-2838).
- Replace: "The Council was slow to act on it, and the law entered our church order only in 1561."

**6. NON-BLOCKING.** `rzg.witness.marriage-a-holy-ordinance`, `positions[2]`, last sentence.
- Current: "Even so, the one wronged may be urged to forgive, and good counsel may reconcile the two."
- Source: for a husband, he may be exhorted to forgive "mais qu'on ne luy en face point d'instance pour le contraindre oultre son bon gré" (3413-3419); for a wife, the grant holds "synon que par bonnes admonitions on les peult reconcilier ensemble" (3431-3432). The voice merges two differently worded provisos into one symmetric rule.
- Replace: "A wronged husband may be urged to forgive, but not pressed against his will. For a wife, the law adds that good counsel may first try to reconcile them."

**7. NON-BLOCKING.** `rzg.witness.using-this-worlds-goods`, `positions[1]`, sentence 1 (26 words; two small shifts).
- Current: "Feasting that leaves a person unfit for prayer, or fine clothes that make us admire ourselves and look down on others, turn God's gifts against him."
- Source: "unfit for offices of piety, or the duties of your calling"; "Where thankfulness to God for clothing, if on account of sumptuous raiment we both admire ourselves and disdain others?" (vol2:13733-13741). Calvin's charge is lost gratitude and recognition of God, not gifts turned against him; "prayer" narrows "offices of piety".
- Replace: "Some feast until they are unfit to worship God or do the work of their calling. Some wear fine clothes to admire themselves and look down on others. Both forget the God who gave the gift."

**8. NON-BLOCKING.** Sentences past ~25 words. `rzg.witness.using-this-worlds-goods`, `text` sentence 1 (26): "We do not teach that the good things of this life are evil, and we do not teach that a believer may use them without limit." Replace: "We do not teach that the good things of this life are evil. Nor do we teach that a believer may use them without limit." `rzg.story.berthelier-and-the-supper`, `text`, sentence 7 (29): "In a long speech he argued that this would be wrong and against the law, and that it was a sin to destroy the church's discipline in this way." Replace with the two sentences already in `telling`: "In a long speech he argued that this would be wrong and against the law. It would also be a sin, he said, to destroy the church's discipline in this way."

**9. NON-BLOCKING.** `rzg.story.berthelier-and-the-supper`, `text` and `telling`: "For about a year and a half he kept quiet."
- Source: "When Berthelier, a year and a half ago, was interdicted the privilege of the Supper, he complained to the senate ... he has kept quiet ever since" (19741-19747). The year and a half dates the barring, not the silence, which began after the Senate's ruling.
- Replace: "That was about a year and a half before. Since then he had kept quiet."

**10. NON-BLOCKING.** `rzg.quote.marriage-a-good-and-holy-ordinance`, `modern_lens_note`, and `rzg.witness.marriage-a-holy-ordinance`, `text` sentence 2: "a promise of grace" / "He denies only that God gave it a rite to seal a promise of grace."
- Source: "an external ceremony appointed by God to confirm a promise" (vol3:23130-23132). "of grace" is not at this locus, and "only" is not true of the section, which goes on to reject the "sign of a sacred thing" argument (23134-23140).
- Replace in the lens note: "He denies that God gave it an outward rite to confirm a promise." In the witness text: "because God gave it no outward rite to confirm a promise."

**11. NON-BLOCKING.** Wiring.
- (a) `rzg.source.calvin-marriage-ordinance-1545`, `shelf_row`: the row `calvin_opera-omnia-vol10-pars-prior-fra-lat_baum-cunitz-reuss1871--ordonnances-ecclesiastiques-1541-and-1561` is real and `role: tradition`, but its `work` and `locus` (`cic/corpus-map/the-reformed-cities-zurich-and-geneva.yaml:183-197`) name the 1541 draft, the 1561 text, the Leges and the Consilia, not the 1545 marriage draft at file line 2785. The map row should name it (corpus-map change, outside this thread).
- (b) `rzg.limit.no-teaching-on-wealth-or-marriage`, `sources[1]`: cites the 1541 rule "as kept in 1561" under the 1545-draft source record. The 1541 rule belongs to `rzg.source.ecclesiastical-ordinances-1541` (projet at 2321-2329; as adopted, 7812-7818).
- (c) `rzg.limit.consistory-case-narrative`, `sources[1].locus`: gives no file lines; add "(cic/texts/calvin_letters-vol2_bonnet1858.txt, lines 19719-19801)". `rzg.source.calvin-letters-vol2` body lists the loci used in this world's records and does not yet name letter CCCXXV.
- (d) `rzg.quote.the-wifes-equal-right-in-divorce`, `speaker_or_author`: "John Calvin, draft marriage ordinance for the Geneva Council (1545)" differs in form from every other rzg quote (name only); the draft is already in `setting`. Suggest "John Calvin".

## Not findings

- The French `text` of `rzg.quote.the-wifes-equal-right-in-divorce` is long (88 words) because it is the source; the rendering carries the voice.
- Several fields score FK below 8 (e.g. `rzg.witness.using-this-worlds-goods` text 5.7, tensions 5.1; both limit statements 5.2 and 7.2). Reading ease is 63-81 throughout. The Kit sets grade 8 as a floor to watch, not a target; nothing here is flattened. Logged only.
- Open_Gaps entry 101 is accurate to the commit and numbered in sequence; its items (a)-(f) cover the known open work, including the stale limit id and the stale thin-topic note.
