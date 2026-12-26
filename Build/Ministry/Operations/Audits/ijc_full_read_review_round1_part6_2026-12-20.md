# Review of the ijc full-read fix pass, round 1, part 6

Reviewer: independent Opus review, round 1

Range: `09aa8fc1..2b2fa4e6`, branch `claude/records-full-read-ijc`. Set: 1 changed record (`ijc.figure.constantine`), 7 unchanged records (`ijc.figure.ambrose`, `ijc.figure.constantius`, `ijc.figure.damasus`, `ijc.figure.eusebius-caesarea`, `ijc.figure.julius`, `ijc.figure.justina`, `ijc.figure.leo`).

VERDICT: REVISE. 2 blocking, 4 non-blocking. The one changed record passes with one non-blocking note. Both blocking findings come from the second read of unchanged records.

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| ijc.figure.constantine | 1 spoken sentence (`bridge_line`, first sentence); 2 `sources` loci; body removed | Pass, one non-blocking note (finding 1) |

### What I checked in ijc.figure.constantine

- `bridge_line` OLD: "He was the emperor who stopped the hunt for the church and began to fund it." NEW: "He was the emperor who gave the church back its worship and began to fund it."
  - Lactantius, Of the Manner in Which the Persecutors Died, ch. 24, `cic/texts/anf07_lactantius-apostolic-constitutions-didache-liturgies.xml`, line 10337: "Constantine Augustus, having assumed the government, made it his first care to restore the Christians to the exercise of their worship and to their God". The line number in the new locus is exact, and the notes' quote matches word for word.
  - Funding: Eusebius, Church History X.6, `cic/texts/npnf201_eusebius-church-history-life-of-constantine.xml`, lines 50766-50772: "Constantine Augustus to Caecilianus, bishop of Carthage. Since it is our pleasure that something should be granted in all the provinces of Africa and Numidia and Mauritania to certain ministers of the legitimate and most holy catholic religion, to defray their expenses ... three thousand folles." This supports "began to fund it".
  - The change removes the false picture that Constantine had hunted the church. It matches the world file's entry 52 and the brief's line on this matter. `grep` for "stopped the hunt", "hunting the church" and "stop.* hunt" across `records/ijc` and `records/worlds/ijc.yaml` finds no remaining instance.
  - No new ranking, universal, scheme or link. No quoted span. No record-talk words.
- Second sentence, unchanged: "His alliance made a bishop's office a power the state had to reckon with." Fair synthesis. Eusebius, Life of Constantine IV.27, same file, lines 66848-66851: "He likewise added the sanction of his authority to the decisions of bishops passed at their synods, and forbade the provincial governors to annul any of their decrees".
- `sources`: Lactantius locus now begins with "24 (...line 10337)". The Lactantius source record's `work` reads "esp. ch. 44 ... and ch. 48". That is "especially", not "only", so ch. 24 is within scope. The Eusebius HE locus adds X.6, which lies inside "Books VIII-X" in `ijc.source.eusebius-historia-ecclesiastica`. No entry added or removed. Both `license: public-domain` lines are unchanged and on their own entries.
- Front matter: confidence unchanged. Figure records in this world carry no `use_note`, so there is no status to set. No figure record in the pass gained one (checked the figure diff). `status: ready` is unchanged. The body is now empty, as the brief requires.
- Removed body: it held build notes only (cross-references, an author caution, a modern historian's name, and the line that Eusebius of Nicomedia baptized him). None of it was a spoken field. Removing it was required because the record changed. It does not count as an over-removal.
- Dates: the diff changes no date, name or span.
- Consistency: the new line agrees with `ijc.force.constantine-alliance` `description`, which dates the legal end of persecution from Galerius's edict of 311 and Milan 313. It also agrees with the `telling` of `ijc.story.vision-and-alliance`, which now ends "Constantine won at the bridge, and within a year toleration was law." None of the seven unchanged figure records in this set says Constantine hunted the church.

## Findings

1. NON-BLOCKING. `ijc.figure.constantine`, `bridge_line`: "He was the emperor who gave the church back its worship". Lactantius ch. 24 (line 10337) speaks of Constantine restoring "the Christians" when he took power. At that point he ruled only his father's lands. Galerius's edict of 311 had already let Christians "hold their conventicles" in law (Lactantius ch. 34, which `ijc.force.constantine-alliance` cites at lines 10480-10498). The words "the emperor who gave the church back its worship" are true of what he did. They lean toward his being the only one who did it. This is not wrong, but it could be tighter. Minimal fix: "He was the emperor who gave the Christians in his lands back their worship and began to fund the church."

2. BLOCKING (second read, unchanged record). `ijc.figure.ambrose`, `bridge_line`: "He went from governor to bishop in about a week, by his Vita's telling." The Vita says otherwise. Paulinus, Life of Ambrose, `cic/texts/paulinus-milan_vita-ambrosii_kaniecka1928.txt`:
   - ch. 8, lines 3306-3307: after the people called for him, "a relation was sent to the most kind emperor then Valentinian";
   - ch. 9, lines 3314-3317: "while the relation was pending he again prepared for flight and hid himself for some time on the estate of a certain Honorable Leontius. But when the answer was made to the relation he was betrayed";
   - ch. 9, lines 3326-3328: "on being baptized he is said to have fulfilled all the ecclesiastical offices and on the eighth day was consecrated bishop".

   The Vita's eight days run from his baptism, not from his time as governor. Before that came a report to the emperor, a reply, and a time in hiding "for some time" (Latin "aliquamdiu", line 3262). The sentence joins the two periods and shortens what the Vita tells. The fixer's notes call it "SUPPORTED" and quote only ch. 5 and the last line of ch. 9. `dates.floruit`, "baptized and consecrated within about a week", is accurate and is not affected. Minimal fix: "He was a governor when the people called him to be their bishop. By his Vita's telling, he was made bishop on the eighth day after his baptism."

3. BLOCKING (second read, unchanged record). `ijc.figure.julius`, `bridge_line`, second sentence: "Among the letters we hold, his is the earliest to voice that claim." "Among the letters we hold" is archivist wording. The project lead's ruling of 2026-12-16 (world file, decisions) forbids the voice to speak of its evidence that way. The brief names this exact phrase as a finding. The fixer flagged it under Not settled but left it. The ranking itself is fair: Julius's letter in Athanasius, Defence against the Arians 35, `cic/texts/npnf204_athanasius-select-works-letters.xml`, lines 23550-23552, says "Are you ignorant that the custom has been for word to be written first to us, and then for a just decision to be passed from this place". Eusebius reports that Victor and Stephen wrote letters (HE V.24, lines 31416-31424; VII.5, lines 39444-39448), but neither report claims a right to review another church's judgment. Minimal fix: "Of the letters we tell, his is the first to voice that claim."

4. NON-BLOCKING (second read, unchanged record). `ijc.figure.julius`, `bridge_line`, third sentence: "Victor, about 190, and Stephen, 256, made Roman claims earlier still." The content is supported by Eusebius HE V.24, lines 31416-31418 ("Victor, who presided over the church at Rome, immediately attempted to cut off from the common unity the parishes of all Asia"), and VII.5, lines 39444-39446 (Stephen "had written previously concerning Helenus and Firmilianus ... saying that he would not commune with them"). But the record's only `sources` entry is Athanasius. `ijc.source.eusebius-historia-ecclesiastica` licenses "Books VIII-X ... earlier books used only as background". Books V and VII lie outside that. The sentence is old, so this is not the brief's rule (b) on new sentences. It goes to the project lead (see below). The years "about 190" and "256" are editor or standard dating. They stay under the dates rule.

5. NON-BLOCKING (second read, unchanged record). `ijc.figure.damasus`, `sources` locus "ch. 103 (npnf203 line 41380, verified verbatim)". Line 41380 is the chapter's `div3` heading. The words of the notice, "had a fine talent for making verses and published many brief works in heroic metre", begin at line 41382 and run to 41383 in `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml`. Fix: change the locus to "line 41382".

6. NON-BLOCKING, for the build thread (outside this set; see "Same fault elsewhere"). `ijc.force.constantine-alliance`, `sources` Lactantius locus added in this pass: "24 (...line 10339)". The sentence "made it his first care to restore the Christians" is at line 10337 (`grep -n` result). Line 10339 is the footnote's paragraph. The two records now cite the same sentence at two different lines.

## Dates to restore

None. The diff for `ijc.figure.constantine` changes no year, span, name or date key.

## Rulings on the fixers' unsettled items

- `ijc.figure.constantine`. "Dates: `dates.died` ... `dates.floruit` ... rest on the standard chronology". This is a policy item and goes to the project lead unchanged.
- `ijc.figure.constantine`. "`names` scholarly tag 'c. 272/273-337, sole emperor 324-337'". This is a policy item and goes to the project lead unchanged.
- `ijc.figure.constantine`. "entry 52 fix ... belongs to that story's holder". This needs no ruling. I checked: the story no longer says it, and this record agrees with Lactantius ch. 24.
- `ijc.figure.julius` (unchanged; the fixer's Not-settled item on a spoken sentence). "Among the letters we hold". STRETCH in form. It is archivist wording that a ruling forbids. Ruled in finding 3, with the rewording "Of the letters we tell, his is the first to voice that claim."
- `ijc.figure.damasus` (unchanged). `dates.floruit` "the martyr-epigram program; the see's self-presentation as guardian of apostolic memory". UNSUPPORTED by any ijc vendored text. Jerome, De Viris 103 (npnf203 lines 41382-41383), says only that Damasus wrote verses in heroic metre. It says nothing about martyrs or tombs. The brief records that the tomb inscriptions rest only on a modern editor's note and were held. The second phrase is a modern characterization. If `dates.floruit` is ever voiced, it should read "bishop of Rome 366-384; a writer of verse". As a dates key this pass may not change, it goes to the project lead.
- `ijc.figure.ambrose` (unchanged). `dates.floruit` parenthesis "an irregular path remarkable enough to be recorded, not a general rule". This is build talk in a dates key and goes to the project lead.
- `ijc.figure.justina` (unchanged). `dates.floruit` "no formal regency title is attested". This is record-talk ("attested") in a dates key and goes to the project lead.

## Second read of unchanged records

The three I read in full, sentence by sentence, chosen for limits, rankings and dates:

- `ijc.figure.ambrose`. Sentence 1 is contradicted by the Vita (finding 2). Sentence 2, "in a church the court wanted taken, he told the people that the emperor is within the Church, not above it", is supported by the Sermon against Auxentius 35-36, `cic/texts/npnf210_ambrose-select-works-letters.xml`, lines 42655-42663: "The Church belongs to God, therefore it ought not to be assigned to Caesar" and "For the Emperor is within the Church, not above it." Sources check: the Augustine Confessions locus "IX.7" is within that source record's "Book 9 ch. 7 and Book 8 ONLY". The Paulinus entry's `license: referenced-only` matches the five other ijc entries for that source.
- `ijc.figure.julius`. Sentence 1 is supported (Athanasius, lines 23550-23552). Sentence 2 uses forbidden wording (finding 3). Sentence 3 is supported in content but rests on books outside its source record's scope, with no sources entry (finding 4).
- `ijc.figure.justina`. "The empress who demanded a basilica for the Homoian faith she truly held." Fair synthesis. Sozomen VII.13, `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml`, lines 41170-41174: "Justina ... having espoused the Arian heresy ... to obtain the predominance of the form of belief set forth at Ariminum". Theodoret V.13, npnf203 lines 16333-16334: "the Arian teaching which she had long ago received". Ambrose Ep. XX.12, npnf210 lines 41570-41571: "Wherever that woman goes, she carries with her all assemblage". The words "demanded a church" in Theodoret appear only in the editor's endnote at line 16331 and are not relied on. "We know her words only as her enemies told them." This is a true limit and is said in the community's words. Every ijc vendored teller of her (Sozomen, Theodoret, Paulinus, Augustine IX.7, Ambrose) is hostile, and none gives her own words outside their telling. Theodoret is not in the record's `sources`, but Sozomen alone carries "Homoian", so this is not a finding.

I also read, as a lighter check, the `bridge_line` of `ijc.figure.damasus` and `ijc.figure.leo`:
- Damasus: supported by Jerome 103. The locus line is off by two (finding 5).
- Leo: supported by the acts of Chalcedon, `cic/texts/npnf214_seven-ecumenical-councils.xml`, line 20000: "Peter has spoken thus through Leo."

I did not read `ijc.figure.constantius` or `ijc.figure.eusebius-caesarea` sentence by sentence.

## For the project lead

- Whether `ijc.source.eusebius-historia-ecclesiastica` should be widened beyond "Books VIII-X" to cover V.24 (Victor) and VII.5 (Stephen), which `ijc.figure.julius` already speaks from. If not, that sentence needs another footing or should be cut.
- Dates and scholarly name tags in `dates.*` and `names` (Constantine, Julius, Damasus, Ambrose, Justina) rest on standard chronology. This is open under your dates ruling.
- Build talk inside `dates.floruit` keys (Ambrose "remarkable enough to be recorded"; Justina "no formal regency title is attested"; Damasus "martyr-epigram program", which no ijc vendored text supports). Is `dates.floruit` a spoken field?
- Unchanged figure records keep bodies with build notes and modern scholars' names (Ambrose, Damasus, Julius, Justina, Leo). The brief allows this for unchanged records. Noted only.

## Same fault elsewhere (for the build thread)

- `ijc.force.constantine-alliance`, Lactantius locus "24 (Constantine's first care on taking power was to restore the Christians to their worship; ... line 10339)". The sentence is at line 10337 (finding 6).

## What was searched

- `git diff 09aa8fc1 2b2fa4e6` for the changed record and for `records/ijc/figure/` as a whole. Also `git diff --stat` for `records/ijc` and the diff of `ijc.force.constantine-alliance`.
- `grep -rn "stopped the hunt\|stop.* hunt\|hunting the church"` across `records/ijc` and `records/worlds/ijc.yaml`.
- `grep -n` for "made it his first care to restore" (anf07), "Since it is our" (npnf201), and "Peter has spoken" (npnf214).
- Source record `work:` lines for all 30 ijc source records, and the licenses carried by every ijc entry for Lactantius, Eusebius HE and Paulinus.
- `grep -rn -i damasus` across `cic/texts`, filtered for epigram, inscription, tomb and martyr. The only hit in an ijc vendored file is Theodoret npnf203 line 36803, which does not speak of inscriptions.
- Passages read in place, with line numbers as cited above: anf07 10330-10340; npnf201 31414-31425, 39440-39450, 50760-50775, 66845-66852; npnf203 41375-41392, 16324-16345; npnf204 23546-23554; npnf202 41168-41176; npnf210 41455-41462, 41568-41572, 42650-42666; npnf214 19990-20002; Paulinus kaniecka1928 3108-3116 and 3240-3330 (Latin and English of ch. 7-9).
- The notes files for all eight records in the set.

What I could not check: whether `dates.floruit` is a spoken field in this world's engine. I ran no engine code, per the brief.

## Disposition

Written by the build thread after the review, 2026-12-20. Round 1 returned 14 revise and 2 pass across the 16 files, with 44 blocking findings and no date to restore. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 1c1f8d56), with these exceptions: findings that ask to change a `name`, `names`, `dates`, `floruit`, `use_note.years`, `formation_confidence`, `divergence_note`, `verification_state`, `retrieve_when` or `speaker_or_author` field are left for the project lead; findings on the word "modern" in `senses.translational`, `false_friend`, `modern_lens_note` and `modern_contrast` are left for the project lead, because those fields speak to today's hearer by design and the gate passes them; findings on the unvoiced bodies of unchanged records are left for the project lead; optional points that would add a claim were not added; and the few the fixer declined with reasons. Each record's notes file in `records_full_read_2026-12-20/ijc/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. Items one reviewer raised about another set's record were passed to the fixer holding that record.

Source-record scope. Most of the blocking findings were of one kind: the first pass had grounded a sentence in a passage of a vendored file that the world's own source record does not take in (Confessions outside Book 9 ch. 7 and Book 8; City of God XIII and XVI; Eusebius HE V.24; Leo Letter XVI; Ambrose Ep. LVII; Ammianus XIV and XXI; the editors' prefaces). In the fix round each such `sources` entry and each sentence that stood only on it was taken out; a limit the first pass had rightly softened stays softened; and the passage is listed in the record's notes under "Possible widening for the project lead". Whether any source record should be widened is the project lead's, and is carried in this world's Open Gaps entry for this read.

One thing the build thread did itself after the fix round and before the commit: the spelling gate flagged "metre" in an unquoted sentence of `ijc.contested.damasine-decretals`, and it now reads "meter"; the quoted Jerome text elsewhere keeps its own spelling. The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
