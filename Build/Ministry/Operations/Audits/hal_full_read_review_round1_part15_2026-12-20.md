# hal full-read fix pass: independent review, round 1, part 15

Reviewer: independent Opus review, round 1

Branch `claude/records-full-read-hal`, HEAD `bbdb13a8`, base `3a71d46a`. Set: six changed quote records (hal_R15_changed.txt) and two unchanged quote records (hal_R15_unchanged.txt).

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 3 non-blocking; 0 dates to restore; 1 ruling, which waits on the project lead under OG-24)

## Changed records

| Record | Sentences changed | Result |
|---|---|---|
| hal.quote.hail-bethlehem | 2 (modern_lens_note; not_for[1]), locus widened, body | Pass |
| hal.quote.helmeted-preface | 1 (modern_rendering), body | Pass |
| hal.quote.i-gather-the-rose-from-the-thorns | 3 (modern_lens_note x2; means), locus extended, 1 new sources entry, body | Pass, one non-blocking note (finding 3) |
| hal.quote.innocent-ravages | 1 (modern_lens_note), locus widened, body | Pass, one non-blocking note on an unchanged sentence (finding 1) |
| hal.quote.let-her-be-brought-up-in-a-monastery | 2 (means; modern_lens_note), body | Pass |
| hal.quote.no-one-preferred-to-the-seventy | 3 (modern_lens_note), locus widened, body | Pass, one non-blocking note (finding 2); one item for the lead |

What I checked for each changed record: `git diff 3a71d46a bbdb13a8`, the whole record in the working tree, every changed sentence against the lines the notes give, every new or changed locus printed out, quote `text`, `speaker_or_author` and `license` untouched (all six untouched), no confidence mark raised (no confidence line changed in any of the six), `use_note.status` set to provisional where a use_note exists (five of five; no-one-preferred has no use_note), bodies empty or citation sentences only (rose and let-her empty; the other four one citing sentence each), `means` one sentence, `not_for` at most four lines (all at three or fewer), no new record-talk word in a changed spoken sentence, the pins (hail-bethlehem still Jerome's).

Sentence-level results, in brief:

- hail-bethlehem. "'House of bread' is the meaning of the name Bethlehem itself." Ep. 108 sec. 10, npnf206 lines 21151-21154: "Hail Bethlehem, house of bread, ... Hail Ephratah, land of fruitfulness". Jerome sets each name beside its meaning, so "the meaning of the name" is fair. "Hebrew" stood only on the editor's endnote 2789 ("The name means this in Hebrew.", lines 21151-21152); its removal is warranted. I grepped all vendored files for "house of bread": the other npnf206 hit (line 15597) is an endnote in unregistered Ep. 66. The widened locus 21151-21154 begins at the quoted line and ends inside sec. 10. The body cites 21151-21153, which is where the quoted text itself stands; both are true.
- helmeted-preface. Rendering now carries "to the Scriptures" and "what", matching npnf206 lines 46908-46911 exactly; adds and drops nothing. The preface is div vii.iii.iv (line 46794), inside the registered vii.ii-vii.iv.
- rose. "It is a narrow one": Ep. 22 sec. 19, lines 5964-5967, "I do not detract from wedlock when I set virginity before it. No one compares a bad thing with a good. Wedded women may congratulate themselves that they come next to virgins." Supported. "Jerome's ranking of virginity above marriage drew attack in his own lifetime": Rufinus, Apology II.39 (div vi.xi.iii.xliv, chapter opens line 50557, "39." at 50559), npnf203 lines 50566-50570, "You yourself in the books you published against Jovinian ... declare marriage to be so disgraceful a state that its stain cannot even be washed away by the blood of martyrdom." The sentence says only that the ranking drew attack; it does not voice Rufinus's charge as true. Fair. The new entry is inside the registered div vi.xi (Book II is vi.xi.iii, line 48730); the range lies inside chapter 39; the license `public-domain` matches the nine other hal entries for this source. Removed "This is the sentence that got Jerome into trouble": no vendored text attacks this sentence. Rufinus II.5 (lines 49018-49030) attacks Letter XXII for its "infamous charges and foul reproaches ... against all orders", not for this line. Removal warranted. `means` dropped "only"; sec. 19 bears that out.
- innocent-ravages. "is Innocent's own reading of the violence: the devil at work through an unnamed man": Ep. 137, line 28471-28474, "which they say that the devil has perpetrated ... his human agent". "Later in the same letter he speaks again of the devil's power and the wiles of the old enemy": lines 28485-28486 "that the devil has shewn himself so powerful against you and yours", lines 28494-28495 "Beware then, brother, of the wiles of the old enemy". Supported. Locus 28468-28495 starts at the letter's first line of text (div2 at 28454) and ends inside it.
- let-her. `means`: Ep. 107 sec. 13, lines 20723-20730, "You will answer, 'How shall I, a woman of the world, living at Rome, surrounded by a crowd, be able to observe all these injunctions?' In that case do not undertake a burthen to which you are not equal. ... send her to her grandmother and aunt". "if Rome makes his rules too hard" is fair synthesis of that condition; "infant" stands at line 20739-20740 ("while she is still but an infant"). The new lens sentence "That is one plain answer to how a person came into this life here" claims no universal. Pass.
- no-one-preferred. "and they say the Septuagint translators erred in many places": npnf102 lines 36739-36741, "while they contend that the Septuagint translators have erred in many places". Corrects a real misattribution. "For him the question turns on the authority of the seventy, who he holds were moved by one divine Spirit, and on the version the churches have received": lines 36741-36742 "no one should be preferred to the authority of so many men"; 36744 "one spirit, without doubt divine"; 36753-36754 "the same Spirit who was in the prophets ... was also in the seventy men"; 36725-36726 "the Church has received this Septuagint translation just as if it were the only one". Supported. "In his own day, he says, the Latin churches used a Latin version made from the Septuagint": lines 36728-36730, "From this translation there has also been made a translation in the Latin tongue, which the Latin churches use." Supported. Held "the account that won ... for generations": the only text on later standing is Schaff's bracketed endnote 1217 (lines 36733-36738, "the Vulgate is still the authorized Bible of the Roman church"); removal warranted. Locus 36723-36755 lies inside chapter 43 (opens line 36715), inside the registered XVIII.42-44.

## Findings

1. hal.quote.innocent-ravages, `use_note.means`, NON-BLOCKING (unchanged sentence). Words: "reports Eustochium and the younger Paula's complaint of murders, fires and outrages". Ep. 137, npnf206 lines 28468-28470: "have deplored to me"; lines 28490-28492: "These ladies tell me that up to the present they have been in a state of too great apprehension to complain of what they have already suffered." Innocent says they did not complain. "complaint" sits against his own words. Fix: "reports what Eustochium and the younger Paula told him of murders, fires and outrages in their church's district, perpetrator unnamed."

2. hal.quote.no-one-preferred-to-the-seventy, `sources[0].locus`, NON-BLOCKING. Words: "lines 36723-36755". Line 36723 begins mid-sentence ("tongue into Greek, as Aquila, Symmachus, and Theodotion"); the sentence whose words the lens note uses ("the Church has received this Septuagint translation") opens at line 36721, "For while there were other interpreters". The cited words do stand inside the range, and it does not begin in chapter 42, so this is not wrong. Fix: "lines 36721-36755".

3. hal.quote.i-gather-the-rose-from-the-thorns, `modern_lens_note`, NON-BLOCKING. Words: "the three images all rank the product above the source". Kept from the old sentence. Here "source" means where the rose grows, not a text, so nothing is untrue; but the word list treats bare "source" as record-talk and a gate may flag it. Fix: "the three images all rank what is gathered above what it grows from."

No blocking finding. No new `sources` entry rests on an unregistered passage. No changed sentence voices an editor's heading, note or date as the ancient author's word. No telling field is in this set.

## Dates to restore

None. The diffs of all six changed records change no AD year or span. Each fixer listed the years left in place: hail-bethlehem "404", "around 386", years 386-404; helmeted-preface years 391-392; rose "in 384", years 384; innocent-ravages years 416-417, "who died in 404"; let-her "Around 403", years 403; no-one-preferred divergence_note "c. 426", "dead by seven years". All are still present.

## Rulings on the fixers' unsettled items

- hal.quote.no-one-preferred-to-the-seventy, `modern_lens_note`, "Augustine gives away every point of scholarship and then declines the conclusion." Reading at the passage: STRETCH. Augustine grants Jerome's learning and his three languages and reports the Jews' praise of the work (npnf102 lines 36730-36740), but he does not grant that the seventy erred: where another translator "is not found to agree with them, then we ought to believe that the prophetic gift is with them" (lines 36751-36752). The record's own corrected sentence before it now shows the error as the Jews' claim, so "every point" overreaches inside the record itself. A minimal true wording: "Augustine grants Jerome's learning and reports the Jews' praise of his work, and then declines the conclusion." This phrase is named in OG-24 as waiting on the project lead, so I leave the decision there and do not count it as a finding.
- All other "Not settled" items in the six changed records and the two unchanged ones are dates left as they were. They are correct to leave under the dates rule; nothing to rule.
- hal.quote.helmeted-preface: the removed body said the later Latin church carried the disputed books in Jerome's translation. No field voices it now, and `not_for[1]` only fences off a claim. Nothing spoken to rule on.

## Second read of unchanged records

The part has two unchanged records; I read both, sentence by sentence.

- hal.quote.hindered-by-jerome. Text matches Palladius (Clarke) ch. XLI, `palladius_lausiac-history_clarke1918.txt` line 475, once the note number "276" is removed; note 276 at line 1191 reads "2 Cf. XXXVI. 6." `modern_lens_note` ("Jealousy" as envy over standing): fair, ch. XXXVI line 435, "his envy will include even his own brother ... he drove out the blessed Oxyperentius". `means`, `not_for`: supported; the record is etic and outside the world's voice. `verified-via-authority` intact (pin). No faulty sentence. One point for the lead below (the open bracket before the Paula passage).
- hal.quote.house-destroyed. Text matches Ep. 139, npnf206 lines 28596-28602, once endnote 3896 is removed. "'Our house' names the Bethlehem monastic establishment": the identifying words in the file are the editor's endnote 3896 ("i.e. the monastic establishment under Jerome's guidance at Bethlehem", lines 28596-28598), but Jerome's own Ep. 108 sec. 20 (lines 21696-21698) calls Paula's Bethlehem foundations a "monastery for men" and "monasteries" of virgins, and Ep. 139 invites Apronius "to come to the East" (28588-28589). Fair synthesis. "fellow Christians on the other side of the Pelagian controversy" and not_for[0] "Christian opponents in the Pelagian quarrel": Ep. 139 says only "the heretics" (28590, 28600); Jerome's own last letter, npnf101 Ep. 202 (registered under hal.source.augustine-letters), lines 54159-54166, names "the heresy of Celestius" whose adherents "hated us"; the quarrel's name stands on the registered work title "Against the Pelagians" (npnf206 div vi.ix, line 42432). Fair as a piece-together; the record does not name Pelagius or say who led the attack. No faulty sentence.

## Matters several records tell (those my set touches)

- 3, the attack. Ep. 137 (28468-28474): "ravages, murders, fires and outrages"; the agent is left unnamed, though Innocent says "there can be no doubt as to who is the guilty person" (28474-28475). Ep. 139 (28598-28600): our house "completely destroyed by the onslaughts of the heretics". In Epp. 135-139 every naming of Pelagius or the Pelagians is a headnote or endnote (28391-28394, 28459-28461, 28475-28476, 28521-28526). In registered primary text, the party is named once, in Jerome's Ep. 202 (npnf101 54159-54166), "the heresy of Celestius", and that letter does not tie the hatred to the attack. "Our house" is Jerome's word for what was destroyed; "monastery" and "monasteries" are his words for Paula's Bethlehem foundations (Ep. 108 sec. 20). Both records in my set agree with this: innocent-ravages leaves the agent unnamed, house-destroyed says "heretics" and names no leader. Not in my set but bearing on the attack: Ep. 138 (registered), lines 28529-28531, "I myself have thought it better to change my abode than to surrender the true faith; and have chosen to leave my pleasant home". The build thread may want this beside "our house".
- 6, Paula. hail-bethlehem places the cry at her arrival (sec. 10), not her death, as the world decided. Consistent.
- 11, the women's words. innocent-ravages says the women's account comes only through Innocent's summary and the removed body's "lost letter" went with it; Innocent writes "deplored to me" and "These ladies tell me" (28470, 28490). Consistent with "told". See finding 1 on "complaint".
- 13, "Pelagian". In my set it stands only in house-destroyed's lens note and not_for, as the name of the quarrel, not of a person. See matter 3.

No record in my set tells a matter otherwise than another record in my set.

## For the project lead

- OG-24: "Augustine gives away every point of scholarship" in hal.quote.no-one-preferred-to-the-seventy. My reading at the passage is a stretch (see Rulings); the wording is yours to settle.
- hal.quote.no-one-preferred-to-the-seventy `divergence_note`: "c. 426" and "Jerome was dead by seven years" rest on the editor's chronology (Schaff's endnote 1217, line 36737, gives 419). Left under the dates rule.
- hal.quote.hindered-by-jerome: Clarke's note 275 (line 1189) says "Passages enclosed in square brackets are translations of Butler's Greek text, which is here a critical reconstruction." An open bracket stands just before "[2] Among them was the Roman lady Paula" on line 475, and I found no closing bracket in lines 475-478. If the Paula passage is inside that bracket, it is Butler's reconstructed text, and the record does not say so. I could not settle where the bracket closes.
- Possible widening: none raised by this set.

## For the build thread: same fault elsewhere

None reported in the notes for this set. My grep of records/hal for "house of bread", "account that won", "for generations", "into trouble", "the era's genuine" found no other record carrying the faults fixed here (hal.dw.jesus, hal.demo.jesus and hal.story.journey-to-bethlehem say "house of bread" without "Hebrew").

## What was searched

- `git diff 3a71d46a bbdb13a8` for all six changed records; whole records for all eight.
- Notes files for all eight under `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/hal/`.
- npnf206 lines 5960-5968, 6019-6024 (Ep. 22 secs. 19-20); 20270-20285, 20718-20745 (Ep. 107); 21145-21156 (Ep. 108 sec. 10); 21694-21700 (Ep. 108 sec. 20); 28440-28500 (Epp. 136-137); 28518-28545 (Ep. 138); 28549-28605 (Ep. 139); 46790-46800, 46900-46914 and the div3 list 46727-46794 (Vulgate prefaces); 42432-46000 for "Pelagi".
- npnf203 lines 49010-49035 (Rufinus II.5), 50550-50575 (Rufinus II.39); division headers for Books I and II.
- npnf102 lines 36705-36760 (City of God XVIII.42 end, XVIII.43).
- npnf101 lines 54140-54170 (Ep. 202); every "Pelagi" line inside the registered Augustine letters (all editor's notes); hal.source.augustine-letters letter list.
- Palladius (Clarke) lines 431-436, 473-482, 1189-1192.
- Source records rufinus-apology, jerome-ep22, attack-letters-416, jerome-ep107, augustine-city-of-god, vulgate-prefaces, jerome-ep108, palladius-lausiac for scope.
- License lines of every hal entry for hal.source.rufinus-apology and hal.source.augustine-city-of-god.
- All vendored files for "house of bread"; records/hal for the removed phrases and for "old version", "seventy".
- A word scan of the six changed records for record-talk words.

## Disposition

Written by the build thread after the review, 2026-12-24. Round 1 returned 10 revise and 7 pass with non-blocking findings across the 17 files, with 18 blocking findings and three dates to restore. The fix round was run twice: the first set of editors was cut off partway on 2026-12-20, and a second set on 2026-12-24 checked every edit already in the tree against its passage and completed the rest. Every blocking finding, every non-blocking finding that named a concrete fix and every ruling that found a spoken sentence faulty was applied, applied in other words that are true to the passage, left for the project lead by rule (`name`, `names`, `dates`, `floruit`, `use_note.years`, `divergence_note`, `speaker_or_author`, `retrieval.retrieve_when`, `status`, `relations`, `formation_confidence`, and every "For the project lead" item), or declined with the lines that show why. The declines: part 8 findings 1 and 4 and part 14 findings 1 and 3 (the reviewer's line ranges were one line off, and the ranges in the records are exact), and part 12's item on the scholars named in an etic field of `hal.contested.ep46-authorship`. The three dates were put back as they stood ("for decades" in `hal.term.epistula`, "in 385" in `hal.gravity.marcella-authority`, "We were born after the great council" in `hal.dw.was-jesus-god`). Each record's notes file in `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/hal/` has a section "Round 1 review fixes".

Matters several records tell. Many findings were one fault in several records: the same matter told two ways. The fix round gave fifteen such matters one shape each, checked at the passage; the list is in this world's Open Gaps entry OG-42. One shape in the first reading notes was wrong and was the build thread's error: Jerome's own account of leaving Rome (Apology III.22) does name the month and the port, and the records now say so. Where reviewers disagreed on whether Jerome reads Rome's fall as God's sentence, the build thread opened Ep. 127 sec. 10 and found that he does; the reading was put back as his.

The fix round went to a round 2 recheck.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
