import textwrap
def F(s, ind=2):
    return '>-\n' + '\n\n'.join(textwrap.fill(p.strip(), 98, initial_indent=' '*ind, subsequent_indent=' '*ind, break_on_hyphens=False) for p in s.strip().split('\n\n'))
def whole(path, field, nxt):
    """exact current text of a top-level field, up to the next field"""
    t = (ROOT/'records'/path).read_text(encoding='utf-8')
    i = t.index('\n%s:' % field) + 1; j = t.index('\n%s' % nxt, i)
    return t[i:j]
# ---------------------------------------------------------------- lpc
p='lpc/honest_limit/lpc.limit.the-lapsed-own-account.md'
rec(p,
 ('means: "The lapsed left nothing in their own words, so every account of them is a bishop\'s, written to decide what should be done."',
  'means: "We have no page written by a lapsed believer; Cyprian reports the pleas some made and the letters some sent him."'),
 ('- "a claim that we have a first-person text from a lapsed believer"',
  '- "a claim that we have a first-person text from a lapsed believer"\n    - "a claim that nothing is known of what the lapsed said, since Cyprian reports their pleas and their letters"'),
 (whole(p,'statement','why_sources'), 'statement: '+F('''
The lapsed are the one group our whole first crisis was actually about, and we have no page that one of them wrote. What we have is a bishop telling us what they said.

Cyprian gives the plea of people who paid for a certificate. They knew they must not sacrifice. So when the chance came, they paid, so as not to do what was unlawful. He also gives the plea a person broken by torture might make. "Not my mind, but my body, yielded in the suffering." Such a plea, he says, may well move us to pity.

He was harder on others. Many, he wrote, did not wait to be arrested. They "ran to the market-place of their own accord."

Some of the lapsed wrote to him. One letter spoke in the name of the church, and he rebuked it. Others wrote humbly. They owned their sin, and they said they would wait for him to come.

All of this is told in a bishop's words, written to decide what should be done. We cannot tell you what any one of them would have said without him.''')),
 (whole(p,'why_sources_cannot_answer','nearest_material'), 'why_sources_cannot_answer: '+F('''
No text written by a lapsed believer about giving way is in the mapped files. Their pleas and letters are reported by Cyprian. Epistle LI.14 (to Antonianus) gives the plea of those who bought certificates in the first person. De Lapsis 13 gives, in the first person, a plea that one overcome by torture "may ask, and say"; it is Cyprian's composition of a typical plea and not a named person's words. Epistle XXVI answers a letter some of the lapsed wrote in the name of the Church and describes the humble letters of others. De Lapsis 8 describes those who sacrificed before anyone compelled them. The motives in these passages are therefore known only as the bishop who judged them chose to report them.''')),
 ('locus: the whole treatise, describing and judging the lapsed at length, never quoting one in the first person',
  "locus: 'sections 8 and 13: many \"ran to the market-place of their own accord\"; the plea of one overcome by torture, \"not my mind, but my body, yielded in the suffering\" -- %s, lines 43828-43840 and 43963-43981'" % A),
 sources=[('lpc.source.cyprian-epistles', f'Epistle LI (to Antonianus) 14, the plea of those who bought certificates, given in the first person -- {A}, lines 33696-33722'),
          ('lpc.source.cyprian-epistles', f'Epistle XXVI, to the lapsed, answering the letters they had written to him -- {A}, lines 31265-31309')])

rec('lpc/honest_limit/lpc.limit.411-gesta-unread.md',
 ('cannot say how the other bishops argued.', 'cannot say how the other bishops argued there.'),
 ('We have not properly read that transcript. So we cannot tell you how our own bishops, beyond Cyprian and Augustine, argued authority.',
  '''We have not properly read that transcript. So we cannot tell you how each of our bishops argued in that room.


  We can show you others arguing in an earlier one. At Cyprian's council of 256 the bishops gave their
  judgments one by one. Some of them argued about what custom is worth. Libosus of Vaga said that the Lord
  calls himself the truth. "He said not," Libosus went on, "I am the custom." Felix of Bussacene said, "let no one prefer
  custom to reason and truth."'''),
 sources=[('lpc.source.cyprian-seventh-council-of-carthage', f'the 256 council, sentences of Libosus of Vaga and Felix of Bussacene -- {A}, lines 57216-57222 and 57457-57461')])

rec('lpc/honest_limit/lpc.limit.rural-punic-berber-life.md',
 ('What we have comes from two cities and says little of country churches or of Punic and Berber speakers.',
  "What we have comes from two cities; Augustine's letters give only glimpses of country people and of Punic, and nothing from their side."),
 (whole('lpc/honest_limit/lpc.limit.rural-punic-berber-life.md','statement','why_sources'), 'statement: '+F('''
We know our own two cities well. We know far less of what lay beyond them. What we have of the country comes from Augustine's letters, and only in glimpses.

One letter, which some scholars have doubted, tells of Fussala, a small town forty miles from Hippo. In it Augustine wanted it to have its own bishop, and he looked for a man who knew the Punic language.

He wrote too about the Mappalians, country people on an estate that a Donatist bishop had bought. That bishop had them baptized again, and Augustine says it was done through fear. He asked that both sides' words be put into Punic, so that these people could hear them and choose for themselves.

That is what a bishop saw and wanted. No country believer speaks to us directly. We cannot tell you how they prayed, or how far their older ways shaped them, and we will not invent it.''')),
 (whole('lpc/honest_limit/lpc.limit.rural-punic-berber-life.md','why_sources_cannot_answer','nearest_material'), 'why_sources_cannot_answer: '+F('''
Both anchor figures write from two cities, and no text by a rural or a Punic-speaking or Berber-speaking believer is in the mapped files. Rural life appears only as a bishop reports it. Letter CCIX.2-3 describes Fussala and the search for a bishop who knew Punic; the NPNF note says its genuineness has been disputed. Letter LXVI describes the rebaptism of the Mappalians and proposes a Punic translation. Letter LXXXIV says that want of a language hinders the preaching of the gospel near Hippo; its printed Latin reads latina, and the NPNF editor corrects it to punica, so it is not used in the spoken text. None of these describes how a rural congregation worshipped.''')),
 sources=[('lpc.source.augustine-general-correspondence', f'Letter CCIX, sections 2-3, Fussala and the search for a bishop who knew Punic -- {L}, lines 54443-54472'),
          ('lpc.source.augustine-donatist-correspondence', f'Letter LXVI, to Crispinus, the Mappalians and the Punic translation -- {L}, lines 32101-32164')])

rec('lpc/doctrinal_witness/lpc.witness.the-pattern-we-are-modelled-on.md',
 ('"a claim that we kept a developed telling of his life as its own story"', '"a claim that Augustine left nothing on what Jesus taught or on how the Gospels tell his life"'),
 ("We have not preserved a developed account of what he taught in his own lifetime, or a settled telling of the good news as its own story. What we hold, and hold firmly, is this: the shape of his death and rising is the shape our own life is cut to.",
  "Augustine also wrote two books on the Lord''s Sermon on the Mount and four on how the Gospels agree, and he preached through the Gospel of John. The words we give here are about one thing only: the shape of his death and rising is the shape our own life is cut to."),
 sources=[('lpc.source.augustine-general-correspondence', 'PLACEHOLDER')])
C['lpc/doctrinal_witness/lpc.witness.the-pattern-we-are-modelled-on.md'] = (C['lpc/doctrinal_witness/lpc.witness.the-pattern-we-are-modelled-on.md'][0], [
 ('lpc.source.augustine-tractates-on-john-and-related-exegesis', 'Our Lord\'s Sermon on the Mount (2 books) and The Harmony of the Gospels (4 books), cic/texts/npnf106_augustine-sermon-mount-harmony-gospels-homilies.xml, from lines 754 and 3212; Tractates on the Gospel of John, cic/texts/npnf107_augustine-homilies-john-soliloquies.xml; named here for their existence and subject only')], None)

Q=('We baptized infants, and we would not make a newborn wait. Cyprian and his colleagues met in council, sixty-six in number, and wrote to Fidus.',
   'We baptized infants, and Cyprian\'s council would not make a newborn wait. He and his colleagues met, sixty-six in number, and wrote to Fidus.')
delay='Not every family did the same. Augustine\'s mother was a believer, and his own baptism was put off when he was a boy, for fear that sin after the washing would bring a greater guilt. He wrote that people still said, "Let him alone, let him act as he likes, for he is not yet baptized." He judged that it would have been far better for him to be healed at once.'
p='lpc/doctrinal_witness/lpc.witness.infants-and-the-sin-of-another.md'
_t=(ROOT/'records'/p).read_text(encoding='utf-8')
_pos=_t[_t.index('\npositions:'):_t.index('\ntensions:')]; _pos_new=_pos.replace(' '.join([]),'',0)
_ten=_t[_t.index('\ntensions:'):_t.index('\nclaim_guards:')]
_txt=_t[_t.index('\ntext:'):_t.index('\n---\n',10)]
rec(p,
 ('means: "We did not make babies wait to be baptized; Augustine said those who die without it get the mildest of all punishments."',
  'means: "Cyprian\'s council would not make a newborn wait for baptism, though not every family did so; Augustine said infants who die without it get the mildest punishment."'),
 (_pos.strip('\n'), _pos.strip('\n').replace('We baptized infants, and we would not make a newborn wait. Cyprian and his colleagues met in council,\n  sixty-six in number, and wrote to Fidus.', "We baptized infants, and Cyprian's council would not make a newborn wait. He and his colleagues met,\n  sixty-six in number, and wrote to Fidus.")),
 (_ten.strip('\n'), 'tensions:\n- '+F(delay,2)+'\n'+_ten.strip('\n').split('\n',1)[1]),
 (_txt.strip('\n'), 'text: '+F(' '.join(str(yaml.safe_load(_txt)['text']).split()).replace(*Q).replace(' Augustine went on to the hard end of this.', '\n\n'+delay+'\n\nAugustine went on to the hard end of the teaching.'))),
 sources=[('lpc.source.augustine-confessions', f'Book I, chapter XI, sections 17-18, his baptism deferred in boyhood and the common saying about the unbaptized -- {L}, lines 4428-4487')])

rec('lpc/force/lpc.force.plague-of-cyprian.md',
 ('It was a pressure no discipline could sort. Persecution at least asked a question a person could answer rightly or wrongly, but the plague asked nothing -- it took the faithful and the lapsed alike.',
  '''It took believers and unbelievers alike. Cyprian taught that it was a test all the same. The plague, he wrote,
  "searches out the righteousness of each one." It shows whether the healthy tend the sick, whether masters
  pity their servants, and whether the rich give.'''),
 ('This is the clearest case in this world of a pressure that produced teaching rather than structure. It created no lasting concern the world organizes around, and no practice. It produced a treatise. That makes it the sharpest example of how this world typically responded to crisis: by turning it into teaching, through preaching and catechesis.',
  '''It produced teaching, and it produced work. Cyprian wrote a treatise and preached mercy, even toward enemies.
  His deacon Pontius says that the tasks were then shared out to suit each person, and that good was done to
  everyone, not only to believers. Only Pontius tells of this relief, and he writes in praise of his bishop.'''),
 ('It is the clearest case of a pressure that shaped what was taught without shaping how the church was built.',
  'No lasting office or rite came out of it that we can show.'),
 ("- De Mortalitate, Cyprian's own treatise directly addressing the plague of c. 249-262",
  "- De Mortalitate, Cyprian's own treatise directly addressing the plague of c. 249-262\n- the relief of the sick and the poor in Carthage, as Pontius tells it (Life 9-10)"),
 sources=[('lpc.source.pontius-life-and-passion-of-cyprian', f'Life 9-10, the sermon on mercy, the duties shared out, the good done to all -- {A}, lines 27957-27999'),
          ('lpc.source.cyprian-minor-pastoral-treatises', f'On the Mortality 16, the plague "searches out the righteousness of each one" -- {A}, lines 47050-47068')])

rec('lpc/gravity/lpc.gravity.preaching-and-catechesis.md',
 ('The plague is the clearest case. It produced no new concern and no new practice, only a treatise, and that treatise came entirely through preaching and teaching.',
  '''The plague is the clearest case. Cyprian wrote a treatise on it and preached mercy to the gathered church, and
  Pontius says that organized relief followed from that preaching.'''),
 ('a pressure that produced teaching, not new structure', 'a pressure answered by teaching, and by the relief that Pontius says followed it'),
 sources=[('lpc.source.pontius-life-and-passion-of-cyprian', f'Life 9-10, the preaching on mercy and the relief that followed -- {A}, lines 27957-27999')])

rec('lpc/gravity/lpc.gravity.collegial-communion-preserved.md',
 ("Letter 185 takes the same tone with the Donatist split: a pastor's tone, meant to correct.",
  '''Letter 185, on the Donatist split, is a harder case. Augustine writes there of bringing people back, not of
  casting them out. He also defends the emperors' laws that fined Donatists and exiled their clergy to do it.'''),
 ('Our bishops kept it each time.',
  '''Over rebaptism, both bishops kept it. With the Donatists the bond was already broken, and Augustine came to
  defend force as a way to restore it.'''),
 ("- Letter 185's pastoral, corrective tone toward the Donatist schism",
  "- Letter 185, which speaks of recovering the Donatists and defends fines and exile as the means"),
 sources=[('lpc.source.augustine-correction-of-the-donatists', f'Letter 185, sections 21, 24 and 26, compulsion defended; the fine and the sentence of exile -- {D}, lines 19545-19546, 19616-19617 and 19634-19636')])

rec('lpc/doctrinal_witness/lpc.witness.tradition-tested-by-apostolic-warrant.md',
 ("Cyprian held that nothing counts as apostolic unless it is written in the Gospel or in the apostles' own letters. Custom alone, however old, is not enough.",
  "Against Stephen of Rome, Cyprian asked whether a claimed tradition was written in the Gospel or in the apostles' own letters. Custom alone, however old, was not enough."),
 ('Custom without truth, he said, is only the old age of error. Augustine took up a related question',
  'Custom without truth, he said, is only the old age of error. He could also speak more broadly. The way our bishops were chosen, he told the church in Spain, came down "from divine tradition and apostolic observance," and he added that almost all the provinces kept it. Augustine took up a related question'),
 sources=[('lpc.source.cyprian-epistles', f'Epistle LXVII, section 5, the choosing of bishops as "the practice delivered from divine tradition and apostolic observance," kept "almost throughout all the provinces" -- {A}, lines 37556-37566')])

rec('lpc/contested_claim/lpc.contested.compel-coercion-development.md',
 ('Whether Augustine truly changed his mind on force stays open, since we know his earlier view only from his own account.',
  'Augustine wrote against coercion in 392 and 396 and later defended it; how far his own account of the change explains it stays open.'),
 ('- a claim that we have a contemporaneous statement of the earlier view',
  '- a claim that the earlier view is known only from his later account, since Letters XXIII and XXXIV state it at the time'),
 sources=[('lpc.source.augustine-donatist-correspondence', f'Letter XXIII, to Maximin (dated 392 by the editor), section 7: "I do not propose to compel men to embrace the communion of any party" -- {L}, lines 24472-24483'),
          ('lpc.source.augustine-donatist-correspondence', f'Letter XXXIV, to Eusebius (dated 396 by the editor), section 1: his desire is "not that any one should against his will be coerced into the Catholic communion" -- {L}, lines 26179-26188')])
_c=yaml.safe_load((ROOT/'records/lpc/contested_claim/lpc.contested.compel-coercion-development.md').read_text(encoding='utf-8')[4:].split('\n---',1)[0])
C['lpc/contested_claim/lpc.contested.compel-coercion-development.md'][0].__class__
_p='lpc/contested_claim/lpc.contested.compel-coercion-development.md'
_s=C[_p]; C[_p]=(_s[0]+((_c['held_against'][0],
 "The live modern question is whether the three-phase development is a genuine change of mind or a retrospective self-presentation. The earlier view does not rest on the later account alone. Letter XXIII (392) promises no appeal to the civil power, and Letter XXXIV (396) says he wishes no one coerced into the Catholic communion. What rests on Letter XCIII §17, written after the later position was already argued, is Augustine's explanation of why he changed."),), _s[1], None)

rec('lpc/force/lpc.force.donatist-schism.md',
 ('It is also the whole reason Augustine argued about the authority of councils at all.',
  "It is also the main reason Augustine argued at length about the authority of councils. He names it elsewhere, too: a letter to Januarius on church customs speaks of plenary councils."),
 sources=[('lpc.source.augustine-general-correspondence', f'Letter LIV, to Januarius, section 1, customs held on the authority of the apostles or of "plenary Councils" -- {L}, lines 29892-29901')])

# ---------------------------------------------------------------- don
rec('don/doctrinal_witness/don.dw.becoming-one-of-us.md',
 ("are two pieces" if False else "What this record does add directly is two pieces that are not hostile-only report: Augustine's own polemic conceding that almost all our laity found rebaptism distasteful, and a Donatist bishop's own recorded words at the 411 Conference. That transcript is itself extremely poor OCR (this corpus's worst, per `don.core.donatism` caution 2) and the rendering here is this record's own translation, not a certified one; re-read closely, the bishop's own answer reads as a claim to his own standing more than a plea in mitigation, and on either reading it names fear, in his own word, as what secured the ground.",
  "What this record does add directly is Augustine's own polemic conceding that almost all our laity found rebaptism distasteful, and a Donatist bishop's own recorded words at the 411 Conference. The transcript is a very poor scan and the rendering is this record's own, not a certified one. Adeodatus first says that violence had shut out all the clergy and presbyters from the place, and then, `Etiam mei terrore succubuerunt omnes`. `Mei` is read here as `my people`, so that the sentence continues his complaint: his own people too had all given way through terror. The other reading, `through terror of me`, would make it a boast; it fits neither `Etiam` nor the sentence before it. Severianus's reply, that he is lying, fits a complaint."),
 ("first cognitio, act 154 - the Donatist bishop Adeodatus, asked at Carthage in 411 whether his own see still had a bishop in it",
  "first cognitio, act 154 - the Donatist bishop Adeodatus on the congregation of Ceramussa, which he claimed as his, and the denial by the Catholic bishop Severianus; cic/texts/pl11-zeno-optatus-collatio-carthaginiensis_migne.txt, lines 121371-121387"),
 ('''And when one of our own bishops, Adeodatus, was asked at Carthage in 411 whether his own see still had a bishop in it, his answer went on the record: "through terror of me, all who were established in that place gave way." Read plainly, that sounds less like an apology than a claim to his own standing - but either way, fear is the word he himself used for what held the place.''',
  '''


  We spoke of force from the other side as well. At Carthage in 411 our bishop Adeodatus claimed a
  congregation that a Catholic bishop, Severianus, said had always been Catholic. Violence had shut out
  all the clergy there, Adeodatus said, and his own people in the place had all given way through terror.
  Severianus answered that he was lying. We have both men's words, and nothing that settles which of them
  was right.'''),
 ("Nobody condemned, nobody cleared.", "Nobody condemned, nobody cleared. Our bishops at Carthage in 411 said that the acts of that meeting were false, so we give the scene as the other side kept it."),
 ("shipwrecked bodies that cannot find burial - and then took two of the condemned bishops back into office",
  "shipwrecked bodies that cannot find burial - and two or three years later our party took two of the condemned bishops back into office"),
 ("The one reason we know comes from a writer named Cresconius. We have his reason only through Augustine's answer to him.",
  "Some of ours did give reasons. A writer named Cresconius said the council had allowed time to return. Our bishop Clarentius said Felicianus had been condemned while absent and innocent. We have both reasons only through Augustine's answers to them."),
 ("- our laity's dislike of rebaptizing, and one bishop's words naming fear as what held his congregation, are the closest we come to hearing how the choice felt from inside. Both are told through an opponent's argument or a hostile court",
  "- our laity's dislike of rebaptizing is the closest we come to hearing how the choice felt from inside, and it is told through an opponent's argument. At Carthage in 411 one of our bishops said terror had made his own people give way"),
 ("our handling of wrongdoing does not resolve into a rule: one council left an unanswerable charge to God, another condemned a party and then received two of its bishops back with nothing repeated, and a dissenting interpreter was cut off permanently",
  "our handling of wrongdoing does not resolve into a rule. One council left an unanswerable charge to God. Another condemned a party, and two of its bishops were later taken back with nothing repeated. One man who would not stop preaching was cut off for good"),
 sources=[('don.source.augustine-donatist-correspondence', 'Letter LXX, Clarentius on Felicianus of Musti; Latin at cic/texts/augustine_epistulae-1-123-lat_goldbacher-csel34.txt, lines 20184-20203; editor\'s summary at '+D+', lines 10295-10297')])

rec('don/doctrinal_witness/don.dw.the-line-we-actually-drew.md',
 ('''Whether we thought outsiders were going to hell, we will not say; we will not put words in our own mouths. What our bishop actually said is that a man who receives faith from the faithless receives not faith but guilt - which is a claim about what a rite does or fails to do, not a claim about where anyone ends up. All the argument of ours we can show stays on that ground: what the hand can give. No text of ours says what became of anyone baptized by the other party, and it would be easy and dishonest to slide the one into the other.''',
  '''Did we think other people were going to hell? Of the rival
  church, our bishop Petilian did speak, and he spoke hard. He told them they "ought to be burned" with the
  tares "at the last judgment." He added that we do not utter curses, and that the sentence is God's. He
  ended by calling all the people to leave the company of the traditors, "if you would not also perish with
  them."


  Most of our argument is about something narrower. A man who receives faith from the faithless, Petilian
  wrote, receives not faith but guilt. That is about what a rite can give. We have his words only inside
  Augustine's answer to him, and nothing shows us that every one of us would have said the same. He names no
  one person as lost.'''),
 ('''- "the language of ours we can show is about what a rite can and cannot confer. It is never about anyone's fate after death. The two are not treated as the same claim here."''',
  '''- "most of the language of ours we can show is about what a rite can and cannot confer. Petilian also warned that those who stayed with the traditors would perish, and spoke of burning at the last judgment."'''),
 ("- a doctrine of sacramental nullity is easy to hear as a doctrine of damnation, and our own texts never make that step; the distinction is stated here rather than assumed",
  "- the doctrine that a rite gives nothing and the warning that people will perish are two claims, and Petilian makes both; his words come from a quarrel and reach us inside Augustine's answer, and they name no one person as lost"),
 ("not around it at outsiders, and claimed nothing about anyone's fate after death.", "not around it at outsiders; Petilian also warned that those who stayed with the traditors would perish."),
 ('- "a claim that the Donatists taught those baptized by the other party were damned"',
  '- "a claim that any one person is lost, or that every Donatist spoke as Petilian did"'),
 sources=[('don.source.augustine-answer-to-petilian', f'Book II, chapter 91, section 198, burning with the tares "at the last judgment"; chapter 109, section 246, "flee the company of traditors, if you would not also perish with them" -- {D}, lines 17584 and 18159')],
 note="The body note above says the step to eternal destiny is made nowhere in `records/don/`. That is true of the records and not of the source: Answer to Petilian II.91.198 and II.109.246 make it.")

INF='''Whether babies were washed, or only adults choosing for themselves, we cannot tell, and we would rather admit it than round the answer off. What we can hand you is one sentence out of the account we read aloud every year: when the soldiers took the basilica at Carthage, a boy lay dying inside it, a catechumen, not yet baptized, and he begged the people around him - help me, a catechumen. That tells you the young were among us unbaptized and waiting. It does not tell you whether infants were washed. We will not build a practice out of one dying boy.'''
INFN='''Yes, small children were washed among us. We know it from the other side. Their councils ruled more than
  once about people we had baptized as small children who later came over to them. The children had not
  chosen it, those bishops said, so it should not keep them from serving at the altar. No text of ours says
  how common it was, or why we did it.


  Not every child was baptized early. In the account we read aloud every year, the soldiers take the
  basilica at Carthage, and a boy lies dying inside it. He was a catechumen, not yet baptized, and he begged
  the people around him - help me, a catechumen.'''
CAN=('don.source.code-of-canons-african-church-419','Canons XLVII and LVII, on "those infants alone who are baptized by Donatists" and on "those who as children were baptized by the Donatists" -- cic/texts/npnf214_seven-ecumenical-councils.xml, lines 34018-34032 and 34588-34637')
rec('don/doctrinal_witness/don.dw.washed-for-the-first-time.md',
 (INF, INFN),
 ("On infant baptism: the sermon read at our own anniversary mentions a dying catechumen described as a boy, which establishes that unbaptized young people were among us and establishes nothing about whether infants were washed - the record says exactly that much and no more.",
  "On infant baptism: two canons of the African Code, made by the rival communion, treat infants baptized by Donatists as a known class, so the practice is attested from outside. Its frequency and its reasons are not. The sermon read at our own anniversary mentions a dying catechumen described as a boy, so not every child was baptized early."),
 ("the other three are refused at three different strengths", "one is answered from the rival church's canons, and the other two are refused"),
 ("- we cannot say whether infants were baptized among us; what we can show is that unbaptized young catechumens were present in our congregations",
  "- small children were baptized among us, as the rival church's own canons show; unbaptized young catechumens were present in our congregations as well"),
 ("- the dying catechumen establishes that the unbaptized young were present and establishes nothing about infants; the record refuses to extend it",
  "- that we baptized small children is known from the other church's rules and not from any text of ours; no reason of ours for it is known"),
 ('- "a claim that the Donatists baptized infants, or that they did not"', '- "a claim about how many Donatists were baptized as infants, or why"'),
 sources=[CAN])
rec('don/demonstration/don.demo.born-again.md',
 ('''If your next question is whether we washed infants, we cannot tell you, and we would rather admit that than round the answer off. What we can hand you is one sentence out of the account we read aloud every year. When the soldiers took the basilica at Carthage, a boy lay dying inside it, a catechumen, not yet baptized, and he begged the people around him: help me, a catechumen. That tells you the young were among us unbaptized and waiting. It does not tell you whether infants were washed. We will not build a practice out of one dying boy.''',
  '''If your next question is whether we washed infants, yes, small children were washed among us. We know it
    from the other side. Their councils ruled about people we had baptized as small children who later came
    over to them. No text of ours says how common it was, or why we did it. Not every child was baptized
    early. In the account we read aloud every year, a boy lies dying in the basilica the soldiers took. He
    was a catechumen, not yet baptized, and he begged the people around him: help me, a catechumen.'''),
 ('sources:', 'sources:\n  - {source_id: don.source.code-of-canons-african-church-419, locus: "Canons XLVII and LVII, on those baptized as infants or children by the Donatists; cic/texts/npnf214_seven-ecumenical-councils.xml, lines 34018-34032 and 34588-34637", license: public-domain}'))

rec('don/doctrinal_witness/don.dw.who-decides-a-disputed-case.md',
 ('''The great eastern councils of that century are not our fight and never come up in anything of ours; every council of ours that we can see was about one question, which was who the true church is.''',
  '''The great eastern councils of that century were not our fight. One does come up. Our bishop Fortunius showed
  Augustine a book with a letter from a council at Sardica, sent to a bishop named Donatus among others. He
  offered it as proof that churches beyond Africa had written to us. Augustine answered that nothing showed
  it was our Donatus, and that this was a council of Arians. We used the letter to show who had been in
  fellowship with us, not to say who Christ is. Every council of ours that we can see was about one question,
  which was who the true church is.'''),
 ('and the same body later took two of the condemned back into office.', 'and two or three years later our party took two of the condemned back into office.'),
 ('imperial notaries took down every word for three days.', 'imperial notaries took down what was said for three days, though the acts we have break off during the third.'),
 ("and the full 411 conference transcript.", "and the 411 conference transcript, which breaks off on the third day."),
 ("The doctrinal councils of that century do not appear in anything of ours at all.", "The one eastern council that comes up, Sardica, our bishops used as proof of fellowship and not of doctrine."),
 sources=[('don.source.augustine-donatist-correspondence', f'Letter XLIV, section 6, Fortunius and the letter of the council at Sardica -- {L}, lines 28577-28611; the same appeal by Cresconius in the editor\'s summary at {D}, line 10354')],
 note="The body note above says nothing documents this communion's view of an eastern council. Letter XLIV.6 does, for Sardica.")

rec('don/doctrinal_witness/don.dw.what-we-argued-among-ourselves.md',
 ('Then it took two of the condemned bishops back into office', 'Two or three years later our party took two of the condemned bishops back into office'),
 ('and suspended it once inward, and nobody who was in that room left an explanation.', "and suspended it once inward. Some of ours gave reasons. We have them only in Augustine's answers."),
 ('We can show you no school, no system, no line of doctors - only one book of interpretation, by that same man.',
  '''We can show you no school, no system, no line of doctors. The one book of ours on Scripture that we can show
  is by that same man.


  There were others we cannot show you. Jerome, no friend of ours, says that our Donatus wrote a book on the
  Holy Spirit, and he calls its teaching Arian. We cannot put that book in your hands, so we cannot tell you
  whether he was fair.'''),
 ("at Bagai we condemned a breakaway party in the harshest terms we owned and then received two of its bishops back without repeating baptism or ordination, and left no explanation of the difference",
  "at Bagai we condemned a breakaway party in the harshest terms we owned. Two or three years later we took two of its bishops back, and we repeated neither baptism nor ordination"),
 ("One work of interpretation is known among us, by Tyconius,", "One work of interpretation can be shown, by Tyconius,"),
 ('- "a claim that the Donatists produced a school of theology"', '- "a claim that the Donatists produced a school of theology, or that Jerome was right about Donatus\'s lost book"'),
 sources=[('don.source.augustine-donatist-correspondence', 'Letter LXX, Clarentius on Felicianus of Musti; Latin at cic/texts/augustine_epistulae-1-123-lat_goldbacher-csel34.txt, lines 20184-20203')],
 note="Evidence for the paragraph on Donatus: Jerome, De viris illustribus 93, cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 41238-41247. No source record in this world covers that text yet, so it is named here and not in `sources`. For the date of the reception: Augustine, De gestis cum Emerito 9, "+PL43+", lines 46466-46483 (\"post annos duos aut tres\").")

rec('don/honest_limit/don.limit.theology-beyond-tyconius.md',
 ("Beyond that one case, we can show no school of interpretation,", "Others of ours wrote too, and we have only the names of their books. Jerome says Donatus wrote on the Holy Spirit. Gennadius says Vitellius wrote on why the servants of God are hated by the world, and Macrobius wrote to confessors and virgins. We cannot tell you what those books argued. So beyond Tyconius we can show no school of interpretation,"),
 ("- \"a claim that Tyconius's rules represent a settled method of the communion\"", "- \"a claim that Tyconius's rules represent a settled method of the communion\"\n    - \"a claim that Tyconius was the only Donatist who wrote, since lost works by Donatus, Vitellius and Macrobius are named\""),
 note="Evidence for the lost works: Jerome, De viris illustribus 93, and Gennadius, De viris illustribus 4 and 5, cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 41238-41247, 42200-42211 and 42214-42228. No source record in this world covers these texts yet. The coverage check (Build/worlds/don/donatism_B1a_B1b_Coverage_Check.md) lists them as unregistered.")

BREV=('don.source.migne-pl11-collatio-carthaginiensis','PLACEHOLDER')
rec('don/contested_claim/don.contested.cirta-reserved-to-the-lord.md',
 ("- The only surviving account of this council is Optatus's own (Against the Donatists I.14) -- this world's own later opponent,",
  "- The Donatist bishops at Carthage in 411 disputed the document itself. Augustine reports that they tried to show the council of Cirta was false, arguing that bishops could not have met in a time of persecution, and that the Catholics answered from the consular dates and from martyr acts (Breviculus Collationis III.17.31-33, "+PL43+", lines 42417-42530). The report is Augustine's and it is hostile, but it shows that this communion did not accept the acts.\n- The only surviving account of this council is Optatus's own (Against the Donatists I.14) -- this world's own later opponent,"),
 ("The bare facts of what happened at Cirta are Documented and not in dispute: the council met;",
  "The acts and Optatus agree on the sequence of events: the council met;"),
 ("What is genuinely contested is not any of this sequence but its own MEANING", "The Donatists of 411 contested the document. What this record weighs is chiefly the MEANING of the sequence"),
 ("was evasion, as Optatus tells it, or mercy or humility about the unverifiable is contested.", "was evasion or humility is contested, and in 411 the Donatists disputed the acts themselves."),
 ('- "a claim that the ruling is settled as an act of mercy or humility"', '- "a claim that the ruling is settled as an act of mercy or humility"\n    - "a claim that the Donatists accepted the acts of Cirta as genuine"'))
rec('don/story/don.story.council-of-cirta.md',
 ("absent_detail: We can show no account of this council from our own side - no minute, no later defense, no explanation of what the phrase \"reserved to the Lord\" was understood to mean by the men who said it.",
  "absent_detail: We can show no account of this council from our own side - no minute, and no explanation of what the phrase \"reserved to the Lord\" was understood to mean by the men who said it. At Carthage in 411 our bishops said the document was false, and argued that bishops could not have met in a time of persecution. We know that from Augustine, who says the other side answered them."),
 note="Evidence for the challenge of 411: Augustine, Breviculus Collationis III.17.31-33, "+PL43+", lines 42417-42530. No source record in this world covers the Breviculus yet.")

rec('don/contested_claim/don.contested.circumcellion-agonistici.md',
 ("is confirmed ABSENT from the Theodosian Code, and its source passage in Augustine remains unidentified - so even the claim",
  "and is confirmed ABSENT from the Theodosian Code. The passage is Augustine's exposition of Psalm 132, section 6, where he reports the Donatists' own explanation of the name from the good fight of 2 Timothy 4:7 (cic/texts/augustine_enarrationes-in-psalmos-lat_migne-pl36-37.txt, lines 123416-123446) - so even the claim"),
 ("The phenomenon is regionally concentrated in Numidia on this world's own boundary-document terms, with no attested reach to Carthage, Cirta or Hippo - which",
  "The phenomenon is concentrated in rural Numidia. Augustine's letters place it in the country around Hippo (don.gravity.circumcellion-agonistici), and no attested reach to Carthage or Cirta is known here - which"))

rec('don/doctrinal_witness/don.dw.silver-and-the-goods-of-the-poor.md',
 ("and of all the ranks assessed at ten pounds in that law, ours is the only one reckoned in silver rather than gold.",
  "and theirs is the only rank that law reckons in silver rather than gold."))

rec('don/term/don.term.reception-without-reordination.md',
 ("Our own council at Bagai took the Maximianist clergy back. It did not baptize them again. It did not ordain them again.",
  "Our council at Bagai condemned the Maximianists. Two or three years later our party took some of their clergy back. No one baptized them again or ordained them again."),
 ("No Donatist statement of why the Bagai council decided as it did survives at all, so the practice is Documented while its own reasoning is not.",
  "The reasons Donatists gave, by Cresconius and by Clarentius, survive only in Augustine''s replies, so the practice is Documented while its own reasoning is known at second hand."),
 ("The Donatist side's own account of the decision -- how it squared Bagai with the rule it otherwise enforced -- does not survive in any form. So the fact is secure and the reasoning behind it is a genuine blank.",
  "Two Donatist reasons are reported there. Cresconius said the council had granted a season for return, and Clarentius said Felicianus had been condemned absent and innocent. No account from the Donatist side survives outside those replies."),
 ("It does not preserve anyone explaining why the rule was set aside.", "The explanations Donatists gave reach us only in Augustine''s replies."),
 ("Bagai took our own dissidents back. No one was baptized or ordained again.", "After Bagai condemned them, we took some of our own dissidents back. No one was baptized or ordained again."),
 sources=[('don.source.augustine-donatist-correspondence', 'Letter LXX, Clarentius on Felicianus of Musti; Latin at cic/texts/augustine_epistulae-1-123-lat_goldbacher-csel34.txt, lines 20184-20203')],
 note="Date of the reception: Augustine, De gestis cum Emerito 9, "+PL43+", lines 46466-46483 (\"post annos duos aut tres, per Optatum Gildonianum\"). No source record in this world covers that text yet.")

# ---------------------------------------------------------------- gallic
rec('gallic/force/gallic.force.africa-and-rome-pressure.md',
 ("They did not name the bishop across the sea, and our own texts nowhere do.",
  "On grace, they did not name the bishop across the sea. Cassian does name him once, on another matter. In his books against Nestorius he quotes \"Augustine the priest of Hippo Regiensis\" among the teachers who say that God was born of a woman (On the Incarnation VII.27)."),
 sources=[('gallic.source.cassian-de-incarnatione', f'VII.27, Augustine cited by name against Nestorius -- {G}, lines 54858-54895')])

EUC='cic/texts/eucherius-lyon_de-laude-eremi_migne-pl50.txt'; HIL='cic/texts/hilary-arles_sermo-de-vita-sancti-honorati_migne-pl50.txt'
HS=('gallic.source.hilary-arles-vita-honorati', f"sections 17-21, the church and dwellings built on the island, the brethren from many nations, Honoratus's care for the sad, the overworked, the idle, the cold and the sick, and his welcome of travelers -- {HIL}, lines 725-746, 873-878, 887-902 and 918-950; rough OCR, this record's own rendering")
ES=('gallic.source.eucherius-de-laude-eremi', f'sections 42-43, the elders in separate cells ("divisis cellulis"), the brethren "obedientia citi, occursu taciti" -- {EUC}, lines 705-775; rough OCR, this record\'s own rendering')
SEEN="Hilary's sermon tells of a church built there and dwellings for the monks. Men came from many nations, and they called Honoratus lord and father. He watched that no one was crushed by sadness, worn down by work or dulled by too much rest. He noticed who was cold, who was sick, and whose food did not suit him. He welcomed every traveler who landed. Eucherius adds old men living in separate cells, and brethren quick to obey and quiet when they met."
SHORT="Hilary, preaching his master's life, tells of a church built there and dwellings for the monks, of men from many nations, and of a father who noticed who was sad, who was cold and whose food did not suit him. Eucherius speaks of old men in separate cells, and of brethren quick to obey and quiet when they met."
rec('gallic/world_core/gallic.core.gallic.md',
 ("Of the island's own customs, day by day, we have nothing. We have the founder's coming",
  "Of the island's own life we have two short pictures, both written to praise. "+SEEN+" We have no written rule from the island. We have the founder's coming"),
 ("and it is the house you can see least from inside.", "and we see it only through men who loved it."),
 ("Not one of them speaks. The country people the saint's power was shown for never speak for themselves.",
  "Not one of them speaks. The country people the saint's power was shown for speak only a line or two, and only as Sulpitius tells it."),
 ("and Vincent's own rule against forgetting -- and nothing of what a day on the island actually held.",
  "Vincent's own rule against forgetting, and two short pictures of the common life by Hilary and Eucherius, both written to praise -- but no written rule from the island."),
 sources=[HS, ES])
rec('gallic/honest_limit/gallic.limit.only-on-paper.md',
 ("and a funeral sermon for the island's founder.", "a sermon on the island's founder by his disciple; and a letter by Eucherius in praise of the desert."),
 ("Of the island's own day, not a line. What we ate,", "Of the island's own life we have two short pictures, both written to praise. "+SHORT+" What we ate,"),
 ("and nothing at all from inside the island (gallic.core.gallic thinness).", "and two short pictures of the island, in Hilary's sermon on Honoratus (sections 17-21) and Eucherius's letter (sections 42-43), which praise and set down no rule."),
 ("with nothing from the ground and nothing on the island's day.", "with nothing from the ground and only two praising glimpses of the island's life."),
 sources=[HS, ES])
rec('gallic/story/gallic.story.honoratus-and-the-island.md',
 (whole('gallic/story/gallic.story.honoratus-and-the-island.md','absent_detail','modern_contrast'), 'absent_detail: '+F("""
We have no written rule from Lerins. We do have a picture of the common life, in the same sermon, as far as its words can be read. """+SEEN.replace("Hilary's sermon tells of","Hilary tells of").replace(" Eucherius adds"," Eucherius, writing to Hilary, adds")+""" Both men wrote to praise. Vincent, who dwelt there, says of the island only that he lives "in the seclusion of a Monastery."""+'"')),
 sources=[HS, ES])
rec('gallic/demonstration/gallic.demo.record-thinnest.md',
 ("On the island. The house the churches came to for so many of their bishops is the one our books cannot enter. What we carry of it is its edges.",
  "Among our women and our country people. The island is next. The churches came to that house for many of their bishops, and we see it only through men who loved it."),
 ("Of the island's own day - a rule kept, a novice received, an elder's saying, an office sung - nothing.",
  "The same sermon gives a short picture of the common life. There was a church, and there were dwellings for the monks. Men came from many nations. Honoratus noticed who was sad, who was cold, and whose food did not suit him. Eucherius speaks of old men in separate cells, and of brethren quick to obey. Both wrote to praise, and neither gives us a rule."),
 ("not even of the island he wrote it on. That is the thinnest place. There are others.", "not even of the island he wrote it on. Other places are thinner. Not one woman of our houses left us her own word."),
 ("converted in crowds by a hand laid on all of them; not one of them speaks.",
  "converted in crowds by a hand laid on all of them. They speak a line or two, and only as Sulpitius tells it. One dared Martin to stand under the falling pine. A mother begged him for her dead son."),
 ("sources:\n", "sources:\n  - {source_id: gallic.source.hilary-arles-vita-honorati, locus: \"sections 17-21, lines 725-950 of "+HIL+"; rough OCR, own rendering\", license: public-domain}\n  - {source_id: gallic.source.eucherius-de-laude-eremi, locus: \"sections 42-43, lines 705-775 of "+EUC+"; rough OCR, own rendering\", license: public-domain}\n  - {source_id: gallic.source.sulpitius-vita-martini, locus: \"ch. XIII, the heathen who dares Martin; "+G+", lines 1254-1258\", license: public-domain}\n  - {source_id: gallic.source.sulpitius-dialogues-ii-iii, locus: \"II.4, the mother's plea; "+G+", lines 4077-4083\", license: public-domain}\n"))
rec('gallic/term/gallic.term.heathen-rustics.md',
 ("Under Article 20 the rustics are visible only as the ministry's object; none of them speaks.",
  "The rustics are visible only as the ministry's object. Two of them are given speech, both by Sulpitius: a bold man at the sacred pine (Vita XIII) and a bereaved mother (Dial. II.4)."),
 ("The rustics themselves never speak; they are converted in crowds, made catechumens by one hand, exorcised, catechized - always the ministry's object.",
  "The rustics speak only in lines Sulpitius gives them. At the sacred pine one man dares Martin, \"we ourselves will cut down this tree, and be it your part to receive it when falling\" (Vita XIII). A mother begs, \"restore me my son, who is my only one\" (Dial. II.4). No account of theirs exists apart from his."),
 sources=[('gallic.source.sulpitius-vita-martini', f'ch. XIII, the speech of the heathen at the pine -- {G}, lines 1254-1258'),
          ('gallic.source.sulpitius-dialogues-ii-iii', f'II.4, the mother\'s plea -- {G}, lines 4077-4083')])

# ---------------------------------------------------------------- second batch: related records
CIR="Our bishops at Carthage in 411 said that the acts of that meeting were false, so we give the scene as the other side kept it."
NC="Evidence for the challenge of 411: Augustine, Breviculus Collationis III.17.31-33, "+PL43+", lines 42417-42530. No source record in this world covers the Breviculus yet."
rec('don/doctrinal_witness/don.dw.what-we-never-settled.md',
 ("The men who would make a bishop's purity the test of whether a sacrament exists at all found that test unusable on themselves in that room.",
  "The men who would make a bishop's purity the test of whether a sacrament exists at all found that test unusable on themselves in that room. "+CIR),
 ("We can show you no line from anyone on our side explaining how those two acts fit together.",
  "Some of ours gave reasons for it, and we have them only in Augustine's answers."),
 ("and afterwards took two of those same condemned bishops back into office", "and two or three years later our party took two of those same bishops back into office"),
 ("The third we can show you in our own handwriting, because a court read it out.", "The third comes from our own bishops' letters, because a court read them out."),
 sources=[('don.source.augustine-donatist-correspondence', 'Letter LXX, Clarentius on Felicianus of Musti; Latin at cic/texts/augustine_epistulae-1-123-lat_goldbacher-csel34.txt, lines 20184-20203')], note=NC)
rec('don/demonstration/don.demo.never-settled.md',
 ("found that test unusable on themselves.", "found that test unusable on themselves. "+CIR),
 ("We can show you no line from anyone on our side explaining how those two acts fit together, and we were not hiding it:", "Some of ours gave reasons, and we have them only in Augustine's answers. We were not hiding it:"),
 ("and afterwards took two of those same condemned bishops back into office", "and two or three years later our party took two of those same bishops back into office"),
 ("The third we can show you in our own handwriting, because a court read it out.", "The third comes from our own bishops' letters, because a court read them out."), note=NC)
rec('don/doctrinal_witness/don.dw.room-for-dissent.md',
 ("found the question unanswerable about themselves, and stopped.", "found the question unanswerable about themselves, and stopped. "+CIR), note=NC)
rec('don/doctrinal_witness/don.dw.forgiving-a-man-and-trusting-a-hand.md',
 ("Our own council at Bagai took back two bishops it had condemned in the most violent words it had, and did not ask them to redo anything, and did not record a single condition.",
  "Our council at Bagai condemned a breakaway party in the most violent words it had. Two or three years later we took back two of its bishops, and did not ask them to redo anything."),
 ("instead of finishing the case they gave it to God and sat down.", "instead of finishing the case they gave it to God and sat down. "+CIR), note=NC)
rec('don/contested_claim/don.contested.rigor-against-reception.md',
 ("and the same council then took two of those men back into full office exactly as they had been ordained under the schism it had just condemned in those terms",
  "and two or three years later the party that had passed it took two of those men back into full office exactly as they had been ordained under the condemned schism"),
 ("- Nothing survives of the reasoning by which the same council that wrote those words received the two bishops back unrepeated. It is not known what was said in the room, or whether anyone present named the inconsistency out loud (don.story.bagai-reconciliation, absent_detail)",
  "- The reception was not the council's act. Augustine dates it two or three years after the condemnation, and says Optatus Gildonianus brought it about by lawsuits and force (De gestis cum Emerito 9, "+PL43+", lines 46466-46483). The reasons Donatists gave are known only from his replies. Cresconius said the council had granted a season for return, and Clarentius said Felicianus had been condemned absent and innocent (Letter LXX)"))
rec('don/story/don.story.bagai-reconciliation.md',
 ("and nothing at all tells the reasoning by which the same council that wrote those words received Felicianus and Praetextatus back unrepeated. We do not know what was said in the room, or whether anyone present named the inconsistency out loud.",
  "and Felicianus and Praetextatus were received only two or three years after it. Two of our people gave reasons, and we have them only in Augustine's answers. Cresconius said the council had allowed a season for return. Our bishop Clarentius said Felicianus had been condemned while absent and innocent. We do not know whether anyone named the inconsistency out loud."),
 note="Date of the reception: De gestis cum Emerito 9, "+PL43+", lines 46466-46483. Clarentius: Letter LXX, cic/texts/augustine_epistulae-1-123-lat_goldbacher-csel34.txt, lines 20184-20203.")
rec('lpc/demonstration/lpc.demo.compel-three-phase.md',
 ("By his own later account, he first held that no one should be forced into the church. Words only, argument only, never compulsion.",
  "At first he held that no one should be forced into the church. Words only, argument only, never compulsion. Two early letters of his say so, and he said it again when he looked back."),
 sources=[('lpc.source.augustine-donatist-correspondence', f'Letter XXIII, section 7 (392), and Letter XXXIV, section 1 (396), the earlier view stated at the time -- {L}, lines 24472-24483 and 26179-26188')])
HT=('gallic.source.hilary-arles-vita-honorati', f"sections 22-24, Hilary's own account of resisting Honoratus, being torn between willing and not willing, giving way, and being received -- {HIL}, lines 1043-1056, 1079-1091, 1145-1160 and 1199-1216; rough OCR, this record's own rendering")
rec('gallic/doctrinal_witness/gallic.dw.christ-in-the-beggar-and-the-guest.md',
 ("We have one story of coming to believe, and it is one man's. Martin,", "We have two stories of turning to God. One man tells his own. Martin,"),
 ("The one private word about Christ that we hold is Martin's. Alone in his cell, he told a Christ in purple that he would believe only in one who showed the wounds. Beyond that word, we hold what we did at the gate and at the hours.",
  "Hilary of Arles tells his own story, in the sermon for his master Honoratus. It is not about first believing. It is about leaving the world to become a monk. He loved the world, he says, and he swore he would not come to the island. Honoratus prayed for him. For some days he was torn, willing and then not willing. Then he gave way. He thanks the good Jesus for breaking his chains. Martin left a private word too. Alone in his cell, he told a Christ in purple that he would believe only in one who showed the wounds."),
 ("- the one story of coming to believe is Martin's - a boy begging to be a catechumen, a soldier baptized after the cloak - told by another man, not by Martin",
  "- Martin's story is told by another man. As a boy he begged to be a catechumen, and he was baptized after the cloak. Hilary of Arles tells his own turning himself."),
 ('- "the one private word in our books is Martin\'s."', '- "two men left us a private word to Christ: Martin alone in his cell, and Hilary thanking him for broken chains."'),
 ("- no one among us wrote his own account of coming to believe; the one story is a hagiographer's, who had it partly from Martin and partly from those who lived with him",
  "- Martin's story is a hagiographer's, who had it partly from Martin and partly from those who lived with him; Hilary's is his own, told in the sermon for Honoratus, and it is about leaving the world for the island, not about first believing"),
 ("with thin personal testimony.", "with one man's own story of his turning."),
 ("- \"a personal conversion testimony from anyone but Martin, or any claim about what guests said afterwards, which our books lack\"", "- \"Hilary's turning as a pagan's first belief, or any claim about what guests said afterwards, which our books lack\""),
 sources=[HT])
rec('gallic/demonstration/gallic.demo.someone-like-me.md',
 ("Not one man who came to our door left an account of how he was met there, and the countryside people the saint's power was shown for never speak at all.",
  "One man did tell how he was met. Hilary of Arles had gone off proud, he says, and he came back ashamed. Honoratus wept and received him as humbly as if he were the one being taken in. The country people the saint's power was shown for left us only a line or two, in another man's telling."),
 ("sources:\n", "sources:\n  - {source_id: gallic.source.hilary-arles-vita-honorati, locus: \"section 24, Hilary received by Honoratus; "+HIL+", lines 1206-1216; rough OCR, own rendering\", license: public-domain}\n"))
rec('gallic/doctrinal_witness/gallic.dw.laughed-at-and-reported.md',
 ("- the countryside the saint's power was shown for never speaks; what the rustics of Gaul said of us is not held",
  "- the country people the saint's power was shown for speak only in lines Sulpitius gives them, a dare at a sacred pine and a mother's plea; what they said of us among themselves is not held"),
 sources=[('gallic.source.sulpitius-vita-martini', f'ch. XIII, the dare at the pine -- {G}, lines 1254-1258')])
rec('gallic/doctrinal_witness/gallic.dw.one-person-two-substances.md',
 ("One man's private word is in our books. Martin, alone in his cell, refused a Christ without wounds.",
  "Two private words to Christ are in our books. Martin, alone in his cell, refused a Christ without wounds. Hilary of Arles, telling how he gave way, thanked the good Jesus for breaking his chains."),
 sources=[HT])
# ---------------------------------------------------------------- third batch, group 1
def more(path, *subs, sources=()):
    s0, src0, n0 = C.get(path, ((), (), None)); C[path] = (tuple(s0)+subs, list(src0)+list(sources), n0)
PL8='cic/texts/monumenta-vetera-donatistarum_migne-pl8.txt'; PL8A='cic/texts/monumenta-vetera-donatistarum-303-340_migne-pl8.txt'
OP='cic/texts/optatus_against-the-donatists.txt'
VIS="The dream was Isaac's. The letter tells it straight after his death in prison, says he completed his martyrdom so that the revelation in his vision should not fail (\"ne in aliquo visionis ejus revelatio falleretur\"), and only then turns to Maximianus as the one who confessed first and outlived him: "+PL8+", lines 1628-1668 and 1745-1767. Monceaux, Histoire litteraire V, reads it the same way (\"la vision d'Isaac\")."
rec('don/story/don.story.macrobius-letter.md',
 ("prison, and there Isaac died.\n\n  Maximianus, still living, had his own vision that night: he saw himself in combat, first against the emperor's ministers and then against the emperor himself, whose eye he struck out in the dream - and then a bright youth appeared and crowned him. The proconsul,",
  "prison, and there Isaac died.\n\n  Isaac had been given a vision first. In a short sleep he saw himself in\n  combat, first against the emperor's ministers and then against the\n  emperor himself, whose eye he struck out in the dream - and then a\n  bright youth appeared and crowned him. As he was carried upward he heard\n  an old man cry three times, woe to you, world, for you are lost. Then,\n  the letter says, he lived out by day what he had seen by night. The proconsul,"),
 ("That night, Macrobius writes, Maximianus dreamed he fought the emperor's officials and then the emperor himself, and struck out his eye. Then a bright youth crowned him.",
  "Before he died, Macrobius writes, Isaac dreamed he fought the emperor's officials and then the emperor himself, and struck out his eye. Then a bright youth crowned him."),
 ("Macrobius does not say how he knew what Maximianus dreamed, and the letter does not report what either man said in his own words at the end.",
  "Macrobius does not say how he knew what Isaac dreamed. Of what Isaac said besides his cry, he keeps only that Isaac foretold ruin for the world."),
 ("Maximianus''s combat vision", "Isaac''s combat vision"),
 ("he identifies himself as bishop to the specific congregation he addresses;", "he writes to the people of Carthage;"),
 note=VIS)
rec('don/story/don.story.macrobius-letter-isaac-maximianus.md',
 ("Maximianus, still living, had his own vision that night: he saw himself", "Isaac had been given a vision first, in a short sleep: he saw himself"),
 ("Maximianus''s combat-vision", "Isaac''s combat-vision"),
 note=VIS)
rec('don/figure/don.figure.maximianus-martyr.md',
 ("He also dreamed that he fought the emperor himself and was crowned by a bright youth.", "He was beaten with whips and rods, and he was still alive when he was thrown into the sea."),
 ("the wine-cup omen and the combat vision, which are Macrobius's own reported understanding of what these events signified and are presented as his rather than as independently verified occurrences. Macrobius does not say how he knew what Maximianus dreamed.",
  "the wine-cup omen, which is Macrobius's own reported understanding of what the event signified and is presented as his rather than as an independently verified occurrence. The combat vision in the same letter is Isaac's."),
 ("display: a layman of the Carthage congregation, chosen", "display: one of the Carthage congregation (the letter does not say whether he held any office), chosen"),
 note=VIS)
rec('don/figure/don.figure.isaac.md',
 ("and told them to come and heal their madness of unity.", "and told them to come and heal their madness of unity. In prison he dreamed that he fought the emperor himself and was crowned by a bright youth. Then he died."),
 ("display: a layman of the Carthage congregation, flogged", "display: one of the Carthage congregation (the letter does not say whether he held any office), flogged"),
 note=VIS)
rec('don/figure/don.figure.isaac-and-maximianus.md',
 ("Isaac has a name given like a sign, and Maximianus is the soldier who saw the fight before he fought it.",
  "Isaac has a name given like a sign, and he saw his fight in a dream. Maximianus is the soldier who saw a crown in his cup."),
 note=VIS)
more('don/doctrinal_witness/don.dw.room-for-dissent.md',
 ("After the beating he dreamed he fought the emperor himself and was crowned by a bright youth. Another was shown",
  "The man beaten with him dreamed in prison that he fought the emperor himself and was crowned by a bright youth. Another was shown"))
rec('don/figure/don.figure.macrobius.md',
 ("bishop over the Carthage congregation he addresses, writing in the immediate aftermath of the deaths of Isaac and Maximianus during the Macarian repression of 347-348",
  "writes to the people of Carthage about the deaths of Isaac and Maximianus in the Macarian repression of 347-348; usually taken to be the Macrobius whom Optatus names as Donatist bishop in Rome, writing from there some years later"),
 ("Macrobius, our bishop, writing to his own people", "Macrobius, our bishop, writing to the people of Carthage"),
 ("Documented as author, office and audience - he names himself, names the congregation he is writing to, and writes close in time to what he describes.",
  "Documented as author and audience from the closing title of the manuscripts. That he is the Donatist bishop at Rome is the reading of the editors and of Monceaux, Widely Accepted. The date is Contested. Monceaux puts the letter about 366; the text itself gives no year."),
 sources=[('don.source.optatus-against-the-donatists', f'Against the Donatists II.4, Macrobius in the line of Donatist bishops at Rome -- {OP}, lines 845-859'),
          ('don.source.monceaux-histoire-litteraire-tome5', 'the chapter on the Passio Maximiani et Isaac: written at Rome, probably about 366 -- cic/texts/monceaux_histoire-litteraire-afrique-chretienne-tome5_1920.txt, lines 4518-4670')],
 note="Donatus held Carthage in 347, so Macrobius cannot have been bishop of the congregation he addresses.")
rec('don/story/don.story.acta-purgationis-felicis.md',
 ("Nothing tells us what Felix himself said, or what Ingentius said before the threat was made. No account of this inquiry from our own side exists at all - not a defense of the accusation, not a challenge to the proceeding, not an explanation of who sent Ingentius or on whose authority.",
  "Felix was not there, and he was cleared in his absence. Ingentius did speak before the threat. No one had sent him, he said, and he had called Felix a betrayer to his face, out of grief for his guest. Our side did answer the ruling, but a century later. At Carthage in 411 our bishops said that the judge had shown favor, that false persons had been put forward, and that a man should not be cleared while absent. We can show no fuller defense than that."),
 ('- "a claim that anyone can show an account of the inquiry from the Donatist side"', '- "a claim that the Donatists let the ruling stand unanswered, since their bishops attacked it in 411"'),
 sources=[('don.source.breviculus-collationis-cum-donatistis' , f'III.24.42, the Donatist objections to the acquittal of Felix in 411, in Augustine\'s summary -- {PL43}, lines 42863-42884')] if (ROOT/'records/don/source/don.source.breviculus-collationis-cum-donatistis.md').exists() else (),
 note=f"The Donatist objections of 411: Augustine, Breviculus III.24.42, {PL43}, lines 42863-42884 (\"objicientes gratiam judicis, vel suppositas fuisse personas ... non recte Felicem absentem fuisse absolutum\"). Ingentius before the threat: {OP}, Appendix I, the answers beginning \"No one sent me\".")
rec('don/story/don.story.gesta-apud-zenophilum.md',
 ("a formal inquiry was opened into what had actually happened to the church's own money.", "a formal inquiry was opened. It asked whether the bishop of Cirta had been a betrayer, and it went on to ask what had happened to the church's own money."),
 ("four hundred pieces of silver given by the noble woman Lucilla, for the sake", "four hundred folles, bags of coin, given by the noble woman Lucilla, for the sake"),
 ("had paid twenty pieces to be made a priest.", "had paid twenty of them to be made a priest."),
 ("In 320 a Roman official named Zenophilus asked what had become of the church's money.", "In 320 a Roman official named Zenophilus asked whether one of our bishops had been a betrayer. Then he asked what had become of the church's money."),
 ("had given four hundred pieces of silver.", "had given four hundred bags of coin."),
 ("the proceeding is about him rather than with him, and no answer of his to any of it is written down.",
  "the proceeding is about him rather than with him. One answer of his is reported. A witness said that Silvanus had stood up in the basilica and asked the people why they called him a betrayer. Was it because of the lamp and the casket?"),
 ('- "a claim that anyone can show Silvanus\'s own answer"', '- "a claim that Silvanus was heard in court, since his answer is known only from a witness"\n    - "a claim that Silvanus was shown to have handed over the scriptures, when the witnesses name a lamp and a casket"'),
 note=f"Money: the Latin has \"folles\" throughout (cic/texts/optatus_appendix-decem-monumentorum-lat_ziwsa1893-csel26-tei.txt, lines 317, 561, 591-632), never silver. Silvanus's reported words: {OP}, line 6380.")
rec('don/figure/don.figure.silvanus-of-cirta.md',
 ("A court found that he had handed over the scriptures before he ever became one.", "A court found that he had been a betrayer before he ever became one. The things witnesses saw him give up were a silver lamp and a casket."),
 note=f"The search report of 303 has Silvanus, then a subdeacon, bring out a silver casket and a silver lamp; the books are said to be with the readers ({OP}, lines 6056-6110). Witnesses in 320 say the same (6308-6380).")
rec('don/figure/don.figure.lucilla.md',
 ("the four hundred pieces of silver traced in court", "the four hundred folles (bags of coin) traced in court"))
rec('don/figure/don.figure.constantine.md',
 ("For a century after that, we refused to accept the emperor as a judge of the church at all.",
  "When the bishops at Arles ruled against us, we appealed from them to him. Later we said that the emperor had no business with the church."),
 sources=[('don.source.optatus-appendix-of-documents', f'Appendix V, Constantine to the bishops after Arles: "they are appealing to my judgement"; "They ask judgement from me, who am myself waiting for the judgement of Christ" -- {OP}, lines 7123-7139')])
rec('don/figure/don.figure.axido-and-fasir.md',
 ("named in a Donatist petition reproduced in Optatus's appendix material, alongside the Octavensis killings and a priest named Clarius",
  "named by Optatus himself (III.4), just before he reports that Donatist bishops wrote to the count Taurinus against such men, and that many were then killed in the district of Octavum; the priest in that story is Clarus"),
 ("the killings at Octavum and the priest Clarius", "the killings at Octavum and the priest Clarus"),
 ("verification_state: named-not-rechecked", "verification_state: verified-direct"),
 note=f"Read at {OP}, lines 2002-2012 (III.4). The letter to Taurinus is reported by Optatus (\"they are said to have written\"); no petition is reproduced.")
rec('don/figure/don.figure.maximian-of-cebarsussi.md',
 ("Nothing of his life before or after is recorded.", "Augustine says he was reported to be a kinsman of Donatus (Letter 43.26). Little else of his life is recorded."),
 sources=[('don.source.augustine-donatist-correspondence', f'Letter XLIII, section 26, "said to be a kinsman of Donatus" -- {L}, lines 28355-28362')])
OWN="A Donatist telling does exist. The Acts of Saturninus and his companions, in the form the Donatists kept, close by accusing Mensurius of surrendering the books and Caecilian of posting armed men at the prison to keep food from the martyrs: "+PL8A+", lines 2120-2185 and 2340-2350. The Maurists and Ruinart call these sections Donatist additions. In 411 the Donatists also read letters of Mensurius and Secundus: Breviculus III.13.25, same file, lines 5541-5700."
ABIT=[('don.source.acta-saturnini-abitinian-martyrs', 'sections XVI-XX, the Donatist closing sections against Mensurius and Caecilian -- '+PL8A+', lines 2120-2350')]
rec('don/story/don.story.lucilla-affair.md',
 ("Nor does any account of these events from our own side.",
  "Our side did tell of these men, but not of her. It is in the closing part of the acts of the martyrs of 304. Scholars dispute who wrote that part. It says that Mensurius gave up the scriptures. It says that Caecilian, his deacon, set men with whips at the prison door to keep food from the martyrs. Of the bone, the gold and the election, we have only Optatus."),
 ("No account of these events by anyone on our own side survives to set beside it.", "A Donatist account of Mensurius and Caecilian survives in the closing sections of the Acts of Saturninus; it does not mention Lucilla."),
 ("No proof was ever produced. What", "No proof was ever produced, Optatus says. What"),
 ("No proof was produced. Instead", "Optatus says no proof was produced. Instead"),
 sources=ABIT, note=OWN)
rec('don/story/don.story.lucilla-consecration-dispute.md',
 ("not something anyone else tells; no account of ours tells these events, to back it or to set it right.",
  "not something anyone else tells. The closing part of the acts of the martyrs of 304 tells a different story of why Caecilian was refused. There he keeps food from the martyrs in prison. Scholars dispute who wrote that part."),
 ("This world's own founding dispute began with a personal rebuke over an unauthorized relic-kiss, a mishandled treasury, and two men passed over for an office they wanted -- the doctrine came after, to explain a rupture that had already happened for entirely human reasons.",
  "Optatus wants his reader to think this one began with a rebuke, a mishandled treasury and two men passed over for an office. That is an opponent's explanation. The Donatists gave another. The bishop who consecrated Caecilian had betrayed the scriptures, and Caecilian himself had wronged the martyrs."),
 sources=ABIT, note=OWN)
rec('don/contested_claim/don.contested.church-of-the-martyrs.md',
 ("Augustine disputes something else entirely, and the two arguments must not be merged. On the question of whether the men threw themselves down or were thrown, he argues that the label martyrdom does not apply to a death that was sought",
  "Augustine disputes something else, and the two arguments must not be merged. He does not grant that Marculus and Donatus were killed. He calls it a great question whether they threw themselves down, says elsewhere that he has heard Marculus did, and argues that the label martyrdom does not apply to a death that was sought"),
 ("Only the later Macarian repression of 347-348 was suffered AT the rival's own instigation, and it is that second persecution, not the first, that supplies the martyrs actually commemorated (Doc_07 SS3A, carried in don.core.donatism's own formation_logic)",
  "The repressions after the schism were blamed on the rival. One was under Leontius and Ursatius, for which the Passio Donati sermon blames Caecilian. The other was the Macarian one of 347-348. Those two supply the dead of the three passions this world reads"),
 ("bare fact of the killing, its visionary", "bare fact of the killing (Optatus grants it; Augustine doubts it), its visionary"),
 ("What the hostile record supplies is that they were killed, and an argument about whether the killing counts",
  "Isaac's cry to his floggers and the words Marculus used of his vision are reported by their admirers. The hostile record does not speak with one voice. Optatus grants that they were killed and argues that it does not count, and Augustine reports that Marculus threw himself down"),
 ("The bare killings are corroborated from two separate hostile directions, but neither hostile writer accepts this communion's account of what happened, so that corroboration covers the killing and nothing beyond it.",
  "One hostile writer, Optatus, corroborates the killing of Marculus and Donatus, and nothing beyond it. Augustine does not: he leaves open whether they were killed at all."),
 ('- "a claim that the rivals denied the killings"', '- "a claim that both rivals granted the killings, since Augustine doubted that Marculus and Donatus were killed"'),
 note=f"Augustine: Answer to Petilian II.20.46 ({D}, lines 16209-16211), Contra Cresconium III.49.54 ({PL43}, lines 34468-34486, \"Nam de Marculo, quod se ipse praecipitaverit audivi ... quid autem verum sit, Deus noverit\"), Tractate on John XI.15.")
COUNT=("Augustine gives the officials' own count from the conference. It had 279 names on the Donatist side, including absent bishops for whom others had signed and one who had died, against 286 Catholics present, of whom twenty had not signed.")
CSRC=f"Augustine, Breviculus I.14, {PL43}, lines 40870-40925: \"nomina Donatistarum episcoporum esse ducenta septuaginta novem, annumeratis etiam illis pro quibus absentibus alii subscripserant, computato et illo defuncto. Catholicorum autem omnium praesentium nomina esse constitit ducenta octoginta sex. Viginti enim non subscripserant\" (OCR corrected)."
rec('don/contested_claim/don.contested.bishop-count-411-conference.md',
 ("279 Donatist bishops seated against 286 Catholic.'", "279 Donatist bishops present against 286 Catholic.'"),
 ("The corrected figure rests on one located tally, at one line (73363) of a 19th-century Migne scan this world's own Registry independently flags as 'notably poor OCR quality even by this corpus's own standards' -- legible despite that, but not a manuscript-certain reading placed beyond all doubt by the correction alone.",
  "The figure of 279 is a count of names, not of men in the room. "+COUNT+" So 279 bishops were not all present, and 'seated' is wrong of either side, since the Donatists refused to sit."),
 ("The located tally ('...licis 286, et ex Donalislarum parte 279') is Migne's own editorial/summary apparatus surrounding the acts, not necessarily the acta's own verbatim tally list -- a distinction Doc_02 SS1's own correction paragraph carries explicitly as a caveat, not one the correction itself resolves away.",
  "The Donatists disputed the comparison. They said many more of their bishops had not come and that some of their sees were vacant. The Catholics answered that 120 of theirs were absent and sixty sees vacant (Breviculus I.14)."),
 (whole('don/contested_claim/don.contested.bishop-count-411-conference.md','concedes','divergence_partners').rstrip('\n'),
  "concedes: 'The two totals, 279 and 286, are secure. Two witnesses give them: the editors'' summary of the acts and Augustine''s Breviculus, written by a man who was there. The figure of 266 Catholic subscriptions in the acts is not a rival count, because the twenty who had not yet signed make up the difference. What stays open is how many Donatist bishops were in Carthage, and how many each side had in all.'"),
 ("but rests on one tally.", "and Augustine explains that the 279 includes absent bishops and one who had died."),
 ("seats 279 Donatist and 286 Catholic bishops at the 411 Conference,", "gives 279 Donatist names and 286 Catholic bishops at the 411 Conference,"),
 ('- "a claim that any second tally backs the figure"', '- "a claim that 279 Donatist bishops were in the room"'),
 note=CSRC)
rec('don/contested_claim/don.contested.parallel-hierarchy.md',
 ("two hundred and seventy-nine of our bishops seated at Carthage in 411 against two hundred and eighty-six of theirs.", "two hundred and seventy-nine of our bishops named at Carthage in 411 against two hundred and eighty-six of theirs."),
 ("- reported by a seventeenth-century editor annotating a sermon whose full Latin this build has not read (don.term.catholicus)", f"- made in the Latin of the Passio Donati sermon itself, chapter XII (don.term.catholicus; {PL8}, lines 645-652)"),
 ("The precise numbers do not agree even inside this communion's own vendored transcript: the volume's editorial summary gives 286 against 279, while the acts' own roll-call reports the Catholic subscriptions at two hundred and sixty-six with twenty further bishops present who had not yet subscribed, and neither figure corrects the other here.",
  "The precise numbers count different things. "+COUNT+" So 266 signatures and twenty unsigned make the 286, and the 279 is a list of names, not of men in the room."),
 ('- "a claim that the 411 figures of 279 and 286 are agreed, since the counts given do not agree"', '- "a claim that 279 Donatist bishops were present, since the count includes absent bishops and one who had died"'),
 note=CSRC)
rec('don/doctrinal_witness/don.dw.two-churches-in-one-town.md',
 ("an imperial officer had both communions counted in one room, and the roll was read name by name: two hundred and seventy-nine of ours stood up, against two hundred and eighty-six of theirs.",
  "an imperial officer had both communions counted, and the roll was read name by name. Our list held two hundred and seventy-nine names. Some were bishops who could not come, and one was a man who had died. Theirs came to two hundred and eighty-six."),
 ("people on their knees with their eyes closed, clubbed where they knelt.", "people with their hands stretched out to the Lord and their eyes closed, killed with clubs as they prayed."),
 ("- 'authority ran through bishops and through councils with real disciplinary force, and the structure was a complete duplicate hierarchy: 279 of our bishops against 286 of theirs, counted by name in one room'",
  "- authority ran through bishops and through councils that could punish. We were a whole second church. Our list in 411 held 279 names, against 286 bishops of theirs"),
 note=CSRC)
REC=("Donatists turned to imperial power more often than three times. They petitioned in 313. After Arles they appealed to Constantine himself. Later they petitioned Constantine again, Julian, and the courts against the Maximianists.")
APP=('don.source.optatus-appendix-of-documents', f'Appendix V, Constantine after Arles, 314: "they are appealing to my judgement" -- {OP}, lines 7123-7139; Appendix VI, Constantine to the Donatist bishops, 315, on their demand that the case be tried again -- lines 7141-7149')
APPN=f"After Arles: {OP}, lines 7123-7149. A later petition to Constantine, cited by the Donatists themselves in 411: {PL8}, the notes on the Conference index, chapter 544 (\"principi Constantino libellum asserunt proprios dedisse majores\")."
rec('don/contested_claim/don.contested.refusal-of-imperial-legitimacy.md',
 ("That is why we rejected Rome in 313 and Arles in 314. It is why our bishops refused the chairs at Carthage in 411 and stood while the judge sat.",
  "We rejected the rulings of Rome in 313 and Arles in 314. At Carthage in 411 our bishops refused the chairs and stood while the judge sat."),
 ("This communion turned to the same imperial machinery three times - the 313 petition",
  "The rejection of Arles was not a refusal of the emperor. This communion appealed from the bishops at Arles to Constantine's own judgment, and he answered that they asked judgment from one who was himself waiting for the judgment of Christ. The refusal of the chairs had its own stated reason, that Christ had stood before the governor. This communion also turned to the same imperial machinery on other occasions - the 313 petition"),
 ("The earliest of the three is not a late drift", "The earliest of them is not a late drift"),
 ("Three documented turns to imperial or proconsular machinery stand on the record - 313, 361, and the 390s against this communion's own dissidents - and each falls",
  "At least four documented turns to imperial or proconsular machinery stand on the record - 313, the appeal after Arles in 314, 361, and the 390s against this communion's own dissidents - and each falls"),
 sources=[APP], note=APPN)
rec('don/contested_claim/don.contested.refusal-against-recourse.md',
 ("We turned to imperial and proconsular machinery three times. In 313 we petitioned Constantine. In 361",
  "We turned to imperial and proconsular machinery more than once. In 313 we petitioned Constantine. In 314 we appealed to him from the bishops at Arles. In 361"),
 ("We name these three turns.", "We name these turns."),
 ("The 313 petition arises alongside", "The 313 petition, with the appeal that followed Arles a year later, arises alongside"),
 ("Every one of the three instances is Documented", "Every one of these instances is Documented"),
 sources=[APP], note=APPN)
rec('don/doctrinal_witness/don.witness.refusal-and-recourse.md',
 ("But three times we went to that same power ourselves, when it served our case. Once we petitioned the emperor himself for a hearing. Once we asked",
  "But we went to that same power ourselves, when it served our case. We petitioned the emperor himself for a hearing. When the bishops at Arles ruled against us, we appealed from them to him. Once we asked"),
 ("We can show no account of how we explained those three times to ourselves.", "We can show no account of how we explained those times to ourselves."),
 ("and the three exceptions stand beside it.", "and the exceptions stand beside it."),
 ("'those three turns were not really us.'", "'those turns were not really us.'"),
 ("and three times we asked him to rule in our favor anyway.", "and more than once we asked him to rule in our favor anyway."),
 sources=[APP], note=APPN)
rec('don/doctrinal_witness/don.dw.the-emperor-and-the-church.md',
 ("and buried inside the walls because there was nowhere else and nobody to stop it.",
  "and buried inside the walls with their names set over them, so that no one should forget."),
 ("and both ruled against us, and we refused both. A council can rule, but a court convened, staffed and enforced by a power that has already decided which side is the church is not the church judging itself.",
  "and both ruled against us, and we refused both. After Arles we appealed to the emperor himself, and he judged against us too. Later we said it plainly. A court called and enforced by a power that has already decided which side is the church is not the church judging itself."),
 ("Three times we used the same machinery we denied had standing: when we asked Constantine for judges, when we asked a later emperor",
  "We used the same machinery we denied had standing: when we asked Constantine for judges, when we appealed to him from Arles, when we asked a later emperor"),
 ("- we rejected the Rome and Arles rulings on the ground that a court convened and enforced by a state that has already named the other side the church is not the church judging itself",
  "- we rejected the rulings of Rome and Arles. From Arles we appealed to the emperor himself. Later we held that a court the state calls and enforces is not the church judging itself"),
 ("we used the emperor's machinery three times ourselves. We did so in 313. We did so again", "we used the emperor's power ourselves. We did so in 313. We did so after Arles. We did so again"),
 ("- reading three separate appeals to imperial power", "- reading these separate appeals to imperial power"),
 ("and owned three recourses to imperial power.", "and owned their recourses to imperial power."),
 sources=[APP], note=APPN+f" Burial with names: Passio Donati VIII, {PL8}, lines 528-540: \"et illic ex titulationibus nominum persecutionis ... in finem memoria prorogatur\".")
rec('don/doctrinal_witness/don.witness.one-formation-aim.md',
 ("our councils received some Maximianist clergy back without washing or ordaining them again.", "some years after a council of ours condemned them, some Maximianist clergy were received back without being washed or ordained again."),
 ("The refusal we held as principle, we set aside three times when it served us.", "The refusal we held as principle, we set aside more than once when it served us."),
 ("We can show no account of how we explained this to ourselves.", "One of ours, Cresconius, said the council had given them time to come back."),
 ("turned to that emperor's own machinery three times, when it served our case.", "turned to that emperor's own machinery more than once, when it served our case."),
 note=f"Cresconius on the delay: Contra Cresconium III.15.18, {PL43}, lines 32955-32980. Appeal after Arles: {OP}, lines 7123-7139.")
rec('don/doctrinal_witness/don.dw.walking-to-one-font.md',
 ("And when a council of ours took back clergy it had condemned in the harshest words it owned, it took them back without repeating anything",
  "And when we took back clergy whom a council of ours had condemned in the harshest words it owned, we took them back without repeating anything"))
CRES="Cresconius, a Donatist layman, gave a reason, and Augustine quotes it: the council had allowed a term within which anyone who came back should be held innocent, so those men had never been cut off when they baptized. Augustine answers that Felicianus and Praetextatus came back long after the term, and that the sentence named them outright."
CRN=f"Contra Cresconium III.15.18, {PL43}, lines 32955-32980; the date of the reception, De gestis cum Emerito 9, lines 46466-46483."
rec('don/contested_claim/don.contested.ministerial-purity.md',
 ("At Bagai in 394 the same body that condemned the Maximianists in the imagery of shipwrecked corpses received Felicianus of Musti and Praetextatus of Assuris back into office without rebaptism and without reordination,",
  "At Bagai in 394 a council condemned the Maximianists in the imagery of shipwrecked corpses. Two or three years later the same communion received Felicianus of Musti and Praetextatus of Assuris back into office without rebaptism and without reordination,"),
 ("What this record cannot supply is any reasoning of this communion's own for holding the two together, because none survives; what it can say is that the gap was not hidden,",
  CRES+" What this record can say beyond that is that the gap was not hidden,"), note=CRN)
rec('don/contested_claim/don.contested.rebaptism-boundary.md',
 ("The Maximianist clergy condemned at Bagai in 394 were received back into office without repeated baptism", "Some of the Maximianist clergy condemned at Bagai in 394 were received back into office two or three years later without repeated baptism"),
 ("The rite's own councils suspended it for the Maximianist clergy without saying why, and nothing of that reasoning survives.",
  "The rite was not required of the returning Maximianist clergy or of those they had baptized. "+CRES),
 ('- "a claim that anyone can show the reasoning for suspending the rite for Maximianist clergy"', '- "a claim that no reason was given for sparing the Maximianist clergy, since Cresconius gave one and Augustine disputed it"'), note=CRN)
rec('don/doctrinal_witness/don.dw.hypocrites-and-those-who-left.md',
 ("Several of the letters end the same way. Let no one learn of it.", "Several of the letters say the same thing. Let no one learn of it."),
 ("and those are our founding bishops in their own hand, arranging for a true charge to go quiet.", "and those are our founding bishops, read out in court, arranging for a true charge to go quiet."),
 ("Our own texts do not argue where God was when suffering came to us. They tell it.", "Where was God when suffering came to us? Our own texts mostly tell what happened, and now and then they answer."),
 ("Nowhere in that letter does he explain why any of it was allowed. What he does instead, at the end, is turn",
  "He does say why it was allowed. The Lord let their dead bodies be troubled too, he writes, to add to their victory, so that his power could be seen in the dead as well as the living. Then, at the end, he turns"),
 ("to the people reading and tell them the two are waiting for them, and that they should hurry after them. That is the whole of the answer he gave.",
  "to the people reading and tells them the two are waiting for them, and that they should hurry after them. That is the answer he gave."),
 ("It was never a teaching about suffering that we worked out.", "The preacher of our yearly sermon asked it too. Why did God's great mercy not let everyone be killed that day? He left the reason to God. He said that God, who sees the heart, crowned them all. One of our bishops, Petilian, wrote that Christ told us to die for the faith and never to kill for it."),
 ("- 'our texts answer suffering by narration rather than by argument: what was done, and that the same may yet be asked of the reader, with no explanation of why it was permitted'",
  "- our texts mostly tell what we suffered. When they give a reason, they say God allows it, to crown the faithful and to show his power"),
 ("- we produced no worked-out teaching about suffering at all, and the nearest thing to one is a pastoral letter written to people who expected to be next",
  "- we wrote no treatise on suffering. We have a letter and a yearly sermon. We have Petilian's words too, that we may die for the faith and never kill for it"),
 ("- \"a claim that the Donatists worked out a teaching about suffering\"", "- \"a claim that the Donatists wrote a treatise on suffering\""),
 ("a bishop's letter narrating martyrdom without explaining it,", "a letter and a sermon that give reasons for martyrdom,"),
 sources=[('don.source.augustine-answer-to-petilian', f'II.88.192 and II.90.196, Petilian: "not any form of slaying, but one of dying only" -- {D}, lines 17530 and 17569')],
 note=f"Macrobius's reason: {PL8}, lines 1768-1778 (\"Hoc illis ad cumulos triumphorum providerat Dominus, ut ... in defunctis corporibus posset sicut et in vivis exhibere virtutem\"). The sermon's: same file, Passio Donati IX (\"Viderit enim cur non omnes permiserit summa pietas trucidari ... non sanguinem sed fidem credentium quaerit\").")
rec('don/doctrinal_witness/don.dw.what-belonging-cost.md',
 ("What we cannot give you is the smaller ledger: what belonging cost inside one family or one street. Whether a man lost his brother over which font he walked to. Whether a household split. Whether the neighbors stopped speaking. That much nobody among us wrote down, and the people who wrote about us were arguing with us and had no reason to.",
  "The smaller ledger is thinner: what belonging cost inside one family or one street. Nobody among us wrote it down. One man who wrote against us did. Augustine told our bishop at Hippo that husbands and wives agreed at home and were divided at the altar of Christ. Children lived in one house with their parents, he said, and did not share one house of God. He was pleading for peace when he wrote it, and he names no one. Whether the neighbors stopped speaking, we cannot tell you."),
 ("- most of the personal cost the question asks about - a household split, a brother lost over which font he walked to, neighbors who stopped speaking - is still nowhere recorded, and the legal record still cannot be transposed into a personal one",
  "- households divided at the altar are attested in one general sentence of Augustine's, addressed to a Donatist bishop; no single family is named, no Donatist tells it, and the legal record cannot be transposed into a personal one"),
 ("and by one count two hundred and seventy-nine of our bishops in another room seventeen years later,", "and most of the two hundred and seventy-nine on our list at Carthage seventeen years later,"),
 ("reaches only as far as grief after violence, not the different question of a household divided by the schism itself", "reaches only as far as grief after violence"),
 ('- "a claim that Donatist households are shown to have split by the schism"', '- "a claim about any one named household, since Augustine speaks of divided homes only in general"'),
 sources=[('don.source.augustine-donatist-correspondence', f'Letter XXXIII, section 5, to Proculeianus, Donatist bishop at Hippo: "Husbands and wives, agreeing together at the family hearth, are divided at the altar of Christ" -- {L}, lines 26119-26128')])
PET=('don.source.augustine-answer-to-petilian', f"Book II, Petilian's letter quoted chapter by chapter, with some of its longest runs of scripture at chapters 32-49 and 63-79 -- {D}, lines 16452-16877 and 17102-17336")
rec('don/doctrinal_witness/don.dw.how-we-read-and-heard.md',
 ("That is our reading in one exchange. We went", "That is our reading in one exchange. A letter of our bishop Petilian shows more. He quotes scripture on almost every page. He takes the Beatitudes one by one against our rivals. He hears our baptism in the psalm of the shepherd and the still waters. Even there he keeps to the same quarrel. We went"),
 ("- the one exchange that shows our bishops handling a text at length reaches this telling in the corpus's worst-damaged copy, so the sequence of verses is carried as reported and not as quotable wording",
  "- our bishops handle scripture at length in two places, the exchange of 411 and the letter of Petilian; the first is in a badly damaged copy, and the second is quoted piece by piece by the man answering it"),
 sources=[PET])
rec('don/doctrinal_witness/don.dw.the-test-we-took-from-the-text.md',
 ("The true church, we held, was the one being hated.", "The true church, we held, was the one being hated. Our bishop Petilian read the same way in his letter. \"Blessed are they which are persecuted,\" he quoted, and turned it on the men who persecuted us."),
 ("Whether the violence in those books troubled us, we cannot tell. Nobody among us left a line about it either way, and we would rather leave it open than answer it with someone else's words.",
  "Did the violence in those books trouble us? Petilian comes near it. Has God ordered the killing even of schismatics? he asked. God never took joy in human blood, he said, for he let even Cain live. Of the wars in the old books we can show you nothing."),
 ("- the whole description rests on one extended exchange preserved in a transcript, which is a narrow base for a claim about a community's habitual reading",
  "- the description rests on one exchange in a transcript and one bishop's letter quoted by his opponent, which is a narrow base for a claim about a community's habitual reading"),
 ("- nothing survives of what we thought about the violence in the scriptures, in either direction, and none is supplied here",
  "- Petilian argues from scripture that God does not want bloodshed; nothing is held on the wars of the Old Testament, and none is supplied here"),
 ('- "a claim about the whole community\'s habit of reading beyond the one 411 exchange"', '- "a claim about the whole community\'s habit of reading beyond the 411 exchange and Petilian\'s letter"'),
 sources=[PET, ('don.source.augustine-answer-to-petilian', f'II.72.159, II.86.188 and II.87.190 -- {D}, lines 17227, 17492 and 17504')])
CRF=("Cresconius, who was one of ours, said that our bishops had forbidden such deaths and condemned them in council.")
CRFN=f"Contra Cresconium III.49.54, {PL43}, lines 34476-34480: \"quod conciliis suis hoc vestri episcopi prohibuisse et damnasse se jactant, sicut ipse commemorasti\" (OCR corrected). Augustine reports it in order to say it did no good. The council acts are not known."
rec('don/doctrinal_witness/don.dw.not-a-death-wish.md',
 ("That accusation is real and we cannot dismiss it - but almost everything", "That accusation is real and we cannot dismiss it. "+CRF+" Augustine repeats that, and says it did no good. Almost everything"),
 ("- reading the martyr ideal as settled readiness rather than appetite is an interpretation of a genre and not a rule anyone among us set down",
  "- reading the martyr ideal as settled readiness rather than appetite is an interpretation of a genre; the nearest thing to a rule is the report that our bishops condemned self-sought deaths in council"),
 ('- "a claim that any Donatist set down a rule defining the martyr ideal, or that the martyr texts tell how Donatists actually behaved"',
  '- "a claim that the wording of the councils that condemned self-sought deaths is known, or that the martyr texts tell how Donatists actually behaved"'),
 note=CRFN)
rec('don/honest_limit/don.limit.fate-of-those-who-end-their-own-lives.md',
 ("In our words that I know, there is no teaching on it.", "We left no teaching on what becomes of them. "+CRF),
 ("They record no Donatist teaching on the fate of the dead.", "They record no Donatist teaching on the fate of the dead. One passage reports a Donatist rule about the act. Augustine tells Cresconius that the Donatist bishops boast of having forbidden and condemned it in their councils, as Cresconius himself had said (Contra Cresconium III.49.54, "+PL43+", lines 34476-34480)."),
 ("We give no teaching on the fate of a person who dies by suicide, and no verdict on any such person.", "We give no teaching on the fate of a person who dies by suicide, and no verdict on any such person; Donatist bishops are reported to have forbidden the act."),
 note="Safety-adjacent: the added sentence reports a prohibition and gives no verdict on any person. A Representative does not handle a person in danger; that stays with the Facilitator.")
rec('don/doctrinal_witness/don.dw.older-than-the-schism.md',
 ("We never argued that our practice came down from the apostles in an unbroken chain of custom. We argued something narrower and, we thought, harder to dodge: that it came down from Carthage.",
  "We did not claim an unbroken chain of custom from the apostles. We argued two things. One came from the apostles' own acts. Paul met men at Ephesus who had been washed with John's baptism, and he had them baptized again. Our bishop Petilian asked why he should not do the same for men guilty of sacrilege. The other came from Carthage."),
 ("Past that we cannot go. We cannot show you the apostles.", "Past that we have the story of Paul at Ephesus, and no line of custom to join the two."),
 ("so an apostolic claim is not available to us even if we had wanted to make one", "and Petilian's appeal to Paul at Ephesus is an argument from scripture, not a line of custom"),
 ("- we did not claim an unbroken apostolic pedigree for our practice; the claim we made was that it was the settled African position, ruled on by eighty-seven bishops under Cyprian half a century before the schism",
  "- we did not claim an unbroken line of custom from the apostles. We argued from what Paul did at Ephesus. We also said that eighty-seven African bishops had ruled our way under Cyprian, half a century before the split"),
 ("an African rather than apostolic pedigree, while conceding", "and Petilian argued it from Paul at Ephesus, while conceding"),
 ('- "a claim that Donatists asserted an apostolic pedigree for their practice"', '- "a claim that Donatists showed an unbroken line of custom from the apostles"'),
 sources=[('don.source.augustine-answer-to-petilian', f"II.34.79 and II.37.85, Petilian's argument from Acts 19 -- {D}, lines 16541 and 16586-16592")])
TY=[('don.source.tyconius-liber-regularum', 'Rule III, De promissis et lege: no one is justified by works of the law; grace alone, through faith, sets free -- cic/texts/tyconius_liber-regularum_burkitt1894.txt, lines 7371-7383, 7571-7586 and 7938-7962')]
rec('don/honest_limit/don.limit.questions-we-never-argued.md',
 (whole('don/honest_limit/don.limit.questions-we-never-argued.md','statement','why_sources').rstrip('\n'),
  'statement: '+F('''
You have asked us three questions. Two of them we never argued. We held one creed with the church we fought, and the split was never about God or the bread. It was about whose hand may give what the church gives.

So we wrote no book that I can show you on whether a baby is born guilty. We wrote none on what the bread becomes. We did share the cup. Our enemies accuse us of breaking the other church's chalices and throwing its bread to the dogs. Our bishop Petilian told them that a sinner's sacrifice is worth nothing. That is all about the priest, not about the bread.

On faith set against works, one of us did write. Tyconius gave it the third of his seven rules. No one is ever made righteous by the works of the law, he said. Only grace, through faith, sets a captive free. He was the man our own bishop told to stop, and for another reason. We cannot tell you how many of us thought as he did.''')),
 ("and never once have to correct a Donatist position on original sin, on the eucharistic elements, or on justification - because none was on offer to correct.",
  "and never once have to correct a Donatist position on original sin or on the eucharistic elements. On faith and works a Donatist text does exist: Tyconius, Book of Rules, Rule III, argues at length that no one is justified by works of the law and that grace alone, through faith, frees. It is one man's teaching, and Augustine later used it and judged it incomplete."),
 ("nothing of theirs on inherited guilt, the bread, or faith against works can be shown.", "nothing of theirs on inherited guilt or the bread can be shown, and on faith against works only Tyconius's third rule."),
 ('- "a claim that Donatists held a distinctive position on inherited guilt, the eucharistic bread, or faith against works"', '- "a claim that Donatists held a distinctive position on inherited guilt or the eucharistic bread"\n    - "a claim that Tyconius on faith and works speaks for the whole communion"'),
 sources=TY, note=f"Chalices and the Eucharist: Optatus II.19 and VI.2, {OP}, lines 1121-1123 and 4492-4494. Petilian on sacrifice: II.52.119, {D}, line 16922.")
rec('don/honest_limit/don.limit.doubt-and-reception.md',
 ("What a believer felt who wavered, who feared, or who quietly drifted back to the rival church -- none of that is in our own words anywhere. Nor can I tell you how our own people received the ruling against us at Carthage in 411, or the day the Vandals took Carthage from the empire that had so long ruled against us. Those days happened. What they felt like from inside, no word of ours says.",
  "What a believer felt who wavered or feared, no one of ours wrote down. Augustine tells what some said after the laws had pushed them into his church. We already knew this was true, some said, but old custom held us. We thought it did not matter where we kept the faith of Christ, said others. He had good reason to repeat it, and they had good reason to say it. After the ruling at Carthage in 411, he says, our bishops told the people that the judge had been bribed and had given his sentence by night. That is how our leaders took it, as an enemy tells it. How the people took it, I cannot tell you. Of the day the Vandals took Carthage, we have no word at all."),
 ("''is not recoverable from surviving sources'' at Forces 3A-1, 3A-2, 3B-1, and 3B-2", "''is not recoverable from surviving sources'' at Forces 3A-1, 3A-2, 3B-1, and 3B-2 (two hostile reports qualify this: Augustine, Letter XCIII.17-18, on what converts said, and Ad Donatistas post collationem 1.1 and following, on what the Donatist bishops told their people about the 411 sentence)"),
 ("No Donatist text keeps what wavering believers felt, or how people received the 411 ruling and the Vandal conquest.", "No Donatist text keeps what wavering believers felt or how the 411 ruling was received; Augustine reports what converts said and that Donatist bishops called the judge bribed."),
 ('- "a claim that anyone can show the community\'s own reception of the 411 verdict"', '- "a claim that Augustine\'s report of the bishops\' answer to the 411 verdict is a neutral one"'),
 note=f"Letter XCIII: {L}, lines 38270-38305. The bribe and the night sentence: {PL43}, lines 42990-43005, 43798-43806 and 44050-44060.")
rec('don/honest_limit/don.limit.bagai-violence-no-account.md',
 ("I cannot tell you our own side of any of them. I can show you no account from inside our own communion, answering these charges in our own words. I will not build you one out of what is not there.'",
  "I can show you no answer of ours to any one of them. Our bishop Petilian did write, about the year 400, that it was far from our conscience to force anyone into our faith. Augustine answered him with charges like these. I cannot settle that quarrel for you, and I will not build you an answer out of what is not there.'"),
 ("and none is supplied.", "and none is supplied; Petilian made only a general denial of forcing anyone."),
 sources=[('don.source.augustine-answer-to-petilian', f'II.83.183-84.184, Petilian: "far be it from our conscience to compel any one to embrace our faith", with Augustine\'s answer -- {D}, lines 17417-17440')])
rec('don/doctrinal_witness/don.dw.the-word-catholic-and-no-door-today.md',
 ("- the counter-pun on catholicus reaches this telling through a modern editor's annotation of a sermon whose own full Latin has not been read here, and is attributed to that editor rather than voiced as ours",
  f"- the counter-pun on the word catholic is in the Latin of our own sermon, the Passio Donati, chapter XII; the text is a rough scan of an early edition"),
 ('- "a claim that the pun on catholicus comes from more than a single report"', '- "a claim that the pun on catholicus comes from more than one sermon"'),
 note=f"{PL8}, lines 645-652: \"Nam et hoc ad injuriam magnopere procuravit nominis inimicus, ut eam vulgo dici fecisset catholicam, ubi impune committitur quicquid publico jure damnatur\" (OCR corrected).")
# lpc
MAX=('lpc.source.augustine-general-correspondence', f'Letter XVI, from Maximus of Madaura to Augustine (about 390): martyrs honored above the gods, crowds at tombs, a God worshipped "in secret places" -- {L}, lines 23369-23433')
rec('lpc/honest_limit/lpc.limit.the-outsiders-own-view.md',
 ("Were we really hiding in catacombs, and what would an outsider have found strangest about us? On these two, I cannot answer from inside our own writings.",
  "Were we really hiding in catacombs? I cannot answer that from our own writings. What would an outsider have found strangest about us? One told Augustine plainly. Maximus, an old pagan teacher at Madaura, wrote to him about the year 390. He could not bear to see dead men with ugly names honored above Jupiter. He called the crowds at the martyrs' tombs fools. And he asked who this God was whom we \"pretend to see present\" among us \"in secret places,\" when his people worshipped in open day. That is one man's letter, and we have it whole."),
 ("- a claim that we have an outsider's own words", "- a claim that Maximus speaks for every outsider"),
 ("Our writings cannot say if Christians hid in catacombs or what outsiders thought odd.", "Our writings cannot say if Christians hid in catacombs; one pagan teacher's letter tells Augustine what offended him."),
 ("neither states a position on catacombs or an outsider''s own strangeness-perception.", "neither states a position on catacombs. An outsider''s own view is in Augustine''s correspondence: Letter XVI from Maximus of Madaura, and later letters from Nectarius of Calama (XC, CIII)."),
 sources=[MAX])
rec('lpc/doctrinal_witness/lpc.witness.blamed-for-the-worlds-troubles.md',
 ("We still cannot tell you what an outsider would have found strangest about us, in his own voice.", "For an outsider in his own voice, we have a letter that Maximus, a pagan teacher at Madaura, wrote to Augustine about 390."),
 ('- "a claim about what an outsider found strangest about them"', '- "a claim that this charge is what every outsider found strangest about them"'),
 sources=[MAX])
CEL=('lpc.source.cyprian-epistles', f'Epistle XX (Celerinus to Lucian), section 2: "weeping day and night, have spent the days in tears, in sackcloth, and ashes" -- {A}, lines 30569-30590')
rec('lpc/honest_limit/lpc.limit.ordinary-interior-life.md',
 ("There is one real exception, and it is not really ordinary. Augustine's own Confessions", "There are two real exceptions, and neither is quite ordinary. In 250 Celerinus wrote to a friend in prison about his sister, who had sacrificed. He was a believer who had confessed Christ, and he held no office yet. He spent the days of Easter in tears, he said, \"weeping day and night.\" The other is Augustine. His own Confessions"),
 ("Both of our own voices are otherwise bishops.", "Almost all our other voices are bishops."),
 ("and that -- with this one exception -- is still not ours to give you.", "and that -- with these two exceptions -- is still not ours to give you."),
 ("Every text in this world''s own Native corpus is authored by Cyprian or Augustine, addressed either to fellow clergy or to a congregation being taught or corrected -- almost never a first-person account by a believer of their own experience. One real exception exists: Confessions IX.vi.14,",
  "Most texts in this world''s own Native corpus are by Cyprian or Augustine, addressed either to fellow clergy or to a congregation being taught or corrected -- almost never a first-person account by a believer of their own experience. Two exceptions are used here. Epistle XX in the Cyprian collection is a letter from Celerinus, a confessor not yet ordained, on his grief for his lapsed sister. The other is Confessions IX.vi.14,"),
 sources=[CEL])
rec('lpc/honest_limit/lpc.limit.apostolic-origin-undefended.md',
 ("Neither of them traces catechesis, the road back, or the teaching before the water to the apostles by name. That gap is real.",
  "The yearly feasts of the Lord's passion, his rising and his going up, he says, were set up either by the apostles or by great councils. For the teaching before the water he pointed to Peter. The three thousand were baptized in one day, but Peter first told them, at length, to leave this crooked age. So people coming to baptism must hear how to live as well as what to believe. Neither of them traces the road back to the apostles by name. That gap is real."),
 ("Two of our practices, infant baptism and the refusal to rebaptize, Augustine traces to the apostles by name.", "Two of our practices, infant baptism and the refusal to rebaptize, Augustine traces to the apostles outright."),
 ('- "a claim that catechesis, the road back or teaching before the water is traced to the apostles"', '- "a claim that the road back is traced to the apostles"\n    - "a claim that Augustine traces the whole order of catechesis to the apostles, when he argues from Peter\'s example"'),
 sources=[('lpc.source.augustine-general-correspondence', f'Letter LIV (to Januarius), section 1, on the yearly feasts -- {L}, lines 29892-29901')],
 note="Teaching before baptism: Augustine, De fide et operibus 8.13, cic/texts/augustine_de-fide-et-operibus-lat_zycha1900-csel41-tei.txt, lines 696-789 (Acts 2:37-41).")
BAR='cic/texts/bardenhewer_geschichte-altkirchlichen-literatur-band2-cyprian-slice-deu_2e-aufl1914.txt'
rec('lpc/contested_claim/lpc.contested.de-unitate-recensions.md',
 ("Chapman's own foundational study (1902-03) first identified and argued the interpolation thesis at length, but the question he opened has not, on this world's own Registry's own account, been closed by scholarly consensus in the seven decades since -- van den Eynde's 1933 restatement",
  "The interpolation view was the older one, held by Hartel, Cyprian's editor. Chapman's study (1902-03) argued against it and concluded that Cyprian himself wrote the second version. Bardenhewer (1914) calls that reading almost generally accepted by then. Koch opposed it. Van den Eynde's 1933 restatement"),
 ("the foundational 1902-03 study first identifying and arguing the two-recension interpolation thesis", "the 1902-03 study arguing that the second version is not an interpolation but Cyprian''s own later revision"),
 sources=[('lpc.source.bardenhewer-geschichte-altkirchliche-literatur-band2', f'on De unitate 4: Chapman became convinced that it is not an interpolation but a new version by Cyprian himself -- {BAR}, lines 1124-1181')] if (ROOT/'records/lpc/source/lpc.source.bardenhewer-geschichte-altkirchliche-literatur-band2.md').exists() else (),
 note=f"Chapman's position as reported by Bardenhewer, {BAR}, lines 1124-1181 (\"dass es sich nicht um eine Interpolation, sondern um eine von Cyprian selbst herruehrende neue Redaktion handle\"). Chapman's article itself is not in the Library and was not opened.")
P5='cic/texts/npnf105_augustine-anti-pelagian-writings.xml'
rec('lpc/contested_claim/lpc.contested.grace-pelagius-characterization.md',
 ("On that reading, Pelagius held that a believer can keep God's commands by their own effort. They need no help.",
  "On that reading, Pelagius held that a believer can keep God's commands by the power God gave our nature. What he called grace was that power, with the law, Christ's example and forgiveness, and not an inner help to will and do the good."),
 ("and no Pelagian first-person answer survives in this world's own Native record to check that characterization against.",
  "and that corpus itself carries Pelagius's own words against the plainest form of the charge. Asked in Palestine, he anathematized anyone who says that God's grace is not necessary for every moment and every act. Augustine quotes that, and answers that Pelagius meant something less by grace. Pelagius's own letter to Demetrias is also in the Library and has not been weighed here."),
 note=f"The anathema: On the Grace of Christ I.2.2, {P5}, lines 10648-10661. Letter to Demetrias: cic/texts/pelagius_epistula-ad-demetriadem-lat_migne.txt.")
# gallic
GB='cic/texts/augustine_epistulae-critical_goldbacher-csel57-pars4.txt'; P33='cic/texts/augustine_epistulae-maurist-order-lat_migne-pl33.txt'
EPN=f"The letters of Prosper and Hilary (Epp. 225 and 226) are in the Library in Latin twice: {P33}, lines 73480-73960, and {GB}, lines 16888-17850. They are absent only from the English volume (npnf101). Celestine's letter to the bishops of Gaul is in cic/texts/mansi_sacrorum-conciliorum-collectio-tomus-4-410-431-lat_welter-facsimile1901.txt, from line 45545, and in cic/texts/facundus-ferrandus-caesarius-dionysius-pl67-lat_migne1865.txt, lines 21219-21281."
rec('gallic/contested_claim/gallic.contested.beginning-of-good-will.md',
 ("Augustine's own statement of what the brethren hold - \"faith itself of ourselves, but ... its increase is of God\" - is his characterization of a report by Prosper and Hilary whose own letters (Epp. 225-226) are absent from this library. The summary the claim rests on reaches this record at two removes and on one side.",
  "Augustine's own statement of what the brethren hold - \"faith itself of ourselves, but ... its increase is of God\" - rests on the letters Prosper and Hilary sent him (Epp. 225-226), which are in the Library in Latin. Prosper says the brethren want obedience to come before grace, so that the beginning of salvation is from the one who is saved (225.6). Hilary says they grant that no one can begin or finish a good work alone, but do not count the frightened wish to be healed as a work (226.2). Neither letter names Cassian. Both writers were asking for help against the men they describe."),
 sources=[('gallic.source.prosper-aquitaine-ep-225' if (ROOT/'records/gallic/source/gallic.source.prosper-aquitaine-ep-225.md').exists() else 'gallic.source.augustine-letters-221-226-absence', f"Epp. 225.6 and 226.2 read in Latin -- {P33}, lines 73480-73960")], note=EPN)
rec('gallic/contested_claim/gallic.contested.who-holds-antiquity.md',
 ("(obstinationem suam vetustate defendunt, Ep. 225 - the letter itself unvendored, the phrase known here only as Heurtley's Latin quotation)",
  "(obstinationem suam vetustate defendunt, Ep. 225.3 - read in the Latin). His complaint in the same sentence is that they say no churchman ever understood Paul as Augustine does"),
 ("because the reporters' letters are not in this library, Celestine's letter reaches this record as editorial paraphrase and Vincent's own quotation, and the Commonitory's fuller applications were lost with its second book.",
  "because each side claimed it in letters written to win, Celestine's own letter names no doctrine of theirs when it says \"if the case be so\", and the Commonitory's fuller applications were lost with its second book."),
 note=EPN)
# ---------------------------------------------------------------- fourth batch: don forces, gravities, terms, demonstrations, core
G11='cic/texts/pl11-zeno-optatus-collatio-carthaginiensis_migne.txt'
JAN=('don.source.gesta-collationis-carthaginiensis-411', f"act III.258, the letter of Januarianus and the other Donatist bishops, read out on the third day: a defence of their case from scripture, with a list of those who had persecuted them -- {G11}, lines 129601-130040; a cleaner extract is quoted in {PL8}, lines 230-240")
JANN=f"The letter opens \"Januarianus et caeteri episcopi veritatis catholicae, quae persecutionem patitur, non quae facit\" (OCR corrected). It names Leontius, Ursatius, Macarius, Paulus, Taurinus and Romanus as persecutors. The scan is very poor; it was read for its shape, its opening and its list, not word by word."
W270=('don.source.augustine-donatist-correspondence', f'Letter XCIII, section 43: Tyconius on a council of 270 Donatist bishops at Carthage, which let traditors be received without baptism if they refused it, and on Donatus keeping communion with bishops who did so -- {L}, lines 39045-39072')
W270N="Augustine says the council is known only from Tyconius, and that Parmenian did not deny it. Tyconius said men were still alive who knew it was true."
T270="Tyconius, who was one of ours, tells of an early council at Carthage. Two hundred and seventy of our bishops sat for seventy-five days. They agreed to take traditors into communion even if they would not be baptized. He says some of our bishops did so for forty years, and Donatus stayed in communion with them."
def redo(path, a, b):
    s,src0,n0=C[path]; hit=[i for i,x in enumerate(s) if a in x[1]]; assert len(hit)==1,(path,a[:50],len(hit))
    s=list(s); i=hit[0]; s[i]=(s[i][0], s[i][1].replace(a,b)); C[path]=(tuple(s),src0,n0)
def addsrc(path,*x): s,src0,n0=C[path]; C[path]=(s,list(src0)+list(x),n0)
q='don/honest_limit/don.limit.doubt-and-reception.md'
redo(q,"After the ruling at Carthage in 411, he says, our bishops told the people that the judge","One of us did speak of the ruling at Carthage in 411. Seven years later Augustine asked our bishop Emeritus about it in public. \"The acts show whether I was beaten or won,\" he said, \"whether I was beaten by the truth or crushed by power.\" Then he would say no more. Augustine says too that our bishops told their people that the judge")
redo(q,"and that Donatist bishops called the judge bribed.","and that Donatist bishops called the judge bribed; one answer by Emeritus in 418 was taken down.")
q='don/doctrinal_witness/don.dw.how-we-read-and-heard.md'
redo(q,"Even there he keeps to the same quarrel. We went","Even there he keeps to the same quarrel. So does the long letter our bishops had read out at Carthage in 411. It runs from text to text to show that the church must be pure. We went")
redo(q,"in two places, the exchange of 411 and the letter of Petilian; the first is in a badly damaged copy, and the second is quoted piece by piece by the man answering it","in the acts of 411, in debate and in their own letter, and in the letter of Petilian; the acts are in a badly damaged copy, and Petilian is quoted piece by piece by the man answering him")
addsrc(q,JAN)
q='don/contested_claim/don.contested.refusal-of-imperial-legitimacy.md'
redo(q,"The refusal of the chairs had its own stated reason, that Christ had stood before the governor.","The refusal of the chairs had its own stated reasons. Petilian said that Christ had stood before the governor, and Augustine reports that the Donatists also cited the psalm that forbids sitting with the wicked (Breviculus III.9.18).")
more(q,("No Donatist-authored account of any of this survives - no chronicle of Arles, no administrative record of the Macarian repression, no reception of the 411 verdict in this communion's own words.",
 "Little Donatist-authored account of any of this survives. There is no chronicle of Arles and no administrative record of the Macarian repression. There is a long letter of defence by Januarianus and the other bishops, read into the acts of 411 (III.258), and one answer by Emeritus in 418 on whether he had been beaten by truth or crushed by power."),sources=[JAN])
more('don/contested_claim/don.contested.refusal-against-recourse.md',
 ("There is no Donatist chronicle, administrative record, or documentary self-defense of any of these acts, so nothing in the record shows",
  "There is no Donatist chronicle or administrative record of any of these acts, and the bishops' letter of defence in the acts of 411 (III.258) has not been read closely for it, so nothing yet read shows"))
more('don/contested_claim/don.contested.parallel-hierarchy.md',
 ("And the catholicity argument was never answered on its own terms in any surviving text of this communion's own.",
  "And the argument about the worldwide church was answered, in this communion's own words, by the bishops' letter read at Carthage in 411. It says the scriptures foretell a church holy and without stain everywhere. That answer turns the question from where the church is to what it is."),
 ("this communion's answer to it was procedural rather than substantive.", "this communion's first answer to it was procedural. A longer answer from scripture came in the bishops' letter on the third day (III.258)."),
 ("No vendored source gives this communion's own everyday self-naming in its own words - what Augustine actually calls them, and in which contexts, remains an open question.",
  "This communion's own formal name for itself is on the record. Its bishops wrote in 411 as \"bishops of the catholic truth, which suffers persecution and does not inflict it\" (Gesta III.258). What ordinary members called themselves is not known."),
 sources=[JAN])
more('don/contested_claim/don.contested.rebaptism-boundary.md',
 ("The bare practice is not in dispute and this record does not pretend it is contested ground: it is attested",
  "The bare practice is not in dispute, but its place in the first decades is. Tyconius told of a council of 270 Donatist bishops at Carthage that let traditors be received without baptism, and of Mauretanian bishops who did so until the time of Macarius (Augustine, Letter 93.43). The practice is attested"),
 sources=[W270])
more('don/contested_claim/don.contested.ministerial-purity.md',
 ("The doctrine's own councils did not apply it to themselves.", "The doctrine was not always applied. Tyconius told of an early council of 270 Donatist bishops that let traditors into communion without baptism (Augustine, Letter 93.43)."),
 sources=[W270])
rec('don/world_core/don.core.donatism.md',
 ("The first is the empire-wide Diocletianic persecution, suffered alongside the eventual rival before the schism existed. It supplies the traditio accusation that the whole doctrinal argument stands on. The second is the later Macarian repression of 347-348, suffered at that same rival's own instigation. It supplies the named martyrs actually commemorated.",
  "The first is the empire-wide Diocletianic persecution, suffered alongside the eventual rival before the schism existed. It supplies the traditio accusation that the whole doctrinal argument stands on. The second kind came after the split and was blamed on that same rival. It came more than once. Leontius and Ursatius led one early repression, and its dead were remembered each March. The Macarian repression of 347-348 is the best known. In 411 our bishops named six such persecutors. These repressions supply the martyrs actually commemorated."),
 ("That is exactly why the refusal is held with three specific pragmatic exceptions, rather than as absolute purity of principle. They are the 313 appeal to Constantine and the 361 petition to Julian. The third is the 390s invocation",
  "That is exactly why the refusal is held with pragmatic exceptions, rather than as absolute purity of principle. They are the 313 appeal to Constantine, the second appeal to him after Arles, and the 361 petition to Julian. The last is the 390s invocation"),
 ("Last, no Donatist-written account of the outside forces on this world can be shown. We have no Donatist chronicle of Arles. We have no official Donatist account of the Macarian repression. There is only the martyr-cult narrative that answered it.",
  "Last, Donatist writing on the outside forces is thin. We have no Donatist chronicle of Arles. We have no official Donatist account of the Macarian repression. There are the martyr narratives. There is also the long letter of defence our bishops had read out at Carthage in 411."),
 ("The 411 conference transcript also holds Donatist bishops' own words. No adversary picked them out for refutation. Every one is short or occasional beside the vast opposing corpus.",
  "The 411 conference transcript also holds Donatist bishops' own words, and one long letter by them (III.258). No adversary picked them out for refutation. All of them are few beside the vast opposing corpus."),
 ("This communion turned to the power of emperors and proconsuls at three points: 313, 361 and the 390s. The last turn", "This communion turned to the power of emperors and proconsuls at several points: 313, after Arles in 314, 361 and the 390s. The last turn"),
 ("Its councils also took back Maximianist clergy.", "Some years after its council condemned them, it also took back Maximianist clergy."),
 ("No Donatist chronicle, administrative paper, or written self-defense of these events can be shown - only the martyr-cult narrative response.",
  "No Donatist chronicle or administrative paper on these events can be shown. There are the martyr narratives, and the letter of defence by Januarianus and the other bishops in the acts of 411."),
 sources=[JAN], note=JANN+f" Appeal after Arles: {OP}, lines 7123-7139.")
WHY="Now and then our own people said why they wrote. The preacher of the yearly sermon says these things are written down and read out each year to honor the martyrs and to build up believers. He adds that sly tricks should be written down too, to warn plain people. The writer of the Passio Marculi says such accounts are read in church to stir courage. How they thought their books would last, they do not say."
WHYN=f"Passio Donati I, {PL8}, lines 246-250 (\"in honorem martyrum et aedificationem credentium anniversaria solemnitate leguntur\"); Passio Marculi, same file, lines 878-885 (\"ad incentivum virtutis et laudis Ecclesiae semper auribus recitantur\"). OCR corrected."
rec('don/force/don.force.transmission-hostile-manuscript-tradition.md',
 ("What survives is only the martyr cult's narrative response to that repression. This is a genuine absence, not a silence we have filled. We cannot know what this world thought it was doing when it produced its texts. Its own view of how they would or would not survive cannot be recovered from what remains.",
  "What survives is the martyr narratives, and a long letter of defence that Donatist bishops had read out at Carthage in 411. "+WHY),
 sources=[JAN], note=WHYN+" "+JANN)
rec('don/force/don.force.transmission-through-hostile-hands.md',
 ("What survives is only the martyr cult's narrative response to that repression. This is a genuine absence, not a silence we have filled. We cannot know what this world thought it was doing when it produced its texts. Its own view of how they would or would not survive cannot be recovered from what remains.",
  "What survives is the martyr narratives, and a long letter of defence that Donatist bishops had read out at Carthage in 411. "+WHY),
 ("Its record does not show its own people reflecting on it directly.", "Its record shows little of its own people reflecting on it."),
 sources=[JAN], note=WHYN+" "+JANN)
rec('don/doctrinal_witness/don.dw.written-by-our-opponents.md',
 ("Add to that the transcript of the great conference, where a notary took our bishops down verbatim with no adversary choosing which words to keep.",
  "Add to that the transcript of the great conference, where a notary took our bishops down verbatim with no adversary choosing which words to keep. In it stands the longest thing we wrote together, a letter our bishops had read out in their own defence. They called themselves bishops of the catholic truth, which suffers persecution and does not inflict it."),
 ("Our own account of any of the councils that judged us.", "Our own account of Rome and Arles."),
 sources=[JAN], note=JANN)
EM="We can read what one of them said of the ruling, seven years later. At Caesarea in 418 Augustine asked Emeritus about it. The acts show whether I was beaten or won, he answered, whether I was beaten by the truth or crushed by power. How our people at home received it, we know only from Augustine, who says our bishops told them the judge had been bribed."
EMN=f"The numbered acts break off before the sentence (don.story.conference-of-carthage-411), so no words on the verdict are in them. Emeritus in 418: De gestis cum Emerito 3, {PL43}, lines 46172-46174. The bribe: Ad Donatistas post collationem 1.1, lines 42990-43005. Count: {PL43}, lines 40870-40925."
rec('don/force/don.force.conference-of-411-verdict.md',
 ("It seated 279 Donatist bishops against 286 Catholic bishops.", "Our list held 279 names, against 286 Catholic bishops."),
 ("Their words on the verdict itself can be read. We cannot say how our people at home received it.", "The acts stop before the sentence. "+EM),
 ("- 279 Donatist against 286 Catholic bishops seated, Marcellinus presiding,", "- 279 Donatist names against 286 Catholic bishops, Marcellinus presiding,"), note=EMN)
rec('don/force/don.force.conference-of-carthage-verdict.md',
 ("It seated 279 Donatist bishops against 286 Catholic bishops.", "The Donatist list held 279 names, against 286 Catholic bishops."),
 ("We can read their words on the verdict directly. We cannot say how ordinary Donatists back home took it.", "The acts stop before the sentence. "+EM),
 ("- 279 Donatist against 286 Catholic bishops seated", "- 279 Donatist names against 286 Catholic bishops"), note=EMN)
rec('don/force/don.force.cyprianic-rigorist-inheritance.md',
 ("What changed was the pressure, as persecution sharpened the old conviction to answer a question Cyprian never had to ask. What happens when the minister who baptizes has himself handed over the scriptures?",
  "Cyprian had faced something close to our own question. Two bishops in Spain had fallen in persecution. He told their people to leave them. No one could stay clean, he wrote, while sharing in the sacrifice of a priest who was a sinner. Persecution then put the question to us in a new form. What happens when the minister who baptizes has himself handed over the scriptures?"),
 sources=[('don.source.cyprian-epistles', f'Epistle LXVII (Oxford 67), sections 2-3, on Basilides and Martialis: "Nor let the people flatter themselves that they can be free from the contagion of sin, while communicating with a priest who is a sinner" -- {A}, lines 37462-37513')])
for p_ in ('don/force/don.force.sustained-purity-and-rebaptism.md','don/force/don.force.sustained-purity-rebaptism-practice.md'):
    rec(p_, ("It was a contested pattern the whole time.", "It was a contested pattern the whole time, and at first not every one of us kept it. "+T270), sources=[W270], note=W270N)
rec('don/gravity/don.gravity.ministerial-purity.md',
 ("It held from our beginning through the conference of 411.", "It held from our beginning through the conference of 411, though not everywhere at first. "+T270), sources=[W270], note=W270N)
for p_ in ('don/gravity/don.gravity.rebaptism-boundary-marking.md','don/gravity/don.gravity.rebaptism-boundary.md'):
    rec(p_, ("It held from our beginning through "+("411." if 'marking' in p_ else "that conference."), "It was the settled rule by the time of that conference. At first it was not kept everywhere. "+T270), sources=[W270], note=W270N)
rec('don/term/don.term.rebaptism.md',
 ("Its one recorded internal exception is the Maximianist clergy, received back without repeating either rite.",
  "Two internal exceptions are recorded. One is the Maximianist clergy, received back without repeating either rite. The other is earlier. Tyconius told of a council of 270 Donatist bishops that let traditors be received without baptism, and of Mauretanian bishops who did so until the time of Macarius (Augustine, Letter 93.43)."),
 sources=[W270], note=W270N)
rec('don/term/don.term.concilium.md',
 ("condemned that election in 394 and later received his clergy back.", "condemned that election in 394; some of his clergy were received back two or three years later."),
 ("Beyond that the conciliar life of this church is invisible: no acta of its own survive, so how often it met, how it deliberated, and what else it decided are not recoverable from the vendored corpus.",
  "Beyond that there are glimpses. Augustine preserves the letter the Cebarsussi council sent out against Primian. Tyconius told of a council of 270 bishops at Carthage that sat for seventy-five days and let traditors be received without baptism (Augustine, Letter 93.43). Cresconius said that councils had forbidden self-sought deaths (Contra Cresconium III.49.54). No full acts survive."),
 sources=[W270], note=f"The Cebarsussi letter: cic/texts/augustine_enarrationes-in-psalmos-lat_migne-pl36-37.txt, lines 28049-28130 (on Psalm 36, sermon 2).")
OG="Augustine says it was not our choice alone. Optatus, our bishop at Thamugadi, he writes, had the soldiers of Count Gildo behind him. The people of Musti and Assuris were afraid of them, and they pressed their own bishops to come back. When our people were asked about it, some said, Optatus wanted this, Optatus did this."
OGN=f"Contra Cresconium III.60.66 and IV.25.32, {PL43}, lines 34914-34932 and 37192-37206 (\"Optatus hoc voluit, Optatus hoc fecit\"). Gildo held imperial command in Africa."
for p_ in ('don/gravity/don.gravity.rigor-against-reception.md','don/gravity/don.gravity.purity-rigor-vs-institutional-reception.md'):
    rec(p_, ("The strain came from inside our councils. No outside force caused it.", OG),
     ('- "a claim that the tension was driven by an outside imperial force"', '- "a claim that the reception was free of force, or that the emperor\'s policy drove it, when the soldiers stood behind a Donatist bishop, Optatus of Thamugadi"'),
     sources=[('don.source.augustine-contra-cresconium', f'III.60.66 and IV.25.32, the towns\' fear of Gildo\'s soldiers -- {PL43}, lines 34914-34932 and 37192-37206')], note=OGN)
rec('don/term/don.term.martyr-martyrdom.md',
 ("The imperial commissioners Paul and Macarius came in 347-348 to enforce unity across Africa. A bishop of Sicilibba was gravely wounded; the bishop of Advocata was killed with many of his faithful and buried near the altar; Marculus, Isaac and Maximianus died in the same repression.",
  "Two repressions supplied the best-known dead. In the earlier one, under the count Leontius and the duke Ursatius, with Caecilian blamed for it, a tribune''s sword grazed the throat of a bishop of Sicilibba, and the bishop of Advocata was killed with many of the faithful in a basilica at Carthage. In 347-348 the commissioners Paul and Macarius came to enforce unity across Africa, and Marculus, Isaac and Maximianus died."),
 ("Two persecutions are held distinct in memory: the Diocletianic one, suffered alongside the eventual rival, and the Macarian one, suffered at that rival''s instigation.",
  "The Diocletianic persecution, suffered alongside the eventual rival, is held apart from the later ones, suffered at that rival''s instigation."),
 note=f"Leontius, Ursatius and Caecilian: Passio Donati II, {PL8}, lines 325-332. The sword \"did not go in, but pricked\" (chapter VII).")
rec('don/term/don.term.persecutio.md',
 ("We held two persecutions in memory, and we did not let them blur into one. The first came from the empire, and our eventual rival suffered it beside us. The second came at that rival's own urging, through the emperor whose favor they had and we did not.",
  "We kept two kinds of persecution apart. The first came from the empire, and our eventual rival suffered it beside us. The others came after the split, at that rival's own urging, through the emperor whose favor they had and we did not. In 411 our bishops could list six men who had led them, from Leontius to Macarius and after."),
 ("The Macarian repression of 347-348, when the commissioners Paul and Macarius came to enforce unity, was suffered by this communion specifically and at the rival's instigation.",
  "The repressions after the split were suffered by this communion specifically and at the rival's instigation, one under Leontius and Ursatius, and the Macarian one of 347-348, when the commissioners Paul and Macarius came to enforce unity."),
 sources=[JAN], note=JANN)
rec('don/term/don.term.episcopus.md',
 ("At the great Conference at Carthage, 279 of our bishops sat facing 286 of theirs.", "At the great Conference at Carthage our list held 279 names, against 286 of theirs. Our men stood, for we would not sit."),
 ("Where our rival had a bishop, so did we. Two men claimed one office over one city.", "In town after town our rival had a bishop, and so did we. Two men claimed one office over one city."),
 ("Not one office per see but two, from Carthage down to the smallest town.", "In many places there was not one office per see but two, from Carthage down to small towns. In others one side had no bishop, as the roll-call of 411 shows."),
 ("condemned him and later received his clergy back without repeating ordination or baptism.", "condemned him; some of his clergy were received back two or three years later without repeating ordination or baptism."),
 ("the 411 Conference -- 279 Donatist against 286 Catholic bishops seated", "the 411 Conference -- 279 Donatist names against 286 Catholic bishops"),
 ("the 411 Conference''s own acts record the seated counts precisely.", "the counts of 411 are on record.") ,
 note=CSRC+f" One-bishop towns in the roll: {G11}, lines 121350-121375 (\"Non habemus\"; \"Catholica est omnis\").")
rec('don/term/don.term.primas.md',
 ("So there were two primates in one city, as there were two bishops in every town.", "So there were two primates in one city, as there were two bishops in many towns."),
 note=f"In the roll-call of 411 a bishop often says the other side has no one in his town: {G11}, lines 121350-121375.")
rec('don/term/don.term.pars-donati.md',
 ("Whether we named ourselves that way among ourselves, we cannot say.", "We also claimed another name. In 411 our bishops wrote as bishops of the catholic truth, which suffers persecution and does not inflict it."),
 ("What is thin is the other side of the pair: no vendored source gives this communion''s own everyday self-naming in its own words.",
  "The other side of the pair is on record too: the letter of Januarianus and the other bishops, read at Carthage in 411, calls them \"bishops of the catholic truth, which suffers persecution and does not inflict it\". What ordinary members said is not known."),
 sources=[JAN], note=JANN)
rec('don/term/don.term.catholicus.md',
 ("on Mabillon''s reading of the commemorative sermon, twisted", "in the commemorative sermon (Passio Donati XII), twisted"),
 ("The pun is reported by a modern editor annotating a sermon whose own full Latin this build has not read, and Doc_02 SS9 item 12 names that gap explicitly. The contest over the word itself is not in doubt; this particular witticism rests on editorial mediation and should be attributed that way if it is used.",
  f"The pun is in the sermon''s own Latin ({PL8}, lines 645-652), in a rough scan. The contest over the word itself is not in doubt."),
 note=f"\"ut eam vulgo dici fecisset catholicam, ubi impune committitur quicquid publico jure damnatur\" (OCR corrected). In 411 the bishops also used the word for themselves: \"episcopi veritatis catholicae\".")
THREE=[('don/gravity/don.gravity.principled-refusal-vs-pragmatic-recourse.md',),('don/gravity/don.gravity.refusal-against-recourse.md',)]
for (p_,) in THREE:
    rec(p_, ("Yet at three points we also turned to that same imperial power for our own gain. In 313 we petitioned Constantine, through Anulinus's report, called a relatio. In 361",
     "Yet we also turned to that same imperial power for our own gain. In 313 we petitioned Constantine, through Anulinus's report, called a relatio. The next year, when the bishops at Arles ruled against us, we appealed from them to the emperor himself. In 361"),
     ("These are three separate acts that can be shown.", "These are separate acts that can be shown."), sources=[APP], note=APPN)
rec('don/gravity/don.gravity.refusal-of-imperial-legitimacy.md',
 ("So we rejected the rulings against us at Rome in 313 and at Arles in 314, and did not take them as verdicts of the church.", "We rejected the rulings against us at Rome in 313 and at Arles in 314. From Arles we appealed to the emperor himself, so the refusal was not whole at the start."),
 ("Three times we turned to the same imperial power: in 313, in 361 and in the 390s.", "We turned to the same imperial power in 313, after Arles, in 361 and in the 390s."),
 ("our three turns to the emperor, in 313, 361 and the 390s, are another matter", "our turns to the emperor are another matter"),
 sources=[APP], note=APPN)
rec('don/term/don.term.refusal-of-imperial-legitimacy.md',
 ("Yet three times we went to that same court when it served us.", "Yet more than once we went to that same court when it served us."),
 ("both verdicts were rejected -- not because a council cannot rule, but because a council convened and enforced by a state already favoring the rival is not the church judging itself. Three documented exceptions are held alongside: the 313 petition to Constantine through the governor Anulinus;",
  "both verdicts were rejected. The first response to Arles was an appeal to the emperor himself, so the principle that a state-convened court is not the church judging itself is attested later, in Donatus''s reported question. Four documented turns to imperial power are held alongside: the 313 petition to Constantine through the governor Anulinus; the appeal to him after Arles;"),
 sources=[APP], note=APPN)
rec('don/force/don.force.oscillating-imperial-policy.md',
 ("Yet three times we turned to that same power, when its swing offered something: in 313, in 361 and in the 390s.", "Yet we turned to that same power when its swing offered something: in 313, again after Arles, in 361 and in the 390s."),
 sources=[APP], note=APPN)
rec('don/force/don.force.maximianist-fracture.md',
 ("Yet in taking those clergy back, they did not repeat the rebaptism we otherwise insisted on.", "Yet when some of those clergy came back, two or three years later, no one repeated the rebaptism we otherwise insisted on. Augustine says the soldiers behind Optatus of Thamugadi had frightened their towns into it."),
 ("and it was also one of the three times we turned to the state's power, this time against our own.", "and it was also one of the times we turned to the state's power, this time against our own."),
 note=OGN)
for p_ in ('don/gravity/don.gravity.parallel-hierarchy.md','don/gravity/don.gravity.parallel-institutional-hierarchy.md'):
    rec(p_, ("with 279 bishops seated against 286.", "with 279 names on our list against 286 bishops of theirs."),
     ("- 279 Donatist against 286 Catholic bishops seated at the 411 Conference of Carthage", "- 279 Donatist names against 286 Catholic bishops at the 411 Conference of Carthage"), note=CSRC)
rec('don/demonstration/don.demo.did-the-empire-change-you.md',
 ("and we refused both, because a court convened, staffed and enforced by a power that had already decided which side was the church was not the church judging itself.",
  "and we refused both. From Arles we appealed to the emperor himself, and he judged against us too. In time we said it plainly. A court called and enforced by a power that has already chosen its side is not the church judging itself."),
 ("Three times we used the same machinery we denied had standing: when we asked for judges at the start, when we asked", "We used the same machinery we denied had standing: when we asked for judges at the start, when we appealed from Arles, when we asked"))
rec('don/demonstration/don.demo.death-wish.md',
 ("That accusation is real and we cannot dismiss it. But you should know", "That accusation is real and we cannot dismiss it. "+CRF+" But you should know"),
 ("We can neither repeat that portrait as fact nor produce a better one,", "We can neither repeat that portrait as fact nor draw a full one of our own,"), note=CRFN)
rec('don/demonstration/don.demo.power-against-dissenters.md',
 ("When our own council at Bagai condemned the breakaway party and then decided to take two of its bishops back, one of our own bishops, Optatus Gildonianus, came with soldiers and enforced the reconciliation.",
  "Our own council at Bagai condemned the breakaway party. Two or three years later two of its bishops came back. Augustine says that one of our own bishops, Optatus Gildonianus, had soldiers behind him, and that their towns were afraid."),
 ("We can show you not one page from anyone on our side explaining how those two things go together. We are not going to invent the page.",
  "One of ours, Cresconius, tried to explain the return. The council had given them time to come back, he said. No one of ours that we can show explained the use of the law. We are not going to invent the page."),
 ("a charge that named four hundred pieces of silver,", "a charge that named four hundred bags of coin,"), note=OGN+" "+CRN)
rec('don/demonstration/don.demo.undiscovered-traditor.md',
 ("had handed over the scriptures to be burned.", "had been a betrayer in the persecution. The witnesses named a silver lamp and a casket that he gave up."),
 ("says the men who consecrated Majorinus at Carthage had admitted at Cirta, years before, that they had handed over the scriptures. Their line stayed our line. No text of ours says how we fitted those two things together.",
  "says the men who consecrated Majorinus at Carthage had admitted at Cirta, years before, that they had handed over the scriptures. In 411 our bishops said the account of that meeting was false. If it is true, their line stayed our line, and no text of ours says how we fitted those two things together."),
 note=f"Silvanus: {OP}, lines 6308-6380. Cirta disputed in 411: Breviculus III.17, {PL43}, lines 42417-42530.")
rec('don/demonstration/don.demo.woman-authority.md',
 ("her money — four hundred pieces of silver, named as hers", "her money — four hundred bags of coin, named as hers"),
 ("A hostile account of a rich woman's anger is the whole of what we have,", "For the power of a woman among us, a hostile account of a rich woman's anger is the whole of what we have,"),
 note="Money: the Latin has folles, not silver (see don.story.gesta-apud-zenophilum).")
VIC=('don.source.acta-saturnini-abitinian-martyrs', f'the interrogation of Victoria (chapters XVI-XVII of the Donatist form), "Mens mea est, numquam mutata sum" -- {PL8A}, lines 1946-1985')
rec('don/honest_limit/don.limit.womens-own-voice.md',
 ("We have neither woman''s own words. Everything we know of either of them,", "We have neither woman''s own words. One woman does speak in the acts of the martyrs of 304. The church had not yet split then, and both sides later claimed them. Her name was Victoria. Her brother told the proconsul she was out of her mind. \"My mind is my own,\" she said. \"I have never changed.\" She would not go home with him. Her brothers, she said, were those who keep God''s commands. Everything we know of Lucilla and the other woman,"),
 ("but a woman''s own voice, in her own words, is attested nowhere in this world''s vendored record.", "but neither woman''s own voice is attested. The answers of Victoria, in the Acts of Saturninus, are the nearest thing to a woman''s own words; the acts come down in a form the Donatists kept, and whose they first were is disputed."),
 sources=[VIC])

# ---------------------------------------------------------------- fifth batch: gallic, lpc and don groups 2 and 3
P33G='cic/texts/augustine_epistulae-maurist-order-lat_migne-pl33.txt'
E56='gallic.source.augustine-letters-221-226-absence'
rec('gallic/term/gallic.term.combat-athlete.md',
 ('challenged him to single combat" - an athlete who fights "not with his own strength, but with the grace of God alone."',
  'challenged him to single combat." Chaeremon\'s point is that Job truly fought. Had he gone out "not with his own strength, but solely with the protection of God\'s grace," the devil could have said the victory was not his. Yet grace was not "altogether wanting to him" either.'),
 ("gluttony first, by an athlete who never wins alone.", "gluttony first, by an athlete who truly fights and never without God's help."),
 sources=[('gallic.source.cassian-conferences-part-ii', f"XIII.14, Job's combat: the clause on fighting \"solely with the protection of God's grace\" is a case Chaeremon supposes and sets aside -- {G}, lines 38251-38285")])
rec('gallic/term/gallic.term.possessed-exorcism.md',
 ("and his daily ministry - done without touch or words, until the demon named itself.",
  "and part of his work as bishop. One friend says he did it by prayer, touching no one. The Life also tells of a boy he freed by laying his hand on him."),
 ("prayed on the ground in sackcloth and ashes, and questioned the demons, who confessed their crimes and \"revealed their names, too, of their own accord.\"",
  "and prayed on the ground in sackcloth and ashes. \"Without any question being addressed to them,\" the demons confessed their crimes and \"revealed their names, too, of their own accord.\" The Life does not always match this. There Martin frees the servant of Tetradius by \"laying his hand upon the boy.\""),
 ("and his daily work, done in silence and sackcloth.", "and part of his work as bishop, done mostly by prayer in sackcloth."),
 ("Martin's first church office and daily work, done in silence, which Cassian warns monks not to seek.", "Martin's first church office and part of his work as bishop, which Cassian warns monks not to boast of."),
 sources=[('gallic.source.sulpitius-vita-martini', f'ch. XVII, the servant of Tetradius: "Martin, then, laying his hand upon the boy, cast the evil spirit out of him" -- {G}, lines 1431-1450')])
rec('gallic/force/gallic.force.power-displayed-disowned.md',
 ("When he cast out demons, he did it face-down in sackcloth, the door bolted, without touching or scolding anyone (Dial. III.6).",
  "When he cast out demons in the church, Gallus says, he did it face-down in sackcloth, the door bolted, without touching or scolding anyone (Dial. III.6). In the Life he also frees a boy by laying a hand on him (Vita XVII)."))
rec('gallic/term/gallic.term.massilians.md',
 ("What a hostile outsider called the monks and clergy of Marseilles who held that grace and effort work together. Never a name we used of ourselves.",
  "A later heading's name for the monks and clergy of Marseilles who held that grace and effort work together. It comes from letters their critics wrote. Never a name we used of ourselves."),
 ("The word belongs to the reporters:", "The word comes from the reporters:"),
 ('so that Prosper called them "the remnants of the Pelagians" - a hostile phrase, and a geographical one that by its own letters does not reach Lerins, let alone Tours.',
  'where Prosper found them. He wrote to Augustine of "many of the servants of Christ who live in the city of Marseilles." He praised their lives, and he also saw in them "remnants" of the Pelagian error. Hilary, writing with him, said the same things were being aired at Marseilles "and in some other places in Gaul." Neither says a word of Tours.'),
 ("The label is attested only in Augustine's chapter heading (Praed. ch. 2, context only) and in the editors' apparatus (Warfield, Gibson, Heurtley). No ancient text of ours uses it. Prosper's letter itself is unvendored.",
  "The noun stands only in a chapter heading to Augustine's treatise (Praed. ch. 2, context only) and in the editors' apparatus (Warfield, Gibson, Heurtley). Behind it are two letters of 428/429 that are in the Library in Latin. Prosper (Ep. 225.2, 225.7) writes of servants of Christ \"qui in Massiliensi urbe consistunt\" and of \"pelagianae pravitatis reliquiis\". Hilary (Ep. 226.2) writes of what is aired \"Massiliae, vel aliis etiam locis in Gallia\". No text by the brethren themselves uses the name."),
 sources=[(E56, f"Epp. 225.2, 225.7 and 226.2, read in Latin -- {P33G}, lines 73512-73513, 73756-73757 and 73858-73859 (OCR corrected)")],
 note="The English of the two letters is this record's own rendering from a rough Latin scan and needs a second Latin reader.")
rec('gallic/term/gallic.term.perseverance.md',
 ("which is context only; Hilary's own letter is unvendored.", "which is context only. Hilary's own letter (Ep. 226.4) is in the Library in Latin and says the same."),
 sources=[(E56, f"Ep. 226.4, Hilary's own words on perseverance -- {P33G}, lines 73984-73996")])
rec('gallic/force/gallic.force.transmission-in-ending.md',
 ("The letters that reported the Marseilles teaching to Augustine were left out of the first NPNF volume of Augustine, under its stated policy.",
  "The letters that reported the Marseilles teaching to Augustine were left out of the first NPNF volume of Augustine, under its stated policy. They survive in Latin among Augustine's own letters."),
 ("They include the reports on Marseilles in the reporters' own words, and the Lérins writers in their own words. They include the body of Faustus's treatise and the Commonitory's second book.",
  "They include the Commonitory's second book. Other works were never lost, only left untranslated in those editions: the two reports on Marseilles, the Lérins writers' own Latin, and the body of Faustus's treatise."),
 ("women's own voices, the ordinary Gallic Christian, worship at Marmoutier, and daily life at Lérins.",
  "women's own voices, the ordinary Gallic Christian, and worship at Marmoutier. Daily life at Lérins is thin but not silent. Hilary's sermon tells of a church and dwellings built, of monks from many nations, and of Honoratus watching who was sad, cold or sick."),
 sources=[(E56, f"Epp. 225 and 226 are extant in Latin -- {P33G}, lines 73480-74010")])
rec('gallic/force/gallic.force.contest-over-antiquity.md',
 ("Prosper's Ep. 225, unvendored - its 'they defend their obstinacy by antiquity' reaching this build only as Heurtley's Latin quotation",
  f"Prosper's Ep. 225.3, read in Latin: 'obstinationem suam vetustate defendunt' -- {P33G}, lines 73600-73604"))
rec('gallic/term/gallic.term.council-synod.md',
 ("At Tours, the assembly of bishops that handed heretics to the sword, and that Martin never entered again.",
  "At Tours, the place where bishops judged heretics and then let the case pass to an emperor. After Trier, Martin never entered one again."),
 ("At Saragossa the Priscillianists were condemned in their absence; the affair ended at Trier with an emperor's sword.",
  "At Saragossa the Priscillianists were condemned in their absence. At Bordeaux Priscillian himself appealed to the emperor. Sulpitius blames the bishops there for allowing it. They \"should not have transferred to the emperor a cause\" that was theirs to judge. Two bishops followed as accusers, and the affair ended at Trier with an emperor's sword."),
 ("For Martin, the assembly that handed heretics to the sword, and which he never attended again.",
  "For Martin, bishops who had let an emperor judge heretics. After Trier he never went to one again."),
 ("(the assembly of bishops that handed the Priscillianists to the sword;", "(the bishops who let Priscillian's appeal go to the emperor, and the accusers who pressed it;"),
 sources=[('gallic.source.sulpitius-sacred-history', f'II.49-50, the synod at Bordeaux: Priscillian "appealed to the emperor," and "that was permitted to be done through the want of resolution on the part of our friends" -- {G}, lines 11615-11640')])
rec('gallic/term/gallic.term.antichrist.md',
 ("From the false Christs in Spain and the East, Martin infers \"that the coming of Antichrist is at hand;", "From the false Christs in Spain and the East, Sulpitius himself infers \"that the coming of Antichrist is at hand;"),
 ("Asked about the end, \"he said to us", "Asked about the end, Martin \"said to us"),
 ("reached the years of boyhood. Now, this is the eighth year", "reached the years of boyhood ... Now, this is the eighth year"),
 ("Martin gave a dated, near-term calculation - \"this is the eighth year\" -", "Martin said Antichrist was already a boy, and Gallus counted the years since - \"this is the eighth year\" -"))
rec('gallic/term/gallic.term.apostolic-see-pope.md',
 ("Sulpitius's one reference calls Liberius \"bishop of the city of Rome,\" one bishop among those the Arians exiled.",
  "Sulpitius does not use the title \"Pope.\" He calls Liberius \"bishop of the city of Rome,\" one of the bishops exiled in the Arian conflict. When he tells how Priscillian went to Rome and then to Milan, he calls Damasus and Ambrose \"the two bishops, who were at that time possessed of the highest authority\" (Sacred History II.48)."),
 ("Leontius (Marseilles)", "Leontius (see uncertain, possibly Fréjus)"),
 sources=[('gallic.source.sulpitius-sacred-history', f'II.48, Damasus and Ambrose -- {G}, lines 11544-11568')])
rec('gallic/term/gallic.term.elder-senior-abbot.md',
 ("No Gallic superior is called Abbot in what was read.", "So one Gallic superior is called abbot, by a writer at Marseilles about 495. Cassian, Sulpitius and Vincent give no Gallic superior the title."),
 ("is the honorific of an Egyptian father, never applied in what survives to a Gallic superior;", "is the honorific of an Egyptian father, and he gives it to no Gallic superior (Gennadius later calls Faustus abbot at Lerins);"),
 ("is Cassian's Egyptian usage, never applied in what survives to a Gallic superior", "is Cassian's Egyptian usage, which Cassian never applies to a Gallic superior"))
rec('gallic/term/gallic.term.bagaudae.md',
 ('and "the very lifeblood of widows and orphans is not drained by the leading men of their states" alone but by the whole apparatus beneath them.',
  'and he asks what place there is "where the very lifeblood of widows and orphans is not drained by the leading men of their states." He means that there is none.'),
 ('"the very lifeblood of widows and orphans is not drained by the leading men of their states";', '"what place is there ... where the very lifeblood of widows and orphans is not drained by the leading men of their states";'))
rec('gallic/term/gallic.term.humility.md', ("or even of his thoughts from his senior,\"", "or even of his thoughts from his superior,\""))
rec('gallic/term/gallic.term.sackcloth-and-ashes.md', ("abstains from meat and drink.\"", "abstains from food and drink.\""))
rec('gallic/term/gallic.term.obedience.md', ("at once snatched him up and carried him in his arms to the river's bank,\"", "at once snatched up the child as quickly as possible, and carried him in his arms to the river's bank,\""))
rec('gallic/term/gallic.term.monk-solitary.md', ("could be \"regarded as a monk,\"", "could be \"regarded not so much as being a soldier as a monk,\""))
rec('gallic/term/gallic.term.anchorite-hermit.md', ("For no one of them ... like Martin, ruled over deaths of all kinds.\"", "For no one of them, like your friend, or rather our friend, Martin, ruled over deaths of all kinds.\""))
rec('gallic/term/gallic.term.soldier-of-christ.md', ("what he has left, \"the tempests of secular warfare,\"", "what he has left, the \"tempests of secular warfare,\""))
rec('gallic/term/gallic.term.the-devil-demons.md', ("one acknowledged that he was Jupiter, another Mercury", "one acknowledged that he was Jupiter, and another that he was Mercury"))
rec('gallic/term/gallic.term.monk-bishop.md', ("\"escorted under guard,\"", "taken to the city \"under a kind of guard,\""))

lc='lpc/world_core/lpc.core.latin-pastoral-congregational-christianity.md'
PUB=('lpc.source.augustine-general-correspondence', f'Letter XLVI, Publicola, a layman and landowner, to Augustine, asking about oaths, crops, wells, baths and food touched by pagan rites -- {L}, lines 28861-28960')
rec(lc,
 ("First, by his own later account,\\ \\ he held an early opinion against any coercion.", "First he was against any coercion. He said so at the time, in Letters\\\n  \\ 23 and 34, and again in his later account."),
 ("What remains true is this. No writing of ours is by an ordinary lay believer about ordinary congregational life as such.",
  "One more layman writes to Augustine. Publicola owned land, and his scruples were daily ones. May a Christian use crops guarded by a man who swore by false gods? May he eat meat if he is not sure where it came from? He wanted a bishop's answer to each.\n\n\n  What remains true is this. No writing of ours is by an ordinary lay believer about ordinary congregational life as such."),
 ("What we have is about a specific crisis, one that drew a bishop's attention, and so we have it.", "What we have was sent to a bishop or drew a bishop's attention, and so we have it."),
 ("No writing of ours is by an ordinary lay believer about ordinary congregational life as such, rather than about a specific crisis that drew a bishop's own attention.",
  "No writing of ours is by an ordinary lay believer about ordinary congregational life as such. The nearest is Letter 46, where the landowner Publicola asks Augustine about oaths, crops and food."),
 sources=[PUB])
more('lpc/honest_limit/lpc.limit.ordinary-interior-life.md', sources=[PUB])
rec('lpc/term/lpc.term.compel-them-to-come-in.md',
 ("an early opinion, by later account, against any coercion at all;", "an early opinion against any coercion at all, stated at the time in Letters 23 and 34 and again in a later account;"),
 sources=[('lpc.source.augustine-donatist-correspondence', f'Letters XXIII.7 and XXXIV, the earlier opinion stated at the time -- {L}, lines 24472-24483 and 26179-26188')])
PELD="Pelagius''s own letter to Demetrias is in the Library in Latin, and Augustine quotes other sentences of his, including one that condemns anyone who says grace is not needed for every act"
rec('lpc/term/lpc.term.grace.md',
 ("No Pelagian first-person answer survives in our own record.", PELD+"; neither is carried in this term."),
 ("No Pelagian first-person answer survives in our own Native record.", PELD.replace("''","'")+"."),
 sources=[('lpc.source.augustine-anti-pelagian-corpus' if (ROOT/'records/lpc/source/lpc.source.augustine-anti-pelagian-corpus.md').exists() else 'lpc.source.augustine-general-correspondence', f'Pelagius quoted on grace as needed "for every act of our lives" -- {P5}, lines 10648-10661')])

rec('don/term/don.term.schisma.md',
 ("Both African hierarchies hold the same Trinitarian and Christological confession, so neither can call the other heretical; schism is the available charge, and it is made in both directions.",
  "Both African hierarchies hold the same Trinitarian and Christological confession, so schism is the natural charge, and it is made in both directions. Their rivals went further. Petilian complains that they \"call us by the false title of heretics.\" Augustine answers that \"dissension and division\" make them so."),
 sources=[('don.source.augustine-answer-to-petilian', f'II.96.218-219, "you call us by the false title of heretics" and the reply -- {D}, lines 17831-17833')])
PENO=('don.source.optatus-against-the-donatists', f'II.24-26, penance laid on boys, old men, married women and virgins who came over, for a year, a month or a day -- {OP}, lines 1233-1319')
PENI='sources:\n  - {source_id: %s, locus: "%s"}\n  - {source_id: don.dw.walking-to-' % PENO
rec('don/demonstration/don.demo.someone-like-me.md',
 ("At our font, it was never the comer's record that was examined. It was the giver's.", "At our font, the question that decided a baptism was never the comer's record. It was the giver's."),
 ("The question we asked was whose hand was going into the water with you. We did not ask you for an account of yourself first.",
  "The question we asked was whose hand was going into the water with you.\n\n\n    You might have been asked for more than that. Optatus, who wrote against us, says our bishops laid penance on people who had been with the other side: boys, old men, married women. One served a year of it, he says, another a month, another hardly a day."),
 ("The washing was not a hurdle you cleared to earn a place with us. It was the entry itself.", "The washing was the entry itself."),
 ("actually did: it washed people without asking them to account for themselves first, and it took back men it had cursed in the harshest words it owned.",
  "actually did: it washed people whom others called baptized already, and it took back men it had cursed in the harshest words it owned."),
 ("sources: - {source_id: don.dw.walking-to-", PENI))
rec('don/demonstration/don.demo.came-to-believe.md',
 ("We did not examine the person coming. We examined the hand.", "What made a baptism true, for us, was not the person coming. It was the hand."),
 ("sources: - {source_id: don.dw.walking-to-", PENI))
rec('don/force/don.force.caecilianist-victory-selects-survivors.md',
 ("It includes Tyconius's Liber Regularum, the Passio Marculi, the Passio Isaac et Maximiani, and the commemorative sermon.",
  "It includes Tyconius's Liber Regularum, the Passio Marculi, the Passio Isaac et Maximiani, and the commemorative sermon. There is also a long letter by the Donatist bishops. They read it out at Carthage in 411 to argue their own case."),
 sources=[JAN], note=JANN)
rec('don/honest_limit/don.limit.no-ordinary-day-survives.md',
 ("We know both of them only from our opponents' pages, written to blame them for a split.",
  "We know both of them only from our opponents' pages, written to blame them for a split. One woman does speak, in the acts of the martyrs of 304, from before the split. Her name was Victoria. \"My mind is my own,\" she told the proconsul. \"I have never changed.\""),
 sources=[VIC])
rec('gallic/force/gallic.force.synodal-commission.md',
 ("fitly and wholesomely joins to it the obedience of labor's servant.", "fitly and wholesomely joins to it the obedience of its servant, labor."),
 ("who joins to it the obedience of labor's servant'", "who joins to it the obedience of its servant, labor'"),
 note="Faustus calls grace the patron and labor the attendant who never leaves its side (lines 3569-3576). The English is this record's own rendering from rough OCR and needs a second Latin reader.")
rec('don/force/don.force.transmission-caecilianist-victory.md',
 ("It is the commemorative sermon.", "It is the commemorative sermon. It is also a long letter by the Donatist bishops. They read it out at Carthage in 411 to argue their own case."),
 sources=[JAN], note=JANN)
rec('gallic/voice_craft/gallic.voice.craft.md',
 ("No text of ours tells the island's day-to-day. None of us", "Of the island's day-to-day we have two short pictures, Hilary's and Eucherius's, both written to praise. None of us"),
 ("The island's day was never told. We hold no woman's word from women's houses. The rustics converted in crowds never speak.",
  "The island's day is told only in glimpses, by men who loved it. We hold no woman's word from women's houses. The rustics speak only a line or two, as Sulpitius tells it."),
 ("Of the island we have the serpents that gave way before its founder, his departure to a see, and Vincent's rule.",
  "Of the island we have the serpents that gave way before its founder, his departure to a see, and Vincent's rule. Hilary adds the church and dwellings built there, the monks from many nations, and Honoratus watching who was sad, cold or sick. Eucherius adds old men in separate cells."),
 ("None of us set down what an ordinary day on the island contained, and those rustics never speak in our writings.",
  "None of us set down the order of a whole day on the island. Those rustics speak only a line or two in our writings, as Sulpitius tells it."))
redo_note="The sermon's own opening speaks of its day as one that will come round every year, so it may have been preached on an anniversary. 'Funeral sermon' is the Library editor's phrase, not the text's."
more('gallic/demonstration/gallic.demo.record-thinnest.md', ("That is a disciple's funeral sermon,", "That is a disciple's sermon in memory of his master,"))
more('gallic/story/gallic.story.honoratus-and-the-island.md', ("is a disciple's funeral eulogy,", "is a disciple's eulogy,"), ("This is a disciple's funeral", "This is a disciple's memorial"))
HELD={'don/doctrinal_witness/don.dw.not-a-death-wish.md','don/honest_limit/don.limit.fate-of-those-who-end-their-own-lives.md','don/demonstration/don.demo.death-wish.md'}

# ---------------------------------------------------------------- sixth batch: random second look at records first judged correct
N3G='cic/texts/npnf103_augustine-holy-trinity-doctrinal-moral-treatises.xml'
PEN2=[('lpc.source.augustine-the-enchiridion', f'chapter 65: "those who govern the Church have rightly appointed times of penitence" -- {N3G}, lines 22136-22156'),
      ('lpc.source.augustine-creedal-catechetical-works', f'On the Creed (to the catechumens) 15-16: "those whom ye have seen doing penance", and penance as one of three ways sins are remitted -- {N3G}, lines 30987-31005'),
      ('lpc.source.augustine-general-correspondence', f'Letter LIV, a person forbidden the altar by the bishop, appointed to do penance and restored by the same authority -- {L}, lines 29963-29972')]
rec('lpc/force/lpc.force.transmission-asymmetric-span-133-year-silence.md',
 ("Penitential discipline and the confessor-versus-bishop tension are found only in the first phase. The concern with grace and human incapacity shapes only the second. Each of these limits rests on a positive check, not on silence.",
  "The confessor-versus-bishop tension is found only in the first phase. The concern with grace and human incapacity shapes only the second. Public penance runs through both. In Cyprian's years it was fought over. In Augustine's it was a settled practice, and he could point to people his hearers had seen doing it."),
 sources=PEN2)
rec('lpc/gravity/lpc.gravity.penitential-discipline.md',
 ("It does not appear as this same concern under its own name.",
  "The practice itself went on. Augustine told those preparing for baptism about people they had seen doing penance for grave sins. He wrote that the church had rightly fixed times for it, and that the bishop kept a person from the altar and restored them. What we do not find is the same crisis."),
 sources=PEN2)
rec('don/figure/don.figure.majorinus.md',
 ("Nothing of his life before or after the see is recorded.", "Optatus says he had been a reader while Caecilian was archdeacon. Nothing else of his life before the see is recorded, and nothing after."),
 sources=[('don.source.optatus-against-the-donatists', f'I.19, Majorinus "had been lector when Caecilian was archdeacon" -- {OP}, line 229')])
JER="Jerome, On Illustrious Men 93 (392): Donatus wrote \"On the Holy Spirit, a work which is Arian in doctrine\" -- cic/texts/npnf203_theodoret-jerome-gennadius-rufinus.xml, lines 41238-41247. No source record in this world covers Jerome yet."
rec('don/doctrinal_witness/don.dw.who-jesus-was-among-us.md',
 ("because no one charged us with a different creed. Then", "and our opponents in Africa granted that we held the same creed. One writer overseas, Jerome, did say in 392 that a lost book by our Donatus on the Holy Spirit was Arian. Then"), note=JER)
rec('don/doctrinal_witness/don.dw.the-creed-we-shared.md',
 ("because no one charged us with a different creed. By about 400", "and those in Africa granted that we held the same creed. One writer overseas, Jerome, did say in 392 that a lost book by our Donatus on the Holy Spirit was Arian. We cannot test it. By about 400"), note=JER)
rec('gallic/story/gallic.story.paesius-and-john.md',
 ("\"When the aged John, who was superior of a large monastery and of a quantity of brethren, had come to visit the aged Paesius, who was living in a vast desert, and had been asked of him as of a very old friend, what he had done in all the forty years in which he had been separated from him and had scarcely ever been disturbed in his solitude by the brethren: 'Never,' said he, 'has the sun seen me eating,' 'nor me angry,' said the other.\"",
  "Old John ruled a large house with many brethren. He came to visit old Paesius, who lived alone in a vast desert. They were friends of long standing. John asked him what he had done in all the forty years since they parted, with hardly a brother to disturb him. \"The sun has never seen me eating,\" said Paesius. \"Nor me angry,\" said John."),
 ("The abbot said the sun had never seen him eat. The hermit said it had never seen him angry.", "The hermit said the sun had never seen him eat. The abbot, who lived among many, said it had never seen him angry."),
 ("the fast is what the abbot has to show; the heart is what the hermit has to show.", "the fast is what the hermit has to show; the heart is what the abbot has to show, after forty years among many brothers."),
 ("the abbot of many says the sun has never seen him eating,", "the hermit says the sun has never seen him eating,"),
 sources=[('gallic.source.cassian-institutes', 'V.27 in Latin: "ab eodem velut antiquissimo sodali perquireret quidnam ... in solitudine ... egisset, numquam me sol, ait, reficientem vidit. et ille, nec me, inquit, iratum" (OCR corrected) -- cic/texts/cassian_institutes-and-contra-nestorium_petschenig1888.txt, lines 13296-13303')],
 note="The English of the exchange is this record's own rendering of Petschenig's Latin. Gibson's English has John \"asked\"; the Latin has him asking.")
more('gallic/story/gallic.story.paesius-and-john.md', ("and the hermit answers, \"nor me angry.\"", "and the abbot of many answers, \"nor me angry.\""))

# ---------------------------------------------------------------- final pass: reviewer's second round, and guards restored
more('don/doctrinal_witness/don.dw.written-by-our-opponents.md',
 ("Four things escape that, and only four, and each is short. A sermon preached", "A few things escape that, and most of them are short. A sermon preached"),
 ("And one book of interpretation by a man our own council is reported to have condemned.", "And one book of interpretation by a man our own council is reported to have condemned. The acts of the martyrs of 304 also come down in a form that takes our side, though scholars dispute who wrote it."),
 ("exactly four texts speak as us, not about us. Each is short or written for one occasion.", "a handful of texts speak as us, not about us. Most are short or written for one occasion."),
 ("only four short texts, the damaged 411 transcript and the Deo laudes stones escape them,", "a handful of texts, the damaged 411 transcript with the bishops' own letter, and the Deo laudes stones escape them,"),
 sources=[('don.source.acta-saturnini-abitinian-martyrs', 'the closing sections, which take the Donatist side; authorship disputed -- '+PL8A+', lines 2120-2350')])
redo('don/doctrinal_witness/don.dw.the-line-we-actually-drew.md', "- \"a claim that any one person is lost, or that every Donatist spoke as Petilian did\"",
 "- \"a claim that any one person is lost, or that every Donatist spoke as Petilian did, or that calling a baptism empty meant calling the person damned\"")
redo('don/doctrinal_witness/don.dw.hypocrites-and-those-who-left.md', "- \"a claim that the Donatists wrote a treatise on suffering\"",
 "- \"a claim that the Donatists wrote a treatise on suffering or worked out a teaching about it\"")
redo('don/doctrinal_witness/don.dw.not-a-death-wish.md', "- \"a claim that the wording of the councils that condemned self-sought deaths is known,",
 "- \"a claim that any Donatist set down a rule defining the martyr ideal, that the wording of the councils that condemned self-sought deaths is known,")
rec('don/gravity/don.gravity.circumcellion-agonistici.md',
 ("the only rank of ten fined in silver rather than gold", "the only one of the ten groups in that law fined in silver rather than gold"),
 ("with no attested reach to Carthage, Cirta or Hippo", "in the country around Hippo too, by Augustine's letters, with no attested reach to Carthage or Cirta known here"))
rec('don/demonstration/don.demo.bagai-unresolved.md',
 ("We never settled which was the truer face of us.'", "It was not the only exception. Tyconius, one of ours, tells of an early council of two hundred and seventy of our bishops. It let men who had given up the scriptures back in, even if they would not be baptized. We never settled which was the truer face of us.'"),
 sources=[W270], note=W270N)
rec('don/story/don.story.passio-donati-sermon.md',
 ("A bishop arriving from Advocata to see what was happening was killed before", "A bishop who had come from Advocata as a guest was killed before"))
rec('lpc/force/lpc.force.manichaeism-and-pelagian-anthropology.md',
 ("This force directly and entirely produces the world's teaching on grace and human incapacity. The anti-Pelagian writings are our single densest body of text.",
  "This force drew out most of what this world wrote on grace and human incapacity. It did not start it. Augustine says he had already found the answer in his books to Simplicianus, written at the very beginning of his time as bishop. The anti-Pelagian writings are our single densest body of text."),
 sources=[('lpc.source.augustine-anti-pelagian-corpus', f'On the Predestination of the Saints, chapter 8 [IV]: the question "solved" in the first book to Simplicianus, "in the very beginning of my episcopate" -- {P5}, lines 20950-20953')])

# ---------------------------------------------------------------- last mends from the second reviewer
more('lpc/gravity/lpc.gravity.penitential-discipline.md', ("and this concern belongs to his years only.", "and this crisis belongs to his years only."))
more('don/doctrinal_witness/don.dw.who-jesus-was-among-us.md',
 ("No one charged us with a different faith about the Trinity or about Christ", "No one in Africa charged us with a different faith about the Trinity or about Christ"))
more('gallic/story/gallic.story.paesius-and-john.md',
 ("The whole exchange, including \"said he,\" read at npnf211 div iv.iii.v.xxvii at Doc_09 construction.", "The exchange was first read in English (npnf211 div iv.iii.v.xxvii), which leaves the speakers unclear, and is now told from Petschenig's Latin."),
 ("the aged John and the aged Paesius; forty years; \"Never,\" said he, \"has the sun seen me eating,\" \"nor me angry,\" said the other", "the aged John and the aged Paesius; forty years; Gibson''s English, not used for the wording because it leaves the speakers unclear"))
BODY={'gallic/story/gallic.story.paesius-and-john.md': [("The quotation is carried verbatim including \"said he\";", "The exchange is told in this record's own English from the Latin, not quoted from Gibson;")]}
