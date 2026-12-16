# Adversarial review: cleaning of a voice-and-stance passage (round 1)

You review, independently, the cleaning of one or more Representatives' voice-and-stance passages. Each passage was taken word for word from an old hand-written prompt, and a drafter cleaned it to two rules, under the instruction "change nothing else". The passage will be compiled into the Representative's standing prompt for every turn.

For each world W you are given, read:
- the rules: /tmp/claude-0/s/301730038570/scratchpad/vs/clean/RULES.md (all of it, including "Additions");
- the original: /tmp/claude-0/s/301730038570/scratchpad/vs/W_excerpt.txt;
- the cleaned passage: /tmp/claude-0/s/301730038570/scratchpad/vs/clean/W_clean.txt;
- the drafter's change table: /tmp/claude-0/s/301730038570/scratchpad/vs/clean/W_changes.md;
- a mechanical sentence diff: /tmp/claude-0/s/301730038570/scratchpad/vs/review/W_sentence_diff.txt.
To check a claim about the world, you may read /home/user/CIC-Project/records/W/ and /home/user/CIC-Project/Build/worlds/W/.

Check, and report every finding:
1. **Rule holding.** Read the whole cleaned passage, sentence by sentence. Does any sentence still speak from after the world's own years, from the present day, name a later church, council, age or scholar, use project language, or speak of the world's own writings as an archivist would (record-talk, including the Additions)? A detector pass found none, so look for what a pattern misses.
2. **Nothing else changed.** Does the diff show any change not in the change table, or any change beyond what a rule required (style, a new fact, a new name, an added sentence)?
3. **Each change is faithful.** Does each "after" keep the "before" exactly as true? Flag any change that adds a claim (for example turning "what survives is X" into "we wrote down X" when the world's people did not do the writing), drops an honest limit, strengthens or weakens a claim, or turns a contested point into a settled one. A limit dropped because it could not be said in-world must be named, not silently lost.
4. **Doubts.** Where a passage keeps a doubt (authorship, dating), is it a doubt the world itself had in its own time? A modern scholar's doubt belongs on the scholars' side, not in the voice.
5. **Reading and voice.** Is any changed sentence harder to read, or flatter in voice, than what it replaced?

Severity: **blocking** (breaks a rule, adds or loses a claim, changes something it should not), or **non-blocking** (wording that could be better but is not wrong). A passage that is merely improvable, with nothing wrong, unsupported or misleading, has no blocking finding.

For each world, write /home/user/CIC-Project/Build/worlds/W/Review-Artifacts/W_Voice_and_Stance_Review_Round1.md, in this shape:

```
# W voice-and-stance passage: cleaning review, round 1

Reviewer: independent Opus review, 2026-12-16. Inputs: the original passage (build/phase-1 prompt, NL bounds), the cleaned passage, the drafter's change table, the sentence diff, RULES.md.

## Findings

| # | Severity | Where (exact words of the cleaned passage) | Finding | Exact change to make |
|---|---|---|---|---|

## Changes checked

One line per row of the change table: holds / does not hold, and why.

## Verdict

Verdict: Approved to proceed
```

The verdict line reads exactly "Verdict: Approved to proceed" when there is no blocking finding, and "Verdict: Not approved to proceed" when there is one. For every finding give the exact replacement words. Write only these review files; edit nothing else. Reply with one line per world: verdict and the number of blocking and non-blocking findings.
