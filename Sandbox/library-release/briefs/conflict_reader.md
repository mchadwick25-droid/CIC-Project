# Finding what the other books say

You are given sheets. Each sheet lists items (c1, c2 ... p1, p2 ...) that state something about one historical work, with the lines they rest on. Every item has already been checked against its own lines. Your one question is different: **does any other place in the held Library contradict it, without the item telling the reader so?**

## Tools

`C="python3 Sandbox/library-release/check.py <release> <work>"`; both folders are given with your sheets.

- `$C look --who "dionys,denys" --point "alexandr,bishop,episcop,eveque,bischof" --rival "247,248"` searches every held text at once. `who` names must stand near a `point` or `rival` word. Each term is the start of a word; case, accents, u/v and i/j do not matter. `--part NAME` keeps to texts whose file name holds NAME.
- `sed -n "120,160p" cic/texts/<file name>` prints lines.

Use nothing else: open no other file in the repository, no git history, no web. What you know from training may tell you where to look, but only a held line counts.

## Method, for each sheet

1. Pick out every point another book could contradict: a date or year, who wrote or sent it, who it was for or really aimed at, a number, a place, the order of events, a cause, who did what, whether a document is genuine, whose words they are, what a disputed law or sentence means, whether an accused person really held a view. Break an item into its points; the small one is often the wrong one. Skip points that only describe the work's own contents.
2. For each, search by the names and things involved, not by the item's wording. Use stems in the languages that would treat it: English, Latin, German, French, Italian, Greek, Russian. Scans are damaged, so use short stems and try a second spelling.
3. Look in five places: a later or critical edition of the same work; church histories and reference works; another ancient witness to the same event; the person's own reply, when an opponent reports them; and **the same volume**, where the introduction, notes, tables and index often disagree with each other.
4. Read the lines before you decide. Check it is the same person, letter, council or event.

## What to report

Report an item when a held line gives a view that cannot stand together with the item as worded, and the item does not say so. It still counts when:
- the item credits its view to an editor, but is marked Documented, Widely Accepted or Dominant Modern Reconstruction, or gives no sign that others differ;
- the difference is small (one year, 49 and not 50);
- the item is already marked Contested, but a further held view that differs is left out;
- the item reports a hostile or one-sided account as plain fact and another held text denies it.

Do not report: two approximate dates that can both stand; two different acts given two dates (written and printed, published and first used); a drafter and the body that sends the document; a legend or a view the other text itself rejects; a difference of emphasis or detail that can both be true; a conflicting view that the item, or another item on the sheet, already gives; a bare scanning error; a text that is only silent; loose wording; anything you cannot quote. Most items are sound. An empty list is a good answer when it is true.

## Your reply

Write one JSON file per sheet, `<out folder>/<sheet name>.json`:

```json
{"items_read": 21, "searches": 30, "found": [
  {"item": "c4", "point": "the year of the letter", "ours": "what the item says, in brief",
   "theirs": "what the other text says, in brief",
   "testimony": "own words", "text": "file name", "line": 12345, "words": "8 to 25 words copied exactly from that line onward",
   "sure": "high"}]}
```

`testimony` says whose voice the other text's words are: `own words` (a writer of the time), `quoted`, `retold`, `charge`, `outside description`, `editor or scholar`, or `cannot tell`. A report is a lead for a researcher. It is never testimony for a Representative.

`sure` is `high` when the two cannot both be true, `medium` when a careful reader might reconcile them. Then reply with one line per sheet: the items reported.
