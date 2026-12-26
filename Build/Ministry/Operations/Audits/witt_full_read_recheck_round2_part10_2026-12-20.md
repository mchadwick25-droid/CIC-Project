# Witt full read: independent review, round 2 (targeted recheck), part 10 (term records: the keys to worthy/unworthy)

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-witt`, HEAD `c577aba2`. Round 1 state `7cca0c00`; base `538bd05a`. Read-only; this file is the only write.

VERDICT: PASS WITH NON-BLOCKING. 0 blocking, 2 non-blocking.

Every round 1 blocking finding is fixed in the field where it stood. Every non-blocking finding with a fix that was not left for the lead by rule is fixed. The "seen in passing" build talk in the keys, the sword, vows and worthy/unworthy is gone. Each new sentence stands on the passage its notes give. No AD year or span in my twelve records changed between `538bd05a` and `c577aba2`. The two points below are small: a missing source entry for a newly cited passage, and one leftover line about the record's own quoting.

## Recheck table

| Round 1 item | Record | Fixed? | Checked against |
|---|---|---|---|
| Finding 1 (blocking) | witt.term.transubstantiation, `senses.evidential` | yes | luther_works-v2-selected_jacobs-spaeth1916.txt 7103-7105 ("transubstantiation--forsooth, a monstrous word for a monstrous idea!") |
| Finding 2 (blocking) and ruling "remains unread" | witt.term.the-two-governments, `senses.evidential` and Secular Authority locus | yes | luther_works-v3-selected_various1930.txt 12318-12319, 13133-13140; melanchthon_augsburg-confession_anon-pg275.txt 1281-1285 |
| Finding 3 (blocking) and ruling "six of eight registers" | witt.term.the-word, `senses.evidential` | yes | v2 11678-11680, 14917-14918; luther_large-catechism_bente-dau1921.txt 3861-3864; luther_hymns_bacon-allen.txt 3695; AC 1287-1290 |
| Finding 4 (blocking) | witt.term.we-are-all-priests, `senses.evidential` | yes | v2 2412; melanchthon_apology-augsburg-confession_bente-dau1921.txt 8720-8721 |
| Finding 5 (blocking) | witt.term.the-mass, `senses.evidential`, `senses.translational` | yes | record's own loci; AC 786-788, 816 |
| Finding 6 (blocking) | witt.term.to-have-a-god-is-to-trust, `senses.evidential` | yes (see finding 1 below on `sources`) | LC 405-416; AC 603-607 |
| Finding 7 | witt.term.the-two-governments, `senses.informational` | yes | v2 14856-14857, 14864-14866 |
| Finding 8 | witt.term.the-two-governments, `senses.informational` and locus | yes | v2 14759-14766 |
| Finding 9 | witt.term.what-does-this-mean, `senses.evidential` | yes | luther_works-v6-selected_various1932.txt 8775-8780 |
| Finding 10 | witt.term.what-does-this-mean, `sources` locus | yes (locus); divergence note left for lead by rule | LC 2605-2606 |
| Finding 11 | witt.term.to-have-a-god-is-to-trust, `plain_meaning` | yes | LC 412-416 |
| Finding 12 | witt.term.the-mass, `senses.informational` | yes | AC 816 ("Private Masses were discontinued among us") |
| Seen in passing | witt.term.the-keys, `senses.evidential` | yes | luther_works-v1-selected_jacobs-spaeth1915.txt 1381-1382; v2 2388-2389, 8921; AC 1287-1290; Apology 4955-4956 |
| Seen in passing | witt.term.the-sword, `senses.evidential` | yes | v2 2250; AC 410-415 |
| Seen in passing | witt.term.vows, `senses.evidential` | partly (finding 2 below) | AC; Apology 9619, 9646-9649 |
| Seen in passing | witt.term.worthy-unworthy, `senses.evidential` | yes | AC 797, 46-48 |
| Dates to restore | (none listed for this part) | n/a | `git diff 538bd05a c577aba2` on all twelve records: no AD year or span added or removed |

Rulings on the fixers' unsettled items: the two-governments "remains unread" (CONTRADICTED) is gone, and the "Part One only" locus that carried it is widened to Part Two. The word's "six of eight registers" (UNSUPPORTED) is gone. Transubstantiation's "a single work" limit and ranking are gone, and no new limit is put in their place. To-have-a-god's process statement is gone. The rest went to the lead.

## Findings

### 1. NON-BLOCKING. witt.term.to-have-a-god-is-to-trust, `sources` (new claim without a source entry)

Words (new, `senses.evidential`): "Our confession follows the same thought when it says that without faith we expect nothing from God and trust in man's help."

The claim is true. `cic/texts/melanchthon_augsburg-confession_anon-pg275.txt`, lines 603-607: "For without faith human nature can in no wise do the works of the First or of the Second Commandment. Without faith it does not call upon God, nor expect anything from God, nor bear the cross, but seeks, and trusts in, man's help." But the record's `sources` list has only the Large Catechism, the Small Catechism and the Table Talk. No entry points to the Augsburg Confession, so a reader of the record cannot find the passage the new sentence rests on.

Minimal fix: add a source entry. `source_id: witt.source.melanchthon-augsburg-confession`; `locus: the Augsburg Confession XX -- without faith it does not 'expect anything from God' (cic/texts/melanchthon_augsburg-confession_anon-pg275.txt, lines 603-607)`; `license: public-domain`.

### 2. NON-BLOCKING. witt.term.vows, `senses.evidential` (changed sentence)

Words: "Our confession and its Apology teach it. The Apology says our founder treated the whole matter fully in his book on monastic vows. We do not quote from that book itself."

The first two sentences are true. Apology, `melanchthon_apology-augsburg-confession_bente-dau1921.txt`, lines 9646-9649: "this entire cause has been carefully and fully treated by Luther in the book to which he gave the title _De Votis Monasticis_, we wish here to consider that book as reiterated." The third sentence is still talk about the record's quoting, not something the community would say. It is the old "not in our library" limit in new words. Also, the line names only the confession and the Apology, while the record's own sources quote the founder on vows: To the Knights of the Teutonic Order, `luther_works-v3-selected_various1930.txt`, lines 20907-20908: "such a vow is nothing at all and is not to be kept", and the Babylonian Captivity, `luther_works-v2-selected_jacobs-spaeth1916.txt`, line 8645: "that widespread delusion of vows lowers baptism". Nothing is false, so this is not blocking.

Minimal fix: "Our confession and its Apology teach it. The Apology says our founder treated the whole matter fully in his book on monastic vows. He writes of vows in other books too, such as his letter to the Teutonic Knights."

## Whole-record reads after the fixes

I read all eleven changed records whole, and the-turk (unchanged this round). Each reads the same way from top to bottom after the fixes. The jus verbi quote now reads one way in both records: the limit is on "our preaching" (the-two-governments), and the Word acts on its own (the-word). That matches Second Sermon lines 14856-14857 and 14864-14866. The mass's evidential ("The way we hold the service in public changes") and translational ("a change in how we held it in public") agree. No term record in the set still carries "Attested", "register" (outside the schema key), "lexicon", "library", "this pass" or "this build" in any spoken field. Those words remain only in `confidence.divergence_note`, which is left for the lead by rule. "Modern" in the translational fields of the-turk and the-two-governments is with the lead.

Shared matters from the brief (Marburg, martyrs, women's words, the father as priest, the visitation, the Augsburg Confession's claim, the Brussels date) do not appear in these twelve records. No record in the set calls the father a priest.

Every `sources` entry in the twelve records has exactly `source_id`, `locus` and `license`. No entry repeats.

## What was searched

- The round 1 review file for part 10, read whole.
- `git diff 7cca0c00 c577aba2` and `git diff 538bd05a c577aba2` for the twelve records; each record read whole at HEAD.
- Each record's notes file under `Build/Ministry/Operations/Audits/records_full_read_2026-12-20/witt/`, section "Round 1 review fixes".
- Passages opened at the lines given: luther_works-v1-selected_jacobs-spaeth1915.txt 1378-1383; luther_works-v2-selected_jacobs-spaeth1916.txt 2248-2251, 2386-2390, 7102-7106, 8638-8645, 8919-8922, 11678-11680, 14757-14767, 14862-14866; luther_works-v3-selected_various1930.txt 12317-12320, 13131-13142, 20903-20909; melanchthon_augsburg-confession_anon-pg275.txt 44-50, 408-416, 600-608, 794-798, 1280-1292; melanchthon_apology-augsburg-confession_bente-dau1921.txt 4952-4957, 8718-8722, 9619, 9644-9650; luther_large-catechism_bente-dau1921.txt 3861-3864; luther_hymns_bacon-allen.txt 3693-3696.
- Searches: "vow" in the v2 and v3 files; "such a vow is nothing at all"; "teutonic"; "lawful vows ought"; build-talk words (attest, register, lexicon, library, this pass, this build, documented, modern, evidentiary, read entire) across the twelve records; "priest in his own", "only martyr", "one martyr", "rename", "no report" across the twelve records; AD years in both diffs.
- A read-only parse of each record's front matter to check `sources` entries for keys and repeats.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 18 files it returned 15 pass (9 with non-blocking findings) and 3 revise, with 3 blocking findings: `witt.force.internal-radical-force` (part 3), `witt.term.indulgence` (part 7) and `witt.term.pope-and-antichrist` (part 8). The build thread applied the three blocking corrections and every non-blocking finding that gave a concrete fix (commit 89eb0796). One was declined: part 13 F1, long quoted spans inside `sources` loci, which are never spoken and which the long-quotation test does not scan. Notes that were not findings and touch dates or `divergence_note` fields are carried in OG-113 for the project lead. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
