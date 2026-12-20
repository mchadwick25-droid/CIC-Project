# alx full-read fix pass: independent review, round 1, part 9 (figure records)

Reviewer: independent Opus review, round 1

VERDICT: PASS WITH NON-BLOCKING. Blocking findings: 0. Non-blocking findings: 3. Dates to restore: 0. Changed records reviewed: 6. Unchanged records read a second time: 3 of 4.

Repo `/home/claude/cic-project`, branch `claude/records-full-read-alx`, HEAD `ef6f6dd8cc878442feb81f84768b61a11bc6c0a7`, diffed against base `6a47f10fec1d786618199a196adf3dbeee11e809`. Read-only. Only this file was written.

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| alx.figure.athanasius | 1 (`bridge_line` span) | Supported. One non-blocking consistency note (finding 1). |
| alx.figure.clement | 1 (`bridge_line` limit), 2 sources added, body removed | Supported. No finding. |
| alx.figure.demetrius | 1 (`bridge_line` ranking), 1 source added, body removed | Supported. No finding. |
| alx.figure.didymus | 2 (`bridge_line` sentences 1 and 3), 1 source added, body removed | Supported. Hold warranted. One non-blocking consistency note (finding 3). |
| alx.figure.origen | 1 (`bridge_line` sentence 1), 1 source added, body removed | Supported. No finding. |
| alx.figure.pantaenus | 1 (`bridge_line` sentence 2), 1 source added, body removed | Supported. One non-blocking over-shrink (finding 2). |

Front matter, all six: no confidence field changed (the diff touches only `sources`, `bridge_line` and the body). Bodies are now empty. Figure records carry no `use_note` at all, before or after this pass (schema `engine/m1/schemas.py` lines 396-411 makes it optional; no alx figure has one), so the `use_note.status` and `not_for` checks do not apply; see "For the project lead". `status` stays `ready`. The only spoken field of a figure is `bridge_line` (`engine/m1/spoken_fields.py` line 263, and the `figure` entry at line 154). No new `bridge_line` holds "modern", a scholar's name, a year past the window, or a record-talk word ("whose books we still have", "whose name was kept", "is told" are not on the list).

### Sentence checks

alx.figure.athanasius, `bridge_line`: "through some forty-six embattled years". Socrates IV.20, `cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml` lines 13310-13322: "having governed that church amidst the greatest perils forty-six years". Matches, and matches the record's own `dates.died` and alx.term.homoousios line 49. The old "forty-five" rested on the standard 328-373 count; the change rests on a primary text, so it is not a date to restore.

alx.figure.clement, `bridge_line`: "though only a little of his life is told". True and milder than the old "almost nothing". Told in vendored texts with source records: Stromateis I.1 (anf02 lines 27484-27495, "Of these the one, in Greece, an Ionic ... having tracked him out concealed in Egypt, I found rest"); Eusebius VI.6 (npnf201 lines 33009-33088, "having succeeded Pantænus, had charge at that time of the catechetical instruction in Alexandria"); Eusebius VI.11 (npnf201 lines 33611-33616, "Clement, the blessed presbyter, a man virtuous and approved"); Jerome 38. The two new source loci check out at the lines given.

alx.figure.demetrius, `bridge_line`: "whose office clashed with Origen, the school's famed teacher". Eusebius VI.8, npnf201 lines 33216-33233: "becoming great and distinguished among all men, the same Demetrius ... wrote of his deed as most foolish to the bishops throughout the world" and "his fame increased greatly, and his name became renowned everywhere ... But Demetrius ... accused him bitterly". VI.3, lines 32797-32799: "the catechetical school had been entrusted to him alone by Demetrius". Supported. "Greatest" was a ranking; its removal is right. No new link added.

alx.figure.didymus, `bridge_line`:
- "A blind teacher of Alexandria." Teacher: Jerome, On Illustrious Men 126 (npnf203 lines 41689-41691, "Ambrose ... of Alexandria, pupil of Didymus"). Blind: Palladius IV (line 211). Supported.
- "Later tellers say he was held a great bulwark of the true faith against the Arians." Socrates IV.25, npnf202 lines 13848-13850: "Didymus was then regarded as the great bulwark of the true faith, answering the Arians". Attribution to later tellers is right (Socrates writes after the window). No quoted span is claimed. Supported.
- Removed "remembered as heading the school" (held). I searched npnf202, npnf203, palladius_lausiac-history, npnf201 for Didymus with school or head. Socrates IV.25 (lines 13797-13852), Jerome 109 (lines 41448-41467), Jerome 126 and Palladius IV do not say it. Sozomen III.15 does (npnf202 lines 31953-31954, "an ecclesiastical writer and president of the school of sacred learning in Alexandria"), but no alx source record covers Sozomen (grep of `records/alx/source/` for "sozomen" finds only the shared file name in the Socrates record). The npnf203 line 44086 words are an editor's. The hold is warranted under the brief.
- Removed "He was among the last great voices of that tradition." A ranking plus "last". Palladius IV praises him highly ("he surpassed all the ancients in knowledge", line 211), but nothing gives "last". The replacement is supported; not an over-removal.

alx.figure.origen, `bridge_line`: "The school's renowned and contested teacher." Eusebius VI.8 lines 33228-33233 ("his name became renowned everywhere ... But Demetrius ... accused him bitterly"). Supported. Unchanged sentences two and three re-checked: Athanasius, De Decretis 27 (npnf204 lines 28646-28655, "the labour-loving ... Origen" and "what he has written as if inquiring and by way of exercise, that let no one take as expressive of his own sentiments"); Socrates IV.25 lines 13823-13830 (Didymus's commentaries on Origen, his detractors "mere cavilers"). Fair.

alx.figure.pantaenus, `bridge_line`: "He had been trained among the Stoic philosophers." Eusebius V.10, npnf201 lines 28574-28576: "as he had been educated in the philosophical system of those called Stoics". Fair paraphrase. Removing "who became a Christian" is right: no vendored ancient line tells a conversion from Stoicism (the "originally a Stoic philosopher" words at npnf201 ~line 28490 are the editor's note). See finding 2 on "philosopher".

## Findings

1. NON-BLOCKING. alx.figure.athanasius, `bridge_line` against `dates.floruit`. The bridge line now says "some forty-six embattled years"; the record's own floruit still says "bishop 328-373", which counts to 45. Both stand on something (Socrates IV.20, npnf202 lines 13320-13321, "forty-six years"; the standard dating for 328-373), and "some" softens the bridge line, so nothing is wrong. A reader who sees both may still notice the gap. Minimal fix, if the lead wants the line to name its witness as alx.term.homoousios does: "the bishop who held the line drawn at Nicaea through what later tellers count as forty-six embattled years, and wrote the treatise on the Word made flesh". Or leave as is.

2. NON-BLOCKING. alx.figure.pantaenus, `bridge_line`, old words "He was a Stoic philosopher who became a Christian." New words "He had been trained among the Stoic philosophers." The conversion clause was rightly cut, but the rewrite also drops that he was himself counted a philosopher, which a vendored text with a source record in this world says plainly: Jerome, On Illustrious Men 36, `cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml` line 40205: "a philosopher of the stoic school". The new line is true, only thinner. Minimal fix: "Jerome calls him a philosopher of the Stoic school."

3. NON-BLOCKING. alx.figure.didymus, `bridge_line` against `dates.floruit`. The bridge line dropped "remembered as heading the school" as resting on Sozomen only. The floruit still says "remembered by later tradition as heading the catechetical school in its final line" and still rests on the same unrecorded Sozomen III.15 (npnf202 lines 31953-31954). The fixer could not touch a dates field. The record now tells the headship in one field and withholds it in another. The dates `born`/`died`/`floruit` strings are handed to the frontend with the figure (`engine/m4/name_bridge.py` line 169, `"dates": figure.get("dates")`). Minimal fix: once the lead rules on a Sozomen source record, either add it and let both fields say "later tellers say he led the school", or drop the clause from the floruit.

## Dates to restore

None. No AD year or span was removed or changed in this set on the ground of an editor's dating. The one span changed (Athanasius, forty-five to forty-six) rests on Socrates IV.20, a primary text, not on an editor.

## Rulings on the fixers' unsettled items

- alx.figure.athanasius, `dates.floruit` "the dominant late-horizon voice": STRETCH (a ranking). It is not a spoken field, but dates reach the frontend. Nothing vendored ranks him over Didymus or Antony in those years. Minimal rewording: "bishop 328-373, five times sent away or made to flee; much of the late horizon is heard in his writings".
- alx.figure.athanasius, `born` "c. 296-298" and `floruit` "328-373": dates rule; stay. Policy for the lead.
- alx.figure.clement, `dates.floruit` "(left during the Severan persecution)": FAIR, not editor-only. Eusebius VI.3, npnf201 lines 32671-32673: "there was no one at Alexandria to give instruction in the faith, as all were driven away by the threat of persecution"; Eusebius VI.6 (lines 33009-33088) puts Clement in charge of the instruction "at that time"; Eusebius VI.1-2 sets that persecution under Severus. Clement's own leaving is a fair synthesis of these, and Alexander's letter (VI.11, lines 33611-33616) shows him later away from Alexandria. No rewording needed.
- alx.figure.clement, `born`/`died`/`floruit` years: dates rule; stay.
- alx.figure.demetrius, `died` "232" and `floruit` "189-232": dates rule; stay. Eusebius VI.26 (npnf201 lines 36334-36335) gives the forty-three years; the start year is the editor's (line 36337).
- alx.figure.didymus, Sozomen source record: policy, under "For the project lead".
- alx.figure.didymus, `dates.floruit` headship clause: rests on Sozomen III.15 (npnf202 lines 31953-31954), a text with no source record here. UNSUPPORTED within the world's recorded sources until the lead rules; see finding 3. "Until his death in 398" and `born`/`died`: dates rule; stay.
- alx.figure.origen, `dates.died` "Tyre": SUPPORTED by Jerome, On Illustrious Men 54, npnf203 lines 40589-40591: "died at Tyre, in which city he also was buried". alx.source.jerome-de-viris exists. Adding that locus to `sources` would be good housekeeping, not a fault.
- alx.figure.origen, `born`/`died`/`floruit` years: dates rule; stay.
- alx.figure.pantaenus, `died`/`floruit` years: dates rule; stay.

## Second read of unchanged records

I read alx.figure.antony, alx.figure.gregory-thaumaturgus and alx.figure.heraclas sentence by sentence (the ones with a limit, a singling-out and a causal framing). alx.figure.dionysius was not read a second time. No faulty sentence found.

- alx.figure.antony, `bridge_line`: "the landowner's son who gave his land away and went out" is supported by Vita Antonii 1-2, npnf204 lines 31212-31252 ("possessed considerable wealth"; "went out immediately from the church, and gave the possessions of his forefathers to the villagers—they were three hundred acres"). "the man through whom this city's church saw what the desert meant" is fair: the Life is the city bishop's portrait, and Vita 69-70 (lines 32930-32955) has "all the people in the city ran together to see Antony". The fixer's unsettled note on `floruit` "known to this world chiefly through Athanasius's portrait": FAIR. The Syriac Life is the same Life under Athanasius's name (alx.source.vita-antonii-syriac, divergence_note and attribution_status), and Palladius and Socrates IV.25 mention him only briefly.
- alx.figure.gregory-thaumaturgus, `bridge_line`: "told us, in his own voice, what Origen's teaching was like at Caesarea" is supported within the world by Jerome, On Illustrious Men 65, npnf203 lines 40777-40787 ("to Cæsarea in Palestine ... Theodorus, on his departure, wrote a panegyric of thanks to Origen, and delivered it before a large assembly, Origen himself being present"), and Eusebius VI.30, npnf201 line 36568. The Address itself names only Palestine (anf06 lines 2845-2860). The limit "the one first-person account of it" holds: I searched npnf201 for other first-person accounts of Origen; Porphyry's "a man whom I met when I was young" (Eusebius VI.19, lines 34985-34987) is an outsider's polemic, not a student's account of the teaching at Caesarea, and Firmilian's visit (VI.27) is told in the third person.
- alx.figure.heraclas, `bridge_line`: "the pupil who took over the teaching from Origen and then the bishop's chair" is supported by Eusebius VI.3 (line 32680, Heraclas among the first pupils), VI.26 (lines 36333-36339, "leaving the charge of the catechetical school in that city to Heraclas ... and Heraclas succeeded him") and VI.29 (lines 36553-36558). "teaching and office joined in one man" is fair: he held each in turn.

## For the project lead

- Sozomen. Sozomen III.15 (npnf202 lines 31953-31954) is the only ancient vendored line calling Didymus head of the school. With an alx source record for Sozomen, the Didymus headship could return in `bridge_line` as later tellers' word, and the floruit would then stand on it. The same matter touches other records in the world (alx.story.didymus-meeting, alx.term.catechetical-school).
- Figure records have no `use_note`. The brief's `use_note.status` check cannot apply to them. If figures should carry a provisional or reviewed mark after a spoken field changes, the schema allows `use_note` on any record, but none of the ten alx figures has one.
- Dates fields are not spoken fields, but `engine/m4/name_bridge.py` line 169 passes `dates` to the frontend with each figure. Two items above (Athanasius "the dominant late-horizon voice"; Didymus headship in floruit) sit there because fixers were barred from dates fields. The lead may want a rule for non-date words inside dates fields.

## For the build thread: same fault elsewhere

- alx.story.origen-demetrius, `tellable_as` (a spoken and participant field, `engine/m1/spoken_fields.py` lines 247 and 265), line 50: "the remembered rupture between the city's greatest teacher and its bishop". The same ranking "greatest" was removed from alx.figure.origen and alx.figure.demetrius in this pass. The story record was changed in this pass but this line was left. Minimal fix: "the remembered rupture between the city's renowned teacher and its bishop".

## What was searched

- `git diff 6a47f10f..ef6f6dd8` for each of the six changed records; each record read whole in the working tree; the fixer notes for all ten records in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/alx/`.
- npnf202 (Socrates IV.20 lines 13300-13325; IV.25 lines 13795-13855; Sozomen III.15 lines 31944-31960).
- npnf201 (Eusebius V.10 lines 28482-28580; V.11 lines 28695-28724; VI.3 lines 32660-32682 and 32790-32802; VI.6 lines 33005-33090; VI.8 lines 33210-33236; VI.11 lines 33600-33618; VI.19 lines 34980-35010; VI.26 lines 36322-36342; VI.29 lines 36548-36560; grep for "Heraclas", "threat of persecution", "met when I was").
- npnf203 (Jerome 36 lines 40200-40224; 54 lines 40586-40593; 65 lines 40775-40790; 109 lines 41448-41468; 126 lines 41685-41695; grep for "Didymus", "panegyric").
- npnf204 (Athanasius, De Decretis 27 lines 28640-28662; Vita Antonii 1-2 lines 31210-31256 and 69-70 lines 32915-32962; Prolegomena line 7262; grep for "forty-five", "forty-six").
- anf02 Stromateis I.1 lines 27478-27497; anf06 Address lines 2840-2870 and grep for "Cæsarea"; palladius_lausiac-history line 211.
- records/alx: grep for "Stoic", "greatest", "almost nothing", "forty-five", "forty-six", "became a Christian", "last great", "heading the school", and Didymus with school, head, last, bulwark, teacher; the list of vendored files named by `records/alx/source/*.md`; grep of source records for "sozomen".
- engine/m1/schemas.py (use_note, figure), engine/m1/spoken_fields.py, engine/m4/name_bridge.py, to fix which figure fields are spoken and which reach the frontend.
- Not checked: the seven build-thread reading-card trims, because none falls in this set (all six changed records are figures with no reading card).

## Disposition

Written by the build thread after the review, 2026-12-20. Every blocking finding, every non-blocking finding with a concrete fix, and every ruling that found a sentence faulty was applied in the fix round (commit 310dbeba), except findings that ask to change a `name`, `names`, `dates`, `years` or `divergence_note` field, which are left for the project lead, and the few the fixer declined with reasons. Round 1 listed no dates to restore in any part; whether years that rest only on an editor's dating may be voiced is the project lead's open question, carried in this world's Open Gaps entry OG-63. Each record's notes file in `records_full_read_2026-12-20/alx/` has a section "Round 1 review fixes" saying what was applied as worded, applied in other words, or declined, and why. "Same fault elsewhere" items were passed to the fixer holding that record. Items under "For the project lead" were left as they are and are carried in OG-63. The fix round went to a round 2 recheck.

Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
