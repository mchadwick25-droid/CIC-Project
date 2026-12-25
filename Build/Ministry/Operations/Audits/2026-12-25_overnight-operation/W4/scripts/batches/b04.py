T = 'cic/texts/'
def ok(i, claims, f, lines, note=''): return dict(item=i, claims_checked=claims, source_file=f, source_lines=lines, note=note)
SOC = T + 'npnf202_socrates-sozomen-ecclesiastical-histories.xml'
F = []; E = []
C = [
 ok('apollinaris-of-laodicea', 'Sozomen’s epic in twenty-four books given to the son; Socrates’s father and son; the two accounts of George', SOC, '11230-11250; 36690-36715; 39053-39085; 9933-9965', 'Strong. It keeps apart the two accounts that the tradition’s two stories run together.'),
 ok('victor-of-tunnuna', 'Mandracium, Aegimurus, Alexandria, the fifteen days, Canopus, Constantinople, Theodore’s death', T + 'chronica-minora-2_marcellinus-victor-tunnunensis-biclaro-isidore-mgh-aa-11-lat_mommsen1894.txt', '19195-19210; 19300-19352', 'Strong. The Latin Africa story contradicts it.'),
 ok('pamphilus-of-caesarea', 'Two years in prison, the new governor, one question, one answer, the sentence', T + 'npnf201_eusebius-church-history-life-of-constantine.xml', '47190-47215', 'Only the trial was checked. Porphyry’s request is told in the story, not here.'),
 ok('melania-the-elder', 'The governor, her answer, the apology, twenty-seven years', T + 'palladius_lausiac-history_clarke1918.txt', '499-510', 'Only this scene was checked.'),
 ok('columbanus', 'The refusal to bless the king’s sons, the order home', T + 'jonas-bobbio_life-of-st-columban_munro1895.txt', '954-1000', 'Only these scenes were checked.'),
 ok('rufinus-of-aquileia', 'Rhegium in flames across the strait; the last work in Sicily', T + 'npnf203_theodoret-jerome-gennadius-rufinus.xml', '44444', 'Only the close was checked.'),
 ok('ulfila', 'Letters for the Goths; all Scripture but the Books of Kings, and why; ordained at court by Eusebius and others', T + 'philostorgius_ecclesiastical-history_walford1855.txt', '120', 'Philostorgius’s part only. The story in the same tradition quotes him in words he does not use.'),
]
