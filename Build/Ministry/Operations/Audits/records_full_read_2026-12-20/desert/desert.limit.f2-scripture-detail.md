# desert.limit.f2-scripture-detail

Sentences read: 10 | supported+fair: 4 | stretch: 0 | unsupported: 0 | contradicted: 2 | false limit: 4 | rests on unvendored/editor: 0 | changed: 6 | held: 0

## Changes
1. `statement`. OLD: "Do parts of the Bible confuse you, or bore you, or frighten you with their violence? Do you want to know if we thought it was the only authority? Or how we read Genesis? We did not write about scripture's own hard parts. We used the parts that spoke to one struggle at a time. Nothing we kept says what we made of the rest." NEW: the three opening questions kept; then "We used the parts that spoke to one struggle at a time. But we also took up hard passages. Abbot Serenus was asked about the sons of God who went in to the daughters of men in Genesis. He said that spirits cannot lie with women, and he read the sons of God as the line of Seth. Abbot Serapion read the command to destroy the seven nations of Canaan as a figure of the faults we must root out. Abbot Nesteros taught that one text can be read in four ways. Jerusalem can be the city of the Jews, the Church, the heavenly city, and the soul. Once some brethren asked Antony about a verse in the book of the Levites. He went out into the desert and cried to God to send Moses to teach him. Antony also told the monks that the Scriptures are enough for instruction, but that it is good to encourage one another in the faith with words." Class: FALSE LIMIT ("We did not write about scripture's own hard parts"; "Nothing we kept says what we made of the rest", which is also archivist wording). Passages:
   - cic/texts/npnf211_sulpitius-severus-vincent-lerins-cassian.xml, Conference VIII (Serenus), chs. XX-XXI, lines 34153-34250: Germanus asks about "those fallen angels who are said to have had intercourse with the daughters of men"; Serenus: "We cannot possibly believe that spiritual existences can have carnal intercourse with women"; "the seed of Seth ... was by reason of its sanctity termed 'angels of God,' or as some copies have it 'sons of God'".
   - same file, Conference V (Serapion), ch. XVI, lines 30815-30860: the seven nations Israel was to "utterly destroy" are read as the faults ("everything which ... happened to them 'in a figure' we ought to take as written for our correction").
   - same file, Conference XIV (Nesteros), ch. VIII, lines 38874-38950: "historical interpretation and the spiritual sense ... tropological, allegorical, anagogical"; "one and the same Jerusalem can be taken in four senses: historically as the city of the Jews; allegorically as Church of Christ, anagogically as the heavenly city of God ... tropologically, as the soul of man".
   - cic/texts/anan-isho_paradise-v2-sayings_budge1907.txt, ch. XIV, saying 39, line 1452: brethren "asked Abba Anthony a question about the Book of the Levites"; "O God, send Moses unto me, and let him teach me [the meaning of] this verse".
   - cic/texts/npnf204_athanasius-select-works-letters.xml, Vita SS16, lines 31642-31648: "The Scriptures are enough for instruction, but it is a good thing to encourage one another in the faith".
2. `use_note.means`. OLD: "Scripture was used as counsel for one struggle at a time, and we do not say how participants read hard passages, Genesis, or scripture's authority." NEW: "We used a verse for one struggle at a time, but our abbots also took on hard passages and a riddle in Genesis." Class: FALSE LIMIT.
3. `use_note.not_for`. OLD "Narrating how desert monks read violent or difficult passages or Genesis" and "Presenting the silence as proof the questions never occurred to anyone"; NEW "Readings of hard passages that go past the ones our abbots give" and "Presenting these few readings as the habit of every monk". OLD "Claiming whether they held scripture to be their only authority" NEW "A claim that scripture was our only authority" (Antony's "enough for instruction" is not "only authority"). Class: FALSE LIMIT (guards).
4. `why_sources_cannot_answer`. OLD: "desert.gravity.scriptural-engagement's own registered evidence is entirely occasion-bound application (a verse given as counsel for one person's one situation); no source in this corpus records a desert participant discussing scriptural difficulty, textual violence, the relationship between scripture and other authority, or a reading of Genesis as such. This is a genuine content gap in what survives, not evidence that these questions did not occur to anyone." NEW: names the passages above. Class: CONTRADICTED ("no source in this corpus records a desert participant discussing scriptural difficulty ... or a reading of Genesis").
5. `confidence.divergence_note` (not spoken). OLD: "Documented that this content gap exists, matching desert.gravity.scriptural-engagement's own account of this world's practical, non-systematized reading mode - the gap itself, not a claim about what this world believed, is what this record documents. Inferential/Thin for the Apophthegmata half of this claim specifically: no vendored edition of that collection exists, so this record cannot itself verify a passage's absence there, per desert.source.apophthegmata-patrum's own unconditional Inferential/Thin bound for any claim beyond what the surviving sayings themselves state." NEW: practical mode plus the passages above; Antony's SS16 word on authority. Class: CONTRADICTED ("no vendored edition of that collection exists" is false: Budge vol. II is vendored).
6. `sources`: apophthegmata locus extended with saying 39 (line 1452); added desert.source.athanasius-vita-antonii (SS16) and desert.source.cassian-conferences (V.16, VIII.20-21, XIV.8), both kind vendored. `use_note.status` reviewed -> provisional.

## Checked and left as it is
- The three opening questions.
- "We used the parts that spoke to one struggle at a time." Supported by the record's own pointer (desert.quote.whence-canst-thou-prove-to-us, Budge vol. II saying 610, line 2750) and the occasion-bound sayings generally.
Searched: Cassian (Institutes and Conferences), the Syriac sayings, Palladius, the Vita and the Macarian homilies for Genesis passages ("daughters of men", "sons of God"), "seven nations", "Canaan", "tropological", "anagog", "Book of the Levites", "Rahab", "Scriptures are enough". Conference XVII (Joseph, lines 40993ff.) also treats Rahab and Jacob (lines 41457, 41481); not added.

## Held claims
None.

## Confidence
None changed.

## Removed body (verbatim)
```
Named directly rather than filled: desert.gravity.scriptural-engagement's
own description already states this world's reading mode was practical
and applied rather than systematic or exegetical, which is exactly why
no material exists addressing scriptural difficulty as its own topic.

The compiled statement makes no exhaustiveness claim about the
collection; the locus states plainly what can be checked, bounded by
the Inferential-Thin caveat in divergence_note. The compiled statement
opens "We do not have a good answer," matching the fleet's own we-voice
for the tradition's perspective (fleet-voice/EXEMPLAR-TRANSCRIPT.md v4, restated in
desert.voice.craft's own flavor_notes), which reserves "I" for a named,
attributed figure's own quoted words or the one sanctioned self-naming
exception.
```

## Not settled
- desert.demo.honest-limit-scripture-difficulty, desert.dw.writings and desert.gravity.scriptural-engagement (not assigned to me) may repeat the old limit that no desert text treats hard passages; they should be checked against Conference V.16, VIII.20-21 and XIV.8.

## Round 1 review fixes

Review: desert_full_read_review_round1_part12_2026-12-20.md. No finding against this record ("Passes").

- Sources slip only: the apophthegmata entry had no `license` line; added "license: public-domain". No spoken field changed.
