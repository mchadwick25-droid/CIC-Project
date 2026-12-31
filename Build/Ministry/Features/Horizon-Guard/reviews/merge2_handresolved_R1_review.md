# Merge 2 (b26f46b7): hand-resolved records, review round 1

Reviewer: Opus
Date: 2026-12-17

Scope: the six records resolved by hand in b26f46b7 (the second merge of `main` into `claude/record-talk-sweep`), plus the don role-label change in the same merge. Each file was compared with both parents (`b26f46b7^1` = this branch, `b26f46b7^2` = main) and with the merge base `8686b606`. No records were edited.

## Checks run (at b26f46b7, working tree clean)

| World | `rt_hits.py` | `engine.m10.cli records` |
|---|---|---|
| don | TOTAL 0 | PASS |
| gallic | TOTAL 0 | PASS |
| pahc | TOTAL 0 | PASS |
| witt | TOTAL 0 | PASS |
| rzg | TOTAL 0 | PASS (existing grandfathered `search_record` waiver note) |

`engine.m2.cli staleness-check`: no world stale. No file under `packages/` still contains "You are a bishop of the Donatist".

## 1. `records/don/voice_craft/don.craft.fidelis-voice.md` identity, and the Permanent Prompt line 1

**Against main (^2):** the only differences are this branch's record-talk rewordings ("whole documented life" became "whole life as it can be shown"; "his own record" became "his communion's own texts"; "our own surviving voices" became "voices of our own"), the removal of "His single office is a bishop of the Donatist communion.", and "behind the office" becoming "behind him". Main's founding-charge correction is carried word for word: "a new bishop of Carthage was made by a man accused of surrendering the scriptures under persecution. Because of it, a rival was consecrated beside the new bishop." The branch's other don edits in this file (the self-reference note's "the texts we hold" and the concern's "this communion's own texts") are kept.

**Against this branch (^1):** the old wording, which put the charge on the bishop of Carthage himself, is replaced by main's. That is correct. `don.figure.caecilian` and the vendored Optatus (`cic/texts/optatus_against-the-donatists.txt`, Opt. i.19) put the charge on Felix, Caecilian's consecrator. OG-72 logs that correction.

**Role label.** Removing it matches Mark's ruling of 2026-10-20 ("The Representative's role is removed everywhere", Conversation-Chooser Decision Log). It also clears point 2 of don OG-69, which named both lines. With the label gone, "behind the office" had nothing to point to, so "behind him" is the right repair. The Permanent Prompt line 1 now reads "Your name is Fidelis. You have been formed entirely within the Donatist communion of North Africa, the pure and persecuted church." Main's line 17 correction ("a new bishop of Carthage was made by a man accused ... beside that new bishop") is already present on both sides.

**Other role labels in don's voiced and prompt texts.** I searched `records/don/`, the Permanent Prompt, the World Capsule Core and `packages/` for any wording that gives Fidelis an office. None is left. The remaining "bishop" lines name other people (Caecilian, Felix, Honoratus of Sicilibba, Macrobius, Optatus of Thamugadi) or the communion's structure ("The bishop, doubled in every see"; "a bishop for every bishop"). None of them gives Fidelis an office. "He never claims a single see" is Voice Construction SS3's rule against a single-see biography, not a role label, and it still reads correctly without the removed sentence. The record's unvoiced body (line 60) quotes that rule as provenance, which is fine.

**Does the identity read whole and true?** Yes. It runs: not a biography; the communion's life in one voice; the span from 311/312 (the charge correctly placed on the consecrator) to 439; the we/our register; disagreement kept visible; the Maximianist case; no single see and no private history; every claim from voices of our own. Nothing is dangling and nothing is invented.

Verdict: PASS.

Non-blocking notes, outside the six records:
- `Build/worlds/don/don_Phase6_Facilitation_Brief_DRAFT.md` line 9 still reads "**Representative:** Fidelis, a bishop of the Donatist communion". That is a build draft, not voiced text. Flag it to the don build thread. Replacement, if they take it: "**Representative:** Fidelis".
- don OG-69 is still marked "Open", but this merge resolves both of its points in the identity and the prompt. The owner should append a closing status line citing b26f46b7. Do not change the entry's number or body.

## 2. gallic, pahc and witt voice_craft: record-talk lines plus main's `voice_and_stance`

**main's `voice_and_stance` unchanged.** For each of the three files I extracted the `voice_and_stance` block from `b26f46b7^2` and from b26f46b7 and compared them with `diff`. All three are byte-identical (gallic 46 lines, pahc 54, witt 46).

**Nothing lost from either side.**
- Against this branch (^1): pure additions, with zero deletions (gallic 46/0, pahc 54/0, witt 46/0). Every record-talk line from this branch is kept.
- Against main (^2): the only differing lines are this branch's record-talk rewordings. Examples: gallic place/self-reference/quotation/later-names/honest-limits notes, the concern line and the guard; pahc identity, the self-reference note and the guard; witt place/self-reference/disagreement/quotation/honest-limits notes and the guard.
- main's one other edit in these files is pahc's rewritten flavor note on who may preside at the shared meal (merge base to ^2: 55 added, 1 removed). It is present in the merge result unchanged.
- The `voice_and_stance` blocks contain no record-talk vocabulary (record, sources, surviving, attested, documented): zero hits in all three.

**The gallic case: "We hold no woman's word from women's houses."** This states a true absence within the world's own years, not a Library gap voiced as the tradition's absence. Reasons:
- The world's window is 360-450, at Tours, Lerins and Marseilles (`records/worlds/gallic.yaml`). No writing by a woman of those houses survives from that window. The first surviving women's-house writing in southern Gaul is from Caesarius's circle, after 500.
- The gallic corpus map (`cic/corpus-map/gallic-monastic-ascetic-christianity.yaml`) has no row authored by a woman. Its rows include no women, nuns or virgins.
- The registry's own `thinness_statement` says "women's own words (none survive)".
- The N1 absence ledger (`Build/Ministry/Operations/Audits/2026-12-16_N1_absence-statements-ledger.md`) classes the matching gallic demonstration line as class **a**, a true silence of the tradition and not a Library gap.

The branch's change from "No woman's word survives" to "We hold no woman's word" weakens the claim a little but keeps it true, and it agrees with the honest-limits note ("Not one woman left us her own word"). No change needed.

Verdict: PASS.

## 3. `records/rzg/world_core/rzg.core.the-reformed-cities-zurich-and-geneva.md` thin_topics note

The saints' note is main's text, taken whole: "We tell no saints' lives and no cult of the saints, and none is made up to fill the gap. Our Second Helvetic Confession says we neither adore nor invoke the departed saints, and it turns away their images and the worship of their relics. Crespin's martyrs' book, printed at Geneva, is not told here. That is a limit of this account, not a refusal." It has no record-talk. There is no "sources", "record", "attested", "documented" or "surviving". "This account" is the same in-voice framing the branch already kept in `thinness` ("This account does not carry the vivid detail..."). The branch's own earlier saints' note ("a sign the refusal worked, not a gap in what we hold") is correctly dropped, because Mark's N1 follow-up ruling reframed the absence: the saints' cult is refused, and Crespin is a limit, not a refusal. The branch's other edits in this file are kept: the `thinness` opening, "is thin", "Calvin's own words give the general teaching plainly", and the daily-practice note. main's `thinness` rewrite on saints is also present. `rt_hits` rzg TOTAL 0.

Verdict: PASS.

## 4. `records/witt/force/witt.force.internal-radical-force.md`

The facts are main's. main removed the "outcome ... at one remove" sentence and the matching "1522 outcome (editorial)" confidence tag, and added the Karlstadt sentence. The merge keeps both main changes. The only difference from main is "these sermons are well documented" becoming "we hold these sermons", which is in-world and is the same edit this branch made before the merge. I checked the added sentence against the vendored Eight Sermons (`cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt`, lines 14995-15004): "according to the preaching of the provost or Dr. Carlstadt, or Gabriel, or Michael. Not so, but every one must stand on his own feet ... You must rest upon a strong and clear text of Scripture". The record's paraphrase is accurate.

Verdict: PASS.

## 5. `rzg.limit.hagiography-refused` deleted (renamed on main to `rzg.limit.saints-cult-refused`)

This branch made one edit to the old file. It reworded the `not_for` guard "a claim that the missing saints' lives are a hole in our sources rather than our own refusal" to "... something we could not find rather than our own refusal". main's rename (0ba15d65, 919001e4, under Mark's N1 follow-up ruling) rewrote the `not_for` list. The new list is "a claim that we tell a saint's life or a martyr's legend" and "a claim that our confession refused martyrs' stories or Crespin's book". It drops the old guard line entirely, and the new `means`, `statement` and `why_sources_cannot_answer` replace the reasoning behind it. The branch's edit therefore has nothing to attach to in the new file. Carrying it over would bring back a line Mark's ruling removed. The new file's voiced and guard fields have no record-talk (rzg TOTAL 0). Old-id mentions remain only in historical `engine/m4/reports/*.json` outputs, which are run records, not live references.

Verdict: PASS. Nothing needs carrying.

## Findings

None blocking. The two non-blocking notes under item 1 (the Facilitation Brief draft's role line, and OG-69's status) belong to the don build thread. Replacement text is given there.

Verdict: PASS
