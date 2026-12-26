# don full-read recheck, round 2, part 18 (2026-12-20)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-don`, diff `3fa0df13..5e6a07e4` for the fix round, `bf700a7e..5e6a07e4` for dates. Records: 8. Changed in this round: 5 (church-of-the-martyrs, circumcellion-agonistici, circumcellion-character, cirta-reserved-to-the-lord, maximianist-reception). Unchanged in this round: 3 (womens-own-voice, augustine-precipice-charge, bishop-count-411-conference).

VERDICT: PASS WITH NON-BLOCKING. Blocking 0, non-blocking 2. Round 1 items: 2 blocking fixed, 6 non-blocking all fixed or left for the lead as round 1 asked, 6 rulings handled, dates to restore 0.

## Round 1 items

| # | Item | Record | Fixed? | Checked against |
|---|---|---|---|---|
| F1 | Blocking: false limit "no vendored passage of Augustine gives the name" | circumcellion-agonistici, held_against 2 | Yes. Clause gone; "single-channel reportage from an opponent" now "reportage from opponents" | augustine_enarrationes-in-psalmos-lat_migne-pl36-37.txt lines 123418-123428 ("Agonisticos eos vocant"; "Sic eos, inquiunt, appellamus propter agonem"); no new sentence or entry rests on it |
| F2 | Blocking: same false limit | circumcellion-character, held_against 2 | Yes. Sentence now ends "by that name." | Same lines; optatus_libri-vii-lat_ziwsa1893-csel26-tei.txt line 3687 "agonisticos nuncupans" |
| F3 | Non-blocking: not_for "any text this world holds" | circumcellion-agonistici, use_note.not_for 1 | Yes, as worded. "single-channel" in concedes left for the lead, as round 1 ruled | Enarr. 132.6 lines 123425-123426 (party's name for the men, not the men's for themselves) |
| F4 | Non-blocking: Breviculus scope | bishop-count-411-conference, sources | No change asked; for the lead (also part 9) | Petschenig lines 63374-63420, 63463-63465 |
| F5 | Non-blocking: "comes from" the opponents | cirta-reserved-to-the-lord, held_against 3 | Yes, as worded ("is brought forward by") | optatus_against-the-donatists.txt line 183; npnf101 Letter 43.3, 43.10-11 |
| F6 | Non-blocking: add Caecilian pressing the attack | church-of-the-martyrs, held_against 3 and passio-donati-sermon locus | Yes, as worded; locus gains ch. II, lines 326-327 | monumenta-vetera-donatistarum_migne-pl8.txt lines 326-327 "Res apud Carthaginem gesta est Czeciliano Eu-/dinepiso tunc instante"; lines 503 and 520 inside 499-520 |
| F7 | Non-blocking: loci quote the NPNF summary as the work's words | maximianist-reception, Contra Cresconium and Psalmus loci | Yes. Both now say "the NPNF editor's summary" with line | npnf104 line 10353 "The Synod had granted a season of delay during which all who returned should be held innocent"; line 10180 "Why rebaptize us, he exclaims, when you do not repeat the rite upon your once expelled but now restored Maximianists?" |
| F8 | Non-blocking: Bagai rests on NPNF notes | maximianist-reception, held_against 1 | Left for the lead (matter 8, "Bagai" stood at bf700a7e) | Not a finding by brief |
| R1, R2 | Doc_02 quotation against Victoria; waived citation | womens-own-voice | Left for the lead (policy) | Not a finding by brief |
| R3 | "seated" | bishop-count-411-conference | Claim's own "seated" is the held-against position and stands; other records listed by round 1 | Petschenig lines 63415-63418 |
| R4 | Dates; "second persecution" | church-of-the-martyrs | No "second" in this record; dates left | pl8 ch. II, ch. VI |
| R5 | Frend and Shaw loci | circumcellion-agonistici | Left for the lead (policy) | Not a finding |
| R6 | Contra Cresconium locus attribution | maximianist-reception | Yes (same as F7) | npnf104 line 10353 |
| Part 11 | "petition material" | circumcellion-character, concedes | Yes, fixed before round 1 (absent at 3fa0df13 and 5e6a07e4); now "the letters Optatus reports, from men who boasted they were 'Captains of the Saints'" | optatus_against-the-donatists.txt line 2002 "called Axido and Fasir 'Captains of the Saints'" |
| Part 13 | matter 7, "only through Optatus" | cirta-reserved-to-the-lord | Yes. The record names Optatus I.14, the Acts and Letter 43; no "only through Optatus" | grep over the record |
| Part 9 | Breviculus scope | bishop-count-411-conference | For the lead | Same as F4 |
| Dates | None listed | all | Nothing to restore; no year changed in `bf700a7e..5e6a07e4` for these records | git diff |

## New or changed sentences in this round

- church-of-the-martyrs, held_against 3: "which it says Caecilian pressed and soldiers carried out to serve the traditores" and "(Passio Donati chs. II and VI". Lines 326-327 hold "Caeciliano ... tunc instante" (ch. II); lines 503 and 520 hold "militum manus traditorum furiis ministrantes" and "neotericis procurata" (ch. VI). True; ranges right.
- church-of-the-martyrs, passio-donati-sermon locus: "ch. II, the deed at Carthage done with Caecilian then pressing it (... lines 326-327)". Right division and lines. No duplicate entry.
- circumcellion-agonistici, held_against 2: "naming them agonistici. So even the claim that they called themselves this rests on reportage from opponents". True: Optatus III.4 and Enarr. 132.6 are both opponents' texts. No sentence rests on the Enarrationes.
- circumcellion-agonistici, not_for 1: "a claim that any text gives agonistici as the group's own name for itself". Not contradicted: Enarr. 132.6 gives the party's name for the men.
- circumcellion-character, held_against 2: sentence ends "by that name." True to Optatus III.4.
- cirta-reserved-to-the-lord, held_against 3: "is brought forward by the movement's later opponents". True (Optatus line 183; Letter 43).
- maximianist-reception, two loci: line numbers 10353 and 10180 are right; the quoted spans match (the ellipsis stands for "he exclaims,"). YAML parses; one entry per source.

Every record of the eight parses as YAML. No duplicate `sources` entry, no entry missing `source_id` or `locus`, and every license value matches the other don entries for its source. No telling was touched (no story record in this set). No suicide-question wording changed (augustine-precipice-charge untouched).

## Findings

### 1. Non-blocking. don.limit.womens-own-voice, statement (unchanged in this round; matter 20)

Words: "We have neither woman's own words."

Source: matter 20 in FIX_FULL_DON.md asks that limits be said as what we can show ("we cannot show you"), never as what the tradition lacked. The sentence is true: Optatus I.16 and Letter 43.26 give no words of either woman (round 1 searched Optatus English, 13 Lucilla hits, and Letter 43.17 and 43.26). The record's own use_note.means already says "neither's words can be shown". So nothing is untrue; the shape is off.

Minimal fix: "We cannot show you either woman's own words."

### 2. Non-blocking. don.contested.bishop-count-411-conference, use_note.means (unchanged in this round; matter 5)

Words: "Two counts give 279 Donatist and 286 Catholic bishops at the meeting of 411, but others signed for some of the 279 who were not there."

Source: pl11 line 73364 ("...licis 286, et ex Donalislarum parte 279") and Petschenig lines 63415-63420 ("nomina Donatistarum episcoporum esse ducenta septuaginta nouem annumeratis etiam illis, pro quibus absentibus alii subscripserant"; "catholicorum autem omnium praesentium nomina esse constitit ducenta octoginta sex"). Both give the figures, so "two counts" is true and it does not say "seated". But matter 5's one shape is "by one count 279", counted as names on our mandate.

Minimal fix: "By one count, 279 Donatist bishops were named against 286 Catholics present at the meeting of 411. Others signed for some of the 279 who were not there." Or leave "two counts" and ask the lead to accept it as a true variant of matter 5.

## Matters several records tell (this set)

- 5 (411 count): bishop-count tells 279 as names on the mandate and 286 as Catholics present (held_against 2, concedes). Means differs in shape only (finding 2).
- 6 (agonistici): both circumcellion records now tell Optatus III.4 with Donatus of Bagai using the name; no "only through Augustine", no "no passage of Augustine". Nothing rests on the Enarrationes.
- 7 (Cirta): cirta-reserved-to-the-lord names Optatus and Letter 43. Sound.
- 8 (Maximianists): maximianist-reception says no reordination and no repeated baptism of those received; it never says "ordained again" was our rule and never says the council took them back. Sound.
- 11 (sermon): church-of-the-martyrs claim says "Their accounts are read aloud" of our dead on the appointed day; this fits ch. I (acts read at the yearly feast). It does not say the sermon itself was read every year. Sound.
- 12 (persecutions): church-of-the-martyrs gives no count and no "second". Sound.
- 20 (limits): finding 1. Other limit wording ("surviving", "survives", "reaches this record") stands only in etic held_against and concedes fields, which are not spoken.

## For the project lead

- Possible widening: Augustine, Enarr. in Ps. 132.6 (augustine_enarrationes-in-psalmos-lat_migne-pl36-37.txt, lines 123416-123446) for the name agonistici. Still no source record.
- Whether don.source.petschenig-scripta-contra-donatistas-csel51-53 licenses the Breviculus for claims (round 1 finding 4; part 9).
- "single-channel" in circumcellion-agonistici concedes is build wording, left by round 1's ruling.
- "Bagai" as the council's name in maximianist-reception held_against 1 rests on NPNF notes (round 1 finding 8).
- "(305)" for Cirta in the cirta-reserved-to-the-lord claim and means, set against OG-32 "the Cirta date stays disputed". Not touched in this pass; dates are the lead's.

## What was searched

- `git diff 3fa0df13 5e6a07e4` and `git diff bf700a7e 5e6a07e4` for all 8 records; `git show 3fa0df13:` of circumcellion-character for the part 11 item.
- Each record read whole at 5e6a07e4; each notes file's "Round 1 review fixes" section.
- grep of all round 1 review files for each id (parts 9, 11, 13 name records of this set).
- Passages printed: monumenta-vetera-donatistarum_migne-pl8.txt lines 320-330, grep for "ministrantes" and "neotericis" (503, 520); npnf104 lines 10178-10182 and 10353; augustine_enarrationes-in-psalmos-lat_migne-pl36-37.txt lines 123418-123428 and grep "gonistic"; optatus_libri-vii-critical_ziwsa1893.txt lines 7025-7039; optatus_libri-vii-lat_ziwsa1893-csel26-tei.txt line 3687; optatus_against-the-donatists.txt lines 2000-2002.
- YAML parse of all 8 records with a duplicate-source check. grep over the 8 records for "only through", "no vendored", "single-channel", "survive", "our record", "modern", "seated" and "three times".

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff, and a test of the twenty shared matters in the spoken fields of every record, changed or not. Across the 20 files it returned 11 pass (parts 1, 3, 8, 9, 11 and 13 clean; parts 6, 12, 17, 18 and 19 with non-blocking findings) and 9 revise (parts 2, 4, 5, 7, 10, 14, 15, 16 and 20), with 15 blocking and 27 non-blocking findings. Every round 1 finding was found fixed or rightly declined, and no date was missing. Most of the blocking findings stood in sentences the fix round had not touched: a shared matter still told another way (the Maximianists, Marculus's vision, a limit said as a lack), four line ranges, and one false limit. The build thread opened each passage and applied all 42 (commit 4781c580, 33 records). Where its words differ from the reviewer's, the record's notes file gives OLD and NEW under "Round 2 review fixes (applied by the build thread)". The departures: `don.story.bagai-reconciliation` (telling, `tellable_as` and `use_note.means` brought to one shape for the reception of the two bishops); `don.dw.the-emperor-and-the-church` (the limit on Donatus's sentence, raised from outside its part); `don.story.tyconius-condemnation` (two telling sentences made true to the letter's words); `don.contested.bishop-count-411-conference` (`use_note.means`); `don.contested.rebaptism-boundary` (the limit kept in the record's own third person); `don.demo.did-the-empire-change-you` (the list opens "Among those times,"). The line range in the notes file of `don.figure.augustine` was corrected there. Items the reviewers listed for the project lead are in the tracker entry OG-74.

The round 2 corrections went to round 3, the last round the build cycle allows.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
