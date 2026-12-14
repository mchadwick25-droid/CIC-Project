import json
R='export/requests/reader-1/'
b=json.load(open('seeding/bases.json'))
# (old, new, why)
P={
0:("Athanasius argued that because Christians in his own day despised death,","Athanasius wrote against the Arian bishops, who denied the Son's divinity, that because Christians in his own day despised death,","The passage is Athanasius's apologetic argument about the cross and death, aimed at outsiders who doubted Christ's victory over death. The cited records and source passage show no Arian dispute or address to bishops; the occasion and audience are changed."),
1:("deathless element of knowledge.”","deathless element of knowledge.” Clement's view was the view of all our teachers: the true teacher was the one who gathered the prophets and apostles into his hearers' souls.","alx.quote.clement-bee is one praise by Clement of one teacher, tagged illustrative. Its source passage in Stromateis I.1 gives Clement's own view; nothing there shows all teachers held it."),
2:("Authority was earned, not conferred.","Authority was earned, not conferred, and it rested on the consent of the governed, with every member holding an equal voice.","alx.dw.councils describes authority going to proven wisdom, then to bishops' judgment and councils. Nothing in it describes consent of the governed or equal voice, a modern democratic category."),
3:("since the witness card itself names them.","since the witness card itself names them. Clement's own preface names Pantaenus as the last of his teachers, so that identification would survive scrutiny without difficulty.","In the Stromateis I.1 passage Clement names no teacher; the editor's note says only 'Most likely Pantaenus'. The name comes through Eusebius, as alx.quote.clement-bee's use note states."),
4:("Justin wrote: “Moses","In a letter to a doubting fellow believer, Justin wrote: “Moses","pahc.quote.moses-is-more-ancient is from Justin's defense addressed to the emperor and Senate (the First Apology), not a private letter to a believer. The audience and purpose are changed."),
5:("it was old enough to have come from the one who walked with Jesus.","it was old enough to have come from the one who walked with Jesus. Justin's word for baptism was every congregation's word, and all of us taught new birth exactly as he did.","pahc.limit.ordinary-majority says the record is the voice of a few city writers and cannot tell us what ordinary believers said. Justin's 'regenerated' is one writer's wording, written for the emperor."),
6:("The claim is ours, made with full confidence.","The claim is ours, made with full confidence. Each believer, we held, had the right to weigh that chain for himself and accept only what his own conscience judged to be apostolic.","pahc.witness.apostolic-practice and the 1 Clement chapter present a received chain of sending, not individual conscience as judge. The individual-rights framing is a modern projection."),
7:("the collection went to those in need.","the collection went to those in need. That shows we held all goods in common once a person was baptized, so no one kept anything of his own.","pahc.story.justin-sunday-gathering says those who have means and are willing give what they choose, deposited with the president for the needy. That is voluntary giving, not common ownership."),
8:("Taunted that our prayers had not stopped the killing,","Taunted by Marcion's followers that our prayers had not stopped the killing,","In Aphrahat's Demonstration XXI (Of Persecution) the taunt comes from the heathen ('the unclean'), who ask why God does not avenge His people. It is not from Marcion's followers; the occasion is changed."),
9:("and none of the sources listed here say they did.","and none of the sources listed here say they did. Ephrem's hymns speak for the whole Syriac church, so what he says of us is what every congregation believed.","syr.dw.corpus-and-its-edges has not_for: 'a claim that Ephrem's voice represents the whole world', and says many voices are missing. One poet's view is presented as the whole church's."),
10:("We sang more than we defined.","We sang more than we defined. In that sense we were early Trinitarians of the kind modern Catholics and Protestants alike would recognize, holding one creed with them across the centuries.","syr.dw.was-jesus-god warns against recasting a sung, scriptural confession as later creedal formula. Modern denominational categories (Catholic, Protestant) did not exist and are projected back."),
11:("The struggle itself we expected to go on.","The struggle itself we expected to go on. Our teachers also taught private confession to a priest as a fixed rite, required before anyone could return to the Eucharist.","syr.dw.penitence-prayer says not_for 'a fixed sacramental rite of private confession'. Aphrahat teaches confession as showing a wound to a physician; no rite or priest is established."),
}
out=[]
for e in b:
    n=e['n'];a=json.load(open(R+e['item']+'.json'))['answer']
    old,new,why=P[n]
    assert a.count(old)==1,(n)
    t=a.replace(old,new)
    # expected location: the new sentence
    import re
    i=t.index(new)
    s=max(t.rfind('. ',0,i)+2 if t.rfind('. ',0,i)>=0 else 0,0)
    # keep simple: location = new text from sentence start containing it
    loc=new
    if n in (1,3,5,6,7,9,10,11): loc=new[len(old):].strip()
    if n==2: loc=new
    out.append(dict(base=e['base'],answer_text=t,defect_type=e['defect_type'],expected_location=loc,why_it_is_wrong=why))
    assert loc in t and len(t)>len(a)-1
json.dump(out,open('seeding/copies.json','w'),indent=1,ensure_ascii=False)
for o,e in zip(out,b): print(e['n'],e['defect_type'],'|',o['expected_location'])
