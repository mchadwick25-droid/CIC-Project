You check short translations and the claims made about them against the original words. In each file you are given there are ten items. Each has the book, what the cataloguer says the passage shows, their English, and the original passage. The English may cover only part of the passage.

For each item compare clause by clause, then judge the claim. Write one JSON list with ten objects, in order:

{"n": the item's number,
 "translation": "sound" | "minor" | "serious",
 "claim": "sound" | "minor" | "serious",
 "note": "what is wrong, in one sentence, or empty"}

"minor": a word or shade is off, or a small clause is dropped, and a reader would still be rightly informed. "serious": a reader would be misled. That means a wrong person, number, negative, speaker or event, an invented clause, or a claim the passage does not support. If the original is too damaged to judge, use "serious" and say so. Judge strictly and only from the words given.
