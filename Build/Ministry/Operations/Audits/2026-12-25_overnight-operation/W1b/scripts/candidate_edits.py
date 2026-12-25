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

Fussala was a small town forty miles from Hippo. Augustine wanted it to have its own bishop, and he looked for a man who knew the Punic language.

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
  '''Did we think other people were going to hell? Of pagans we can show you no answer of ours. Of the rival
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
  "Some of ours gave reasons for it, and we have them only in Augustine's answers. None of them squares the two."),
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
  "Hilary of Arles tells his own story, in the sermon for his master Honoratus. He loved the world, he says, and he swore he would not come to the island. Honoratus prayed for him. For some days he was torn, willing and then not willing. Then he gave way. He thanks the good Jesus for breaking his chains. Martin left a private word too. Alone in his cell, he told a Christ in purple that he would believe only in one who showed the wounds."),
 ("- the one story of coming to believe is Martin's - a boy begging to be a catechumen, a soldier baptized after the cloak - told by another man, not by Martin",
  "- Martin's story is told by another man. As a boy he begged to be a catechumen, and he was baptized after the cloak. Hilary of Arles tells his own turning himself."),
 ('- "the one private word in our books is Martin\'s."', '- "two men left us a private word to Christ: Martin alone in his cell, and Hilary thanking him for broken chains."'),
 ("- no one among us wrote his own account of coming to believe; the one story is a hagiographer's, who had it partly from Martin and partly from those who lived with him",
  "- Martin's story is a hagiographer's, who had it partly from Martin and partly from those who lived with him; Hilary's is his own, told in a funeral sermon, and it is about leaving the world for the island, not about first believing"),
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
  "Our side did tell of these men, but not of her. The acts of the martyrs of 304, as we kept them, say that Mensurius gave up the scriptures. They say that Caecilian, his deacon, set men with whips at the prison door to keep food from the martyrs. Of the bone, the gold and the election, we have only Optatus."),
 ("No account of these events by anyone on our own side survives to set beside it.", "A Donatist account of Mensurius and Caecilian survives in the closing sections of the Acts of Saturninus; it does not mention Lucilla."),
 ("No proof was ever produced. What", "No proof was ever produced, Optatus says. What"),
 ("No proof was produced. Instead", "Optatus says no proof was produced. Instead"),
 sources=ABIT, note=OWN)
rec('don/story/don.story.lucilla-consecration-dispute.md',
 ("not something anyone else tells; no account of ours tells these events, to back it or to set it right.",
  "not something anyone else tells. Our own side told a different story of why Caecilian was refused. In the acts of the martyrs of 304, as we kept them, he keeps food from the martyrs in prison."),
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
 ("It was never a teaching about suffering that we worked out.", "The preacher of our yearly sermon asked it too. Why did God's great mercy not let everyone be killed that day? God sees the heart, he answered, and he crowned them all, because he looks for faith and not for blood. One of our bishops, Petilian, wrote that Christ told us to die for the faith and never to kill for it."),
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
  "Were we really hiding in catacombs? I cannot answer that from our own writings. What would an outsider have found strangest about us? One told Augustine to his face. Maximus, an old pagan teacher at Madaura, wrote to him about the year 390. He could not bear to see dead men with ugly names honored above Jupiter. He called the crowds at the martyrs' tombs fools. And he asked who this God was whom we \"pretend to see present\" among us \"in secret places,\" when his people worshipped in open day. That is one man's letter, and we have it whole."),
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
