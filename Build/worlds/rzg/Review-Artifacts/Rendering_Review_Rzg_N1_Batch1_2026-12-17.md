# Rendering Review: rzg quote records, N1 batch 1 (5 records)

- **Reviewer:** Opus 5.5 (independent; did not draft or render any of these records)
- **Date:** 2026-12-17
- **Subject:** the `text` and `modern_rendering` of 5 `rzg.quote` records added in commit f229ad127e: `rzg.quote.marriage-a-good-and-holy-ordinance`, `rzg.quote.marriage-permitted-to-all`, `rzg.quote.the-wifes-equal-right-in-divorce`, `rzg.quote.patient-in-want-moderate-in-plenty`, `rzg.quote.rather-die-a-hundred-times`.

## Method

Each record's `text` is compared against the vendored file in `cic/texts/` named by its source record's `edition` field, at the locus lines. Line-end hyphens are rejoined, whitespace folded and Unicode normalised (NFC); all five match. Each `modern_rendering` is checked clause by clause against the edition text, then against `use_note.not_for` and any `divergence_note`. The bar: every clause rendered, nothing added, one thought per sentence, no sentence past about 25 words, no word whose modern sense misleads, the source's own hedges kept. Sentence length is counted in words, splitting at full stops. For the French clause, each French clause is set against its English rendering below.

Files read: `calvin_institutes-christian-religion-vol3_beveridge1845.txt`, `zwingli_selected-works_jackson1901.txt`, `calvin_opera-omnia-vol10-pars-prior-fra-lat_baum-cunitz-reuss1871.txt`, `calvin_institutes-christian-religion-vol2_beveridge1845.txt`, `calvin_letters-vol2_bonnet1858.txt`.

## Results
**5 records: 5 PASS, 0 FAIL.**

| Record id | Edition text at (file, lines) | Text check | Rendering check | Verdict |
|---|---|---|---|---|
| rzg.quote.marriage-a-good-and-holy-ordinance | cic/texts/calvin_institutes-christian-religion-vol3_beveridge1845.txt, lines 23127-23130 | pass ("ordi-nance" rejoined) | "ordinance of God" as "order that God has set up" keeps the sense of divine institution, and "that God has set up" blocks the command or monastic senses of "order"; "architecture" as "building" is the craft Calvin means; "And ... are lawful ordinances" as "are also lawful orders" keeps the comparison; "but they are not sacraments" kept; nothing added; sentences 11, 14, 5; longest 14 | PASS |
| rzg.quote.marriage-permitted-to-all | cic/texts/zwingli_selected-works_jackson1901.txt, lines 4631-4632 (heading at 4629) | pass | "allowed or not forbidden" kept as "allowed, or has not forbidden"; "righteous" as "right" is the article's sense (permitted, not morally holy) and avoids a modern moral-character reading; "hence" as "So"; "all human beings" kept; the article's leading "That" is the list formula, rightly dropped; sentences 11, 8; longest 11 | PASS |
| rzg.quote.the-wifes-equal-right-in-divorce | cic/texts/calvin_opera-omnia-vol10-pars-prior-fra-lat_baum-cunitz-reuss1871.txt, lines 3421-3432 | pass (French, original spelling and accents kept) | clause by clause below; all six clauses rendered, connectives "Combien que", "toutesfois", "puis que" carried by the sentence order, "But" and "So"; nothing added; sentences 14, 15, 18, 26, 8; longest 26 (at the limit, one conditional thought) | PASS |
| rzg.quote.patient-in-want-moderate-in-plenty | cic/texts/calvin_institutes-christian-religion-vol2_beveridge1845.txt, lines 13761-13763 | pass | "placid and patient" as "calm and patient"; "enduring penury" as "bearing poverty"; "no less ... than moderate in enjoying abundance" kept in its comparative form; the introductory "Secondly," lies outside the quoted words; one sentence of 20 | PASS |
| rzg.quote.rather-die-a-hundred-times | cic/texts/calvin_letters-vol2_bonnet1858.txt, lines 19784-19785 | pass | "In truth" as "Truly"; "should rather die a hundred times" as "would rather die a hundred times"; "subject Christ to such foul mockery" kept whole; one sentence of 15; the letter is one party's account, carried by `divergence_note` and `use_note.not_for` | PASS |

## The French clause, set out

`rzg.quote.the-wifes-equal-right-in-divorce`, Opera X.1 lines 3421-3432, against its `modern_rendering`:

| French | Rendering | Check |
|---|---|---|
| Combien que anciennement le droict de la femme n'ayt point esté esgal a celuy du mary en cas de divorce, | In the past, a wife's right in divorce was not equal to her husband's. | "anciennement" (formerly, under the old law) as "In the past"; concessive "Combien que" carried by the following "But"; complete |
| toutesfois puis que selon le tesmoignage de l'apostre l'obligation est mutuelle et réciproque quant a la cohabitation du lict, | But the apostle testifies that the duty of the marriage bed is mutual and reciprocal. | "toutesfois" as "But"; "selon le tesmoignage de l'apostre" as "the apostle testifies"; "obligation ... quant a la cohabitation du lict" as "the duty of the marriage bed"; both "mutuelle et réciproque" kept; complete |
| et qu'en cela la femme n'est point plus subiecte au mary que le mary a la femme, | In this the wife is no more subject to the husband than the husband is to the wife. | "en cela" (in this matter) kept, so the equality is not widened beyond the marriage bed; complete |
| si ung homme est convaincu d'adultère et que la femme demande a estre séparée de luy, | So if a man is convicted of adultery, and his wife asks to be separated from him, | "puis que" (since) carried by "So"; "convaincu" (proved guilty) as "convicted"; complete |
| qu'il luy soit aussi bien octroyé, | let it be granted to her just the same. | "aussi bien" (likewise, equally) as "just the same"; the jussive "qu'il ... soit" as "let it be"; complete |
| synon que par bonnes admonitions on les peult reconcilier ensemble. | This holds unless good admonitions can reconcile them. | the proviso kept as a proviso; "peult" (can) kept; "ensemble" folded into "reconcile them" with no loss |

Note, not a failure: "admonitions" is the source's own word. In modern English it leans toward "warnings" or "reproof", where the French means earnest counsel and exhortation. It does not mislead on the rule. If the clause is re-rendered for another reason, "unless good counsel can reconcile them" is closer. The 26-word fourth sentence is one conditional thought and sits at the bar; it may stay.

## Failed renderings: corrected text

None. All five renderings meet the bar.
