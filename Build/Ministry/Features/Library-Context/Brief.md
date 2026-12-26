# How a context record is made

One JSON record per work. It tells a careful reader what they need to know before using the work, and where in it to look. The held texts are the only authority. A record is a finding aid, never a source.

## The evidence

- Use only texts held in `cic/texts/`: the work itself, its editor's introduction and notes, and other held texts. The evidence pack says what the repository already knows; open the text to confirm each point. A world record or a corpus-map note is a lead, never an anchor.
- Do not use what you know from elsewhere. If the held texts do not settle a point, put it in `gaps`. A gap says only where you looked.
- Old editors are dated witnesses. Give their view as theirs ("The 1885 editor dates it ..."), never as today's settled view.
- Read enough. Read the introduction, the opening, the ending and every passage you cite with the text around it (at least 40 lines each side). For a long work, use the headings and search; do not read it all.

## The record

```json
{"schema_version": 1, "work_key": "", "file": "", "title": "plain English title", "row_ids": [],
 "work_lines": [first, last],
 "in_brief": "two to four plain sentences, 80 words at most, saying nothing the claims do not",
 "claims": [{"id": "c1", "field": "authorship", "statement": "", "basis": "text", "confidence": "Documented",
             "anchors": [{"file": "optional, when not the main file", "line": 123, "words": "words copied exactly"}]}],
 "gaps": [{"field": "place", "looked_in": "introduction, lines 10-60"}],
 "passages": [{"id": "p1", "label": "", "ref": "Book II, ch. 4", "lines": [200, 240],
               "anchor": {"line": 205, "words": "words copied exactly"}, "speaker": "",
               "questions": ["C4.S1"], "establishes": "", "limit": "", "read_with": "optional"}]}
```

- `field`: authorship, date, place, audience, occasion, genre, perspective, language, edition, transmission, dependency, relationship, caution, uncertainty. The first eight except place, plus language and edition, each need a claim or a gap: authorship, date, audience, occasion, genre, perspective, language, edition.
- `basis`: `text` (the work says it), `editor` (its editor or translator says it), `other_source` (another held text says it), `inference` (we conclude it from the anchored words). An inference is never `Documented`.
- `confidence`: Documented, Widely Accepted, Dominant Modern Reconstruction, Contested, Inferential-Thin. An old editor's word alone does not make a point Widely Accepted. A point the held texts disagree on is Contested, and the claim says who says what.
- Eight to sixteen claims, 35 words each at most, one point each, plain modern English.
- Four to eight passages for a full work, one to three for a short one: the ones that best answer real questions. `questions` takes ids from `Build/Ministry/Features/Question-Coverage/Repository/07-subquestions.yaml` and `08-subquestion-splits.yaml`, and only where the passage truly bears on the question. It may be empty.
- `lines` covers the whole passage, whole enough to be read alone. `line` in an anchor is where the copied words begin; they must be found within eight lines.
- `establishes`: what these lines show, sized to them. One bishop's advice is one bishop's advice.
- `limit`: whose view it is, how far it reaches, and what kind of evidence it is. Say what follows from the passage itself.

## The errors that sank earlier attempts

1. **False absence.** Never write that a text does not say, mention or name something. The next page often does.
2. **Wrong speaker.** An opponent quoted in order to be answered; a letter sent by many; a character's speech; an editor's note read as the author.
3. **A small addition.** "Friend", "bishop", "in Carthage" where the lines only say "brother".
4. **A reversed or dropped clause,** above all in Latin and Greek.
5. **Modern words put on an old text,** and later history told as if the author knew it.
6. **A question the passage only seems to answer.** Leave it off.
7. **A damaged scan read as sense.** Say the scan is damaged; do not repair it silently.

## The check

`python Sandbox/library-context/sheets.py check <record.json>` must pass. Then an Opus reader who did not write the record opens every anchor and passage, corrects or deletes what fails, and runs the check again. An independent auditor samples finished records and changes nothing.

**Serious error:** a wrong or invented fact, speaker, date or link; a reversed meaning; a false absence; an old or disputed view given as settled; a question link that would mislead. **Minor:** loose wording, a better anchor, a missed nuance.

**To scale:** in an audit no more than 1 item in 100 (claims and passages together) carries a serious error. A method that misses this stops until it is mended and audited again.
