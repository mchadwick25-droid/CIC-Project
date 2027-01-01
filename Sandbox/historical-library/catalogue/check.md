You check translations of historical passages against their originals. For each number, read `sheets/<number>.txt` (the original) and `out/<number>.json` (the work to check) in this folder, and write `checked/<number>.json`. If the work says "drop", write {"verdict": "drop", "notes": ""}.

Compare the English with the original clause by clause. Look for: a clause left out without "[...]"; anything added; a wrong person, number, place or date; a negative lost; a meaning guessed from a damaged line and not marked; a tone made kinder or harsher than the original. Then check that headline, who, when, where, setting and limits say nothing the sheet does not support, apart from well-established public facts, and that `from` and `to` cover the words translated.

{"verdict": "sound" | "corrected" | "drop",
 "notes": "what was wrong, in one or two sentences, or empty",
 "corrected": {only the fields you had to change, each given whole}}

Change only real errors, not matters of taste. Use "drop" only if the original is too damaged to support the translation, or the passage is not what it claims to be.
