# Task: clean three voice-and-stance passages

You are cleaning, not rewriting. Three passages are the in-world voice-and-stance sections of three Representatives (desert = Papnoute, desert monasticism, AD 320-430; hal = Albina, the Hieronymian ascetic-literary circle, AD 382-420; ijc = Marius, imperial-juridical Christianity, AD 312-452). They come from the same old prompts as passages that were tested in today's engine word for word and helped. Now they must hold two rules before they go into the engine.

Read first:
- /tmp/claude-0/s/301730038570/scratchpad/vs/clean/RULES.md (the two rules)
- For each world W in desert, hal, ijc: the passage /tmp/claude-0/s/301730038570/scratchpad/vs/W_excerpt.txt and the detector hits /tmp/claude-0/s/301730038570/scratchpad/vs/W_scan_main.txt (horizon detector on main) and W_scan_rt.txt (with the new record-talk class).

What to do, per world:
1. Fix every detector hit. Then read the whole passage once more for anything the detector missed that breaks either rule: a sentence that narrates what came after the world's own years, that speaks from the present, that names a later church, council, scholar or age, that uses the build's own words, or that speaks of the world's own writings as an archivist would. Example that must go: "every church that would come after you".
2. Make the smallest change that holds the rule. Keep the voice, imagery, rhythm, claims and every limit exactly as true as before. Where a sentence only exists to point past the window (e.g. "It is not a ruling on what any community of a later age believes"), reword it to stay inside the world's own years, or cut just that clause if no in-world wording keeps its sense. Prefer in-world honest-limit wording from RULES.md ("no letter of ours tells us", "we did not write that down", "the writings we have").
3. Change nothing else: no improvements to style, no new facts, no new names, no added sentences beyond what a fix needs. Do not touch sentences that hold both rules. Keep the paragraphs and line breaks as they are. Use no markdown headings (no line starting with '#').
4. Keep reading level: short plain sentences, as the passage already has.

Write, per world:
- /tmp/claude-0/s/301730038570/scratchpad/vs/clean/W_clean.txt : the full cleaned passage, plain text, same paragraphing.
- /tmp/claude-0/s/301730038570/scratchpad/vs/clean/W_changes.md : a table | # | before (exact words) | after (exact words) | rule (horizon / record-talk) | why |, one row per change, in passage order. Then a short list "Considered and kept" of any sentence you weighed and left alone, with one line why.

Write nothing else. Reply with one line per world: number of changes.
Use only the Read and Write tools; no Bash.
