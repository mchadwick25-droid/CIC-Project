T = 'cic/texts/'
F = [
 dict(item='marcion-of-pontus', original_claim='and gave it money, two hundred sesterces, in the first warmth of his faith.',
  problem='Two hundred sesterces is a trifling sum. Tertullian’s Latin is “ducentis sestertiis”, which is usually read as two hundred thousand, a fortune. The profile follows the held English translation. Its card repeats the figure and says the sources give no modern value.',
  defect_type='sum misread', severity='major', source_file=T + 'tertullian_quae-supersunt-t2-polemica-lat_oehler1853.txt; ' + T + 'anf03_tertullian.xml', source_lines='1777; 21339-21341',
  source_passage='cum ducentis sestertiis quae ecclesiae intulerat … with the two hundred sesterces which he had brought into the church',
  proposed_wording='and gave it a fortune in the first warmth of his faith: two hundred thousand sesterces, by the usual reading of Tertullian’s Latin.',
  confidence='Dominant Modern Reconstruction', conflicting_evidence='The held English translation (Ante-Nicene Fathers) prints two hundred.',
  supporting_evidence='A web search summary reports that the Catholic Encyclopedia article on the Marcionites gives two hundred thousand. The article itself was not opened.',
  remaining_uncertainty='The Latin form can be read either way; no held commentary settles it. Cite a modern edition before release.'),
 dict(item='columba', original_claim='leaving home for good.', problem='He settled in Britain, but he went back. Adomnán tells of a stay in Ireland, with a visit from Durrow to the monks of Clonmacnoise, and the profile’s own translator dates it about 585.',
  defect_type='overstatement', severity='minor', source_file=T + 'adomnan_life-of-saint-columba_huyshe1905.txt', source_lines='1512-1516; 2734-2737',
  source_passage='It was in about the year 585 that, as Adamnan tells us, Columba visited the monasteries of Durrow … and St. Kiaran’s monastery of Clonmacnoise',
  proposed_wording='and he made his home there, going back to Ireland only on visits.', confidence='Documented'),
 dict(item='leo-of-rome', original_claim='In July 451 Leo accepted it and sent his envoys.', problem='His letter to the council, which introduces the envoys, is dated 26 June 451. The July letter to the empress says they have already been sent.',
  defect_type='wrong month', severity='minor', source_file=T + 'npnf212_leo-great-gregory-great.xml', source_lines='8570', source_passage='Dated 26th of June, in the consulship of the illustrious Adelfius (451)',
  proposed_wording='In June 451 Leo accepted it and sent his envoys.', confidence='Documented', remaining_uncertainty='The editors note that the day may be 27 June.'),
 dict(item='byzantine-church-palaiologan', original_claim='The emperor and the patriarch went to Italy, and in 1439 they signed a union with Rome at the Council of Florence.',
  problem='The patriarch, Joseph II, did not sign. He died at Florence on 10 June 1439, and the Greeks signed on 5 July. The “why” field makes the same mistake.',
  defect_type='act given to a dead man', severity='major', source_file=T + 'doukas_historia-byzantina-grc-lat_bekker1834.txt; ' + T + 'sphrantzes-cananus-anagnostes_chronicles-grc-lat_bekker1838.txt', source_lines='32660-32664; index, “Iosephus patriarcha … Florentiae moritur”',
  source_passage='patriarcham scilicet Iunii die 10 … obiisse. decreto vero non subsignaverunt Graeci nisi Iulii sequentis die 5 (OCR corrected)',
  proposed_wording='The emperor and the patriarch went to Italy. The patriarch died at Florence in June 1439, and in July the emperor and the Greek bishops with him signed a union with Rome.',
  confidence='Documented', conflicting_evidence='Doukas’s own text has the patriarch die after the union; his editor’s note corrects him from those who were present.', remaining_uncertainty='Correct the “why” field in the same pass.'),
 dict(item='confessional-lutheran-revival-emigrations', original_claim='In 1817 the king of Prussia ordered his Lutheran and Reformed subjects into one united church.',
  problem='The declaration of 27 September 1817 calls for the union and says he is far from wanting to force it or decide it for them. The force came later, over the common order of worship. The “why” field makes the same mistake.',
  defect_type='appeal reported as an order', severity='major', source_file=T + 'nitzsch_urkundenbuch-der-evangelischen-union-deu_bonn1853.txt; ' + T + 'foerster-erich_die-entstehung-der-preussischen-landeskirche-bd1-2-deu_mohr1905-1907.txt', source_lines='6479-6488; note on p. 278, correcting Nitzsch',
  source_passage='so weit bin Ich, ihre Rechte und Freiheiten achtend, davon entfernt, sie aufdringen und in dieser Angelegenheit etwas verfügen und bestimmen zu wollen (Fraktur scan, OCR corrected by hand)',
  proposed_wording='In 1817 the king of Prussia called on his Lutheran and Reformed subjects to join in one united church. He wrote that he would not force it on them, but in the 1830s his government did use force.',
  confidence='Documented', supporting_evidence='The text’s own next lines tell of the fines, jail and broken-up services.', remaining_uncertainty='The date when force began (about 1830) is from general knowledge. Correct “why” and the relations summary in the same pass.'),
 dict(item='late-anglo-saxon-christianity', original_claim='In the Viking wars, Alfred of Wessex wrote, the churches were ravaged and burned, and learning all but died out.',
  problem='Alfred puts the loss of learning before the ravaging. The churches then stood full of books, he says, but God’s servants could not understand them.',
  defect_type='cause reversed', severity='major', source_file=T + 'alfred-the-great_west-saxon-version-of-gregorys-pastoral-care-ang-eng_sweet1871.txt', source_lines='256-261; 303-312',
  source_passage='I saw, before it had been all ravaged and burnt, how the churches throughout the whole of England stood filled with treasures and books … but they had very little knowledge of the books',
  proposed_wording='Before the Viking wars ravaged and burned them, Alfred of Wessex wrote, the churches of England stood full of books, but few of God’s servants could understand them. Learning had already decayed.', confidence='Documented'),
 dict(item='late-anglo-saxon-christianity', original_claim='When Alfred set out to rebuild, he wrote, he could not think of one man south of the Thames who could translate a Latin letter.',
  problem='Alfred says this of the time when he came to the throne, not of the later time when he began the translations. By then, he says, there were learned men again.',
  defect_type='wrong time', severity='minor', source_file=T + 'alfred-the-great_west-saxon-version-of-gregorys-pastoral-care-ang-eng_sweet1871.txt', source_lines='256-262', source_passage='There were so few of them that I cannot remember a single one south of the Thames when I came to the throne.',
  proposed_wording='When he came to the throne, he wrote, he could not remember one man south of the Thames who could translate a Latin letter.', confidence='Documented'),
 dict(item='maronite-christianity', original_claim='What is clear is that when the crusaders came, the Maronites joined in communion with Rome.',
  problem='The one witness the text names puts the union around 1182, more than eighty years after the crusaders arrived. William of Tyre says the Maronites went to Aimery, the Latin patriarch of Antioch, after nearly five hundred years apart.',
  defect_type='two dates run together', severity='minor', source_file=T + 'william-tyre_historia-rerum-in-partibus-transmarinis-gestarum-v2-lat-fra_rhc1844.txt', source_lines='26903-26920',
  source_passage='cum per annos pene quingentos cujusdam Maronis haeresiarchae errorem fuissent secuti … ad patriarcham Antiochenum Aimericum … accesserunt',
  proposed_wording='What is clear is that in the age of the crusades the Maronites joined in communion with Rome.', confidence='Widely Accepted', remaining_uncertainty='Later Maronite writers claim an unbroken communion. William writes from the Latin side.'),
 dict(item='protestantism-in-latin-america', original_claim='It drew 304 delegates and visitors from 21 nations.',
  problem='The congress’s own report counts 304 representatives without the visitors: 149 from Latin America and 155 from the United States, Canada, England, Spain and Italy. The local visitors came on top. It speaks of twenty-two nations.',
  defect_type='wrong count', severity='minor', source_file=T + 'congress-christian-work-latin-america_panama-1916-v1_1917.txt', source_lines='1322-1343', source_passage='149 representatives from the former and 155 from the United States, Canada, England, Spain and Italy. This did not include 174 accredited visitors from Panama and the Canal Zone',
  proposed_wording='Its report counts 304 delegates, 149 of them from Latin America, with local visitors besides.', confidence='Documented',
  remaining_uncertainty='The next sentence, “Few of them were Latin Americans”, needs its own source. The 149 came from Latin America; the report does not say there how many were missionaries from abroad. Volume 3 gives 204 local visitors, not 174.'),
 dict(item='vietnamese-catholicism-to-1815', original_claim='Lambert de la Motte reached Tonkin in 1670.', problem='He sailed on 23 July 1669 and reached Tonkin on 30 August 1669. The ordinations and the synod of February 1670 followed.',
  defect_type='wrong year', severity='minor', source_file=T + 'launay_histoire-generale-de-la-societe-des-missions-etrangeres-t1-fra_1894.txt', source_lines='12098; 12127-12128', source_passage='Le 23 juillet: il arriva au Tonkin le 30 août suivant après avoir touché à l’île de Hai-nan.',
  proposed_wording='Lambert de la Motte reached Tonkin in August 1669.', confidence='Documented', remaining_uncertainty='Launay counts ten men given minor orders and twenty given the tonsure (lines 12400-12401), not the 48 in the text. The book by George Dutton that the entry names is not held, so the 48 is unresolved.'),
 dict(item='cluniac-reform-monasticism', original_claim='By the eleventh century Cluny\'s church was the largest in Christendom.',
  problem='The great church was only begun in 1088 and was dedicated in 1130, after this entry closes.', defect_type='wrong date', severity='minor', source_file='', source_lines='', source_passage='',
  proposed_wording='In 1088 the monks began a new church, and when it was finished in the next century it was the largest in Christendom.', confidence='Widely Accepted', status='examined',
  supporting_evidence='General knowledge, matched by a web search summary (construction 1088, dedication 1130). No page or held source was opened.', remaining_uncertainty='From general knowledge; no source opened. Not counted in the fault rate.'),
]
for r in F:
    if "Cluny\\'s" in r['original_claim']: r['original_claim'] = r['original_claim'].replace("\\'", "'")
E = [
 dict(item='heraclius', original_claim="Macler's note to Sebeos says the patriarch Sergius crowned Heraclius on 6 October 610.", problem='The facts checked are right, but the profile reads as a list of what notes say. It opens on an editor’s footnote and names people and texts without introducing them.', defect_type='text about the text', severity='editorial', proposed_wording='Recast from the events, with the notes in the source list.'),
 dict(item='innocent-iii', original_claim='In October of that year he wrote to Acerbus.', problem='The facts checked are right. Acerbus is not introduced, and one letter takes half the profile.', defect_type='name not introduced', severity='editorial', proposed_wording='In October of that year he wrote to Acerbus, a leading official in Tuscany.', remaining_uncertainty='His office is from general knowledge.'),
]
C = []
import csv as _c, collections as _k
_ev = _k.OrderedDict()
for _r in _c.DictReader(open('Build/Ministry/Operations/Audits/2026-12-25_overnight-operation/W4/fault-rate/evidence.csv')):
    _ev.setdefault(_r['item'], _k.OrderedDict()).setdefault(_r['source_file'], []).append(_r['line'])
_bad = {r['item'] for r in F}
for _i, _d in _ev.items():
    if _i in _bad: continue
    C.append(dict(item=_i, claims_checked='Sample text. The quotations and claims listed for it in fault-rate/evidence.csv', source_file='; '.join(_d), source_lines=' | '.join(', '.join(v) for v in _d.values()),
        note='No fault found in the sentences checked. fault-rate/tally.csv says how many were.'))
