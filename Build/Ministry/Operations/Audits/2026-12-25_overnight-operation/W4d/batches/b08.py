# Second pass on texts that had only been read. No new fault was found in it.
def U(item, checked, claims, src, lines, note=''):
    C(item, claims, src, lines, note)
    TA[item]['checked'] = max(TA[item]['checked'], min(checked, TA[item]['sentences'])); TA[item]['note'] = 'Second pass: a source line was opened.'
U('coptic-christianity-under-early-islam', 2, 'Benjamin in hiding; ‘Amr’s promise of “protection and security”; his return', 'severus-al-muqaffa_history-patriarchs-coptic-church-v1_evetts1904.txt', '43966, 44467-44469, 44587, 44678')
U('the-franciscan-movement', 2, 'the leper; Clare’s own Rule', 'bonaventure_life-of-saint-francis-legenda-maior_salter1904.txt; clare-assisi_life-of-saint-clare-ascribed-to-thomas-of-celano_robinson1910.txt', '710-716; 287')
U('joachimite-current', 3, 'the year 1260, and Salimbene who then let the doctrine go', 'salimbene_from-st-francis-to-dante_coulton1907.txt', '8055-8060')
U('cistercian-monasticism', 1, 'Bernard enters Cîteaux in 1113', 'bernard-clairvaux_life-and-works-v1_eales1889.txt', '9216')
U('taborite-radicalism', 6, 'goods in common for a time; their bishop Nicholas; Lipany, 1434; the town taken by George of Poděbrady in 1452 and the Utraquist service set up', 'lutzow_life-and-times-of-hus_1909.txt', '15464-15480')
U('inquisition-record-sects-adamites-and-kin', 3, 'the Adamites, known from hostile writers and put down by Žižka', 'lutzow_hussite-wars_1914.txt; lutzow_bohemia-historical-sketch_1920.txt', '314, 5332; 7314')
U('muscovite-monastic-christianity', 2, 'Joseph of Volokolamsk; Jonah made metropolitan in 1448', 'mouravieff_history-of-the-church-of-russia_blackmore1842.txt', '631, 4413', 'The “soon after 1496” plan to take the monasteries’ lands was looked for and not found.')
U('catholics-of-dutch-ceylon', 5, 'about 70,000 converts by 1717, 15,000 communicants at Jaffna, 15 large and over 400 small churches; the regulation of 27 May 1806', 'ceylon-catholic-church_sketch-of-the-rise-and-progress_1848.txt', '918-925, 1080')
U('hungarian-and-transylvanian-protestantism-1650-1815', 4, 'forty-one taken away, thirty in the galleys at Naples on 7 May, fifty piasters apiece; the diet of 1681', 'bauhofer_history-of-the-protestant-church-in-hungary_craig1854.txt', '11035, 11601')
U('georgian-church-1650-1811', 2, 'the exarchs from 1811', 'ioselian_short-history-of-the-georgian-church-eng_malan1866.txt', '15848')
U('port-royal-jansenism', 1, 'the nuns sent away in October 1709 and the convent destroyed', 'lowndes_nuns-of-port-royal-own-narratives_1909.txt', '475, 20661')
U('the-baptists', 1, 'Smyth, who baptized himself', 'burrage_early-english-dissenters-v1_1912.txt', '2030')
U('the-evangelical-awakening-in-new-england', 2, 'the young woman whose conversion moved the town', 'edwards_faithful-narrative-of-the-surprising-work-of-god_1737.txt', '2156, 6380')
U('melkite-greek-catholic-church', 2, 'the split of 1724; Rome’s sittings of 1729', 'charon_histoire-des-patriarcats-melkites-t2-t3-fra_1911.txt; mansi_sacrorum-conciliorum-collectio-tomus-46-synodi-melchitarum-lat_petit1911.txt', '495; 391')
U('oneida-community', 1, 'the settlement at Oneida, 1848', 'noyes_history-of-american-socialisms_1870.txt', '25195')
U('latter-day-saints-lds', 2, 'the church organized on 6 April 1830; the valley in 1847', 'smith-joseph_history-of-the-church-v1_roberts1902.txt; tullidge_life-of-brigham-young_1876.txt', '5410; 7615')
U('the-second-great-awakening-and-camp-meeting-worl', 2, 'Cane Ridge, August 1801: about twenty thousand, day and night for a week', 'mcnemar_kentucky-revival-with-the-entrance-of-shakerism_1808.txt', '1224')
U('the-stone-campbell-restoration-movement', 3, 'the Last Will and Testament; the union of 1832; the debate with Bishop Purcell', 'stone_biography-of-elder-barton-warren-stone_rogers1847.txt; richardson_memoirs-of-alexander-campbell-v2_1870.txt', '258, 392, 2359; 354')
U('vietnamese-catholicism-1815-1906', 2, 'the edict of 1833 and its words', 'shortland_persecutions-of-annam_1875.txt; launay_histoire-generale-de-la-societe-des-missions-etrangeres-t2-fra_1894.txt', '5806; 42295')
U('japanese-christianity-hidden-emergence-meiji', 3, '17 March 1865 and the woman’s words; the end of the exile in 1873', 'marnas_religion-de-jesus-ressuscitee-au-japon-t1-fra_1897.txt; marnas_religion-de-jesus-ressuscitee-au-japon-t2-fra_1897.txt', '21230, 21290; 7375, 10822')
U('japans-hidden-christians', 3, 'the question “Sancta Maria no gozowa doko?”, word for word', 'marnas_religion-de-jesus-ressuscitee-au-japon-t1-fra_1897.txt', '21290')
U('arab-evangelical-churches', 3, 'Fisk at Beirut, 10 July 1823; the Old Testament reported finished on 22 August 1864; the celebration of 10 March 1865', 'jessup_fifty-three-years-in-syria-v1_1910.txt', '2081, 4438')
U('nineteenth-century-latin-american-catholicism', 1, 'the Brazilian bishops condemned to four years', 'macedo-costa_a-questao-religiosa-do-brazil-perante-a-santa-se-por_1886.txt', '986')
U('orthodoxy-after-1821-balkan-autocephalies', 1, 'the Bulgarian exarchate, 1870', 'scheffler_das-bulgarische-exarchat-und-der-mazedonische-kirchenstreit-deu_1909.txt', '1112')
U('moravian-church-after-1815', 1, 'Jamaica in the years before emancipation', 'hamilton-j-taylor_history-of-the-moravian-church_1900.txt', '18234, 18319')
# Severity by the shared brief’s own words: “false, invented, or misleading in a way that changes the meaning”.
for x in FN:
    if (x['item'], x['defect_type']) in {('post-aksumite-ethiopian-christianity', 'contradicted by a source'), ('kongo-christianity-afonso-to-1650', 'false silence about slavery'), ('georgian-christianity', 'wrong cause of death'), ('kongo-christianity-after-1650', 'false silence that blackens a woman')}: x['severity'] = 'blocking'
