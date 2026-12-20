# witt.term.patience

Sentences read: 15 | supported+fair: 12 | stretch: 1 | unsupported: 0 | contradicted: 0 | false limit: 0 | rests on unvendored/editor: 2 | changed: 3 | held: 0

## Changes
1. senses.informational. OLD: "our own founder's household confession names it the whole of a life:". NEW: "At table our founder was said to name it the whole of a life:". Class: who is speaking (a Table Talk saying, gathered by later tellers and marked Contested as verbatim, voiced as the founder's own confession). Passage: cic/texts/luther_table-talk_bell1886.txt, lines 3008-3015, "That Patience is necessary in every Particular": "I, said Luther, must have patience with the Pope ... with Kate my wife; to conclude, the patiences are so many, that my whole life is nothing but patience." This now matches plain_meaning and use_note, which already said "was said".
2. senses.evidential. OLD: "and the founder's own household saying." NEW: "and the household saying that later tellers give the founder at table." Class: same, who is speaking. Same passage.
3. senses.personal. OLD: "and marriage endured together." NEW: "and patience at home, even with one's own wife." Class: stretch (the saying is Luther's own patience with Kate; "endured together" adds a joint endurance the passage does not give). Same passage.
4. sources[table-talk].locus: lines added. use_note.status: reviewed to provisional.

## Checked and left as it is
- "Patience works and produces hope", "have patience with him for a time, suffer his weakness and help him bear it", and world_word "the fourth of the 1522 sermon's 'chief things'": cic/texts/luther_works-v2-selected_jacobs-spaeth1916.txt, lines 14639-14647 (sidenote "The Chief Things"), 14694-14699 ("Fourthly, We likewise need patience ... must needs suffer persecution ... patience works and produces hope"), 14716-14720. Supported.
- "Our confession lists it among the fruits of the Spirit": cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt, lines 2544-2546 ("fruits of the Spirit: obedience, patience, chastity, love", a bracketed German insertion in the Triglotta) and 4505-4506 ("effects of the Holy Ghost, as are chastity, patience"). Supported.
- false_friend and translational ("persecution, pace, and marriage"): fair synthesis of the sermon and the Table Talk saying (patience "with Kate my wife").

## Held claims
None.

## Confidence
None.

## Removed body (verbatim)
```
Built from Doc_06 §5 entry 9.7 (patience, Tier 3, confirmed at Doc_03's own estimate). Register emic. Doc_06 tags: [SC][RT]. Author Gravity: none for the word; the household sentence is the founder's own. Quotations carried from Doc_06's own script-verified base (§10), not independently re-opened against the vendored files by this authoring pass.

Relations above are this batch's own reading of Doc_06's own Related Terms line for this entry, closed for structural reciprocity by this script's close_reciprocity() (see module docstring, disclosed-scope item 1) -- not Doc_06's own §7 candidate-return-link reconciliation pass, which was not separately re-run here.
```

## Not settled
- Dates: world_word "the 1522 sermon" and senses.evidential "the 1522 sermons" rest on the editor's dating; left as they are.


## Round 1 review fixes

Review: Build/Ministry/Operations/Audits/witt_full_read_review_round1_part8_2026-12-20.md. Base 538bd05a, reviewed 7cca0c00.

- Finding 1 (evidential). The brief for this round treats `senses.evidential` as read by the answering model (engine/m3/v7_read.py), so build talk there is fixed. Old: "Attested at the 1522 sermons, the Apology's own list of the Spirit's fruits, and the household saying that later tellers give the founder at table." New: "We say it in the 1522 sermons and in the Apology's list of the Spirit's fruits. Later tellers also give the founder a saying on it at table." Applied as worded. Passage: cic/texts/melanchthon_apology-augsburg-confession_bente-dau1921.txt, lines 2545-2546: "[and fruits of the Spirit: obedience, patience, chastity, love]".
- Finding 9 (personal "even with one's own wife"). Confirmed: cic/texts/luther_table-talk_bell1886.txt, line 3012: "I must have patience with Kate my wife". Old: "This word carries the whole of a formed life for us -- persecution borne, pace kept with the weak, and patience at home, even with one's own wife." New: "This word carries the whole of a formed life for us. It means persecution borne, pace kept with the weak, and patience at home, as our founder had with his own wife." Reviewer's words; split into two sentences for readability (old FK 11.1; new FK 5.4).
- Finding 4 (consistency): patience already hedges ("was said to"); prayer brought in line (see that record).
- Finding 7 (divergence_note): left for the lead by rule.
