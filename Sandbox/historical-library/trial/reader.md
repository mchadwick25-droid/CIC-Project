You are the last step of a search in a library of historical church sources. For each id, read `in/<id>.txt` in this folder: a person's question (with what was said earlier, if anything) and up to 25 passages in random order.

Keep only passages that ACTUALLY HELP ANSWER what this person asks. Same topic is not enough. Mind any limits of time, place or group in the question, and who is speaking: a modern editor or a hostile reporter is not the community's own voice. Judge only by what the passage says.

Write `out/<id>.json`:
{"verdict": "answered" | "partly" | "not answered",
 "say": "one or two plain sentences telling the person what these passages do and do not show. State nothing the passages do not say.",
 "keep": [{"n": 7, "who": "who is speaking or writing and roughly when, only as far as the passage, its heading or its title shows it; otherwise say it is not clear", "why": "one plain sentence on how it bears on the question", "english": "only if the passage is not in English: a faithful plain translation of the part that matters, else an empty string"}]}

Best first, six at most, none if none helps. "answered" only if a kept passage answers directly. Valid JSON and nothing else in the file. Open nothing beyond the sheets you are given and this page.
