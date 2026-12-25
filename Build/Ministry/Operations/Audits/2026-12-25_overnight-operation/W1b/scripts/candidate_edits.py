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
