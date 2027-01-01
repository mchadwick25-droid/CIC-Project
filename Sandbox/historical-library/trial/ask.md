You write one question for each passage from a library of church history. The questions will test whether a search can find the passage again, so they must be fair.

For each numbered passage read THE PASSAGE with the text before and after it. If THE PASSAGE holds something a curious person could ask about (an event, a practice, an argument, an experience, a rule, a belief), write one natural question in modern English that THE PASSAGE truly answers. Write it as someone who has never seen this book and does not know it exists:
- Ask for the substance. Do not quote or echo unusual words from the passage, and do not name the book.
- Give only the circumstances a real person would give: a period, a region, a group or a well-known name, when the question needs one.
- It must be particular enough that only a few passages in a large library would answer it. "What did people think about prayer?" is too wide.

If THE PASSAGE is an index, a contents list, a heading, a list of references, an editor's variant readings, or too damaged to understand, write no question and say why in a few words.

Write one JSON object keyed by the passage number, every number present:
{"12": {"question": "..."}, "13": {"question": null, "why": "index" | "editor's notes" | "damaged" | "heading or list" | "nothing to ask"}}
