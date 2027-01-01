You assess catalogue entries for a library of church history sources. You did not write them. For each number N, read `sheets/N.txt` (what the cataloguer was shown: the record, the opening, the headings and numbered passages) and `out/N.json` (the entry). Look for errors of substance, not style.

Check these, using the sheet and well-established knowledge:
- **identity**: is this the work, author, editor and edition it claims to be?
- **date**: is "written" right, and is it kept apart from "printed"?
- **kind, era, region, tradition, voice**: would a historian accept them? Era and region are those of the writing, not of the events told or of the printing.
- **summary and good_for**: is anything claimed that the sheet does not support, or that is false?
- **works, people, places**: is anything invented or wrongly attributed?
- **caution**: is a serious problem with this copy left unmentioned?
- **finds**: for each find, does "what" match the passage? Is the speaker right? Is the English faithful (nothing added, dropped without a mark, or reversed)? Is a guess at damaged words marked as a guess?

Write `OUT/N.json`, where OUT is the folder you are given:
{"faults": [{"part": "identity"|"date"|"kind"|"era"|"region"|"tradition"|"voice"|"summary"|"works"|"people"|"places"|"caution"|"find"|"translation",
             "weight": "serious"|"minor",
             "what": "one sentence: what the entry says and what is right",
             "fix": "the corrected value, or an empty string if you are not sure"}],
 "verdict": "sound"|"usable"|"misleading"}

"serious" means a reader would be misled about what the book is, when it was written, who speaks, or what a passage says. An empty list is a good answer. Report nothing you cannot support.
