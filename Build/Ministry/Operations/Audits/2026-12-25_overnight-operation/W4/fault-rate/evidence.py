"""evidence.csv: for each sampled text, source lines opened: every quotation found whole in a named file, plus the anchors below. Run from the repo root."""
import csv, html, json, re
from pathlib import Path
W = Path('Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W4/fault-rate'); T = Path('cic/texts')
M = {m['id']: m for m in json.load(open('cic-website/data/world-census.json'))['movements']}
S = json.load(open(W / 'sample.json'))
A = {  # item: [(file prefix, regex; a space matches any whitespace)]
 'abbess-bugga': [('ildefonsus-julian', 'Buggan celebramus'), ('acta-sanctorum_martii-tomus-3', 'cognomento Buggan')],
 'auxentius-of-durostorum': [('auxentius', 'non sufficio et penitus'), ('auxentius', r'Dorostorum \(Silistria'), ('auxentius', 'Ludwig Traube'), ('auxentius', r'W\. Luft überein')],
 'avitus-of-vienne': [('avitus-vienne', 'c. a. 460'), ('avitus-vienne', 'sua perfidia perdito'), ('avitus-vienne', 'eligitis')],
 'caesarius-of-arles': [('facundus', 'Burdegalensem'), ('facundus', 'argenteum discum'), ('facundus', 'Alarico regi'), ('concilia-aevi', r'Arausicanum a\. 529')],
 'columba': [('bede_ecclesiastical', 'whatsoever he was himself'), ('adomnan', 'must stop at the foot')],
 'dhuoda': [('dhuoda', 'picturam speculi'), ('dhuoda', 'ardentis in pectore'), ('dhuoda', 'Elefanto'), ('prudentius', 'dolo magis quam'), ('prudentius', 'dolosius captus')],
 'dionysius-of-alexandria': [('anf06', 'purpose of their coming'), ('npnf204', 'ship-builder from the boat'), ('npnf208', 'ill-grown sapling'), ('npnf201', 'half dead, and left the dead')],
 'dionysius-of-tel-mahre': [('barhebraeus_chronicon-ecclesiasticum-vol1', 'in horto ambulantem'), ('barhebraeus_chronicon-ecclesiasticum-vol1', 'Apschinus'), ('michael-the-syrian_chronique-tome3', 'diacre le vendredi'), ('michael-the-syrian_chronique-tome3', 'chacun cinq dinars')],
 'eusebius-of-nicomedia': [('npnf203', 'Who has taught these'), ('npnf202', 'Five only would not'), ('philostorgius', 'within three months'), ('jerome_eusebii', 'Arrianum dogma')],
 'fulgentius-of-ruspe': [('fulgentius', 'fulget Roma terrestris'), ('fulgentius', 'vindictam'), ('chronica-minora-2', 'CXX episcopos')],
 'heraclius': [('sebeos', 'triarcbe Serge'), ('sebeos', 'croix du Seigneur resta'), ('mansi_sacrorum-conciliorum-collectio-tomus-10', 'nomini Heraclium')],
 'hilary-of-poitiers': [('npnf209', 'Though long ago'), ('npnf211', 'guilt of heresy'), ('npnf211', 'an exorcist'), ('npnf103', 'no mean authority')],
 'hippolytus-of-rome': [('anf05', 'worshippers of two gods'), ('anf05', 'a sin unto death'), ('anf05', 'light of light')],
 'innocent-iii': [('mirbt', 'Sicut universitatis conditor'), ('theiner_vetera-monumenta-slavorum', 'nuper ad apostolice sedis')],
 'leo-of-rome': [('npnf212', 'things secular stand'), ('prosper', 'auxilio dei fretus')],
 'macrina-the-younger': [('gregory-nyssa_life-of-macrina_clarke', 'freed us from the fear'), ('gregory-nyssa_life-of-macrina_clarke', 'a sack had been'), ('gregory-nyssa_life-of-macrina_clarke', 'to be absent only')],
 'marcion-of-pontus': [('anf01', 'Marcion, a man of Pontus')],
 'martin-i-of-rome': [('liber-pontificalis_texte', 'de civitate Tudertina'), ('mansi_sacrorum-conciliorum-collectio-tomus-10', 'folia ex arboribus'), ('mansi_sacrorum-conciliorum-collectio-tomus-10', 'cum clamore Troilus')],
 'novatian': [('npnf201', 'insignificant corner of'), ('npnf201', 'body and blood of our Lord Jesus Christ that'), ('npnf202', 'Celestinus took away'), ('npnf202', 'suffered martyrdom in the reign')],
 'pelagius': [('pelagius_epistula', 'nullus tibi'), ('prosper', 'Agricola Pelagianus'), ('npnf105', 'fourteen bishops')],
 'philoxenus-of-mabbug': [('chronicle-of-edessa_cowper', 'Xenaias from'), ('evagrius-scholasticus_eccl', 'grave in the'), ('chronica-minora-pars-prior', 'doctor magnus')],
 'theodora-wife-of-justinian': [('michael-the-syrian_chronique-tome2', "l'an 20 de Justinianus"), ('evagrius-scholasticus_eccl', 'mutual un'), ('john-ephesus_lives', 'called Hormisda')],
 'theodore-of-tarsus': [('wasserschleben', 'Discipulus Umbrensium')],
 'tirechan': [('patrick_writings', 'not earlier than a')],
 'vardan-mamikonian': [('eghishe', 'one thousand and thirty-six'), ('eghishe', 'stoned to death on the')],
 'venantius-fortunatus': [('paul-the-deacon', 'Instantly the disease')],
 'palestinian-church-pre-constantinian': [('npnf201', 'one hundred and sixteen years'), ('npnf201', 'oil once failed'), ('npnf201', 'first bound their own'), ('anf06', 'truly a paradise to us'), ('anf04', 'few days I have')],
 'melitian-schism': [('npnf214', 'deal gently with Meletius'), ('bell_jews', r'In the year 512'), ('bell_jews', 'most important of the whole archive'), ('bell_jews', 'Meletians, I mean')],
 'palestinian-ascetic-monasticism-early': [('jerome_opera-pl23-part1', 'Necdum enim tunc'), ('jerome_opera-pl23-part1', 'Thabathe')],
 'church-of-caucasian-albania': [('movses-dask', 'the assembly of Aghuen')],
 'gothic-and-vandal-homoian-christianity': [('auxentius', 'ipsis tribus'), ('victor-of-vita_historia', 'exilio crudeli')],
 'cyrillo-methodian-slavic-christianity': [('ginzel', 'Pilaticos')],
 'late-anglo-saxon-christianity': [('alfred', 'So general was its decay'), ('alfred', 'before it had been all ravaged')],
 'armenian-cilicia': [('rhc-armeniens_documents-armeniens-t1', r'L[ée]on [IT]+ \(1198'), ('rhc-armeniens_documents-armeniens-t1', 'veuve de ce dernier')],
 'maronite-christianity': [('william-tyre_historia-rerum-in-partibus-transmarinis-gestarum-v2', 'haeresiarchae errorem')],
 'byzantine-church-palaiologan': [('doukas', 'aliter tradidere')],
 'carthusians-later-middle-ages': [('kempis_founders', 'though hidden'), ('kempis_founders', 'cell as being a guest'), ('cloud-of-unknowing_cloud', 'William Tregoose'), ('cloud-of-unknowing_cloud', 'Richard Methley'), ('hilton_scale-of-perfection', 'dated 1499'), ('love_mirror', 'fedde with mylke'), ('love_mirror', 'presented to Archbishop')],
 'lutheran-wittenberg-and-its-congregations': [('luther_works-v1', 'forwarded to the Archbishop')],
 'schwenckfelders': [('schwenckfeld_corpus', 'proposed a Stillstand')],
 'armenian-apostolic-church-era-8': [('ormanian', 'imprisoned at Seven-Towers'), ('ormanian', 'proclaimed supreme patriarch'), ('issaverdens_armenia-and-the-armenians-v2', 'thereupon he was decapitated'), ('serpos_dissertazione', 'a battezzarsi'), ('chamich', '1810 Ephraim proceeded')],
 'vietnamese-catholicism-to-1815': [('launay_histoire-generale-de-la-societe-des-missions-etrangeres-t1', 'arriva au Tonkin le'), ('launay_histoire-generale-de-la-societe-des-missions-etrangeres-t1', 'Apostolatis officium')],
 'confessional-lutheran-revival-emigrations': [('loehe', 'Deaconess Institute')],
 'plymouth-brethren-and-dispensational-formation': [('groves_memoir', 'Bellett'), ('muller_life-of-trust', 'never asked any')],
 'protestantism-in-latin-america': [('thomson', '6th October'), ('thomson', 'round Cape Horn'), ('congress-christian-work-latin-america_panama-1916-v1', '149 representatives')],
 'council-of-ephesus-431': [('nestorius_bazaar', 'Who was judge'), ('hefele_history-of-the-councils-v3', 'persuasion and force'), ('wigram_introduction', 'nor had they formally')],
 'council-of-sardica-343': [('npnf202', 'divides the Illyrians')],
 'councils-of-ariminum-and-seleucia-359': [('augustine_arian', 'trecentis et')],
 'councils-of-rome-and-carthage-251': [('anf05', 'neither should hope of communion'), ('anf05', 'grant peace, not to those')],
 'council-of-chalcedon-451': [('npnf214', 'Leo and Cyril taught'), ('evagrius-scholasticus_eccl', 'temple of Serapis')],
 'council-of-dvin-609': [('stepanos-taron_arm', 'geistliche Schwert'), ('ormanian', r'synod of Douine \(609')],
 'second-council-of-constantinople-553': [('evagrius-scholasticus_eccl', 'bishop of Amasea')],
 'third-council-of-toledo-589': [('paulus-emer', 'supra naviculam'), ('chronica-minora-2', 'primo regni sui anno')],
 'first-council-of-constantinople-381': [('npnf202', 'thirty-six in number')],
}
cache = {}
def raw(f):
    if f not in cache:
        t = open(f, encoding='utf-8', errors='replace').read()
        cache[f] = re.sub(r'<[^>]+>', lambda m: re.sub(r'[^\n]', ' ', m[0]), t) if f.endswith('.xml') else t
        cache[f] = cache[f].lower().replace('’', "'")
    return cache[f]
def find(f, words):
    m = re.search(r'[^\w]+'.join(map(re.escape, words)), raw(f)); return m and raw(f).count('\n', 0, m.start()) + 1
rows = []; miss = []
for k in S['people'] + [t for _, t in S['traditions']] + S['councils']:
    m = M[k]; fs = sorted({x for x in re.findall(r'cic/texts/[\w.\-]+\.(?:txt|xml)', json.dumps(m)) if Path(x).exists()})
    for q in re.findall(r'[“"]([^”"]{12,})[”"]', m['longDescription']):
        w = re.findall(r"[\w']+", q.lower().replace('’', "'"))
        for f in fs:
            n = find(f, w)
            if n: rows.append((k, 'quotation', q, f, n)); break
    for pre, rx in A.get(k, []):
        fl = sorted(T.glob(pre + '*')); hit = None
        for f in fl:
            x = re.search(re.sub(r'\\? ', r'(?:[-¬]?\\s+)', rx.lower()), raw(str(f)))
            if x: hit = (str(f), raw(str(f)).count('\n', 0, x.start()) + 1); break
        rows.append((k, 'claim', rx, *hit)) if hit else miss.append((k, pre, rx))
with open(W / 'evidence.csv', 'w', newline='') as o:
    c = csv.writer(o); c.writerow(['item', 'kind', 'searched_for', 'source_file', 'line']); c.writerows(rows)
got = {r[0] for r in rows}
print(len(rows), 'rows;', len(got), 'texts; not found:', *miss, sep='\n '); print('no evidence row:', [k for k in S['people'] + [t for _, t in S['traditions']] + S['councils'] if k not in got])
