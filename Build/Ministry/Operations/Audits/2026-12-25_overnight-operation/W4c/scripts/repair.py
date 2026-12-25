"""Second pass on the proposed wording: each replacement was read inside its own sentence and these were adjusted so that they join cleanly."""
from add import S,rows,save
P={ # id: (text to add to the end of the claim, new wording or None, other fields)
2:('.',None,{}),3:('.',None,{}),4:('.',None,{}),16:('.',None,{}),36:('.',None,{}),
14:('; ',"the accounts record money, a sword and a bow for five men going to a camp at St David’s Down, outside Exeter. The entry does not say which side they joined; historians take it to be the rebels’ camp. ",{}),
5:('; he broke through','followed him onto the ice and broke through',{}),
21:(', crying out','burned. Accounts of his last moments differ, and some of the details were added later. He is said to have cried out',{}),
25:(', that they would',"On 3 January 1653 a crowd gathered at the church at Mattancherry and swore an oath. Sebastiani, a Carmelite sent from Rome soon after, says they swore on the Gospels before a crucifix on the altar. The community’s own tradition remembers a stone cross outside, with ropes tied to it so that everyone could hold on. They swore that they would",{}),
38:('','From then on, the chronicle says, he was starved',{}),
63:('','‘as pure as angels and as proud as Lucifer’',{'remaining_uncertainty':'The title needs the same change: ‘Pure as Angels, Proud as Lucifer’. The shorter form with “devils” is common in later histories; the record printed from the community has “Lucifer”.'}),
92:('','Two days after they died the archbishop issued a pastoral letter that condemned native priests as accomplices in the revolt; yet he is said to have refused, before that, to degrade them from the priesthood',{}),
98:('','Yanovsky talked with him through many such evenings',{}),
99:('','the meeting ended with two men, one of them a servant of the British consul, beaten to death before him, and Stern himself beaten almost to death when he put his hand to his mouth, which the emperor took for defiance. Afterwards the passage in Stern’s book about the emperor’s mother was used against him',{}),
100:('','In January 1892 a Catholic whose gun had been stolen, and whose case a Protestant chief had put off, had another gun seized in return; a Protestant who chased the man into a Catholic’s enclosure was shot dead. The king ruled the killing lawful, the Protestants demanded the killer',{}),
104:('','Nurullah Beg, the Kurdish emir of Hakkari, gave Grant leave to build, perhaps hoping to use the house himself. But reports soon described it to the Ottoman governor of Mosul as a huge fortress',{}),
122:('','It records that she had led Master Geert’s House at Deventer for eighteen years, longing to be an ordinary sister; that she got free in 1408 by overstaying a leave until her place was forfeit; that she loved the humblest work',{}),
137:(', and specifies that they are to be ‘of the true apostolic faith, true krstjani and true krstjanice’ — his own church’s baptized men and women — but also ‘poor Christians of any faith’ who keep the feasts','It disposes of 5,640 ducats, most of it to his family, friends and servants. Six hundred are for the good of his soul. Half of this is to be given, on a long list of feast days, to people ‘of the true apostolic faith, true krstjani and true krstjanice’ — his own church’s baptized men and women — and to its ordinary believers, who ate meat; the other half goes to the lame, the orphaned, the widowed and the old of Dubrovnik',{'problem':'The will leaves 5,640 ducats in all, nearly all to his family, friends and servants: 2,000 to one kinswoman, Pava, and her two sons, and 1,000 to a nephew and his. The poor get 600. Half of that goes through a fellow gost to members of his own church and to “meat-eating people”, whom the editor takes to be its lay believers. The other half goes through two Catholic nobles to the sick, lame, orphaned, widowed and old. The words “poor Christians of any faith” are not in the study, and the list of feasts names about thirteen days, not four.'}),
138:('','and since two Catholic nobles were to see to it, the will’s editor took these ‘temples of God’ to be the Catholic churches of Dubrovnik, whose authorities had received him',{}),
139:('',None,{'severity':'major','confidence':'Contested','status':'unresolved','problem':'Nève, who studied Tovma’s book in 1855, says the reverse. Kirakos was abbot of Virap and known for good sense and learning. Tovma gave him his help, and in his book defended him against the bishops who slandered and deposed him in 1443. Tovma also wrote a separate account of the council, which is not held; the story may rest on it.','remaining_uncertainty':'Do not change the text until Tovma’s own account of 1441 has been read. The teaser, the last sentence and the caveat (“his disappointment”) rest on the same claim.'}),
}
E131=('The royal chronicle and the emperor’s own writings record the outcome. ','The emperor’s own writings record the outcome; the royal chronicle reports only that he taught both Sabbaths. The bishops accepted the observance of both days, and the Ewostathians were readmitted and their monks ordained')
r=rows('findings.jsonl')
for f in r:
    n=int(f['id'][4:]); t=S[f['item']][1][f['field']]
    if n in P:
        ext,fix,more=P[n]
        c=f['original_claim']
        if ext and not c.endswith(ext): 
            c+=ext; assert c in t,(n,c); f['original_claim']=c
        if fix: f['proposed_wording']=fix
        f.update(more)
    if n==131 and not f['original_claim'].startswith(E131[0]):
        c=E131[0]+f['original_claim']; assert c in t; f['original_claim']=c; f['proposed_wording']=E131[1]
    assert f['original_claim'] in t
save('findings.jsonl',r)
