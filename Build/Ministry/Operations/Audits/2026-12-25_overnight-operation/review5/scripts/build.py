"""Writes verdicts.jsonl and controls.jsonl. Run: python3 build.py <W4d findings.jsonl> <output folder>"""
import json, re, sys, collections
F = {json.loads(l)['id']: json.loads(l) for l in open(sys.argv[1])}; O = sys.argv[2] + '/'
def syl(w):
    w = re.sub(r'[^a-z]', '', w.lower()); n = len(re.findall(r'[aeiouy]+', w)) or 1
    if w.endswith('e') and not w.endswith('le') and n > 1: n -= 1
    if w.endswith('ed') and not w.endswith(('ted', 'ded')) and n > 1: n -= 1
    return n
def grade(t):
    S = [s for s in re.split(r'(?<=[.!?:])\s+', t) if s]; w = re.findall(r"[A-Za-z0-9À-ž’'-]+", t)
    return round(.39*len(w)/len(S) + 11.8*sum(map(syl, w))/len(w) - 15.59, 1)
T = 'cic/texts/'; V = []
def v(n, verdict, src, lines, passage, reasons, decision='', wording='', sev=''):
    f = F['W4d-%03d' % n]; w = wording or f['proposed_wording']
    V.append(dict(finding_id=f['id'], item=f['item'], worker_severity=f['severity'], verdict=verdict, reviewer_severity=sev or f['severity'],
      source_file=src, source_lines=lines, passage=passage, reasons=reasons, reviewer_wording=wording, grade_worker_wording=grade(f['proposed_wording']),
      grade_reviewer_wording=grade(wording) if wording else None, decision_needed=decision, status='independently_checked'))
C, CC, SC, CF = 'confirmed', 'confirmed_with_changes', 'severity_changed', 'candidate_faulty'
# blocking
v(11, C, T+'renaudot_historia-patriarcharum-alexandrinorum-jacobitarum-lat_1713.txt', '23805-23870; 21520-21530', 'Jam enim sex Patriarchae Alexandriae fuerunt, qui regionis nostrae nullam rationem habuerunt',
  'The break ran from the time of Patriarch Cosmas to Philotheus, who sent Daniel. Renaudot says it in both lives. The wording is true and the two repeats are right.', sev='blocking')
v(15, SC, T+'paiva-manso_historia-do-congo-documentos-por_1877.txt', '2499-2580 (18 October 1526); 3045-3049 (28 March 1536)', 'possemos por ley que todo homem bramco … o fará ssaber a três fidallgos e oficiaes de nossa corte',
  'The law is real and the 1536 letter shows the trade going on. But the page says that the July letter does not tell what came of the plea, and that is literally true. The fault is a serious omission, not a false statement. The law was Afonso’s own act, not Portugal’s answer, so “His next letter tells us” in the worker’s summary goes too far. The replacement text is accurate.', sev='major')
v(33, CC, T+'cavazzi_istorica-descrizione-tre-regni-congo-matamba-angola-ita_alamandini1687.txt', '37766-37795; 39500-39560; 43548-43575', 'Abiurati gli errori della passata vita … prende Marito conforme il rito della Chiesa Romana (long s and OCR corrected)',
  'Confirmed in the chapter summary and in the narrative. The replacement is true. Missed repeat: Voices says that Njinga is “known only through his hostile account”. Cavazzi served at her court and praises her last years.',
  wording='Then, he says, she came back. She gave up that life in public, married in the church’s way, built churches and wrote to the pope. She died a Catholic. [Voices: “Njinga — queen of Matamba, known here only through Cavazzi, who served at her court”]', sev='blocking')
v(23, CF, 'OUTSIDE SOURCE FOUND. https://www.attalus.org/armenian/smam1.htm to smam6.htm (the Armenian Passion, tr. K. Maksoudian); Lang’s English of the Georgian text, quoted at https://christiansaints.buzzsprout.com/1443073/9378807; Library: '+T+'po18_patrologia-orientalis-t18-yahya-ibn-said-histoire-ara-fra_kratchkovsky-vasiliev1924.txt', 'Armenian Passion ch. XV; PO 18 line 7423', 'at the beginning of the seventh year of her tribulation, bondage and incarceration, the blessed one was taken ill from the excessive torture; “He beat her very severely with clubs”',
  'The fault is real: both ancient accounts have her die ill in the seventh year of prison. But the replacement says he “had her beaten”. Both accounts and the page’s own story say that he beat her himself. “After seven years” in the repeat should be after six years, in the seventh. The Armenian calendar in the Library says her husband put her to death “after many tortures”, so the page misstates how she died, not who was to blame: major, not blocking. The story’s “watched the seven years pass” needs the same small correction.',
  wording='He left Christianity for Zoroastrianism, and she would not follow him. He beat her and locked her up in chains. She died there in the seventh year.', sev='major')
# majors
v(1, SC, T+'npnf211_sulpitius-severus-vincent-lerins-cassian.xml; '+T+'priscillian_quae-supersunt-lat_schepss1889-csel18.txt; '+T+'hefele_history-of-the-councils-v2-326-429_oxenham1876.txt', '11500-11510; 4606-4607; 17956-18015', 'nullum autem in Caesaraugustana synhodo fuisse damnatum',
  'The two witnesses do disagree about persons. But the page says “condemned it”, meaning the movement, and the council’s own canons do condemn its practices: women at private meetings, Sunday fasting, absence in Lent. The page is defensible and thin. The replacement is true and better.', sev='minor')
v(4, C, T+'npnf202_socrates-sozomen-ecclesiastical-histories.xml', '17305-17307', 'those which were published by himself, and such as were noted down by short-hand writers as he delivered them', 'The page gives a cause no source gives. The replacement is what Socrates says.')
v(7, C, T+'npnf212_leo-great-gregory-great.xml', '24522-24612', 'he that seeks, not this ministry of a good work, but the glory of distinction … even knows not what it is', 'Gregory calls the desire sometimes laudable. He also warns those who seek office, so the page overstates a real theme. The replacement follows chapter 8 closely.')
v(9, CC, T+'michael-the-syrian_chronique-tome3-livres-xii-xxi-fra_chabot1905.txt', '102-110', 'Il les y contraignit par les tortures, et les hommes apostasièrent au nombre d’environ cinq mille', 'Confirmed. “Most were left” is not in a source, and Michael says “about”.',
  wording='They were taxed, but as a rule they were left to keep their confession. There were grim exceptions. Their historian Michael says that the caliph al-Mahdi used torture to make about five thousand Christian Arab men near Aleppo become Muslims.')
v(10, C, T+'quatremere_memoires-geographiques-et-historiques-sur-l-egypte-tome2-fra_quatremere1811.txt', '1778-1783; 1846-1905', 'Vous livrerez chaque année trois cent soixante esclaves, des deux sexes', 'The slaves are in the treaty and the return goods are named after it. The replacement is true.')
v(24, C, T+'quatremere_memoires-geographiques-et-historiques-sur-l-egypte-tome2-fra_quatremere1811.txt', '1778-1783; 1846-1905', 'Vous livrerez chaque année trois cent soixante esclaves, des deux sexes', 'Same evidence as 010. The replacement is true.')
v(12, CC, T+'renaudot_historia-patriarcharum-alexandrinorum-jacobitarum-lat_1713.txt', '23815-23832', 'Mulier enim Regnum obtinens super filios Hamavta … Aethiopiam invasit … Ecclesias diruit', 'Confirmed. The letter is of the time, but it survives in a church history written in the next century. It is the same letter as in 011, so the page should say so once. Missed repeats: Voices (“cannot be checked against contemporary sources”) and How Sure (“rests only on late, hostile accounts that cannot be verified”).',
  wording='The name Gudit comes from much later. But the letter of that Ethiopian king, kept in the history of the Egyptian church, says that a queen had invaded, burned cities and torn down churches.')
v(16, C, T+'paiva-manso_historia-do-congo-documentos-por_1877.txt', '790-855', 'vynte esprivos pera em portugal nos comprar allguum vistido', 'Slaves as a royal gift, as gifts to a captain, and as payment for clothes are all in the letter of 5 October 1514. The replacement is true.')
v(20, CF, T+'dollinger_declarations-and-letters-on-the-vatican-decrees-1869-1887_1891.txt', '4114-4117 (18 October 1874); 5715-5719 (1887)', 'I consider that I belong by conviction to the Old Catholic Community. I believe it has a high mission to fulfil', 'The worker quotes 1887 and misses 1874, in the same book. The page says that he led the refusal, which is true. “He would not join” gives half of his own words. A fuller sentence is useful, but this is minor.',
  wording='a body of German, Swiss and Austrian Catholics refused to accept it. They were professors, priests and laypeople. Their best-known voice was the church historian Ignaz von Döllinger. In 1874 he said that he belonged with them by conviction. In 1887 he wrote that he would not be part of a breakaway church.', sev='minor')
v(25, CC, T+'racki_bogomili-i-patareni-rad-x-hrv_jazu1870.txt', '4650-4685', 'hoc est secretum hereticorum de Concorezio, portatum de Bulgaria Nazario suo episcopo, plenum erroribus', 'Confirmed that “none survives” is too strong. The replacement states as fact that the book is theirs, while its own note calls that debated.',
  wording='Almost none of their own writing survives. One book may be theirs, the Questions of John. A note in the Latin copy says that it was brought from Bulgaria.')
v(29, CF, T+'lutzow_bohemia-historical-sketch_1920.txt', '12626 (9 July 1609); 10765-10778 (1485)', 'the king on July 9, 1609, signed the Letter of Majesty', 'The order of events is wrong on the page, as reported. But “only tolerated” is false for the Utraquists: the peace of Kutná Hora in 1485 confirmed their Compacts and their churches. The worker also says that no Library work dates the letter; three do (two by Lützow, one by Müller).',
  wording='In 1609, near the end of its final century, the Letter of Majesty guaranteed religious freedom. It lasted eleven years: [and later] In that century it had produced lasting work')
v(37, CC, T+'dyer_revival-in-india_1907.txt', '1599-1606', 'In January, 1905, she told her pupils about it, and called for volunteers to meet with her daily for special prayer for a Revival in India', 'Confirmed, and already logged. The main replacement is true. The legacy rewrite says that all three revivals “were linked by news and prayer”. The worker found no source for Korea, and neither did I.',
  wording='[Legacy only] News of Wales helped to stir the revival in India. Each of the three took its own shape in its own language.')
v(38, C, T+'dyer_revival-in-india_1907.txt', '1599-1606', 'The news of the Revival in Wales brought gladness to Ramabai', 'Same evidence. The replacement is true.')
v(39, C, 'SOURCE FOUND ONLINE. https://christianhistoryinstitute.org/magazine/article/stubborn-saint; https://www.bdcconline.net/en/stories/wang-mingdao; for Nee, J. T. Lee, Review of Religion and Chinese Society 4 (2017), read only as a search extract', 'n/a', 'to promise to join the TSPM in exchange for release from prison in September 1956 … he was rearrested and imprisoned in 1958 … not released until 1980', 'Two biographies agree with the replacement. Wikipedia gives 1957 for the second arrest. Nee’s death in a labor camp in 1972 rests on the extract.')
# examined minors
v(13, C, T+'john-nikiu_chronicle_charles1916.txt', '11119-11131', 'Heraclius fell ill with fever, and died in the thirty-first year of his reign', 'John has Heraclius die while Egypt was still being fought over. “Within a dozen years the empire” is safe.')
v(21, C, 'No Library source. https://en.wikipedia.org/wiki/Old_Catholic_Church (weak)', 'n/a', 'In 1874, the Old Catholics removed the requirement of clerical celibacy', 'Vernacular worship by 1877 and the end of required celibacy both come before 1889. I found no source for “The Dutch followed later”; leave it out until one is opened.', decision='A better source before release.')
v(22, CC, T+'brine_taeping-rebellion-in-china_1862.txt', '9099-9126', 'he commands that all fields are to be divided into nine orders … Divisions of fields are regulated according to the number of individuals in a household', 'Source found: a written rule for sharing out land. That it was mostly not carried out is still unsourced, but the replacement only says “planning”. The Why text repeats “held land in common” and the worker missed it.')
v(26, C, 'The page itself, and the entry for the conversion era', 'n/a', 'at the second council of Dvin in 554 … an alphabet barely fifty years old', 'Arithmetic: about 405 to 554 is a century and a half.')
v(28, C, 'SOURCE FOUND ONLINE. https://sourcebooks.web.fordham.edu/basis/jordansax1.asp (Jordan of Saxony, Libellus 20-22, a rough machine translation); '+T+'racki_bogomili-i-patareni-rad-vii-hrv_jazu1869.txt', 'Libellus 20-22; 3287-3289', 'returns them to Osma with its crew, its luggage … Under the direction of the bishop … they began to proclaim the faith, on foot', 'Jordan gives the plan to the bishop. The replacement is true. The Why text repeats the fault and the worker did not list it.')
v(30, C, T+'comenius_labyrinth-of-the-world_lutzow1901.txt; '+T+'lutzow_bohemia-historical-sketch_1920.txt', '1666-1682; 16475', 'preacher and schoolmaster of the small Bohemian community; the last bishop of the Bohemian Brethren', 'He left in January 1628 as a preacher and is called the last bishop of the Brethren. The year he became bishop is not in the Library, and the replacement does not give it.')
v(32, C, T+'charon_histoire-des-patriarcats-melkites-t2-t3-fra_1911.txt', '48560-48562', 'confirma au patriarche orthodoxe de Constantinople, Gennade Scholarios, les privilèges', 'This shows the later telling that the page follows. The modern doubt was not opened. The replacement states both fairly.', decision='Open one modern study before release.')
v(35, C, T+'pascoe_two-hundred-years-of-the-spg-v2_1901.txt', '133-134', 'on landing at Tranquebar on July 6, 1706', 'The landing date is sourced, and the replacement claims only that.')
v(36, C, 'Any map', 'n/a', '', 'Java is south-east of North Sumatra.')
v(40, C, T+'anf07_lactantius-apostolic-constitutions-didache-liturgies.xml', '17086 (Apostolic Constitutions 8.32)', 'Let him who is to be a catechumen be a catechumen for three years', 'The long training is attested in later church orders, not in the first century. The replacement is true.')
# other minors, cited passage opened
def m(n, verdict, lines, passage, reasons, wording=''): v(n, verdict, F['W4d-%03d' % n]['source_file'], lines, passage, reasons, wording=wording)
m(2, C, '4650-4656', 'contra pseudoepiscopos et Manichaeos petit et necessario inpetrat', 'The charge was made in his lifetime.')
m(3, C, '828-845', 'Julian Caesar, bringing an army together', 'Julian became Caesar at the end of 355.')
m(5, C, '38994', 'the brethren in Armenia, of whom Merozanes was bishop', 'Which part of Armenia is not said. The replacement claims no more than the source.')
m(6, CC, '56458', 'made at the request of Laurentius, a Bishop', 'True. The Why text repeats the fault and the worker did not list it.')
m(8, C, '649-665', 'his elder brother, Leander', 'Leander came first and was bishop before him.')
m(17, C, '3510-3513; 6605', 'Diego Cam erected the pillar in 1484', 'True.')
m(18, C, '205; 2924', 'dieron a la vela el 25 de Enero de 1524', 'The editor corrects Motolinía’s 1523.')
m(19, C, '510-513', 'five times in the first thirty-three years of its history, namely, 1796, 1803', 'A yearly convention by the 1790s is shown.')
m(27, CC, '46714', 'eos qui se Humiliatos, vel Pauperes de Lugduno, falso nomine mentiuntur', 'The decree names them. The “If so” that follows, and the same words in the teaser, must go too.')
m(31, C, '698-700', 'Az unitaria vallást az 1571-iki országgyűlés tette a más bevett hárommal egyenjoguvá', 'True.')
m(34, C, '3777-3791', 'In August, 1743, Schmidt himself was summoned to Holland', 'True.')
m(14, C, '69045', 'Venerabili fratri Andreae archiepiscopo', 'A Latin archbishop of Nicosia in the 1400s. The replacement is true.')
m(41, C, '17893-17898', 'le P. Grégoire Lopez, dominicain chinois, évêque de Basilée', 'The source shows his appointment. The year he was consecrated, 1685, is from general knowledge, and the replacement does not give it.')
V.sort(key=lambda x: x['finding_id'])
with open(O+'verdicts.jsonl', 'w') as h:
    for x in V: h.write(json.dumps(x, ensure_ascii=False) + '\n')
K = []
def k(era, item, result, read, src, note, sentence='', wording='', sev=''):
    K.append(dict(era=era, item=item, result=result, severity=sev, main_text_read=read, sources_opened=src, note=note, live_sentence=sentence, proposed_wording=wording, status='independently_checked' if src else 'examined'))
k(1,'alexandria-catechetical','no fault found','part','','Main text read. Nothing contradicted what I know of Clement, Origen and Eusebius. No source opened.')
k(1,'montanism-the-new-prophecy','no fault found','most; lines naming the Easter question were filtered out unread','','No source opened.')
k(2,'persian-church-of-the-east-early','no fault found','all',T+'synodicon-orientale_recueil-de-synodes-nestoriens-syr-fra_chabot1902.txt 19311','The 424 rule against appeals to western patriarchs is in the source.')
k(3,'british-welsh-christianity','no fault found','all','','No source opened.')
k(4,'coptic-christianity-under-early-islam','fault missed by the worker','all',T+'renaudot_historia-patriarcharum-alexandrinorum-jacobitarum-lat_1713.txt 13000-13120','Same fault as W4d-009. About 700 the governor’s son Asaba taxed the monks for the first time, and the persecution was so heavy that many became Muslims, among them the prefect of the Thebaid. The next governor branded strangers on the forehead and hands. Renaudot: “tanta & tam gravis persecutio fuit, ut multi ejurata Christiana fide ad Muhamedanos deficerent” (long s corrected). The Why text (“Freed from pressure over its faith”) repeats it.',
  'It was no longer persecuted for its confession, but it was taxed and governed as a protected minority.','As a rule it was left to keep its confession, but it was taxed and governed as a protected minority. Some rulers went much further. Around 700 a governor’s son pressed the Christians so hard that many became Muslims.','major')
k(5,'the-franciscan-movement','no fault found','all','','No source opened beyond the worker’s two.')
k(6,'hesychasm-and-the-palamite-synthesis','no fault found','all','','No source opened.')
k(6,'the-bosnian-church','fault missed by the worker','all','','The page contradicts itself. Its story has Gost Radin leaving money in 1466, three years after the kingdom fell, to living krstjani, and its Legacy says that they vanish “within a generation or two”.',
  'Bosnia fell to the Ottomans in 1463, and the church did not outlast the kingdom.','Bosnia fell to the Ottomans in 1463, and within a generation or two the church was gone.','minor')
k(7,'puritanism','no fault found','all','','No source opened.')
k(8,'church-of-the-desert-huguenots','no fault found','all',T+'coquerel-charles_histoire-des-eglises-du-desert-t1-fra_1841.txt 1521, 16542','Coquerel has Court born in 1696 and at work before he was twenty. The page says twenty: too small to count.')
k(8,'st-thomas-christians-two-obediences','no fault found','all',T+'whitehouse_lingerings-of-light-in-a-dark-land_1873.txt 18820-18830, 19234-19250, 19348-19390; '+T+'buchanan_christian-researches-in-asia_1811.txt 4687','Six quotations and the closing date match the sources. The page credits each to its book.')
k(8,'transylvanian-unitarian-church-1660-1906','no fault found','all',T+'ferencz_unitarius-kis-tukor-hun_1875.txt 1013-1714, 4128-4147; '+T+'ferencz_short-account-of-the-unitarian-church-of-hungary_1907.txt 286, 340-348','Thirteen dates and figures match.')
k(9,'christian-science','no fault found','all',T+'eddy_retrospection-and-introspection_1892.txt 742-760','')
k(10,'catholic-lay-renewal-worlds-catholic-worker-foco','no fault found','all','','No source opened.')
k(10,'the-anglican-communion-twentieth-century','no fault found','all',T+'bell_documents-on-christian-unity-1920-24_1924.txt 985-1040','')
with open(O+'controls.jsonl', 'w') as h:
    for x in K: h.write(json.dumps(x, ensure_ascii=False) + '\n')
print(len(V), collections.Counter(x['verdict'] for x in V), collections.Counter((x['worker_severity'], x['reviewer_severity']) for x in V))
print('worker grades', sorted((x['grade_worker_wording'], x['finding_id'][4:]) for x in V)); print('mine', [(x['finding_id'][4:], x['grade_reviewer_wording']) for x in V if x['reviewer_wording']])
print([(x['item'], grade(x['proposed_wording'])) for x in K if x['proposed_wording']], sum(bool(x['sources_opened']) for x in K))
