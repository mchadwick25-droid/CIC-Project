# Witt full-read recheck, round 2, part 12 (gravity records)

Reviewer: independent Opus review, round 2 (targeted recheck)

Branch `claude/records-full-read-witt`, HEAD `c577aba2`. Round 1 saw `7cca0c00`. Base of the pass `538bd05a`.

VERDICT: PASS WITH NON-BLOCKING (0 blocking, 1 non-blocking; 7 round 1 findings checked, 5 fixed, 2 left for the lead by rule; 0 dates to restore)

## Round 1 items

| Id | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 | witt.gravity.must-and-free | Yes (other words) | v2 14995-14999; Currie 7147-7206 (letter LXXI, lines 7186-7189, 7202-7206) |
| Finding 1, sources entry | witt.gravity.must-and-free | Yes | Currie 7147-7206; source record witt.source.luther-letters-currie exists |
| Finding 2 | witt.gravity.promise-and-sign | Yes ("come" kept for "admitted") | AC 796-797; LC 3760-3762, 4031-4033, 4250-4251 |
| Finding 2, loci (LC, AC) | witt.gravity.promise-and-sign | Yes | LC 4250-4251; AC 796-797 |
| Finding 3 | witt.gravity.two-governments | Partly (true, but see finding 1 below) | v2 14759-14766 |
| Finding 3, same moment | witt.gravity.promise-and-sign | Yes | v2 14759-14766 |
| Finding 4 | witt.gravity.two-governments | Yes | the record's own span sentence |
| Finding 5 | witt.gravity.the-word | Yes | v2 14744-14745 |
| Finding 6 ("1543") | witt.gravity.the-word | No; a date put to the lead, not a finding | v1 250, 351 (as round 1) |
| Finding 7 | witt.gravity.terrified-and-comforted-conscience | Yes | Apology 698, 3197, 3387, 5375, 6228 |
| Finding 7 ruling (count of 29 a stretch) | witt.gravity.terrified-and-comforted-conscience | Yes, count gone from description and locus | same |
| Dates to restore | all six | None listed; none needed | round 1 "Dates to restore: None" |
| witt.gravity.vows-chastity-and-marriage | no finding | No change, none needed | Bacon 149-150, 1744-1807; martyr shape |

## Findings

1. NON-BLOCKING. witt.gravity.two-governments, `description`: "The founder says that with earnest prayer first, and with "the aid of the authorities," one could be sure the change came from God." The words are true to the sermon, cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt lines 14759-14766: "all those have erred who have consented and helped to abolish the mass ... If, beforehand, you had called upon God in earnest prayer, and had obtained the aid of the authorities, one could be certain that it had come from God." But the fix dropped the mass. The sentence before is "The program of the household catechism assumes that territorial rulers support pastors," so "the change" has nothing to point to. A hearer cannot tell what change the founder meant. Fix: "The founder says that if the mass had been abolished with earnest prayer first, and with "the aid of the authorities," one could be sure the change came from God."

## Checks of each changed sentence

- must-and-free: "Karlstadt pushed reform fast while the founder was away." Currie 7186-7189: "We cannot all be so learned as Carlstadt, therefore we must give in to the weak"; 7202-7206: "You began without me, so carry it on without me. What you have done is wrong, no matter how many Carlstadts approve of it." Gabriel is gone from this sentence. True.
- must-and-free: "In them the founder warns that no one may lean on the preaching of Carlstadt or Gabriel." v2 14995-14999: "It is not enough to say: This man or that has done the same, I followed the example of the crowd, according to the preaching of the provost or Dr. Carlstadt, or Gabriel, or Michael. Not so, but every one must stand on his own feet". Fair synthesis. The fixer's choice not to say "many followed" is right; the sermon gives that as an excuse it rejects.
- must-and-free, new locus: "Currie 7147-7206: letter LXXI to the Wittenbergers". Heading "LXXI / To THE WiTTENBERGERS" at 7147-7148. Both quoted spans match the letter's words (line breaks aside). Entry has exactly `source_id`, `locus`, `license`.
- promise-and-sign: "The Confession says that none come to the Supper unless they are first examined." AC 796: "For none are admitted except they be first examined." True. The catechism clause stands alone now, so the rule is no longer read as the catechism's.
- promise-and-sign: "The founder said that with earnest prayer first, and "the aid of the authorities," one could be sure it came from God." Here "it" points back to the mass "abolished 'in wantonness'" in the sentence before. True to v2 14762-14766. The three-word quote matches.
- promise-and-sign loci: "none to be coerced to the Sacrament" (LC 4250-4251: "no one should by any means be coerced or compelled"); "AC 796-797: 'none are admitted except they be first examined'" (matches); "v2 14763-14766" (matches). No duplicate or malformed entry.
- terrified-and-comforted-conscience: "The Apology speaks of terrified consciences again and again." Apology 698 "terrified consciences waver", 3197 "consolation to terrified consciences", 3387 "terrified consciences", 5375 "a terrified conscience", 6228 "terrified consciences are to be taught". True; no count voiced. New locus lines all hold the words. (Lines 566-567, kept from before, say "consolation to devout consciences", not "terrified"; on topic and not new, so not a finding.)
- the-word: "The founder, for his part, tells Wittenberg's own congregation that it has "the pure Word of God"". v2 14744-14745: "I am sure that you have the pure Word of God". The founder is no longer counted among "voices from outside the founders." True.
- two-governments: "Two moments bear on it, 1525 and, after this span, 1555." Agrees with "from 1520 to 1531" just before it. True.

## Whole-record read after the fixes

- must-and-free: Karlstadt's pace, the sermons, and the 1529 reversal read in order. Agrees with the-word ("set against Karlstadt's pace").
- promise-and-sign and two-governments now tell the "aid of the authorities" moment the same way, as a condition for certainty, not a requirement. two-governments lacks the mass (finding 1).
- the-word: Karsthans, the Twelve Articles and the founder now sit in the right groups.
- terrified-and-comforted-conscience: no count left; "It held, and in what was read it never broke" was not touched this round.
- vows-chastity-and-marriage: unchanged. "the martyrs it sang of were monks" fits the fixed shape (the two burned at Brussels are the only ones called monks; one martyr-song). It does not say "only martyrs".
- All six: `use_note.status` is `provisional`; body after front matter is empty; every `sources` entry has exactly `source_id`, `locus`, `license`, with no duplicates. No "modern", scholar name or post-window year was added in a spoken field this round.

## Cross-set shapes

Marburg, Henry of Zutphen, Leonhard Kaiser, the women's words, "a father is a priest in his own house", the visitation, the Augsburg Confession and Antichrist, and the Brussels date do not come up in this set's changed text. The only martyr line (vows-chastity-and-marriage) agrees with the shape.

## For the build thread

- must-and-free's new Currie locus quotes a 15-word span ("We cannot all be so learned as Carlstadt, therefore we must give in to the weak"). It is in a locus, not a spoken field. If the test that pins long embedded quotations counts loci, it may count this one.

## What was searched

- Brief; round 1 part 12 review; assignment list witt_W12.txt (six records).
- `git diff --word-diff 7cca0c00 c577aba2` for each of the six records; `git diff --stat` on records/witt/gravity; each record's notes file, section "Round 1 review fixes".
- Each changed record's description read whole in the working tree; front matter parsed for `sources` shape, duplicates, body length and `use_note.status`.
- Passages opened: luther_works-v2-selected_jacobs-spaeth1916.txt 14755-14768, 14985-15005; luther_letters-of-martin-luther_currie1908.txt 7145-7210; luther_large-catechism_bente-dau1921.txt 4244-4258; melanchthon_augsburg-confession_anon-pg275.txt 785-800; melanchthon_apology-augsburg-confession_bente-dau1921.txt lines 566, 567, 698, 699, 3197, 3387, 5375, 6228, and a search for "terrified".
- Search of the six records for martyr, monk, Brussels, Kaiser, Henry, Marburg, visitation, Antichrist, Katharina, matron, "priest in his", "only", 1522, 1523.
- Source record check: records/witt/source/witt.source.luther-letters-currie.md exists.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 18 files it returned 15 pass (9 with non-blocking findings) and 3 revise, with 3 blocking findings: `witt.force.internal-radical-force` (part 3), `witt.term.indulgence` (part 7) and `witt.term.pope-and-antichrist` (part 8). The build thread applied the three blocking corrections and every non-blocking finding that gave a concrete fix (commit 89eb0796). One was declined: part 13 F1, long quoted spans inside `sources` loci, which are never spoken and which the long-quotation test does not scan. Notes that were not findings and touch dates or `divergence_note` fields are carried in OG-113 for the project lead. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
