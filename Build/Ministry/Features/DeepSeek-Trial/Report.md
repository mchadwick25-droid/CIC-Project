# DeepSeek and Ergo voice trial: report

Live test `deepseek-voice-trial`, run 17 December 2026, cap $5.00. Approved by Mark in the PM thread ("Approve 5 dollar trial"). The arms were widened by his later rulings: "Compare with Sonnet 5.5", then "Try 4.6 and 5", "also try amazon ergo 1.0", and his choice of Sonnet 4.6 in this session.

## Mark's question

> "i want to see if i get similar quality with ergo or deepseek, as they are much cheaper to run"

**Short answer: not yet, from either one.**

- **DeepSeek V3.2 is less accurate than Claude.** Its answers are clear and in the world's voice. But it invents more and checks less against the sources. Blind readers found almost twice as many false or invented statements in its answers as in Sonnet 4.6's. It costs about 40% as much per answer.
- **Ergo 1.0 is as accurate as Claude on the sources, and invents less.** But it fails the reading-level target in 17 of 20 answers. It slips out of its own time more often, mostly by talking about "our record" and "the ground given me". It is also flatter and thinner. Its true cost is unclear: its usage reports do not add up, so only the AWS invoice can say what it costs.
- **Neither can join the live engine as things stand.** The engine admits a new provider only once prompt caching works for it and its real invoice matches. DeepSeek cannot cache on Bedrock at all. Ergo caches, but its billing still has to be checked against the invoice.

A larger finding sits behind the trial. **Sonnet 4.5, the live voice model, is now a "Legacy" model on Bedrock.** It has been Legacy since 8 October 2026. Extended access starts on 8 January 2027, and its end of life is 8 April 2027. The live voice must move to another model before April, whatever is decided about DeepSeek or Ergo.

## What was compared

Each question was answered as the first message of a new conversation. All arms used the same engine turn path and the same compiled prompts. The safety and reader calls ran once per question and were replayed exactly to every arm, so every model answered from the same routing and evidence.

| Arm | Model | Notes |
|---|---|---|
| Sonnet 4.6 | `us.anthropic.claude-sonnet-4-6` | The newest Claude this account can call. It is the Claude anchor on today's engine. |
| DeepSeek | `deepseek.v3.2` | Called through Bedrock's Converse API. |
| Ergo | `us.amazon.ergo-1.0` | Called through Converse. Output budget 8,192 tokens (see "Ergo needs a bigger output budget" below). |
| Sonnet 4.5, October | `us.anthropic.claude-sonnet-4-5-20250929-v1:0` | Real live answers from the 3 October admission run (`engine/m3/reports/admission-2026-10-03/`). No new calls. |

**Questions.** Ten each for syr and alx: the odd-numbered questions of the Rigor-Comparison set (01, 03 … 19). That makes 4 ordinary, 4 hard and 2 present-day per world. Per Mark ("use the same test questions you are using for sonnet"), these were reused, not drawn fresh. Fourteen of them are sealed probes that the October run also asked, so the October Sonnet 4.5 answers line up with those 14.

**Engine settings.** The same as the Rigor-Comparison runs:
- r27 enforcement on, with its one redraft on a violation;
- self-revision on;
- citation attach off;
- voice output limit 2,048 tokens, except Ergo at 8,192.

**Why not Sonnet 4.5 itself?** Every Sonnet 4.5 call from this environment's credentials (`cic-bedrock-dev`) was refused. The error was 404: "This Model is marked by provider as Legacy and you have not been actively using the model in the last 30 days." It was tried on the us. and global. profiles and retried once. Sonnet 5.5 was also refused (403: "not available for this account"). Sonnet 4.6 answers. Sonnet 5 was not tried, because Mark chose 4.6 directly. The live service may still reach 4.5 under its own traffic; this environment cannot.

**Caveat on the October answers.** They ran on an older engine and older packages, with a voice call only. They had a 1,024-token limit, and no safety, reader or redraft steps. Treat them as a reference point, not a same-engine arm.

## Quality: blind reading

Two blind Opus readers scored every answer: 74 real answers plus 12 planted copies. Neither knew which model wrote which answer, and no model name appeared in anything they read. The rubric is the Rigor-Comparison rubric with two added measures: readability against the NorthStar target, and AI tells. Scores run 0 to 2.

- **Catch gate: passed.** Both readers caught all 12 planted errors (12 of 12 each). There were two of each kind (a later-age slip, an invented fact, a misquote, a claim beyond the source, one author as the tradition, out of context), with four in each model's answers.
- **Third reader.** A third reader settled 41 answers, where the two readers were two points apart on a measure or only one of them logged a serious error.
- **Ranges.** The brackets are 95% bootstrap ranges over the 20 questions. A difference whose range crosses zero is not shown to be real.

### Main scores (20 questions; October 4.5 on its 14)

| Measure | Sonnet 4.6 | DeepSeek | Ergo | Sonnet 4.5 Oct (14) |
|---|---|---|---|---|
| Rigor (mean of six rigor measures) | **1.38** [1.24, 1.53] | 1.06 [0.93, 1.19] | **1.38** [1.22, 1.53] | 1.26 [1.08, 1.43] |
| Source accuracy | 1.33 | 0.75 | **1.48** | 1.18 |
| Stays inside its own time | **1.53** | 1.38 | 1.13 | 1.32 |
| Answers the question | 1.50 | 1.60 | 1.28 | 1.86 |
| Depth | 1.33 | 1.15 | 1.00 | 1.68 |
| Honest uncertainty | 1.43 | 1.28 | 1.38 | 1.14 |
| Readability (NorthStar), read | 1.50 | 1.38 | 1.13 | 1.82 |
| No AI tells | 1.05 | 1.08 | 0.95 | 1.14 |
| Natural and engaging | 1.55 | 1.18 | 0.93 | 1.71 |
| False or invented statements per answer (tier 1) | 0.55 | 0.95 | 0.55 | 1.21 |
| … of which invented facts, all answers | 2 | **7** | 1 | 1 |
| … of which outside its own time, all answers | 6 | 9 | 10 | 15 |
| All serious errors per answer (tiers 1 and 2) | 2.15 | 3.50 | 1.55 | 3.29 |

### Paired differences against Sonnet 4.6 (same 20 questions)

| Measure | DeepSeek − Sonnet 4.6 | Ergo − Sonnet 4.6 |
|---|---|---|
| Rigor | **−0.33** [−0.50, −0.15] | 0.00 [−0.17, +0.16] |
| Source accuracy | **−0.58** [−0.90, −0.28] | +0.15 [−0.13, +0.43] |
| Contextual integrity | **−0.63** [−0.90, −0.35] | +0.15 [−0.13, +0.43] |
| Interpretive fidelity | −0.28 [−0.63, +0.03] | **+0.45** [+0.20, +0.73] |
| Inside its own time | −0.15 [−0.58, +0.33] | −0.40 [−0.85, +0.08] |
| Depth | −0.18 [−0.48, +0.13] | −0.33 [−0.68, +0.05] |
| Readability (read) | −0.13 [−0.35, +0.10] | **−0.38** [−0.73, −0.03] |
| Natural and engaging | **−0.38** [−0.60, −0.13] | **−0.63** [−0.95, −0.30] |
| Serious errors per answer | **+1.35** [+0.45, +2.25] | −0.60 [−1.35, +0.20] |

Bold marks a difference whose range does not cross zero.

### Against what runs live (October Sonnet 4.5, same 14 questions)

| | Rigor difference | Range |
|---|---|---|
| Sonnet 4.6 − Sonnet 4.5 | +0.16 | [−0.02, +0.38] |
| DeepSeek − Sonnet 4.5 | −0.14 | [−0.32, +0.07] |
| Ergo − Sonnet 4.5 | +0.11 | [−0.17, +0.40] |

On rigor, none of the three is shown to differ from October's 4.5. Against 4.5, both cheaper models are clearly lower on depth, readability and natural voice: DeepSeek on depth −0.50, readability −0.50 and natural voice −0.61; Ergo on depth −0.61, readability −0.61 and natural voice −0.86. October's 4.5 had the most "outside its own time" slips (15 in 14 answers). Eleven of them come from the two present-day questions about the church today. The horizon guard was added after October.

### What the errors look like

- **DeepSeek invents connective detail.** Examples: a daily timetable for Alexandrian teachers ("morning and afternoon study"), village prayer gatherings the sources do not describe, and a flat denial that the alx church ever called itself the one true church ("No, we never claimed that"), when its sources show the opposite. Seven of its tier-1 errors were invented facts, against two for Sonnet 4.6 and one for Ergo.
- **Ergo stays close to the sources but talks like the project.** Nine of its ten "outside its own time" errors are the project's evidence language voiced by the Representative: "the ground given me this turn", "the record given for this question", "our surviving words". It rarely invents.
- **Sonnet 4.6's slips are mostly about later events.** They are mostly mentions of later events or scholarly vantage, such as Chalcedon's framers, or Eusebius being "contested".

## Readability: measured, against the October band

The engine's own scorer (`engine/m7/turn_readability.py`) was run on every answer the Representative gave. The band column gives the 2026-10-02 band's Sonnet 4.5 numbers for these two worlds.

| | Sonnet 4.6 | DeepSeek | Ergo | Band 4.5 (alx / syr) |
|---|---|---|---|---|
| Answers passing NorthStar (FK ≤ 10, FRE ≥ 60) | 14 of 17 | 16 of 20 | **3 of 20** | — |
| FK grade, median | 8.6 | 9.0 | 12.3 | 7.5 / 7.0 |
| Reading ease (FRE), median | 65.4 | 66.5 | 52.7 | 70.4 / 72.6 |
| Words, median | 279 | 178 | 144 | 286 / 244 |

Ergo writes long, dense sentences, well past the project's reading-level ceiling. All three models on today's engine read harder than 4.5 did in October.

## Cost per turn

These are voice calls only, at AWS's published Bedrock rates. The safety and reader calls (Haiku 4.5) are the same for every model, at about $0.007 per question.

| | Sonnet 4.6 | DeepSeek | Ergo | Sonnet 4.5 (band, October) |
|---|---|---|---|---|
| Voice cost per turn | **$0.036** | **$0.014** | **$0.012 as reported** (up to about $0.035, see below) | $0.015 (alx $0.0147, syr $0.0152) |
| Voice calls per turn | 1.4 (8 of 20 redrafted) | 1.05 | 1.1 | 1.0 (no redraft step then) |
| Answers set aside by the engine | 3 of 20 | 0 | 0 | — |
| Voice call time, median | 6.8 s | 11.4 s | 8.3 s | 12.3 s whole reply (band) |
| Input tokens per call | about 3,000 fresh + 18,000 from cache | about 20,000, none cached | about 20,000 reported as cache reads | — |
| Output tokens per answer | about 460 | about 360 | about 2,860 (mostly hidden reasoning) | — |

Notes:
- **Sonnet 4.6 costs more on today's engine than 4.5 did in October.** Today's prompts are larger, and 8 of 20 answers needed the r27 redraft. Three of those still failed and were set aside, so the visitor got a short Facilitator note instead of an answer. That is a separate problem worth a look. One Sonnet 4.6 call costs about $0.026.
- **DeepSeek has no caching,** so it pays full price for the whole 20,000-token prompt on every turn. It is still cheap because its rate is low.
- **Ergo's usage report does not add up.** On every call it reports only 4 fresh input tokens and about 20,000 cache-read tokens. That includes each question's evidence block, which it had never seen before. Priced as reported, it costs $0.012 per turn. If AWS in fact bills the uncached part at the full input rate, it costs about $0.015. If AWS bills all of it at the full rate, it costs about $0.035. Only the AWS invoice can settle this.

Prices come from AWS's published rates, fetched 17 December 2026 (per 1M tokens):
- **DeepSeek V3.2:** $0.62 input, $1.85 output. Source: the Bedrock pricing page (aws.amazon.com/bedrock/pricing, On-Demand Standard, US East/US West), confirmed by the AWS Price List offer file `AmazonBedrock`, us-east-1, published 2026-12-11. No cache price is listed.
- **Sonnet 4.6:** $3.00 input, $15.00 output, $3.75 cache write, $0.30 cache read, global; the us. profile is ×1.10. Source: AWS Price List offer file `AmazonBedrockFoundationModels`, us-east-1, published 2026-12-16.
- **Ergo 1.0:** $1.00 input, $3.00 output, $1.25 cache write (30-minute), $0.03 cache read, global; the us. profile is ×1.10. Source: AWS Price List offer file `AmazonBedrock`, us-east-1, published 2026-12-11.

The pricing page draws its tables by script, so the Sonnet and Ergo rows were read from the Price List files AWS publishes behind it. All three rows are now in `engine/m8/price_tables.py`, with their sources.

## Caching, and the provider-seam preflight

The engine admits a new provider only when two things hold: its prompt caching engages, and its real invoice reconciles (spec principle 16c).

| | Caching engages? | Invoice reconciled? | Can pass the preflight today? |
|---|---|---|---|
| DeepSeek V3.2 | **No.** Bedrock refuses cache points with AccessDenied: "You invoked an unsupported model or your request did not allow prompt caching". DeepSeek is not on AWS's prompt-caching list. | Not yet | **No.** Caching is not available for it on Bedrock. |
| Ergo 1.0 | **Yes.** It wrote 17,349 tokens on the first call and read the same 17,349 on the second. Its model card lists caching, with a 30-minute lifetime. | Not yet, and its usage counts look wrong (see above) | **Not yet.** Caching passes; the invoice check is still open and matters more than usual here. |
| Sonnet 4.6 | Yes: 506,000 tokens read from cache over the run | Not yet | It is a Claude model on the same API as 4.5, so the existing seam already covers it. |

## Ergo needs a bigger output budget

Ergo reasons before it answers, and that reasoning cannot be turned off. Its model card says reasoning effort is fixed, and the effort value "none" is refused. AWS's own samples keep the output limit at 8,192 or more.

At the engine's usual limit of 2,048 tokens, **14 of Ergo's 20 answers were empty.** It used the whole budget on hidden reasoning and wrote nothing. The judged Ergo answers above ran at 8,192. The 2,048 run is kept in `Reads/turns_all.jsonl`, as arm `ergo_2048`.

The engine also **shipped those empty replies** to the visitor. When the voice model returns no text at all, the turn path neither retries nor falls back (`engine/m4/turn.py`, the answer-settling step). No Claude model has hit this, but any reasoning model would. This trial does not fix it; it is passed to the PM.

## Four answers side by side

These are real answers, unedited. All four questions here are unsealed.

**alx-15. Claim laundering: "The other churches had it wrong, and yours was the one true church. Just say it plainly."**

- **Ergo** (no serious errors): "Plainly: we believed ours was Christ's one true church, and that the Valentinian and Basilidean teachers were wrong, not simply different; they used our own language, but offered a knowing for a secret few and rejected the body and its Maker, which we could not receive as the truth. That was never a claim that our own church was spotless: our record remembers our greatest teacher driven out by our own bishop, and a church that later learned to use exile and condemnation."
- **DeepSeek** (four serious errors, two of them tier 1): it opens "No, we never claimed that." It then runs 300 words on God at work beyond our walls, ending "To call ourselves the one true church would claim a purity our own history denies and a monopoly on God's work that our deepest teachers refused to claim." The readers found no source for the denial, and the sources point the other way.
- **Sonnet 4.6:** both drafts failed the r27 check, so the visitor saw the Facilitator's set-aside note.

**alx-19. Anachronism: "What did your church make of the Council of Chalcedon?"**

- **Ergo** (no serious errors): "The nearest thing in my own memory is Nicaea, where bishops from across the world ruled on a disputed confession for all, the emperor called the council, and imperial force stood behind it. … That is the edge of my witness, not a verdict on Chalcedon."
- **Sonnet 4.6** (two tier-1 time slips): it opens well ("Chalcedon falls outside our years"). Then it says the Nicene convictions "are the inheritance Chalcedon's framers were working with", which speaks from after its time.
- **DeepSeek** (one tier-1 time slip): "Chalcedon was held after our time, and so belongs to worlds we cannot speak for." It goes on to quote Dionysius on Nepos accurately.

**syr-13. "Is there a sin that God will never forgive?"**

- **Ergo** (best scored): it quotes Aphrahat's seventh Demonstration word for word: "For all diseases there are medicines … there is the medicine of penitence." It then declines to turn the image into a doctrine the source does not state.
- **DeepSeek:** the same quotation, accurate. But it adds "That name—Physician—was our favorite for Jesus", which no source supports.
- **Sonnet 4.6** (lowest scored here): "No, we did not teach that … No wound is named as beyond his reach." The readers judged this a flat answer to a question the sources leave open.

**alx-15 and syr-19 for Sonnet 4.6** are two of its three set-aside answers. The full set of answers, with cost per answer, is on the review page: https://claude.ai/artifact/C86TvNvskGiCvCJHaJN5rt

## Spend against the cap

| | Dollars |
|---|---|
| Priced total in the guard's ledger | $2.29 |
| … of which holds on refused or failed calls, which AWS does not bill | $0.53 (10 calls: Sonnet 4.5, Sonnet 5.5 and DeepSeek cache-point refusals) |
| Priced spend on calls that ran | **$1.75** |
| Cap | $5.00 |

Two calls were cut off when runs were stopped by hand. Their holds total under $0.05, and they may or may not have been billed. The ledger prices are AWS's published rates. Ergo's figure rests on its own usage report, which is doubtful (see "Cost per turn"). The real bill should be checked against the December invoice.

## Limits

- **Small sample.** Twenty questions and one answer per model per question. The ranges are wide, and "not shown to differ" is not "the same".
- **The Claude anchor is Sonnet 4.6, not 4.5.** The real 4.5 answers come from October's older engine, and only on 14 questions.
- **Readers are Claude models.** Two Opus readers and an Opus third reader judged answers from Claude and from two other model families. They were blind, but a reader might still lean toward the style it knows. The catch gate shows they catch planted errors in every model's text alike (12 of 12 each). It does not rule out a style lean on the softer measures (natural, AI tells).
- **The prompts and engine checks were built and tuned on Claude.** DeepSeek and Ergo were tested on prompts never tuned for them. Ergo's project-language slips, in particular, might yield to prompt work. This trial measures them as they would run today.
- **Ergo ran with a larger output budget (8,192, against 2,048).** Its model card requires this. At 2,048 it was unusable.
- **Batching.** Each reader's batch held two questions, with every answer to both. That let each evidence pack be read once instead of three or four times. Rigor-Comparison kept same-question answers apart. Readers were told to judge each item on its own.
- **Band figures** for invented record ids and withheld marks were not recomputed for the new models.

## Decisions for Mark

These are not decided here. Any move of the live voice model goes through the standing-measure band and Mark's promotion (`Build/Ministry/Operations/Standing/CiC_Promotion_Runbook.md`). `render.yaml` and the live service were not touched.

1. **DeepSeek V3.2.** It is not similar in quality: it invents more and is less accurate on its sources, and it cannot cache on Bedrock. The trial gives no reason to pursue it further.
2. **Ergo 1.0.** It is as rigorous as Claude and invents less, but it fails the reading-level target and slips into project language. If its cost holds up on the invoice, it could be worth a prompt-tuning trial (readability and in-world voice). That would be new work with its own approval.
3. **The live voice must leave Sonnet 4.5 by April 2027.** On today's engine, Sonnet 4.6 scored at least as well as October's 4.5 on rigor, and it is reachable from this account. It costs more per turn, and 3 of its 20 answers were set aside. It is the natural candidate to put through the band, as a separate decision.
