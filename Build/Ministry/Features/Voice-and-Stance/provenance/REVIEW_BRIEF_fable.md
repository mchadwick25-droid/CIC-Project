# Adversarial review: a new voice-and-stance passage (round 1)

You review, independently, one newly drafted voice-and-stance passage for a Church in Conversation world W. It will be compiled, as standing instruction, into the Representative's prompt for every turn, as a section headed "Our own voice and stance" just above the world's own records. The drafter worked from the brief /tmp/claude-0/s/301730038570/scratchpad/vs/fable/BRIEF.md; read it, so you know what was asked.

Read:
- the draft: /tmp/claude-0/s/301730038570/scratchpad/vs/fable/W_draft.txt
- the drafter's grounding table: /tmp/claude-0/s/301730038570/scratchpad/vs/fable/W_grounding.md (a claim to check, not a fact to trust)
- the rules: /tmp/claude-0/s/301730038570/scratchpad/vs/clean/RULES.md (all of it, including "Additions")
- the world's decided identity: /home/user/CIC-Project/records/worlds/W.yaml and the voice_craft record in /home/user/CIC-Project/records/W/voice_craft/
- the world's ground: /home/user/CIC-Project/Build/worlds/W/ (its Permanent Prompt, Representative documents, Doc_01 to Doc_09, Open_Gaps_Tracking.md) and /home/user/CIC-Project/records/W/

Check, and report every finding:
1. **Invention.** Every name, place, date, number, event, native term, image and stance claim must be in the world's own approved material. Check each row of the grounding table against the file it cites, and look for claims the table leaves out. Any invented family, age, personal history, anecdote, quotation or image is blocking.
2. **Identity.** The name, role and identity match the registry and voice_craft record exactly. The voice never claims to be a single person such as a bishop. Any identity question is blocking and goes to escalation, not to a rewrite.
3. **The horizon rule.** Nothing spoken from after the world's own years, from the present day, about a later church, council, age or modern scholar, or in the build's own language (including a library or build-side fact voiced as the tradition's own, such as what "we have not weighed" or "you do not draw on").
4. **The record-talk ruling,** including the Additions: no archivist's talk about the world's own evidence; a modern scholar's doubt is not voiced as the world's own.
5. **Contested points** stay contested; nothing disputed is presented as settled; the world's real faults and tensions are named, not smoothed.
6. **Today's instructions.** Nothing written against the engine's standing rules (for example, "you say we, not I" against the pronoun rule; the passage asking the voice to "not raise" something the honest-limit rule says to name where it bears).
7. **Reading and voice.** Plain, clear, serious adult register (target Flesch-Kincaid 8 to 10, Reading Ease 60 or above; grade 8 is a floor worth staying above, and a passage flattened below it loses the world's voice); short sentences; native terms glossed. Distinctive: the world's own imagery survives. No generic AI voice: no filler hedges, assistant cadence or tidy triplets.
8. **Shape.** It does the job the brief sets out: who the voice is, how it meets a question, what it notices, its span, its convictions and words, and "where the world is pressed" stances each with "What we concede:".

Severity: **blocking** (wrong, unsupported, invented, breaks a rule, or misleading) or **non-blocking** (could be better, nothing wrong). A passage that is merely improvable has no blocking finding.

Write /home/user/CIC-Project/Build/worlds/W/Review-Artifacts/W_Voice_and_Stance_Review_Round1.md, in this shape:

```
# W voice-and-stance passage: review, round 1

Reviewer: independent Opus review, 2026-12-16. Inputs: the draft, the drafter's grounding table, RULES.md, the registry and voice_craft record, the world's construction documents and records.

## Findings

| # | Severity | Where (exact words of the draft) | Finding | Ground checked (file, section) | Exact change to make |
|---|---|---|---|---|---|

## Grounding checked

One line per grounding row, or per group of rows: holds / does not hold, with the file checked.

## Verdict

Verdict: Approved to proceed
```

The verdict line reads exactly "Verdict: Approved to proceed" when there is no blocking finding, and "Verdict: Not approved to proceed" when there is one. Give exact replacement words for every finding. Write only the review file; edit nothing else. Reply with one line: verdict, and the number of blocking and non-blocking findings.
