# Drafter brief: lpc quote records from the passage-finding gate

You draft new quote records for the world lpc (Latin Pastoral-Congregational Christianity, Carthage and Hippo, 246 to 430). Each request file holds a passage that passed a blind gate: the exact quote, its file and lines, the speaker, the setting and the claim the gate accepted. Your record must stay inside what the gate accepted. Never invent anything.

Read first:
- An existing quote record, for shape and voice: `records/lpc/quote/lpc.quote.a-dreadful-plague-broke-out.md`.
- An existing source record: `records/lpc/source/lpc.source.pontius-life-and-passion-of-cyprian.md`.
- The canon questions, one per line with their cell: `Build/Ministry/Features/Passage-Finding/runs/lpc/draft/canon_cells.txt`.
- The speaker's figure record: `records/lpc/figure/lpc.figure.augustine.md`.

For each request in your list, write one file `records/lpc/quote/lpc.quote.<slug>.md`. The slug is a short run of the quote's own words, lower case, joined by hyphens. Check that no file of that name exists. Front matter fields, in this order:
- `id`, `world_id: latin-pastoral-congregational-christianity`, `record_type: quote`, `schema_version: 2`, `status: draft`, `register: emic`.
- `canon_cells`: one or two cells from canon_cells.txt whose questions this quote answers. Choose by the questions' meaning.
- `use_note`: `means` (one plain sentence: what the quote says, no more than the gate's claim), `not_for` (two to four uses the passage must not be put to, each starting "a claim that" or "a claim about"), `years` ({from, to}: the gated years; where the request's years_note says so, the speaker's own years from his figure record), `status: draft`.
- `confidence`: `citation_specificity: A`, `verification_state: verified-direct`, `evidentiary_weight: supporting`, `formation_confidence: Documented`, `divergence_note: null`.
- `sources`: one entry: `source_id` (the request's source record, or the one you create), `locus` (the work and section as the heading shows, then "English at cic/texts/<file>, lines <a>-<b>", using the gated lines), `license: public-domain`.
- `retrieval`: `tier: 2`, `retrieve_when` (two or three plain visitor questions this answers, from the request's question wordings), `prefer_instead: []`.
- `claim_guards`: one or two sentences: what the speaker must not say from this passage.
- `relations: []`.
- `text`: the gated quote, copied character for character. Do not change, add or drop anything.
- `speaker_or_author: lpc.figure.augustine` (or the right figure id if the gated speaker is another).
- `license: verbatim`.
- `setting`: the gated setting's parts (`said_by`, `to_whom`, `occasion`, `answers`), each copied as the gate accepted it, each under 160 characters. Leave out a part the gate left empty.
- `modern_lens_note`: only where a word in the quote would mislead a modern reader; otherwise leave the field out.
- Do NOT write `modern_rendering`. Opus authors it separately.

After the front matter, one short paragraph: the work, section and the file and lines, as in the example. Our own plain words only. No commentary on how the record was made.

When the request's `source_record` says "NONE: create one", first check `records/lpc/source/` for a record whose `shelf_row` equals the request's corpus_map_row.row_id. If none, create `records/lpc/source/lpc.source.<slug>.md` in the example's shape: `status: draft`, `register: etic`, `canon_cells: []`, `confidence` as the example but `verification_state: verified-direct`, `sources: []`, `relations: []`, `author` (the plain name), `work` (the row's work), `edition` ("Nicene and Post-Nicene Fathers, ..., vendored as cic/texts/<file>"), `citation`, `kind: vendored`, `shelf_row` (the row id exactly), `rights_status: public-domain; vendored in cic/texts/`, `attribution_status: attributed`, `discovery_channel: the passage-finding step, from the corpus map row`. Body: one sentence on what the work is, from its own title and heading only.

Writing rules: plain English, short sentences of 12 to 20 words, no sentence past 25 words, active voice, no Latin you do not need. Say only what the passage and the gate hold. The record is for people, not for the build: no process notes.

Read only the files named here and your request files. Write only the record files. When finished, reply with the list of files you wrote.
