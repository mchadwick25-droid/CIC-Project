"""Builds findings.jsonl, corrections, tally and rates for W4e. Run from the repo root."""
import csv, json, re
from collections import Counter
from pathlib import Path
R = Path('Build/Ministry/Operations/Audits/2026-12-25_overnight-operation'); O = R / 'W4e'
d = json.load(open('cic-website/data/world-census.json')); M = {m['id']: m for m in d['movements']}
F = []
def f(item, era, title, orig, problem, typ, sev, src, lines, passage, prop, conf, unc='', status='source_verified', rec='no', known='new', support='', group='profile'):
    F.append(dict(id='W4e-%03d' % (len(F) + 1), world='church-family-tree', era=era, item=item, title=title, group=group, original_claim=orig, problem=problem, defect_type=typ, severity=sev,
        source_file=src, source_lines=lines, source_passage=passage, supporting_evidence=support, conflicting_evidence='', proposed_wording=prop, confidence=conf, remaining_uncertainty=unc,
        dependencies='', known_or_new=known, status=status, candidate_file='corrections/Corrections.md', needs_new_recording=rec))
T = 'cic/texts/'
f('map:fabiolas-hospital', 2, "Fabiola's Hospital", 'She divorced a violently abusive husband and remarried while he lived, which the church treated as adultery;',
  'Invented accusation. Jerome says only that the faults charged to her husband were terrible, and that he will not recount them because she herself chose to take the blame rather than expose him. He names no violence. The profile of Fabiola has it right.',
  'invented personal accusation', 'blocking', T + 'npnf206_jerome-principal-works.xml', '17396', 'So terrible then were the faults imputed to her former husband … If I were to recount them, I should undo the heroism of the wife who chose to bear the blame of a separation rather than to blacken the character',
  'She left her first husband for faults so terrible that Jerome will not name them, and remarried while he lived, which the church treated as adultery;', 'Documented', rec='yes', group='story')
f('nicene-visigothic-iberia#0', 3, 'Hermenegild: Rebel to One Gregory, Martyr to the Other', 'Gregory the Great, writing in Rome a decade later from what Leander had told him in Constantinople, makes him a martyr in the Dialogues',
  'Wrong source for the martyrdom. Gregory says he learned it from many who came from Spain. He names Leander as a friend and as the man who converted Hermenegild, not as his informant. The profile of Leander has it right.',
  'source misattributed', 'major', T + 'gregory-great_dialogues_gardner1911.txt', '8013', 'Not long since, as I have learned of many which came from Spain, king Hermigildus … converted to the Catholic faith by the most reverent man Leander, Bishop of Seville, with whom I was not long since familiarly acquainted',
  'Gregory the Great, writing in Rome a decade later from what many travelers from Spain had told him, makes him a martyr in the Dialogues', 'Documented', rec='yes', group='story')
f('gothic-and-vandal-homoian-christianity#0', 3, 'The Confessors of Tipasa Speak Without Tongues', 'Procopius, the secular historian, says he saw and heard them himself in the capital;',
  'Procopius does not say this in the passage. He says that even up to his time they were going about in Byzantium with their speech uninjured. The eyewitness claim is what makes the wonder persuasive, so the addition matters. The profile of Victor of Vita quotes him correctly. W4 verified other parts of this story, not this sentence.',
  'eyewitness claim not in the source', 'major', T + 'procopius_wars-3-4-vandalic_dewing1916.txt', '919', 'who even up to my time were going about in Byzantium having their speech uninjured',
  'Procopius, the secular historian, says that even in his time they were going about the capital, their speech unharmed;', 'Documented', 'The two other witnesses in the sentence, Justinian’s law and Aeneas of Gaza, were not opened.', rec='yes', group='story')
f('map:moses-the-ethiopian', 2, 'Moses the Ethiopian', 'A runaway slave and gang leader from south of Egypt became one of the most-quoted of the Desert Fathers — and died in 405 refusing to defend himself when raiders came, because he had killed enough men in his first life.',
  'This is the teaser. Moses did not run away: Palladius says his master drove him out, and the story’s own text says he was dismissed. I first graded this major and also objected to the reason given for his death. The reviewer made it minor: he answers the raiders with “those who take the sword shall perish by the sword”, so that reason is a fair reading.',
  'reverses its source', 'minor', T + 'palladius_lausiac-history_clarke1918.txt; ' + T + 'anan-isho_paradise-v2-sayings_budge1907.txt', '333; 1464', 'His own master drove him out because of his immorality and brigandage.',
  'A slave driven out by his master, and a gang leader from south of Egypt, became one of the most-quoted of the Desert Fathers — and died in 405 refusing to defend himself when raiders came, because he had killed enough men in his first life.', 'Documented',
  'The year 405 is in neither source. The saying calls the man Abba Moses, not the Ethiopian; Palladius says only that he died at Scete at seventy-five.', group='story')
f('map:fabiolas-hospital', 2, "Fabiola's Hospital", "Everything known about her comes from Jerome's memorial letter to her kinsman Oceanus.",
  'Jerome also wrote to Fabiola herself (Letter 64), and mentions the hostel at Portus in Letter 66. The relations line and the caveat repeat the claim (“Everything known of her rests on his eulogy”, “The sole source is Jerome, Epistle 77”), though the source list under it names Letter 66.',
  '“only” claim untrue', 'minor', T + 'npnf206_jerome-principal-works.xml', '15188; 15231', 'Letter LXIV. To Fabiola.', "Almost everything known about her comes from Jerome's letters, above all the one he wrote to Oceanus in her memory.", 'Documented',
  'That Oceanus was her kinsman was not found in the passages opened.', rec='yes', group='story')
f('jovinian', 2, 'Jovinian', 'Jovinian is known only through Jerome and Ambrose.', 'Augustine also writes of him from his own time, so the “only” is untrue. The teaser’s “known only from the men who condemned him” can stand; the relations line repeats the fault. Withdrawn: this finding first said that the profile was due to come down (Open-Gaps 207). That was wrong. Mark replaced that ruling on 2026-11-21, and Open-Gaps 353 closes 207: Jovinian stays, and his story is to be rebuilt on the kit.',
  '“only” claim untrue', 'minor', T + 'npnf105_augustine-anti-pelagian-writings.xml', '4803-4807', 'A few years ago there lived at Rome one Jovinian', 'Jovinian is known only through men who opposed him, above all Jerome and Ambrose.', 'Documented', known='new')
f('peter-the-iberian', 3, 'Peter the Iberian', 'Peter the Iberian is known only through his own disciples.', 'The church historian Evagrius, on the other side of the quarrel, names him twice, and the chronicle under Zachariah’s name gives him a chapter. The profile of Timothy Aelurus tells a scene about him from that chronicle. The relations line repeats the fault.',
  '“only” claim untrue', 'minor', T + 'evagrius-scholasticus_ecclesiastical-history_walford1846.txt; ' + T + 'zachariah-rhetor_chronicle_hamiltonbrooks1899.txt', '3440, 3628; 2677', 'Among these was Peter the Iberian; to whom was committed the episcopal helm of the city called Majumas',
  'Most of what is known of Peter the Iberian comes from his own disciples.', 'Documented')
f('huldrych-zwingli', 7, 'Huldrych Zwingli', 'Within two years Zurich removed its images and ended the Mass, the Latin service at the altar.', 'The debate was in January 1523. The council ended the Mass on 12 April 1525, more than two years later.',
  'date', 'minor', T + 'zurich-council_actensammlung-zuercher-reformation-deu_egli1879.txt', '19593-19608', 'April 12 (Auf Hohenmittwoch) … soll keine Messe mehr gehalten', 'By April 1525 Zurich had removed its images and ended the Mass, the Latin service at the altar.', 'Documented', rec='yes')
f('alcuin-of-york', 4, 'Alcuin of York', 'Mabillon argues instead that Alcuin lived on past 810.', 'The text ends on a seventeenth-century argument, and the date line repeats it (“died 804 or after 810”), as if the year were open. Old annals give 804 outright, and the card itself notes that a Tours chronicle does too. The main text does not say so.',
  'outdated view given equal weight', 'minor', T + 'mgh-ss-2_scriptores-tomus-2-with-vita-rimberti-vita-anskarii-lat_pertz1829.txt', '19580', '804. Alcuinus abbas obiit.', 'Old annals from Trier also give 804. In the seventeenth century Mabillon argued for a year after 810.', 'Widely Accepted',
  'The annals are a short later compilation. That 804 is the accepted year today is general knowledge; no modern study is held. If accepted, the date line becomes “met Charlemagne 780; died 804”.')
f('ignatius-of-loyola', 7, 'Ignatius of Loyola', "At Paris he took his master's degree in March 1534.", 'Paris then began its year at Easter, so a diploma dated March 1534 falls in our 1535. The profile follows a note in the held English edition of 1900.',
  'old-style date', 'minor', T + 'ignatius-loyola_autobiography_oconor1900.txt', '2222', 'At the University of Paris, in 1534, on the 14th of March, St. Ignatius received the degree of Master of Arts', "At Paris he took his master's degree, in 1535 by our calendar.", 'Widely Accepted',
  'The correction rests on general knowledge. The reviewer found only a general reference that agrees. STILL NEEDS A BETTER SOURCE: open the diploma or a modern edition before release.', status='examined')
f('ambrose-of-milan', 2, 'Ambrose of Milan', 'In 374, the people of Milan, where the western emperors then held court, were fighting over their next bishop.', 'In 374 the western emperor Valentinian I kept his court mainly at Trier and on the frontier. Milan became the usual seat a few years later. The place note repeats the phrase.',
  'date', 'minor', T + 'ammianus-marcellinus_roman-history_yonge1862.txt', '29860-29868', 'Gratian … was still at Treves, where his father, when about to set out on his own expedition, had desired him to wait', 'In 374, the people of Milan, soon to be the seat of the western emperors, were fighting over their next bishop.', 'Widely Accepted', 'The source was found by the reviewer. Ammianus shows the court family at Trier when Valentinian set out in 375; he does not name the city for each month of 374.', rec='yes')
f('post-apostolic-house-church', 1, 'Post-Apostolic Household-Church Christianity', 'Pliny ordered those who held firm led away to death, for their stubbornness, he wrote, deserved punishment.', 'The tradition adds “to death” to Pliny’s words. His Latin is only “duci iussi”, ordered to be led away. The profile of Pliny is true as it stands: it says he does not say what became of them, though later Christians took it that they died. I first aimed this correction at the profile; the reviewer rightly moved it here.',
  'adds to its source', 'minor', T + 'mirbt_quellen-zur-geschichte-des-papsttums-3e-aufl-deu-lat_1911.txt; ' + T + 'anf03_tertullian.xml', '2778; 1566', 'perseverantes duci iussi … having condemned some Christians to death', 'Pliny ordered those who held firm led away, most likely to death, for their stubbornness, he wrote, deserved punishment.', 'Widely Accepted',
  'That the order meant execution is the usual reading and Tertullian’s; Pliny does not use the word.', rec='yes', group='story')
f('athanasius-of-alexandria', 2, 'Athanasius of Alexandria', 'He was also the first bishop of the church of Alexandria on this map.', 'In the relations line, not the main text. Three earlier bishops of Alexandria have profiles: Dionysius, Peter and Alexander.', '“first” claim untrue', 'minor', 'cic-website/data/world-census.json', '', 'dionysius-of-alexandria; peter-of-alexandria; alexander-of-alexandria', 'Delete the sentence.', 'Documented', 'The sentence may have been written before those profiles were added.')
f('syriac-orthodox-west-syriac-christianity#0', 3, 'The Bishop in the Horse-Blanket', 'he covered twenty or thirty miles a day;', 'John of Ephesus says thirty or forty miles or more, in a night. The profile of Jacob has it right.', 'number', 'minor', T + 'po18_patrologia-orientalis-t18-yahya-ibn-said-histoire-ara-fra_kratchkovsky-vasiliev1924.txt', '44064', 'would pass the next night thirty or forty miles or more farther on', 'he would move on thirty or forty miles in a night;', 'Documented', rec='yes', group='story')
f('the-english-reformation-and-elizabethan-settleme#0', 7, 'Cranmer Puts His Right Hand in the Fire First', 'Thomas Cranmer had been held at Oxford for two and a half years since Mary’s accession,', 'He was first held in the Tower of London, and moved to Oxford for the disputation of 1554.', 'place and time', 'minor', T + 'foxe_acts-and-monuments-v8_cattley-townsend1837.txt', '3367', 'he should be removed from the Tower where he was prisoner, to Oxford, there to dispute with the doctors and divines', 'Thomas Cranmer had been a prisoner for two and a half years, first in the Tower of London and then at Oxford,', 'Documented', rec='yes', group='story')
f('aksumite-christianity-conversion-era#0', 2, 'The Emperor Writes to Aksum to Recall Its Bishop', 'the church Athanasius had consecrated a bishop for twenty-five years earlier', 'A disputed date is given as fact. Rufinus puts the consecration near the start of Athanasius’s time, but the editor of Athanasius says the story’s timeline forbids that and that a recent consecration fits the letter better. The profile of Frumentius explains the dispute.', 'contested date stated as settled', 'minor', T + 'npnf204_athanasius-select-works-letters.xml', '5676', 'the chronology of the story … forbids this altogether, while the letter of Constantius (p. 250) is most natural if the consecration of Frumentius were then a comparatively recent matter',
  'the church for which Athanasius had consecrated a bishop some years earlier', 'Contested', rec='yes', group='story')
f('map:olympias-the-deaconess', 2, 'Olympias the Deaconess', 'was interrogated by the prefect, fined heavily, and eventually exiled to Nicomedia;', 'The tree gives two endings. Sozomen, and the profile, have her leave the city for Cyzicus after the fine. The exile to Nicomedia is probably from the anonymous Life of Olympias, which the Library does not hold.', 'contradiction within the tree', 'minor', T + 'npnf202_socrates-sozomen-ecclesiastical-histories.xml', '44205', 'she totally disregarded the loss of her property, and quitted Constantinople for Cyzicus', 'was questioned by the prefect and fined heavily. The historian Sozomen says that she then left for Cyzicus. Other accounts say that she was exiled to Nicomedia;', 'Contested', 'STILL NEEDS A BETTER SOURCE: open the ancient Life of Olympias before release. My first replacement is withdrawn, because it dropped the exile to Nicomedia. This wording is the reviewer’s and gives both accounts.', status='unresolved', rec='yes', group='story')
f('priscillianist-asceticism#0', 2, 'The Bodies Go Home to Spain', 'Martin of Tours and Ambrose of Milan broke communion with every bishop who had touched the case.', 'Too absolute for Martin. Sulpicius says he took communion once with the party of Ithacius, under pressure, grieved over it, and afterwards kept away. The profile of Martin tells this.', 'overstatement', 'minor', T + 'npnf211_sulpitius-severus-vincent-lerins-cassian.xml', '5217', 'that communion in which he had taken part for a moment through necessity, and not with a cordial spirit', 'Martin of Tours shared communion with the accusers only once, under pressure, and grieved over it; Ambrose of Milan broke communion with them.', 'Documented', 'Ambrose’s own letter on this is not held, so his part was not checked.', rec='yes', group='story')
f('cyril-and-methodius', 4, 'Cyril and Methodius', 'That Life was written in Bulgaria a generation or more later.', 'Found by the reviewer; I had passed this profile. The Life of Clement carries the name of Theophylact, who died in 1107. Its editor Miklosich argues for a disciple of Clement, and the Patrologia Graeca leaves it to the reader. The page gives one side as fact. Mark ruled on 2026-11-15 that this dispute is to be told.', 'contested claim stated as settled', 'minor', T + 'theophylact-ohrid_opera-t4-with-vita-clementis-pg126-grc-lat_migne1864.txt; ' + T + 'ginzel_geschichte-der-slawenapostel-cyrill-und-method-deu-lat_1861.txt', '96732-96758; 1680-1686', 'Sed judicium penes Lectorem sit', 'That Life was written in Bulgaria. Some think that a disciple of Clement wrote it, and others that it is by an archbishop who lived two centuries later.', 'Contested', known='the dispute is known; its absence from this page is new', rec='yes')
V = {'W4e-004': 'severity_changed', 'W4e-012': 'confirmed_with_changes', 'W4e-017': 'candidate_faulty, replaced', 'W4e-019': 'found by the reviewer'}
for r in F:
    r['reviewer_verdict'] = V.get(r['id'], 'confirmed'); r['worker_severity'] = 'major' if r['id'] == 'W4e-004' else r['severity'] if r['id'] != 'W4e-019' else ''; r['reviewer_severity'] = r['severity']
with open(O / 'findings.jsonl', 'w') as h:
    for r in F: h.write(json.dumps(r, ensure_ascii=False) + '\n')

# the original words must be in the published data
blob = json.dumps(d, ensure_ascii=False)
for r in F:
    assert json.dumps(r['original_claim'], ensure_ascii=False)[1:-1] in blob, r['id']

(O / 'corrections').mkdir(exist_ok=True)
o = ['# Proposed corrections, people profiles and the stories that contradict them', '', 'Proposed for Mark’s review. Nothing here is approved, and no live text was changed. Under `Engine/steps/changes.md` Mark rules on each fault first.', '']
for g, t in (('profile', 'Profiles'), ('story', 'Stories and one tradition about the same people')):
    o += ['## ' + t, '']
    for r in sorted((x for x in F if x['group'] == g), key=lambda x: ('blocking', 'major', 'minor').index(x['severity'])):
        o += ['### %s, %s: %s (era %d)' % (r['id'], r['severity'], r['title'], r['era']), '', '`%s`. %s' % (r['item'], r['problem']), '', '- **Now:** ' + r['original_claim'], '- **Proposed:** ' + r['proposed_wording']]
        if r['source_file']: o.append('- **Source:** `%s`%s. “%s”' % (r['source_file'], ', lines ' + r['source_lines'] if r['source_lines'] else '', r['source_passage']))
        if r['status'] != 'source_verified': o.append('- **Status:** ' + r['status'])
        o.append('- **Review:** ' + r['reviewer_verdict'] + ('; first graded major, reviewed as minor' if r['id'] == 'W4e-004' else ''))
        o.append('- **New recording:** ' + r['needs_new_recording'])
        if r['remaining_uncertainty']: o.append('- **Still uncertain:** ' + r['remaining_uncertainty'])
        o.append('')
(O / 'corrections/Corrections.md').write_text('\n'.join(o))

# tally: sentences of each profile whose quotation was found word for word, or whose fact was seen in the source tonight
HAND = {'melania-the-elder': '8-14,16,21-23', 'moses-the-black': '2-17,24', 'olympias-of-constantinople': '5-15,18,23', 'paula-of-rome': '10,11,14', 'fabiola-of-rome': '1-3,7,8,12,13,15', 'marcella-of-rome': '8,9,16,17,22', 'tyconius': '5,9,13-17', 'paulinus-of-milan': '1-5,17-20',
 'hilarion-of-gaza': '1,5,6,11,12,15-17,22', 'mesrop-mashtots': '12,14,26,28', 'peter-the-iberian': '4,5,8,16', 'alcuin-of-york': '22', 'john-of-ephesus': '1-5', 'severinus-of-noricum': '10,14-17', 'cosmas-indicopleustes': '1-3,8-10,13-18', 'evagrius-scholasticus': '1-3,15-17,21', 'ciaran-of-clonmacnois': '1-3,16,17',
 'jacob-baradaeus': '1-5,17-20,22', 'julian-missionary-to-the-nobadae': '16-22', 'columbanus': '9,13-15,21', 'joshua-the-stylite': '17', 'samson-of-dol': '1-5,13', 'al-baladhuri': '2-7,11-16,19,20', 'isidore-of-seville': '18-20', 'yahya-ibn-said-of-antioch': '1,4-6', 'agathon-of-alexandria': '12', 'john-iii-of-samannud': '1,2,5-7',
 'john-of-nikiu': '16', 'simon-i-of-alexandria': '13,14,18-23', 'alexander-ii-of-alexandria': '1-4,27-29', 'michael-i-of-alexandria': '4,5', 'timothy-i-of-baghdad': '11,12', 'thomas-of-marga': '21,22', 'babai-the-great': '19', 'elias-of-nisibis': '12-14', 'hild-of-whitby': '7-9,11,17', 'cedd-and-chad': '4,10,11,25-27', 'aidan-of-lindisfarne': '13,14',
 'wilfrid-of-ripon': '2-5,15', 'adomnan-of-iona': '12', 'paul-the-deacon': '1,4,5,24,25', 'pisentius-of-coptos-and-john-the-elder': '7,18', 'boniface-of-mainz': '9-11,23,24', 'didymus-the-blind': '4-7', 'socrates-of-constantinople': '2-4', 'eunomius-of-cyzicus': '43-45', 'athanasius-of-alexandria': '18,19', 'liberius-of-rome': '13', 'aetius-of-antioch': '5-7',
 'huldrych-zwingli': '9', 'nestorius': '28', 'patrick-of-ireland': '13-16,20', 'reccared': '24,25', 'dioscorus-of-alexandria': '8-11', 'bernard-of-clairvaux': '26,27', 'pliny-the-younger': '1,2,5-12,35', 'frumentius': '24-27', 'jovinian': '4,12', 'thomas-cranmer': '23', 'photius-of-constantinople': '28', 'jonas-of-bobbio': '6,12', 'victor-of-vita': '18,19', 'augustine-of-hippo': '35', 'cyril-of-alexandria': '9-15', 'priscillian': '4,5,8,12-15,17,20,22-26,28,29,34', 'vigilius-of-rome': '1-3,7', 'benjamin-i-of-alexandria': '6-9,25,26', 'martin-of-tours': '24-29', 'cassiodorus': '1-5,17,27', 'teresa-of-avila': '27,29,30,34', 'jan-hus': '38', 'john-wesley': '17,18', 'timothy-aelurus': '1,8,21'}
def rng(s):
    r = set()
    for p in s.split(','):
        a, _, b = p.partition('-'); r |= set(range(int(a), int(b or a) + 1))
    return r
def sents(t):
    t = t.replace('\n\n', ' ')
    t = re.sub(r'([.!?]["”’\']*)\s+(?=["“‘\'A-Z])', lambda m: m.group(1) + '\0', t)
    t = re.sub(r'\b([A-Z]\.|St\.|Dr\.|c\.)\0', r'\1 ', t)
    return [s for s in t.split('\0') if s.strip()]
Q = {}
for l in open(O / 'quote-check.jsonl'):
    r = json.loads(l)
    if r['found']: Q.setdefault(r['item'], []).append(r['quote'])
sample = set(json.load(open(R / 'W4/fault-rate/sample.json'))['people'])
EASTER = {'polycrates-of-ephesus': 'mostly skipped', 'polycarp-of-smyrna': 'Easter sentences skipped', 'irenaeus-of-lyon': 'no such sentence shown'}
bad = {}
for r in F:
    if r['group'] == 'profile' and r['item'] != 'athanasius-of-alexandria': bad.setdefault(r['item'], []).append(r)
rows = []
for m in d['movements']:
    if m.get('kind') != 'person' or m['id'] in sample: continue
    S = sents(m['longDescription']); hit = rng(HAND.get(m['id'], '0')) - {0}
    for n, s in enumerate(S, 1):
        if any(q.strip()[:40] in re.sub(r'\s+', ' ', s) for q in Q.get(m['id'], [])): hit.add(n)
    names = bool(re.search(r'cic/texts/', json.dumps([m.get('briefSources'), m.get('card')])))
    b = bad.get(m['id'], [])
    rows.append(dict(item=m['id'], era=m['era'], sentences=len(S), read_with_judgment=0 if m['id'] == 'polycrates-of-ephesus' else len(S), found_in_source=len([h for h in hit if h <= len(S)]), names_source_files='yes' if names else 'no',
        faults=len(b), worst=b[0]['severity'] if b else '', findings=' '.join(x['id'] for x in b), status='candidate_prepared' if b else 'not_examined' if m['id'] == 'polycrates-of-ephesus' else 'source_verified' if len(hit) * 2 >= len(S) else 'examined', note=EASTER.get(m['id'], '')))
with open(O / 'tally.csv', 'w', newline='') as h:
    w = csv.DictWriter(h, rows[0].keys()); w.writeheader(); w.writerows(rows)
def wil(k, n, z=1.96):
    p = k / n; c = (p + z*z/2/n) / (1 + z*z/n); e = z * ((p*(1-p)/n + z*z/4/n/n) ** .5) / (1 + z*z/n)
    return [round(100 * x, 1) for x in (p, max(0, c - e), c + e)]
ex = [r for r in rows if r['status'] != 'not_examined']
era = {e: dict(profiles=len(x := [r for r in ex if r['era'] == e]), with_fault=sum(r['faults'] > 0 for r in x), serious=0, sentences=sum(r['sentences'] for r in x), found_in_source=sum(r['found_in_source'] for r in x)) for e in sorted({r['era'] for r in ex})}
k = sum(r['faults'] > 0 for r in ex)
out = dict(note='The counts below are the worker’s own. The reviewed estimates replace them.', reviewed_any_fault_percent=[10, 4, 37], reviewed_serious_percent=[2, 0.4, 12], profiles_examined=len(ex), any_fault=k, any_fault_rate=wil(k, len(ex)), serious=0, serious_rate=wil(0, len(ex)), sentences=sum(r['sentences'] for r in ex), found_in_source=sum(r['found_in_source'] for r in ex), status=Counter(r['status'] for r in rows), no_files_named=[r['item'] for r in rows if r['names_source_files'] == 'no'], by_era=era, findings=Counter(r['group'] + ' ' + r['severity'] for r in F))
json.dump(out, open(O / 'rates.json', 'w'), indent=1); print(json.dumps(out, indent=1))

C = [('cyril-of-alexandria', 'The contested election, the Novatian churches, the threat, the night attack, the synagogues, the monk Ammonius and his honors', T + 'npnf202_socrates-sozomen-ecclesiastical-histories.xml', '19091; 19484', 'Follows Socrates closely and says he was hostile to Cyril.'),
 ('priscillian', 'Saragossa, the imperial order, Damasus and Ambrose, Bordeaux, the two hearings, the deaths, Ithacius and Martin', T + 'npnf211_sulpitius-severus-vincent-lerins-cassian.xml', '11449; 11649', 'Rightly calls the confession the court’s findings.'),
 ('fabiola-of-rome', 'The unnamed faults, the second marriage, the penance, the hospital', T + 'npnf206_jerome-principal-works.xml', '17396; 17456; 17542', 'Right where the map story is wrong.'),
 ('moses-the-black', 'Driven out by his master, the four robbers, six years standing, death at seventy-five', T + 'palladius_lausiac-history_clarke1918.txt', '333-341', 'Close to Palladius throughout.'),
 ('melania-the-elder', 'Widowed at twenty-two, Nitria, the governor, the monastery, the return to Rome', T + 'palladius_lausiac-history_clarke1918.txt', '499-503; 537', ''),
 ('olympias-of-constantinople', 'The prefect, the refusal, the fine, Cyzicus; the trust until thirty', T + 'npnf202_socrates-sozomen-ecclesiastical-histories.xml; ' + T + 'palladius_dialogue-life-of-chrysostom_moore1921.txt', '44205; 9516-9528', ''),
 ('al-baladhuri', 'The church of Saint John, the terms of Damascus and Najran, his death', T + 'baladhuri_origins-of-the-islamic-state-v1_hitti1916.txt', '743; 4559; 8151-8168', 'Handles a sensitive story fairly.'),
 ('simon-i-of-alexandria', 'The poisoners, the bishop for India, the caliph’s punishment', T + 'chronicle-of-seert_histoire-nestorienne-premiere-partie-fasc2-patrologia-orientalis-5-ara-fra_scher-dib1910.txt', '1744; 1981-2027; 2121', ''),
 ('michael-i-of-alexandria', 'The beard pulled out before Marwan', T + 'chronicle-of-seert_histoire-nestorienne-premiere-partie-fasc2-patrologia-orientalis-5-ara-fra_scher-dib1910.txt', '8469', ''),
 ('yahya-ibn-said-of-antioch', 'The attack of 966 and the killing of the patriarch', T + 'po18_patrologia-orientalis-t18-yahya-ibn-said-histoire-ara-fra_kratchkovsky-vasiliev1924.txt', '50502', 'Yahya also blames Jews more than Muslims. The profile leaves this uncorroborated charge out.'),
 ('isidore-of-seville', 'Sixty-six bishops; no Jew to be forced; the forced to be held', T + 'collectio-canonum-ecclesiae-hispanae-toledo-iii-lat_1808.txt', '38616; 40203', 'States both halves of the canon.'),
 ('reccared', 'The bribe refused over the law against the Jews', T + 'npnf213_gregory-great-ephraim-syrus-aphrahat.xml', '3934', ''),
 ('patrick-of-ireland', 'Fourteen days in irons, the enslaved women, the captives sold', T + 'patrick_writings-and-life-with-muirchu-eng_white1920.txt', '2433; 2596; 3076', ''),
 ('jacob-baradaeus', 'The horsemen, thirty or forty miles, a hundred thousand, “a simple man”', T + 'po18_patrologia-orientalis-t18-yahya-ibn-said-histoire-ara-fra_kratchkovsky-vasiliev1924.txt; ' + T + 'john-ephesus_ecclesiastical-history-part3_paynesmith1860.txt', '44064-44207; 11968', ''),
 ('julian-missionary-to-the-nobadae', 'The king’s answer, the caves, two years, Bishop Theodore', T + 'john-ephesus_ecclesiastical-history-part3_paynesmith1860.txt', '11090', ''),
 ('elias-of-nisibis', 'Ordained 994, bishop 1002, metropolitan 1008', T + 'elias-of-nisibis_opus-chronologicum-lat_brooks-chabot-csco1910.txt', '8577', ''),
 ('cedd-and-chad', 'The Lent fast, the interpreter at Whitby, the wind', T + 'bede_ecclesiastical-history-english-people_giles1903.txt', '7630; 7970; 9091', ''),
 ('evagrius-scholasticus', 'The wedding night, the charge against Gregory', T + 'evagrius-scholasticus_ecclesiastical-history_walford1846.txt', '11417; 11453', ''),
 ('teresa-of-avila', 'Báñez and the manuscript; never seen again; seventeen houses', T + 'teresa-of-avila_life_lewis1904.txt; ' + T + 'teresa-of-avila_book-of-foundations_lewis1913.txt', '1153; 2390; 767', '')]
with open(O / 'examined-correct.jsonl', 'w') as h:
    for a, b, c, e, n in C: h.write(json.dumps(dict(item=a, claims_checked=b, source_file=c, source_lines=e, note=n), ensure_ascii=False) + '\n')
json.dump(dict(workstream='W4e', updated_utc='2026-12-25', done=['228 of 229 unsampled people profiles read with judgment', 'all quotations of the 259 profiles searched for in the files they name', 'profiles compared with tradition, story and map texts that name the same person'], in_progress=[], remaining=['most sentences not confirmed in a source tonight (tally.csv)', 'the profile of Polycrates, almost all on the held subject'], blockers=[], counts=dict(Counter(r['status'] for r in rows)), findings=dict(Counter(r['severity'] for r in F)), paths=dict(corrections='corrections/Corrections.md', findings='findings.jsonl', correct='examined-correct.jsonl', tally='tally.csv', rates='rates.json', quotes='quote-check.jsonl')), open(O / 'progress.json', 'w'), indent=1)
