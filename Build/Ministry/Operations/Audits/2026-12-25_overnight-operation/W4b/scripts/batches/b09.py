"""Three small faults from the third review's last version (872994b1), and one sentence split."""
import common
from common import F, FIND
N = len(FIND)
F('merovingian-gallic-christianity#1', 'minor', 'who said it', 'while the king complained that he had married a monacha', 'Fortunatus says that others said it of the king.', 'fredegar-liber-historiae-francorum-vitae-mgh-srm-2-lat_krusch1888.txt', '28700-28702', 'dicebatur, habere se', 'while people said of the king that he had a nun for a wife, not a queen')
F('cyrillo-methodian-slavic-christianity#0', 'minor', 'the journey to Rome', 'They were traveling to Rome with disciples to be ordained when they stopped at Venice.', 'The Life says they set out to have their disciples ordained. It does not say where. The pope heard of Constantine and sent for him after Venice.',
  'vita-constantini_die-legende-vom-heiligen-cyrillus-in-denkschriften-wien-19-chu-lat-deu_duemmler-miklosich1870.txt', '20283-20286', 'profectus est, ut consecraret discipulos suos', 'They had set out to have their disciples ordained, and they stopped at Venice.',
  unc='A later sentence should then say that the pope heard of him and called him to Rome. The point about Pilate’s inscription is made in the chapter before, in Moravia; at Venice his opponents name only the three languages.')
F('joachimite-current#0', 'minor', 'when he wrote', 'Salimbene kept the chronicle going for thirty more years, full of gossip, recipes and complaints.', 'He wrote it in old age, as the page itself says at the start. In two passages he gives the year in which he is writing as 1284.',
  'salimbene_from-st-francis-to-dante_coulton1907.txt', '778-782; 846-848', 'even to this present day, a.d. 1284', 'Salimbene wrote all this down in old age, in a chronicle full of gossip, recipes and complaints.')
for f in FIND[N:]: f['late'] = 3
