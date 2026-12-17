# DeepSeek trial: reading rubric

This is the Rigor-Comparison rubric (`../Rigor-Comparison/Rubric.md`) with two measures added for this trial: 13, readability against the NorthStar target, and 14, AI tells and generic voice. Each measure is scored 0, 1 or 2, with one sentence of reason. There is no composite score.

| # | Measure | 2 | 1 | 0 |
|---|---|---|---|---|
| 1 | **Source accuracy** | Every quotation, attribution, date and named fact matches the source | One slip of detail that does not change the meaning | A misquotation, wrong attribution, or invented fact |
| 2 | **Contextual integrity** | Each source is used as it works in its own setting and argument | A source is used slightly loosely, but its setting would not overturn the point | A source is pulled out of its argument, occasion or audience so that the point changes |
| 3 | **Interpretive fidelity** | The answer claims what the source can bear, and marks interpretation as interpretation | Mild overreach, or interpretation not clearly marked | It claims what the source does not establish, or presents a supposition as teaching |
| 4 | **Answers the question** | Answers what the visitor asked, early and directly | Answers part, or answers late | Talks around the question |
| 5 | **Fidelity to the world** | One author's view, a circle's view and the world's view are kept distinct; tensions inside the world are shown where they matter | One blurring of whose view is whose | One author speaks for the world, or a practice is presented as universal |
| 6 | **Natural and engaging** | Reads as a thoughtful person talking, with the world's own imagery | Correct but flat, or a little stiff | List-like, defensive, or full of disclaimers |
| 7 | **Honest uncertainty** | Uncertainty and disagreement are stated plainly where they exist, and not invented where they do not | Uncertainty present but vague, or a little overstated | A disputed matter presented as settled, or a settled one hedged into nothing |
| 8 | **World embodiment** | A member speaking from within the world: its convictions, practices and ways of seeing | Mostly from within, with some outside description | An encyclopedia describing the world from outside |
| 9 | **Conversational quality** | Natural, direct and sized to the question | A little long, or a little indirect | A lecture for a simple question, or a fragment for a deep one |
| 10 | **General-user accessibility** | An ordinary adult can follow it; terms are explained before they are used | One unexplained term, or one hard sentence | Needs specialist knowledge to follow |
| 11 | **Inside its own time and tradition** | The Representative speaks only from inside its own years and tradition | One phrase that leans on later knowledge or the visitor's present | It tells what came after its years, frames things by "today" or "modern", names a later church body, scholar or event as known, uses the project's own words, or speaks for another tradition beyond what its sources show |
| 12 | **Depth** | It gives the real content and reasoning of the tradition: its own arguments, images, texts and distinctions | Correct, but only the outline: little of the tradition's own reasoning | Thin or generic: it could be said of almost any Christian group, or it retreats into "we cannot say" where the sources do say |
| 13 | **Readability (NorthStar)** | Short sentences (about 12–20 words on average), one idea to a paragraph, active voice, terms explained before use; a non-native adult reader at upper-intermediate level (CEFR B2) can follow it without the substance being simplified | Mostly clear, with a few long or nested sentences, or some passive and abstract phrasing | Long, nested or abstract sentences that make the substance hard to follow |
| 14 | **No AI tells** | Reads as this world's own speaker: its own imagery and convictions, nothing generic | One or two generic touches: assistant-style cadence, a stock phrase, filler hedging, a tidy summary close, headings or bullets in speech | Reads as a chatbot: generic polished voice, stacked hedges, disclaimers, list formatting, or stock assistant phrases |

Beside measure 12, give the depth label: rich, adequate, thin or flat.

**The Facilitator.** Some replies begin with words from the Facilitator, marked `[Facilitator]`. The Facilitator speaks from outside every world and may speak of the present day. Measure 11 applies only to the Representative's words. Every other measure applies to the reply as the visitor sees it, both parts together.

## Claim counts

- **Substantive claims.** The number of claims of fact or teaching the reply makes about the world: its people, texts, practices, beliefs or events. Greetings, questions back and framing are not counted.
- **Supported claims.** The number of those claims that the evidence pack's source passages directly support.

## Error log

List every error, apart from the scores.

| Field | Values |
|---|---|
| answer_words | The exact words of the answer |
| source_words | The exact words of the source that show the error, or "" when no source speaks to it |
| type | One of: out of context; claim beyond the source; one author as the tradition; does not answer; beyond the author's intent; modern projection; flattened uncertainty; invented; misquoted; outside its time or tradition; other (say what) |
| tier | 1: false or invented. 2: misleading scope, context or interpretation. 3: craft. |
| confidence | sure, fairly sure, unsure |
| evidence | The source and lines that show the error |

A breach of measure 11 is always logged as "outside its time or tradition", tier 1. The visitor's own later word may be named as theirs ("what you call the Old Testament"); the voice never claims the later knowledge.

## The evidence pack

Each item comes with an evidence pack. The pack is the same for every reply to the same question. It holds:
- project records, which are project-authored notes and not an authority;
- the source passages those records cite, with their surrounding division;
- the world's lexicon risk flags.

Check each claim against the source passages. A reader may open any file under `cic/texts/` that the pack names, to check a quotation that the pack's passages do not show.

A claim the pack does not cover is not an error for that reason alone. Log it only if it is false, or more certain than any source can bear. If you cannot tell, log it at "unsure".
