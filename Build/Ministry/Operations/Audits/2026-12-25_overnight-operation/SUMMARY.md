# Overnight summary

CIC-Project, night of December 24–25, 2026. Final version, 2:15 AM Mountain. All work has stopped. Nothing live, canonical or on `main` was changed.

**In short:** your quotations are sound. The sentences around them are less so. Outside the Donatist world, about one record in seven has a serious fault. So do about one in three of the Family Tree stories we could check. The faults are mostly fixable from books you already hold. The draft fixes still need a careful edit before use.

## Five decisions for you

- **Correct the live errors first.** I confirmed three on the public sites tonight:

  - The imperial world page says Constantine joined a church “he had once persecuted.” Lactantius says his first care as emperor was to restore Christian worship.

  - Jean Migault’s story says he refused to sign away his faith. His journal confesses that he signed.

  - Afonso of Kongo’s story says he did not ask for the slave trade to end. In 1526 he did.

**Recommendation:** work through [Live corrections](https://claude.ai/artifact/HM4xTcxbaZRavgrFofAQgy). It lists 38 confirmed serious faults in published text, each with the live sentence, a proposed replacement and the source.

- **Decide the rule for documented stories.** 463 of 511 say their primary text was not yet read. **Recommendation:** release or record no more until the primary text has been read.

- **Choose where world repairs begin.** **Recommendation:** the Donatist world, where 44 mistakes repeat across 104 records. Then every sentence that says “we have nothing on this,” in all worlds.

- **Rule on the sensitive wording.** What the voices say about the Jews, Servetus and the drowned Anabaptists, self-chosen death, Basil’s canon on a beaten wife, Hugh of Lincoln, and near texts on same-sex relations and abortion. Drafts are held until you do.

- **Bring in a human Latin reader.** Workers and reviewers were all the same AI model and may share blind spots. **Recommendation:** start with Bishop Adeodatus ([W1b-001](https://github.com/mchadwick25-droid/cic-project/blob/claude/overnight-w1b/Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W1b/findings.jsonl)), where tonight’s reading reverses an earlier project review.

## How sound is the work?

| What was checked | Checked | Serious fault |
|---|---|---|
| Alexandria, Cappadocia, Desert, Syria (records not flagged as risky) | 314 | 35 (11%) |
| Latin Pastoral | 103 | 15 (15%) |
| Gallic | 156 | 16 (10%) |
| **Donatist** | 153 | **73 (48%)**, from 33 separate mistakes |
| Imperial, Hieronymian, House-Church, Zurich–Geneva, Wittenberg (records not flagged as risky) | 315 | 64 (20%) |
| **Family Tree stories, eras 1–5** | 125 | **36 (29%)** |
| **Family Tree stories, eras 6–10** | 106 | **43 (41%)** |
| People profiles (samples) | 42 | about 2%, a rough figure |
| Tradition texts | 203 | about 12%, a rough figure |
| Council profiles | 12 | 1 |

These are the figures the reviewers stood behind, or tested by sample. Small faults are more common: roughly one record in five to two in five, and more than half the stories. Stories were not chosen at random, so theirs is not a rate for all 511.

## Most consequential discoveries

- **Divorce:** the Hieronymian voice tells a visitor there was no ruling on remarriage. Jerome gave one.

- **Grief:** the same voice says weeping was never called faithless. Jerome called a mother’s tears “unbelieving.”

- **Grace:** a Gallic record gives Cassian’s authority to a view he raised in order to reject.

- **Force at Wittenberg:** the voice says “we did not drive anyone toward it by force.” Luther’s 1529 preface threatens people who refuse to learn with loss of the Supper, food and home.

- **The Donatists:** records say no written self-defence survives. Their bishops’ long letter was read out in 411 and is in your Library.

- **Erbil:** the live story leaves out that the patriarch himself called about 150 people down to their deaths.

## Systemic weaknesses

- **False silence.** Voices say “we have nothing on this” when a held source speaks. It is the commonest root fault in the worlds, often on divorce, grief, suffering, slavery and women.

- **Checks test form, not truth.** The gates confirm quotations and structure. They do not test whether a source supports the claim.

- **Stories written from summaries.** In eras 1–5 they were about twice as likely to have a fault as those checked against the primary text.

- **Repairs can lose safeguards.** Some drafts dropped guards on death, despair or marriage. They were put back, and reviewers rechecked most of them.

## Proposed corrections

**947 historical findings stand:** 95 blocking, 457 major and 395 minor, by the workers’ final grades. There are **526 draft records** for the worlds and replacement wording for nearly every Family Tree fault.

- **Independently checked:** all blocking findings and nearly all major ones. Reviewers rejected four and thought many were graded too harshly.

- **Not checked:** most minor findings, and wording changed in the last pass.

- **Not ready to apply in bulk:** many drafts needed changes on review, and some are on hold. Do not use the drafts on Pope Damasus until their wording is settled (W1c-112, W1c-115 and `ijc.gravity.primacy-claiming`).

## Library and research gaps

- **Most of the gap is indexing, not missing books.** Of 218 open questions where the Library held an unread text, 160 (73%) now have a passage. Only 13 have none.

- **311 passages** are ready to consider. Reviewers read 116 and found none false.

- **Real gaps:** rabbinic texts, English versions of the Donatist martyr texts, and primary texts for 173 stories in eras 6–10. See the [ranked list](https://github.com/mchadwick25-droid/cic-project/blob/claude/overnight-w2/Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W2/acquisition-priorities.md).

## Retrieval

- The tool that builds the question maps drops about a third of the entries that link a record to a question. I confirmed this. It affects no one today, because that router is switched off.

- In Experiment 2, solution A is worth revising and adopting; B’s useful rule is already inside it. With either, about 7 in 10 records offered are still irrelevant.

- No answers were generated, so nothing here shows better conversations.

## Examined and not examined

- **Worlds:** all 12 built worlds screened. Sources were opened for about 1,340 of some 1,400 claim records. The rest cannot be settled from the Library or are held for your blind reading. Unbuilt worlds were screened by script only.

- **Family Tree:** 253 stories checked, plus 26 in the first pass. About 230 could not be, mostly because no primary text is held. All 329 remaining tradition texts were read, and 203 checked in part. All 259 people profiles have been read, and are the soundest group; about a tenth of the sentences in 228 of them were matched to a source.

- **Held back:** anything in your blind readings.

## Resources

All eighteen sessions report 3.35 million output tokens and 954 million tokens read from cache. At list prices that would be about $421. It is a measure of volume, not a bill: no session reported paid overage. My own coordinating session is not included, and I cannot see how much allowance is left.

Two workers stalled at permission prompts. One lost about 40 minutes and the other about two hours; no results were lost.

## Detailed results

Worlds: [W1a](https://github.com/mchadwick25-droid/cic-project/blob/claude/overnight-w1a/Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W1a/SUMMARY.md), [W1b](https://github.com/mchadwick25-droid/cic-project/blob/claude/overnight-w1b/Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W1b/SUMMARY.md), [W1c](https://github.com/mchadwick25-droid/cic-project/blob/claude/overnight-w1c/Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W1c/SUMMARY.md), [W1d](https://github.com/mchadwick25-droid/cic-project/blob/claude/overnight-w1d/Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W1d/SUMMARY.md), [W1e](https://github.com/mchadwick25-droid/cic-project/blob/claude/overnight-w1e/Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W1e/SUMMARY.md). Library: [W2](https://github.com/mchadwick25-droid/cic-project/blob/claude/overnight-w2/Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W2/SUMMARY.md). Retrieval: [W3](https://github.com/mchadwick25-droid/cic-project/blob/claude/overnight-w3/Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W3/SUMMARY.md). Family Tree: [W4](https://github.com/mchadwick25-droid/cic-project/blob/claude/overnight-w4/Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W4/SUMMARY.md), [W4b](https://github.com/mchadwick25-droid/cic-project/blob/claude/overnight-w4b/Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W4b/SUMMARY.md), [W4c](https://github.com/mchadwick25-droid/cic-project/blob/claude/overnight-w4c/Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W4c/SUMMARY.md), [W4d](https://github.com/mchadwick25-droid/cic-project/blob/claude/overnight-w4d/Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W4d/SUMMARY.md), [W4e](https://github.com/mchadwick25-droid/cic-project/blob/claude/overnight-w4e/Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W4e/SUMMARY.md). Reviews: [first](https://github.com/mchadwick25-droid/cic-project/blob/claude/overnight-review/Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/review/SUMMARY.md), [second](https://github.com/mchadwick25-droid/cic-project/blob/claude/overnight-review2/Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/review2/SUMMARY.md), [third](https://github.com/mchadwick25-droid/cic-project/blob/claude/overnight-review3/Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/review3/SUMMARY.md), [fourth](https://github.com/mchadwick25-droid/cic-project/blob/claude/overnight-review4/Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/review4/SUMMARY.md), [fifth](https://github.com/mchadwick25-droid/cic-project/blob/claude/overnight-review5/Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/review5/SUMMARY.md). [Progress manifest](https://github.com/mchadwick25-droid/cic-project/blob/claude/overnight-2026-12-25/Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/coordination/manifest.json).
