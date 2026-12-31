# E10S-3: era 10 search names, draft table (2026-12-16, revised after Opus round 1)

Ruling: Mark, 2026-12-14, "Era 10 gate questions all recommended": Q9 (a), the whole batch now, each name resting on its row's own words; E-100 (a); E-101, names that point to an item not yet told stay out; E-42 (a). Nothing is added to `cic-website/data/search-names.json` here.

Kind: every row is "other name" for now. Round 1 finding 1 (a name the entry tells is not "another name" for it) has gone to Mark; the rows are not re-kinded until he rules. The column "true other name?" follows one rule: "yes" only where the name names the whole entry, not one half of a combined entry name and not a body or movement told inside it. Yes: Religious Right (the entry's informal name) and Underground church (Ukraine) (the entry is "The Ukrainian Greek Catholic Underground"). Kyodan and United Church of Christ in Japan are "no": the Kyodan is the entry's spine, but the entry is "The Kyodan and Japan's other churches", so the name is not the whole entry. Jesus People, World Council of Churches, WCC, Neo-orthodoxy, Catacomb Church and Patriarchate of Constantinople are each one half or one part of a combined entry name. The six member bodies (Catholic Worker, L'Arche, Focolare, La Luz del Mundo, Unification Church, Lord's Army) are bodies told inside a combined entry.

Checked: 94 rows plus the 40 existing give 134; no name and target twice; every basis text is in its field; `node tools/validate-census.mjs --skip-quotes` on a temp copy reports 0 errors.

## Proposed rows (94)

| # | Name | Kind | True other name? | Target entry | Basis field | Basis text (verbatim) | Candidate | Round 1 change | Note |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Scopes trial | other name | no | IX.33 `fundamentalism-1910-1970s` | `relationsSummary` | suffered public defeats at the Scopes trial in 1925 and in Princeton Seminary's reorganization in 1929 | NA-17 |  |  |
| 2 | Peoples Temple | other name | no | IX.42 `disciples-of-christ-and-independent-christian-churches` | `documentedStories.1.text` | Jim Jones had founded Peoples Temple in Indianapolis in the 1950s as a racially integrated congregation, and in 1960 affiliated it with the Disciples of Christ, whose congregational polity asked nothing of a member church but that it be listed. | NA-17 |  |  |
| 3 | Waco | other name | no | IX.17 `branch-davidians-and-apocalyptic-splinters` | `documentedStories.0.text` | On 28 February 1993 agents of the Bureau of Alcohol, Tobacco and Firearms raided Mount Carmel, the Branch Davidian center outside Waco, on a warrant for illegal weapons. | NA-17 |  |  |
| 4 | Religious Right | other name | yes | IX.50 `the-christian-right` | `informalName` | the Religious Right | NA-17 |  |  |
| 5 | Moral Majority | other name | no | IX.50 `the-christian-right` | `longDescription` | Jerry Falwell, Tim LaHaye, Charles Stanley, D. James Kennedy and Greg Dixon founded the Moral Majority on 6 June 1979. | NA-17 |  |  |
| 6 | Jesus People | other name | no (part of a combined entry) | IX.45 `charismatic-renewal-and-the-jesus-movement` | `informalName` | The Charismatic Renewal and the Jesus People | NA-17 |  |  |
| 7 | Calvary Chapel | other name | no | IX.45 `charismatic-renewal-and-the-jesus-movement` | `longDescription` | Calvary Chapel, begun in 1965, became its best-known institutional home | NA-17 |  |  |
| 8 | Toronto Blessing | other name | no | IX.57 `the-third-wave-and-the-vineyard` | `longDescription` | In 1994 a revival called the Toronto Blessing began at the Toronto Airport Vineyard. | NA-17 |  |  |
| 9 | Civil rights movement | other name | no | IX.43 `the-black-church-in-the-twentieth-century` | `relationsSummary` | the civil rights movement grew out of these congregations, with Martin Luther King Jr and the Southern Christian Leadership Conference, founded in 1957 | NA-17 |  |  |
| 10 | Martin Luther King | other name | no | IX.43 `the-black-church-in-the-twentieth-century` | `longDescription` | Martin Luther King Jr and the Southern Christian Leadership Conference, founded in 1957, worked out of them | NA-17 |  | pass writes "Martin Luther King" |
| 11 | Church of God in Christ | other name | no | IX.43 `the-black-church-in-the-twentieth-century` | `longDescription` | The Church of God in Christ, which took its Pentecostal turn in 1907 out of Memphis, rose fast and became one of the century's major bodies. | NA-17 |  |  |
| 12 | Catholic Worker | other name | no (member body) | IX.7 `catholic-lay-renewal-worlds-catholic-worker-foco` | `longDescription` | Dorothy Day and Peter Maurin founded the Catholic Worker in 1933: a newspaper, houses of hospitality, and a refusal of war that cost them readers. | NA-17 |  |  |
| 13 | Dorothy Day | other name | no | IX.7 `catholic-lay-renewal-worlds-catholic-worker-foco` | `longDescription` | Dorothy Day and Peter Maurin founded the Catholic Worker in 1933: a newspaper, houses of hospitality, and a refusal of war that cost them readers. | NA-17 |  |  |
| 14 | Orthodox Church in America | other name | no | IX.48 `american-orthodoxy-autocephaly-and-the-convert-wave` | `longDescription` | In 1970 the Orthodox Church in America received autocephaly, and an immigrant church became, at least in part, an American one. | NA-17 |  |  |
| 15 | Left Behind | other name | no | IX.29 `dispensational-prophecy-culture` | `longDescription` | Then came the bestsellers: Hal Lindsey's The Late Great Planet Earth in 1970 and the sixteen Left Behind novels between 1995 and 2007, whose sales figures are the measure of how far this way of reading actually traveled. | NA-17 |  |  |
| 16 | Rapture | other name | no | IX.29 `dispensational-prophecy-culture` | `longDescription` | a reading of scripture divided into dispensations with a rapture ahead | NA-17 | basis moved to the doctrine line | pass writes "the Rapture" |
| 17 | What would Jesus do | other name | no | IX.34 `the-social-gospel` | `legacy` | The question 'what would Jesus do' was still being asked a hundred years after the novel that put it there. | NA-17 |  |  |
| 18 | Vatican II | other name | no | IX.23 `the-post-vatican-ii-parish-world` | `shortName` | Vatican II Parish | WE-35 |  |  |
| 19 | Second Vatican Council | other name | no | IX.23 `the-post-vatican-ii-parish-world` | `longDescription` | The Second Vatican Council opened in 1962, and what it changed most was the ordinary Sunday. | WE-35 |  |  |
| 20 | Society of St Pius X | other name | no | IX.23 `the-post-vatican-ii-parish-world` | `documentedStories.1.text` | Marcel Lefebvre, former archbishop of Dakar and founder of the Society of St Pius X, had refused the reformed Mass since 1974 and been suspended from priestly functions since 1976. | WE-35 |  |  |
| 21 | Modernist crisis | other name | no | IX.47 `the-catholic-church-pius-x-to-the-council` | `relationsSummary` | The modernist crisis — condemned in the 1907 decree Lamentabili and encyclical Pascendi, and enforced by an anti-modernist oath from 1910, targeting scholars like Alfred Loisy and George Tyrrell — ran the same argument over history, scripture, and doctrine inside Catholicism a generation before it split American Protestantism. | WE-35 | replaces "Modernism", which also fits the Protestant fundamentalist-modernist rows |  |
| 22 | Anti-modernist oath | other name | no | IX.47 `the-catholic-church-pius-x-to-the-council` | `longDescription` | In 1907 Rome moved against what it called modernism: the decree Lamentabili and the encyclical Pascendi condemned it, and in 1910 an anti-modernist oath was required of clergy and teachers. | WE-35 |  |  |
| 23 | Worker-priests | other name | no | IX.47 `the-catholic-church-pius-x-to-the-council` | `longDescription` | The worker-priest experiment sent clergy into ordinary workplaces. | WE-35 |  |  |
| 24 | Nouvelle théologie | other name | no | IX.47 `the-catholic-church-pius-x-to-the-council` | `longDescription` | The nouvelle théologie went back behind the manuals to the fathers and to the liturgy. | WE-35 |  |  |
| 25 | Barmen Declaration | other name | no | IX.6 `the-confessing-church` | `legacy` | The Barmen Declaration was taken up well beyond Germany. | WE-35 |  |  |
| 26 | German Church Struggle | other name | no | IX.6 `the-confessing-church` | `longDescription` | Its own record refuses to flatter it: the church struggle was largely about the church's own freedom, and the near-silence about what was being done to Jews is named by the movement's own historians as part of the story. | WE-35 | restored after round 2 (round 1 called it not wrong) | "German" is not in the basis sentence, which says "the church struggle"; "Church struggle" alone is another entry's name |
| 27 | German Christians | other name | no | IX.6 `the-confessing-church` | `longDescription` | When the Nazi state and the pro-Nazi 'German Christians' moved to reorganize the German Protestant churches in 1933, a minority refused. | WE-35 |  |  |
| 28 | Bonhoeffer | other name | no | IX.6 `the-confessing-church` | `longDescription` | Dietrich Bonhoeffer ran an illegal seminary at Finkenwalde from 1935 until it was shut down in 1937, and wrote Discipleship and Life Together out of that community. | WE-35 |  |  |
| 29 | Finkenwalde | other name | no | IX.6 `the-confessing-church` | `longDescription` | Dietrich Bonhoeffer ran an illegal seminary at Finkenwalde from 1935 until it was shut down in 1937, and wrote Discipleship and Life Together out of that community. | WE-35 |  |  |
| 30 | Stuttgart Declaration | other name | no | IX.6 `the-confessing-church` | `longDescription` | In October 1945 the survivors issued the Stuttgart Declaration of Guilt. | WE-35 |  |  |
| 31 | World Council of Churches | other name | no (part of a combined entry) | IX.46 `the-ecumenical-movement-and-the-wcc` | `longDescription` | The last two merged into the World Council of Churches. | WE-35 |  |  |
| 32 | WCC | other name | no (part of a combined entry) | IX.46 `the-ecumenical-movement-and-the-wcc` | `livingEvidence.evidence` | The council's exclusion of the Kimbanguist church (2021): the WCC's own act; verified (IX.4 record); Sjollema, Never Bow to Racism (WCC, 2015): published by the council; [S]. | WE-35 |  | abbreviation appears only in the entry's living-evidence line, where it names the council |
| 33 | Faith and Order | other name | no | IX.46 `the-ecumenical-movement-and-the-wcc` | `longDescription` | Faith and Order, which dealt with the teachings that divided them, followed in 1927. | WE-35 |  |  |
| 34 | Life and Work | other name | no | IX.46 `the-ecumenical-movement-and-the-wcc` | `longDescription` | Life and Work, which dealt with the churches' common action in society, took shape in 1925. | WE-35 |  |  |
| 35 | Neo-orthodoxy | other name | no (part of a combined entry) | IX.35 `the-mainline-century-liberal-and-neo-orthodox` | `relationsSummary` | From within liberal theology, Barth's turn to neo-orthodoxy (1919/1922) was carried further by Niebuhr, Bultmann, and Tillich; Barth's line also runs into the Confessing Church and the Barmen Declaration. | WE-35 |  |  |
| 36 | Karl Barth | other name | no | IX.35 `the-mainline-century-liberal-and-neo-orthodox` | `longDescription` | Karl Barth's Romans commentary of 1919, rewritten in 1922, opened the neo-orthodox turn | WE-35 |  |  |
| 37 | Lambeth Conference | other name | no | IX.52 `the-anglican-communion-twentieth-century` | `longDescription` | The bishops of the Anglican churches met in the Lambeth Conference in 1920, 1930, 1968 and 1998, among other years. | WE-35 |  |  |
| 38 | GAFCON | other name | no | IX.52 `the-anglican-communion-twentieth-century` | `longDescription` | In June 2008 the first Global Anglican Future Conference (GAFCON) met in Jerusalem. | WE-35 |  |  |
| 39 | Welsh revival of 1904–05 | other name | no | IX.2 `the-1904-07-revival-family-wales-mukti-india-pyo` | `voices.0` | the public face of the Welsh revival of 1904–05 | WE-35 | replaces "Welsh Revival", which also fits the era 8 Welsh Revival Tradition row |  |
| 40 | Evan Roberts | other name | no | IX.2 `the-1904-07-revival-family-wales-mukti-india-pyo` | `longDescription` | with Evan Roberts as its public face | WE-35 |  |  |
| 41 | St Sergius Institute | other name | no | IX.9 `emigre-orthodoxy-and-the-paris-school` | `longDescription` | The St Sergius Institute was founded there in 1925 and became the center of it. | WE-35 |  |  |
| 42 | Mother Maria Skobtsova | other name | no | IX.9 `emigre-orthodoxy-and-the-paris-school` | `longDescription` | Mother Maria Skobtsova ran a hostel in Paris, sheltered Jews under the occupation, and died at Ravensbrück on 31 March 1945. | WE-35 |  | WE-35 writes "Mother Maria of Paris"; the row's own form is used |
| 43 | L'Arche | other name | no (member body) | IX.7 `catholic-lay-renewal-worlds-catholic-worker-foco` | `longDescription` | Jean Vanier founded L'Arche in 1964, communities in which people with and without intellectual disabilities share a household. | WE-35 |  |  |
| 44 | Jean Vanier | other name | no | IX.7 `catholic-lay-renewal-worlds-catholic-worker-foco` | `longDescription` | Jean Vanier founded L'Arche in 1964, communities in which people with and without intellectual disabilities share a household. | WE-35 |  |  |
| 45 | Focolare | other name | no (member body) | IX.7 `catholic-lay-renewal-worlds-catholic-worker-foco` | `longDescription` | Chiara Lubich began Focolare in 1943. | WE-35 |  |  |
| 46 | Chiara Lubich | other name | no | IX.7 `catholic-lay-renewal-worlds-catholic-worker-foco` | `longDescription` | Chiara Lubich began Focolare in 1943. | WE-35 |  |  |
| 47 | Brother Roger | other name | no | IX.14 `ecumenical-community-worlds-taize-and-iona` | `longDescription` | Brother Roger was murdered on 16 August 2005, and the community carried on under Brother Alois. | WE-35 |  |  |
| 48 | George MacLeod | other name | no | IX.14 `ecumenical-community-worlds-taize-and-iona` | `longDescription` | George MacLeod founded the Iona Community in 1938. | WE-35 |  |  |
| 49 | Parish Communion | other name | no | IX.56 `the-liturgical-movement` | `longDescription` | Hebert's collection The Parish Communion (1937) set out a practice that changed the pattern of Sunday-morning worship. | WE-35 |  |  |
| 50 | Redeemed Christian Church of God | other name | no | IX.25 `african-diaspora-and-reverse-mission-churches-in` | `longDescription` | The Redeemed Christian Church of God, founded in Nigeria in 1952, opened British parishes from the 1980s and Jesus House in London in 1994. | WE-35 |  |  |
| 51 | Jesus House | other name | no | IX.25 `african-diaspora-and-reverse-mission-churches-in` | `longDescription` | The Redeemed Christian Church of God, founded in Nigeria in 1952, opened British parishes from the 1980s and Jesus House in London in 1994. | WE-35 |  |  |
| 52 | Kingsway | other name | no | IX.25 `african-diaspora-and-reverse-mission-churches-in` | `longDescription` | Matthew Ashimolowo founded Kingsway International Christian Centre in London in 1992. | WE-35 |  |  |
| 53 | Liberation theology | other name | no | IX.8 `latin-american-base-communities` | `longDescription` | Rome's doctrinal office issued two instructions on liberation theology, in 1984 and 1986. | LA-19, LA-20 |  |  |
| 54 | Teología de la liberación | other name | no | IX.8 `latin-american-base-communities` | `voices.3` | Gustavo Gutiérrez — whose Teología de la liberación (1971) gave the movement's theology its name | LA-19, LA-20 |  |  |
| 55 | Óscar Romero | other name | no | IX.8 `latin-american-base-communities` | `why` | Many of these communities' people were killed for it, among them Archbishop Óscar Romero, shot at the altar in March 1980. | LA-20 |  |  |
| 56 | Solentiname | other name | no | IX.8 `latin-american-base-communities` | `longDescription` | Ernesto Cardenal published four volumes of the conversations his peasant neighbors at Solentiname had about the Sunday gospel, beginning in 1975 — one of the few records anywhere of poor people doing theology in their own words, printed as they said them. | LA-20 |  |  |
| 57 | Cristero War | other name | no | IX.62 `latin-american-catholicism-twentieth-century` | `relationsSummary` | The Cristero War of 1926-29 is told here. | LA-20 |  |  |
| 58 | Cristeros | other name | no | IX.62 `latin-american-catholicism-twentieth-century` | `longDescription` | So did rural fighters called cristeros. | LA-20 |  |  |
| 59 | CELAM | other name | no | IX.62 `latin-american-catholicism-twentieth-century` | `longDescription` | There they set up CELAM, their continental council, under Pius XII. | LA-20 |  |  |
| 60 | Medellín 1968 | other name | no | IX.62 `latin-american-catholicism-twentieth-century` | `longDescription` | The second General Conference met at Medellín, Colombia, in August and September 1968. | LA-20 |  |  |
| 61 | Puebla 1979 | other name | no | IX.62 `latin-american-catholicism-twentieth-century` | `longDescription` | The third General Conference met at Puebla, Mexico, in 1979. | LA-20 |  |  |
| 62 | Assembleias de Deus | other name | no | IX.11 `global-south-pentecostal-christianity` | `longDescription` | The Assembleias de Deus in Brazil date from 1911. | LA-20 |  |  |
| 63 | Igreja Universal do Reino de Deus | other name | no | IX.11 `global-south-pentecostal-christianity` | `voices.2` | Edir Macedo — founder of the Igreja Universal do Reino de Deus in Brazil in 1977 | LA-20 |  |  |
| 64 | Panama Congress 1916 | other name | no | IX.63 `protestantism-in-latin-america` | `longDescription` | The Panama congress met from 10 to 20 February 1916. | LA-20 |  |  |
| 65 | CLAI | other name | no | IX.63 `protestantism-in-latin-america` | `longDescription` | That council, CLAI, was set up at Huampaní in 1982. | LA-20 |  |  |
| 66 | Integral mission | other name | no | IX.24 `lausanne-era-global-evangelicalism` | `longDescription` | That argument won enough of the room to change the movement's direction, which is why 'integral mission' became a Lausanne word. | LA-20 |  | target is the Lausanne row, which tells it; IX.63 only names it |
| 67 | La Luz del Mundo | other name | no (member body) | IX.16 `iglesia-ni-cristo-the-way-international-unificat` | `longDescription` | Eusebio Joaquín González founded La Luz del Mundo in Guadalajara on 6 April 1926. | LA-19, LA-20 |  |  |
| 68 | Iglesia Apostólica de la Fe en Cristo Jesús | other name | no | IX.15 `oneness-pentecostalism` | `longDescription` | The Iglesia Apostólica de la Fe en Cristo Jesús grew from it. | LA-20 |  |  |
| 69 | Ethiopian Orthodox Church in Jamaica | other name | no | IX.20 `modern-ethiopian-and-eritrean-christianity` | `longDescription` | In May 1970 Archimandrite Laike Mariam Mandefro, later Archbishop Yesehaq, established the Ethiopian Orthodox Church in Jamaica. | LA-20 |  |  |
| 70 | Hillsong | other name | no | IX.30 `the-megachurch-and-seeker-movement` | `longDescription` | The other great carrier was music: Hillsong, founded in Australia in 1983, became a global publisher of congregational songs, and licensing data shows how widely they were sung. | AP-30, E-42 |  |  |
| 71 | Three-Self | other name | no | IX.5 `the-chinese-church-indigenous-and-suffering` | `longDescription` | After 1950 the Christian Manifesto and the Three-Self Patriotic Movement brought Protestant church life under the state. | AP-30 |  |  |
| 72 | House churches (China) | other name | no | IX.5 `the-chinese-church-indigenous-and-suffering` | `teaser` | China, 1920s to 2010 — house churches carrying forward the pattern of the earliest Chinese Christianity | AP-30 | qualifier "China" is in the basis |  |
| 73 | Little Flock | other name | no | IX.5 `the-chinese-church-indigenous-and-suffering` | `longDescription` | Watchman Nee's Little Flock assemblies date from 1922, and the Jesus Family from 1927. | AP-30 |  |  |
| 74 | Yoido Full Gospel Church | other name | no | IX.11 `global-south-pentecostal-christianity` | `longDescription` | Yoido Full Gospel Church in Seoul dates from 1958, and the Igreja Universal in Brazil from 1977. | AP-30 |  |  |
| 75 | Kyodan | other name | no (the entry's spine, not the whole entry) | IX.68 `japanese-christianity-after-1906` | `why` | Japan's Protestant leaders used the demand to form one church, the Kyodan. | AP-30 |  |  |
| 76 | United Church of Christ in Japan | other name | no (the entry's spine, not the whole entry) | IX.68 `japanese-christianity-after-1906` | `livingEvidence.basis` | The mark rests on dated records of the United Church of Christ in Japan. | AP-30 | basis moved from a source credit to the living-evidence sentence |  |
| 77 | Batak church | other name | no | IX.37 `indonesian-christianity-the-independent-century` | `longDescription` | The Batak church, the HKBP, became independent in 1930 — the first self-governing church in the Dutch East Indies. | AP-30 |  |  |
| 78 | HKBP | other name | no | IX.37 `indonesian-christianity-the-independent-century` | `longDescription` | The Batak church, the HKBP, became independent in 1930 — the first self-governing church in the Dutch East Indies. | AP-30 |  |  |
| 79 | Unification Church | other name | no (member body) | IX.16 `iglesia-ni-cristo-the-way-international-unificat` | `longDescription` | Sun Myung Moon founded the Unification Church in Seoul on 1 May 1954. | AP-30 |  |  |
| 80 | Mizo revival | other name | no | IX.38 `northeast-india-and-mar-thoma-twentieth-century` | `relationsSummary` | The Mizo revivals that began in 1906 transformed the northeastern hills, helping make Mizoram and Nagaland among the most Christian regions on earth. | AP-30 |  |  |
| 81 | Maramon Convention | other name | no | IX.38 `northeast-india-and-mar-thoma-twentieth-century` | `longDescription` | In Kerala, the Mar Thoma Church — the reform wing of the ancient St Thomas Christians — went through its own century under indigenous leadership, with the annual Maramon Convention as its great gathering, and sent congregations out with the diaspora. | AP-30 |  |  |
| 82 | Catacomb Church | other name | no (part of a combined entry) | IX.22 `the-russian-new-martyrs-and-the-catacomb-church` | `informalName` | The Russian New Martyrs and the Catacomb Church | EM-19 |  |  |
| 83 | Underground church (Ukraine) | other name | yes | IX.21 `the-ukrainian-greek-catholic-underground` | `informalName` | The Ukrainian Greek Catholic Underground | EM-19 |  |  |
| 84 | Karol Wojtyła | other name | no | IX.70 `polish-catholicism-wyszynski-and-john-paul-ii` | `longDescription` | On 2 June 1979 Wojtyła, now Pope John Paul II, preached in Victory Square in Warsaw. | EM-19 |  |  |
| 85 | Chronicle of the Catholic Church in Lithuania | other name | no | IX.70 `polish-catholicism-wyszynski-and-john-paul-ii` | `longDescription` | In neighboring Lithuania, Father Sigitas Tamkevičius produced the Chronicle of the Catholic Church in Lithuania at Simnas. | EM-19 |  |  |
| 86 | Lord's Army | other name | no (member body) | IX.12 `persecuted-church-worlds-of-the-communist-era-in` | `longDescription` | In Romania the Lord's Army, founded in 1923 by the priest Iosif Trifa around his weekly paper, went on under Communist rule; Traian Dorz wrote hymns and prison memoirs. | EM-19 |  |  |
| 87 | Burning Bush | other name | no | IX.71 `orthodoxy-in-the-communist-balkans` | `longDescription` | In Bucharest a prayer movement called the Burning Bush met at the Antim monastery from about 1945. | EM-19 |  |  |
| 88 | Patriarchate of Constantinople | other name | no (part of a combined entry) | IX.72 `the-greek-church-and-the-ecumenical-patriarchate` | `livingEvidence.basis` | The mark rests on dated records of the Ecumenical Patriarchate of Constantinople. | EM-19 |  | the row's own name is "Ecumenical Patriarchate"; the basis sentence is its living-evidence line |
| 89 | Assyrians | other name | no | IX.19 `the-sayfo-and-the-syriac-diaspora` | `longDescription` | The Assyrian side of the story has its own twentieth century, including the assassination of Mar Shimun XXIII in 1975, a split in 1968, and a Common Christological Declaration with Rome in 1994. | EM-19 |  |  |
| 90 | Armenian Genocide | other name | no | IX.27 `the-armenian-church-after-the-genocide-medz-yegh` | `why` | In 1915 the Armenian genocide left the church's homeland base destroyed, its clergy killed and its dioceses emptied | EM-19 |  |  |
| 91 | Antelias | other name | no | IX.27 `the-armenian-church-after-the-genocide-medz-yegh` | `longDescription` | The Holy See of Cilicia relocated to Antelias in Lebanon in 1930. | EM-19 |  |  |
| 92 | Catholicosate of Cilicia | other name | no | IX.27 `the-armenian-church-after-the-genocide-medz-yegh` | `documentedStories.0.text` | The parishes divided: those who held to Etchmiadzin remained the Diocese, and those who would not were formed into a separate Prelacy, which from 1957 placed itself under the Catholicosate of Cilicia in Lebanon. | EM-19 |  |  |
| 93 | Russian Church Abroad | other name | no | IX.69 `the-russian-orthodox-church-council-patriarchate-and-reunion` | `longDescription` | It restored communion between the church in Russia and the Russian Church Abroad. | EM-19 |  |  |
| 94 | Greek Orthodox Patriarchate of Alexandria and All Africa | other name | no | IX.4 `african-initiated-churches-harrist-aladura-zioni` | `longDescription` | In 1946 he visited Alexandria and was made the patriarch's trustee, and from then his church was linked to the Greek Orthodox Patriarchate there. | AF-15, E-100 |  | "of Alexandria" is in the row (longDescription, voices.7); "and All Africa" is not: it is the full title in Mark's E-100 ruling and the Christian East 7, no. 3 (September 1926), lines 408-416, cited in the record |

Round 1 changes not shown in a row: Billy Graham, both Greek Catholics rows and Cristiada moved to Held; the offered Coptic row moved to Held (the offered JSON file is removed).

## Held (38 lines)

| Name | Candidate | Why held |
|---|---|---|
| Billy Graham | NA-17 | Round 1 finding 2. IX.24 tells a congress "called by Billy Graham's organization", not Graham; his item is E-07 (new evangelicals), not yet told. Held with E-07, as E-101 says. |
| Greek Catholics (IX.21 and IX.73) | EM-19 | Round 1 finding 5. Neither row uses the plural; both say "Greek Catholic Church", which search already reaches through the rows' own names. The plural is a category the tree tells in several rows. |
| Cristiada | LA-20 | Round 1 finding 8. IX.62 uses the word only as the title of Meyer's book, so the basis does not show the war is called that. Held; "Cristero War" and "Cristeros" carry the row. |
| Coptic Orthodox Church at IX.10 | AF names.md | Outside the ruled batch: no merged id; E-101 does not list AF and E-100 covers only the Alexandria name. Basis ready if ruled: relationsSummary, "The same Coptic Orthodox Church carried both renewals." |
| Copts at IX.10 | AF names.md | One mention, "attacks on Copts", in the 1981 story; not a name for the entry. Outside the ruled batch. |
| Ethiopian Orthodox Tewahedo Church at IX.20 | AF names.md | Outside the ruled batch. The name is in IX.20 only inside a living-evidence source credit; the row says "Ethiopian Orthodox Church". |
| Jonestown | NA-17 | The row tells the 1978 events in Guyana, but "Jonestown" is in IX.42 only in two source titles. A source credit is not a basis. Needs a ruling or a line in the story that carries the word. |
| Scopes Monkey Trial | NA-17 | "Monkey" is in no field of IX.33. "Scopes trial" is proposed. |
| SSPX | WE-35 | Not in any IX.23 text field; it occurs only in a `sources` line, and a source credit is not a basis. The Society of St Pius X is proposed in full. |
| Latin Mass; Tridentine Mass | WE-35 | IX.23 says "the older Latin rite" and "the reformed Mass". Neither term is in the row, and nothing in its words says the older rite is called by them. |
| Kirchenkampf | WE-35 | German word is in no field of IX.6; the equivalence with "the church struggle" is not shown by the row. |
| Dialectical theology | WE-35 | Not in any IX.35 field. |
| Church of England (twentieth century) | WE-35 | IX.52 tells the Anglican Communion; it says only that it "carries on from the Victorian Church of England". |
| Hebrides Revival; Lewis Revival | WE-35 | Told only as a gap story (`hebrides-revival-1949`). A search-names row can target only an entry, a country or a region, resolved against `movements[]`. |
| Le Chambon; André Trocmé | WE-35 | Same: gap story `le-chambon-sur-lignon`. |
| Mother Maria of Paris | WE-35 | "of Paris" is not in IX.9. "Mother Maria Skobtsova", the row's own form, is proposed. |
| CEBs; comunidades eclesiales de base | LA-19, LA-20 | "CEB" occurs in IX.8 only in a `sources` line (a source credit, not a basis); the Spanish name is in no field. IX.8's words are "base communities". |
| misión integral | LA-20 | Spanish form is in no field of IX.24 or IX.63. |
| Integral mission at IX.63 | LA-20 | IX.63 only says Padilla and Escobar "argued for integral mission at Lausanne" and sends the reader to the Lausanne row. The row targets IX.24, which tells it. |
| Assemblies of God in Brazil | LA-20 | English form is in no field of IX.11, which says "Assembleias de Deus". |
| Universal Church of the Kingdom of God | LA-20 | English form is in no field of IX.11; the Portuguese full name is proposed. |
| Light of the World Church | LA-19, LA-20 | English form is in no field of IX.16. |
| Apostolic Church of the Faith in Christ Jesus | LA-20 | English form is in no field of IX.15; the Spanish name is proposed. |
| Uniting Church (Australia) | AP-30, E-42 | Told only in the gap story "The Fire at Galiwin'ku" (`elcho-island-revival`); no movement entry to target. Hillsong, E-42's other name, is in the rows. |
| Karen Christians | AP-30 | Told only in the gap story `ko-tha-byu-karen-apostle` (1828); no movement entry to target. |
| Local Church | AP-30 | IX.5's `floorNote` has only the generic phrase "local-churches teaching"; it does not name Watchman Nee's Local Church as a body. The row names the Little Flock. |
| Moonies | AP-30 | IX.16 has "Moonie" only in a `sources` line (a book title); no text line says the members were called that. |
| Non-Church movement; Mukyōkai | AP-30 | IX.68 only points back to the era 9 row and names it in a voice line. VIII.45 (ends 1906) names it in one clause and one voice line. A bare mention. |
| Aglipayan Church | AP-30 | The word is in no IX.67 field (it is in the era 9 row's name, VIII.39). IX.67 shows only that Aglipay founded the church. |
| Uniates | EM-19 | In no IX.21 or IX.73 text field (only a stream id). The rows say "Greek Catholic". |
| True Orthodox | EM-19 | Not in any IX.22 field. |
| Oasis movement; Oaza | EM-19 | IX.70 says "the Light-Life movement began with a first oasis retreat in 1954"; neither name is in it. |
| Unregistered Baptists; Reform Baptists | EM-19 | Neither is in IX.12, which says "Initsiativniki" and "unregistered churches" only for China. |
| Rugul Aprins; Oastea Domnului | EM-19 | Romanian forms are in no field of IX.71 or IX.12; the English forms are proposed. |
| Phanar | EM-19 | Not in any IX.72 field. |
| Seyfo; Assyrian genocide | EM-19 | IX.19 says "Sayfo" only. |
| ROCOR | EM-19 | Abbreviation is in no IX.69 field; "Russian Church Abroad" is proposed. |
| The Polish Pope | EM-19 | Not in any IX.70 field; "Karol Wojtyła" is proposed. |

## Not search names (for E10S-5/6 or later)

| Item | Why |
|---|---|
| E-99 American Orthodoxy before 1970 | A row-span and rename question (IX.48). |
| E-62 Montgomery: "Montgomery", "Selma", "bus boycott" | Ruled (a): the names come with the new story; they wait for it. |
| E-132 The Patriarchate of Alexandria's own twentieth century | Goes on the named-with-no-source list. Its search name is the Alexandria row (E-100). |
| E-134 The Eastern Catholic churches of the Nile and the Horn | Ruled (a): lines to be on the named-with-no-source list. |
| E-52, E-70, E-71, E-94, E-103 | Their ruled options are stories, a Who or a gap story, not a search name only. |
| LA-19 Legionaries of Christ, Sodalitium, Schoenstatt | No row tells them; named with no source held. |
| Same-body targets (Patriarchate of Constantinople at the era 5 Byzantine row, Catholicosate of Cilicia at the era 5 and 6 Cilicia rows, Redeemed Christian Church of God at IX.11) | Round 1 finding 12: not wrong; a later batch could add those targets. |
