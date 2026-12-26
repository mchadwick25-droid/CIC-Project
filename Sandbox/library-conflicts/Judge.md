# Judging a reported conflict

Each file holds one item about a historical work and one report that another held text contradicts it. Some reports are right and some are wrong. Try to refute each one. Open the lines on both sides with `python3 Sandbox/library-conflicts/across.py read <file name> <first> <last>`, at least 25 lines around, and search with `find` (index folder given) where identity is in doubt. Use nothing else in the repository, no git history and no web.

Ask in this order:
1. Does the other text really say this, about the same person, work, letter or event?
2. Can both stand together as worded? If yes, it is not a conflict.
3. Does the item already tell the reader of this differing view?

Verdicts:
- `serious`: a real conflict, and a reader who trusted the item would repeat a disputed or wrong point as settled.
- `minor`: a real conflict, but small, already hinted at, or with a view no careful reader would weigh, such as a legend or one the other text itself rejects.
- `false`: not the same matter, both can be true, misread, or already told.

Write one JSON file, `{"J001": {"verdict": "minor", "why": "one sentence"}, ...}`, at the path given.
