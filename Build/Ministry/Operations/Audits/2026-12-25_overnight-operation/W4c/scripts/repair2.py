"""Changes after the independent review of the era 7 batch (claude/overnight-review2, af176878), plus whole-work searches for words reported as missing."""
import json,sys
from pathlib import Path
from add import S,O,rows,save,F
U={
1:dict(proposed_wording='The judge had heard that she was with child. He had four women examine her, and they thought she was. He said he would not agree to her death if so. But members of the Council pressed him, and in the end he left the decision to them.'),
16:dict(proposed_wording='he and the provosts were handed over for judgement in July 1570. Giussano says that two provosts, being nobles, were beheaded, and that Farina went to the gallows. The last prisoner was sent to the galleys; Borromeo pleaded for him, and he was moved to a monastery instead.'),
20:dict(status='unresolved',remaining_uncertainty='Not judged. Neither book is in the Library and no source was opened, so this wording must not be used until both texts are read. The point rests on general knowledge.'),
21:dict(remaining_uncertainty='The story as a whole is not judged, because the texts it depends on are not held. Farel’s own letter, the source for the last words, was not found.'),
22:dict(proposed_wording='the pastor Jean Léger, who lost everything he owned and for two or three days could not learn whether his wife and children were alive,',problem='False. Léger says that for two or three days he could not find out what had become of his family, and then found them all. His wife and seven children were in the Perosa valley, stripped of everything. His wife died years later, in 1661.'),
23:dict(proposed_wording='In July he asked for the trade itself to end: ‘it is our will that in these kingdoms there should be no trade in slaves, nor any outlet for them.’ By October he had stepped back, and set up inspections instead: captives who passed them could be shipped.',supporting_evidence='The October letter itself sets out the inspection. An earlier version of this entry cited a letter of 1536 as Afonso’s; it is by a Portuguese official, Manuel Pacheco, and has been dropped.'),
33:dict(severity='minor'),43:dict(severity='minor'),34:dict(severity='major'),
39:dict(status='withdrawn',remaining_uncertainty='Withdrawn. The live words are in chapter 262 of the chronicle the story names (lines 7153-7161). This entry had read chapter 286 only. Do not use the replacement.'),
118:dict(remaining_uncertainty='The whole Examination (lines 6572 to 9620) was searched for such words in several forms.'),
123:dict(remaining_uncertainty='The whole of the held book was searched for blindness and none was found of her. Another manuscript, printed in 1904, is the edition the story names. It may differ.'),
124:dict(remaining_uncertainty='The whole of the held book was searched for a washerwoman. Middle Dutch in an uneven scan; the other edition was not seen.'),
125:dict(remaining_uncertainty='The scan of part 1 prints the number as “722”. The editor’s introduction to part 3 (line 710) confirms “22 images”.'),
127:dict(remaining_uncertainty='All three volumes were searched. The second, shorter list of her gifts (part 1, lines 4228 to 4256) does not have the words either.'),
135:dict(remaining_uncertainty='The whole chronicle was searched for a date in February or at Shrovetide 1420; the scan is uneven. The caveat (“quotes the priests’ letter”) and the teaser’s dates need a source.'),
}
F('ethiopian-christianity-gragn-to-fasilides#0','On 24 June 1632 Susenyos had a proclamation read','Telles, the held Jesuit history, has the scouts’ report on 27 June and the battle after it. So the proclamation cannot have been read on 24 June, after the battle, by that account.','date conflict','minor','cic/texts/telles_travels-of-the-jesuits-in-ethiopia_1710.txt','18900-18975','The scouts’ report is dated 27 June, before the battle','Soon after the battle Susenyos had a proclamation read',conf='Contested',unc='The royal chronicle, which might settle the date, is not held. The day may differ between calendars.')
r=rows('findings.jsonl')
V={x['finding_id']:x['verdict'] for x in map(json.loads,open(sys.argv[1])) if x['finding_id'].startswith('W4c')}
for f in r:
    n=int(f['id'][4:])
    if n in U: f.update(U[n])
    if f['id'] in V: f['independent_review']=V[f['id']]
    assert f['original_claim'] in S[f['item']][1][f['field']]
save('findings.jsonl',r)
