# Witt full-read fix pass: round 2 recheck, part 9 (terms: sacrament of the altar to the devil)

Reviewer: independent Opus review, round 2 (targeted recheck)

Repo `/home/claude/cic-project`, branch `claude/records-full-read-witt`, HEAD `c577aba2`. Round 1 state `7cca0c00`; base `538bd05a`. Read-only; this file is the only write.

VERDICT: PASS (0 blocking, 0 non-blocking)

## Round 1 items checked

| # | Item | Record | Fixed? | Checked against |
|---|---|---|---|---|
| 1 | "never invoked" false limit (blocking) | witt.term.saints | yes | Magnificat, `luther_works-v3-selected_various1930.txt` 8628-8633; AC XXI, `melanchthon_augsburg-confession_anon-pg275.txt` 618-624 |
| 2 | "our library does not carry it" in prefer_instead (blocking) | witt.term.sects-and-new-spirits | yes | record line 45; Kidd 24433, 25212-25214 (per round 1) |
| 3 | "in scare-quotes" (blocking) | witt.term.spiritual-geysterey | yes | works v3 20993-20995, 21027 |
| 4 | evidential record-talk (gate), 11 lines | sacrament-of-the-altar, satisfaction, sects-and-new-spirits, spiritual-and-temporal-estate, spiritual-geysterey, temptation, the-ban, the-cross, the-devil (and its translational), saints, scripture-against-tradition | yes | see "Reworded lines" below |
| 5 | Apology "such as marriage and rulership" reads two ways | witt.term.spiritual-and-temporal-estate | yes | Apology `melanchthon_apology-augsburg-confession_bente-dau1921.txt` 9762-9767 |
| 6 | table vs visible fellowship | witt.term.the-ban | yes | works v2 `luther_works-v2-selected_jacobs-spaeth1916.txt` 1185-1190 |
| 7 | divergence_note contradicts record | witt.term.sin | not a finding (divergence_note left for the lead by rule) | notes file |
| 8 | divergence_note contradicted | witt.term.the-devil | not a finding (divergence_note left for the lead by rule) | notes file |
| Ruling | the-devil divergence_note contradicted | witt.term.the-devil | same as 8 | |
| Ruling | evidential naming the translator | witt.term.spiritual-geysterey | yes | new line names no translator |
| Dates | none listed for this set | all twelve | n/a | `git diff 538bd05a c577aba2`: no AD year or span removed; "In 1522" (the-ban), "1522" and "Our 1529 hymn" (the-devil) stand |

## Checks of each fix

1. saints. Every field that carried the false limit now gives the refusal to the confession: plain_meaning "Our confession teaches no calling on them for help."; world_word "our confession refuses their invocation"; quick_meaning "Our confession will not pray to them."; means "as our confession says, do not call on"; personal "Our confession asks no help of them"; translational "Our confession refuses to call on them". AC lines 622-623 read "the Scripture teaches not the invocation of saints or to ask help of saints". The new informational sentence "Early on, our founder still taught that we may call on Mary and the other saints, so that the work stays God's alone." is true to Magnificat lines 8629-8633: "We ought to call upon her, that for her sake God may grant and do what we request. Thus also all other saints are to be invoked, so that the work may be every way God's alone." "May" is milder than "ought", not stronger. New `sources` entries: the Magnificat entry (source record exists, quoted span "all other saints are to be invoked" matches across the line break at 8630-8632) and the extended AC locus ("teaches not the invocation of saints", lines 618-624) match. Both entries have exactly `source_id`, `locus`, `license`. Body cut and status to provisional, as on the other records. Record reads whole without contradiction; false_friend "refusing only their invocation" agrees.
2. sects-and-new-spirits. prefer_instead now "this entry gives only our charge". It agrees with personal, translational and not_for. No "library" or "does not carry" left in the record's spoken fields.
3. spiritual-geysterey. "scare-quotes" is gone from personal, means, world_word and translational. `grep` finds it nowhere in the record (divergence_note too). New means "a rank that monks and clergy claimed and we mock" and translational "a status some claimed over other Christians, and we mock it" rest on lines 20993-20995 ("few people will become monks and 'spiritual,' because the Gospel is beginning to shine, and it reveals that 'spirituality'"). "Rank" is fair: the claim is a higher status (AC 974-984, "the exalted title of being the spiritual life and the perfect life"). The Geysterey footnote question stays with the lead.
5. spiritual-and-temporal-estate. Now "The Apology mocks the claim that vows make 'holier and higher states than the rest.' The rest are lives such as marriage and rulership." Apology 9765-9767: "holier and higher states than the rest, such as marriage, rulership". Reads one way.
6. the-ban. quick_meaning "Kept from the table and the visible fellowship, to correct, by the Word alone and never by force." Lines 1185-1190 give both the lesser ban (exclusion from communion) and the greater ("all association and fellowship with men"). Now matches personal and translational.

## Reworded lines (finding 4), each checked for truth

- sacrament-of-the-altar: "Both catechisms, our confession and our founder's own treatises on the sacrament teach it. The Large Catechism gives it a whole part." Record cites Small and Large Catechism, AC, Concerning the Blessed Sacrament and Babylonian Captivity; Large Catechism line 4033 "OF THE SACRAMENT OF THE ALTAR." heads Part Fifth. True.
- satisfaction: "Our confession uses the word both ways. It refuses our own satisfaction and rests on Christ's." AC 238 "who, by His death, has made satisfaction for our sins"; AC 400-404 "to make satisfaction for sins, are opposed to the Gospel". True; the fixer rightly dropped "side by side".
- sects-and-new-spirits: "Our founder names them in general. Our confession names them and condemns them." Large Catechism "Our new spirits"; AC "the Anabaptists and others who think". True.
- spiritual-and-temporal-estate: "Our founder makes this pairing. Our confession speaks instead of 'estates of life,' and its Apology of 'states.'" AC 499 "as to what estates of life"; a grep of the AC finds no "spiritual estate" or "temporal estate" (other "Estates" hits are the Empire's estates, lines 68-152); Apology 9766 "states of perfection, i.e., holier and higher states". True.
- spiritual-geysterey: "Our founder mocks the claim in his own letter, and our confession names it." Lines 20993-20995; AC 974-984. True; no translator named.
- temptation: "Both catechisms teach it. Our founder gives the old Saxon word, and the Apology speaks of it too." Large Catechism 3632-3633 "(as our Saxons in olden times used to call it) Bekoerunge"; Small Catechism cited; Apology "nourished in a manifold way in temptations". True.
- the-ban: "Our founder wrote a treatise on it, and our confession condemns its abuse." works v2 line 1140 "A TREATISE CONCERNING THE BAN"; AC "ruthless excommunications" already cited. True.
- the-cross: "We speak of it from our Ninety-Five Theses through our confession and its Apology." Record cites the Theses' close ("Cross, cross"), AC 1041-1046 and Apology 5303-5305. True.
- the-devil: evidential "We name him in sermon, catechism, hymn, table talk and confession." Sermon (works v2 14697-14698), Large Catechism 129, Hymn XXVI, Table Talk `luther_table-talk_bell1886.txt` 3149 "the devil driveth on his servants continually", AC. True. Translational now "named in sermon, catechism, hymn and confession": a narrower list, no universal. True.
- saints and scripture-against-tradition: checked above and against AC 632-633 ("nothing that varies from the Scriptures, or from the Church Catholic"). True.

A grep of the spoken fields of all twelve records finds no "Attested", "register" (outside the `register: emic` key), "library", "read this pass", "translator", "single-register" or "cross-register". Such words stand only in `divergence_note`, which is left for the lead.

## Findings

None.

## What was searched

- `git diff 7cca0c00 c577aba2` and `git diff 538bd05a c577aba2` for the twelve records in `witt_W9.txt`; `witt.term.sin` was not touched this round.
- Each changed record read whole; each notes file's "Round 1 review fixes" section read.
- Passages opened: works v3 8622-8635, 20993-20995 (per round 1 and the notes), 21027; AC 236-239, 399-405, 494-501, 616-626; Apology 9760-9768; Large Catechism 3628-3636, 4030-4036; works v2 1138-1141, 1185-1192; Table Talk 3149.
- Greps: AC for "estate", "spiritual estate", "temporal estate"; Apology for "spiritual estate"; the twelve records for "Attested", "register", "library", "translator", "read this pass", "scare-quote", "modern", "only", "never"; date diffs for AD years.
- Cross-set matters (Marburg, martyrs, women's words, visitation, Augsburg Confession, Brussels): none is voiced in a spoken field of this set. The sacrament-of-the-altar divergence_note names the Weimar 30/3 Marburg file as present, which agrees with the fixed shape.

## Disposition

Written by the build thread after the recheck, 2026-12-20. Round 2 was a targeted recheck of the round 1 findings and the fix diff. Across the 18 files it returned 15 pass (9 with non-blocking findings) and 3 revise, with 3 blocking findings: `witt.force.internal-radical-force` (part 3), `witt.term.indulgence` (part 7) and `witt.term.pope-and-antichrist` (part 8). The build thread applied the three blocking corrections and every non-blocking finding that gave a concrete fix (commit 89eb0796). One was declined: part 13 F1, long quoted spans inside `sources` loci, which are never spoken and which the long-quotation test does not scan. Notes that were not findings and touch dates or `divergence_note` fields are carried in OG-113 for the project lead. The round 2 corrections went to round 3, the last round, as one recheck of that diff.


Simulated review — informational only, not an Article 31 substitute (Constitution Article 31).
