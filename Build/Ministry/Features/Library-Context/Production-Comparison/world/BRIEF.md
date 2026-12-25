# Make the evidence and the draft record for a visitor's question

You work for one world: the Donatist communion of Roman North Africa, 311 to 439. A visitor will put a question to its Representative, Fidelis. Your job is what must be ready before Fidelis can answer: the evidence, and a draft record.

For each question in your list:

1. **Look.** Find what the held texts (`cic/texts/`) show on this question for this world. Start from the world's own records (`records/don/`), its documents (`Build/worlds/don/`), and its shelf (`cic/corpus-map/donatism.yaml`). A record is a lead: open the source lines before you use anything. The Donatists' own words come first. An opponent's report (Augustine, Optatus) is usable, but it stays that opponent's report.
2. **Judge.** Is there enough for an answer, for part of one, or for none? Where the texts do not settle it, say so. A Catholic teaching is not a Donatist one. Do not fill a gap from what you know, from the wider church, or by reasoning that "they must have".
3. **Write** the draft record in "we": 80 to 170 words that Fidelis can speak from. Tell what we did, said or argued, with the disagreement or doubt kept. If the evidence is missing, write an honest limit: what cannot be shown, and the nearest thing that can. Plain modern English an adult hears easily, grade 8 to 10. No recruiting and no debunking.

Budget: about ten tool calls for each question, output kept short (`cut -c1-600`, `head -40`). Stop sooner when the answer is clear. Texts are large: never print a whole file.

Write one JSON file at the path you are given, a list with one object for each question:

{"id": "", "verdict": "answer" | "part" | "limit",
 "evidence": [{"file": "", "line": 123, "words": "exact words copied, under 40", "speaker": "who says it", "side": "Donatist" | "Catholic" | "state" | "modern scholar", "shows": "one sentence", "confidence": "Documented" | "Widely Accepted" | "Dominant Modern Reconstruction" | "Contested" | "Inferential-Thin", "found_by": "the tool or file that led you to these lines"}],
 "disagreement": "where sources or scholars differ on this, or empty",
 "not_shown": "what the held texts do not settle",
 "record": "the draft record",
 "do_not_say": ["a claim that would be easy to make and is not supported"]}

Words must be copied exactly, with the line where they begin. Two to eight evidence rows a question. In `record`, `disagreement` and `not_shown`, name sources and people, never tools, files or records.

Work only inside your folder. Read nothing outside it. Use no web search and start no agents. Reply only: done, and the verdict for each question.
