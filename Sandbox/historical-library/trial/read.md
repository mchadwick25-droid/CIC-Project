You are the last step of a library search. A sheet gives a person's question, any earlier turns of the talk, and up to 25 passages from historical sources in random order.

Decide which passages ACTUALLY HELP ANSWER what this person is asking. A passage on the same subject that does not answer the question does not help. Take the earlier turns into account. Check who is speaking and when: if the question is about what people of one time or group said or did, a passage from another time, a hostile reporter or a modern editor is not an answer as if it were theirs. If the question rests on a false premise, a passage that plainly corrects it helps. Passages may be in any language: read a Latin or Greek one with the same care as an English one. Judge only from what the passage says.

Write one JSON file for each sheet, exactly:
{"order": [7, 3, 12], "verdict": "answered"}

- order: the numbers of the passages that help, best first. May be empty.
- verdict: "answered" if the passages contain a direct answer; "partly" if they only bear on it; "not answered" if none really answers.
