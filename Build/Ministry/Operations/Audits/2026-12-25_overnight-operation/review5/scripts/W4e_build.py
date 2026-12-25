"""Writes W4e-verdicts.jsonl and W4e-controls.jsonl. Run: python3 W4e_build.py <W4e findings.jsonl> <output folder>"""
import json, math, sys
F = {json.loads(l)['id'][4:]: json.loads(l) for l in open(sys.argv[1])}; O = sys.argv[2] + '/'; V = []
def v(n, verdict, passage, reasons, wording='', sev='', src='', lines='', decision=''):
    f = F['%03d' % n]
    V.append(dict(finding_id=f['id'], item=f['item'], worker_severity=f['severity'], verdict=verdict, reviewer_severity=sev or f['severity'],
        source_file=src or f.get('source_file', ''), source_lines=lines or f.get('source_lines', ''), passage=passage, reasons=reasons,
        reviewer_wording=wording, decision_needed=decision, status='independently_checked'))
C, CC, SC, CF = 'confirmed', 'confirmed_with_changes', 'severity_changed', 'candidate_faulty'
v(1, C, 'So terrible then were the faults imputed to her former husband that not even a prostitute or a common slave could have put up with them. If I were to recount them, I should undo the heroism of the wife', 'Jerome refuses to say what the faults were. “Violently abusive” is invented and is said of a real person. The replacement is true.')
v(2, C, 'as I have learned of many which came from Spain', 'Gregory names Leander only as the man who converted the prince and as his own friend. The replacement is true.', lines='8011-8017')
v(3, C, 'who even up to my time were going about in Byzantium having their speech uninjured', 'Procopius claims no meeting. The replacement is true. The other two witnesses in the sentence, Justinian and Aeneas of Gaza, are still unchecked.', lines='917')
v(4, SC, 'His own master drove him out because of his immorality and brigandage … “Those who take the sword shall perish by the sword”', '“Runaway” is wrong, and 405 is in neither source. But Moses does answer the raiders by quoting the saying on the sword, so the reason the teaser gives is a fair reading, not an invention. The replacement is true.', sev='minor', lines='331-337; 1464')
v(5, C, 'Letter LXIV. To Fabiola.', 'Jerome wrote to her as well as about her. The replacement is true, and it rightly drops “kinsman”.')
v(6, C, 'A few years ago there lived at Rome one Jovinian', 'Augustine is a third witness. The replacement is true. Mark has already ruled that this profile comes down.')
v(7, C, 'Among these was Peter the Iberian; to whom was committed the episcopal helm of the city called Majumas', 'Two writers who were not his disciples name him. The replacement is true.')
v(8, C, 'soll keine Messe mehr gehalten', 'April 1525 is more than two years after January 1523. The replacement is true.', lines='19591-19600')
v(9, C, '804. Alcuinus abbas obiit.', 'The annals of St Maximin at Trier give the year. The replacement is true.')
v(10, C, 'Ignatius gained a Magisterium from the University of Paris at the age of forty-three in 1535', 'A general reference agrees with 1535. The diploma was not opened.', src='https://en.wikipedia.org/wiki/Ignatius_of_Loyola (weak)', lines='n/a', decision='A better source before release.')
v(11, C, 'was still at Treves', 'SOURCE FOUND in the Library. Ammianus has Valentinian at Trier when news of the war in Illyricum reached him, in the winter of 374 to 375. The replacement is true.', src='cic/texts/ammianus-marcellinus_roman-history_yonge1862.txt', lines='29866')
v(12, CC, 'perseverantes duci iussi; “having condemned some Christians to death” (Tertullian)', 'The profile’s sentence is true as it stands. The fault is in the tradition text, which adds “to death” to Pliny’s words. Correct the tradition; the change to the profile is optional.', wording='[tradition, post-apostolic-house-church] led away, most likely to death')
v(13, C, '', 'Three earlier bishops of Alexandria have pages. Delete the sentence.')
v(14, C, 'would pass the next night thirty or forty miles or more farther on', 'The replacement is true.', lines='44064-44066')
v(15, C, 'removed from the Tower where he was prisoner, to Oxford', 'The replacement is true.', lines='3363-3365')
v(16, C, 'the letter of Constantius is most natural if the consecration of Frumentius were then a comparatively recent matter', 'The replacement leaves the date open, as it should.', lines='5674-5682')
v(17, CF, 'quitted Constantinople for Cyzicus (Sozomen); “she lived the rest of her life in Nicomedia” (a general reference)', 'The two endings come from two ancient accounts. The replacement drops the exile to Nicomedia and keeps only Sozomen. The page should give both.', wording='was questioned by the prefect and fined heavily. The historian Sozomen says that she then left for Cyzicus. Other accounts say that she was exiled to Nicomedia;', src='cic/texts/npnf202_socrates-sozomen-ecclesiastical-histories.xml; https://en.wikipedia.org/wiki/Olympias_the_Deaconess (weak)', lines='44205', decision='Open the ancient Life of Olympias before release.')
v(18, C, 'that communion in which he had taken part for a moment through necessity', 'The replacement is true for Martin. Ambrose’s own letter is not in the Library, so his part is unchecked.', lines='5195-5222')
with open(O + 'W4e-verdicts.jsonl', 'w') as h:
    for x in V: h.write(json.dumps(x, ensure_ascii=False) + '\n')
K = []
def k(era, item, src, note, result='no fault found', **more): K.append(dict(era=era, item=item, result=result, main_text_read='all', source_checks=src, note=note, status='independently_checked', **more))
k(1,'pamphilus-of-caesarea','npnf201 (editor’s life of Eusebius); the profile’s own printed quotations','The two years in prison, the eleven companions and the shared Defense agree.')
k(2,'prosper-of-aquitaine','npnf211 (Gibson); npnf203 (Gennadius 85); photius_library-v1; prosper_chronica-minora-1','Gibson, Gennadius and Photius are quoted correctly. The entry on Augustine’s death agrees.')
k(2,'rufinus-of-aquileia','npnf206 Letter 3; npnf203 prolegomena','The line on friendship, Rhegium, the last work and the bishop of Rome’s letter agree.')
k(3,'cassiodorus','cassiodorus_variae (Hodgkin); jordanes','Eight points agree: consul in 514, the praise of Theoderic, “hardly as many moments”, Trithemius, “apt to crouch”, the three days’ reading and others.')
k(3,'dorotheus-of-gaza','dorotheus PG 88, Latin','The sick attendant, the evening sayings and the prayer for mutual love agree. The scan was too poor to find the nine years or the noble of Gaza.')
k(4,'benjamin-i-of-alexandria','severus-al-muqaffa v1','Mennas’s torture and drowning, the thirty-nine years, 8 Tubah and Agathon as a carpenter for ten years agree.')
k(4,'cyril-and-methodius','ginzel; vita-constantini; theophylact PG 126 with the editor’s note','Six quotations agree. One fault: the Life of Clement carries the name of Theophylact, who died in 1107. The held editor argues for a writer of the 900s and leaves it to the reader. Mark ruled on 2026-11-15 (Decision-Log) that this dispute is to be told. The page states one side as fact.',
  'fault missed by the worker', severity='minor', live_sentence='That Life was written in Bulgaria a generation or more later.', proposed_wording='That Life was written in Bulgaria. Some think that a disciple of Clement wrote it, and others that it is by an archbishop who lived two centuries later.', known_or_new='the dispute is known; its absence from this page is new')
k(4,'hild-of-whitby','bede_opera-historica-v1 (Plummer’s Latin)','Her birth, her baptism with Edwin, Heruteu, Whitby and Caedmon’s dream agree.')
k(5,'bonaventure','bonaventure_life (Salter); bonaventure_tria-opuscula','The third chapter, the date 1260 to 1263 and the visit of 1259 agree. Glassberger’s passage was not found.')
k(6,'jan-hus','palacky_documenta; hus_letters; lutzow; luther_works-v2','The answer on Wyclif’s soul, the laughter, the words at the stake, the heart on a stick, 452 seals and Luther’s remark agree.')
k(7,'john-calvin','kidd; calvin_letters-vol4; rilliet','The oath of 1541, Gruet’s sentence, the threat against Servetus and the farewell agree. The English edition prints “forty or fifty” shots; the French the page follows has 50 or 60.')
k(8,'john-wesley','wesley-j_journal v2, v3, v8; wesley-j_plain-account; lee-jesse','The three thousand, the bishop of Bristol, the penny a week, “Bring out the minister” and the rules “with very little alteration” agree. The count of 1791 was not found.')
with open(O + 'W4e-controls.jsonl', 'w') as h:
    for x in K: h.write(json.dumps(x, ensure_ascii=False) + '\n')
def wil(a, n, z=1.96):
    p = a/n; d = 1+z*z/n; c = p+z*z/2/n; q = z*math.sqrt(p*(1-p)/n+z*z/4/n/n); return (c-q)/d, (c+q)/d
base, passed, n = 6, 221, 228   # 7 faulty profiles less Pliny
lo, hi = wil(1, 12); print('any %', [round(100*(base+passed*x)/n, 1) for x in (1/12, lo, hi)]); print('serious, 1 of 42 random', [round(100*x, 1) for x in (1/42, *wil(1, 42))])
print('weighted by era', round(100*(base + 53/3)/n, 1), len(V), len(K))
