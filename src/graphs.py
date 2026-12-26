# node: id|x|y|k|zh|en|sub_zh|sub_en ; edge: a|b|type|zh|en
G = [
('gach','阿契美尼德王室','The Achaemenid house','从居鲁士到大流士一世，王位从长支转到旁支。','From Cyrus to Darius I the throne passed to a side branch.',
'''cyr|1|0|m|居鲁士大帝|Cyrus the Great|前559—530|559–530 BC
hys|3|0|p|希斯塔斯普|Hystaspes|旁支贵族|side-branch noble
cam|0|1|m|冈比西斯二世|Cambyses II|前530—522|530–522 BC
bar|1|1|m|巴尔迪亚|Bardiya|前522|522 BC
ato|2|1|p|阿托撒|Atossa|居鲁士之女|daughter of Cyrus
dar|3|1|m|大流士一世|Darius the Great|前522—486|522–486 BC
xer|2|2|m|薛西斯一世|Xerxes I|前486—465|486–465 BC
art|2|3|m|阿尔塔薛西斯一世|Artaxerxes I|前465—424|465–424 BC''',
'''cyr|cam|parent||
cyr|bar|parent||
cyr|ato|parent||
hys|dar|parent||
ato|dar|spouse||
dar|bar|killed|大流士说所杀的是冒名者|Darius says he killed an impostor
dar|xer|parent||
ato|xer|parent||
xer|art|parent||'''),
('gsas','萨珊末期','The last Sasanians','库思老二世之后数年内换了许多君主。','After Khosrow II a string of rulers followed within a few years.',
'''kh1|1|0|m|库思老一世|Khosrow I|531—579|531–579
hor|1|1|m|霍尔米兹德四世|Hormizd IV|579—590|579–590
shi|2|2|p|希琳|Shirin|王后|queen
kh2|1|2|m|库思老二世|Khosrow II|590—628|590–628
kav|0|3|m|卡瓦德二世|Kavad II|628|628
bor|1|3|m|普兰女王|Boran|630—631|630–631
sha|2|3|p|沙赫里亚尔|Shahriyar|王子|prince
yaz|2|4|m|叶兹德格德三世|Yazdegerd III|632—651|632–651
per|2|5|p|卑路斯|Peroz III|赴唐王子|went to Tang China''',
'''kh1|hor|parent||
hor|kh2|parent||
kh2|shi|spouse||
kh2|kav|parent||
kh2|bor|parent||
kh2|sha|parent||
kav|kh2|killed|废黜并处死|deposed and killed
sha|yaz|parent||
yaz|per|parent||'''),
('gsel','塞尔柱宫廷','The Seljuk court','苏丹、宰相与反对者。','Sultans, a vizier and their opponents.',
'''tug|1|0|m|图赫里勒贝格|Tughril Beg|1037—1063|1037–1063
alp|2|1|m|阿尔普·阿尔斯兰|Alp Arslan|1063—1072|1063–1072
mal|2|2|m|马立克沙|Malik-Shah I|1072—1092|1072–1092
niz|0|2|p|尼扎姆·穆尔克|Nizam al-Mulk|宰相|vizier
san|3|3|m|桑贾尔|Ahmad Sanjar|1118—1157|1118–1157
muh|1|3|m|穆罕默德一世|Muhammad I Tapar|1105—1118|1105–1118
kha|0|4|p|欧玛尔·海亚姆|Omar Khayyam|学者诗人|scholar-poet
has|1|4|m|哈桑·萨巴赫|Hasan-i Sabbah|阿剌模忒|Alamut''',
'''tug|alp|kin|叔侄|uncle
alp|mal|parent||
niz|mal|kin|辅政|served as vizier
mal|san|parent||
mal|muh|parent||
niz|kha|kin|赞助（传说）|patron (by legend)
has|niz|rival|敌对|enemies'''),
('gilk','蒙古伊儿汗','The Mongol Ilkhans','旭烈兀家族。','The house of Hulagu.',
'''hul|2|0|m|旭烈兀|Hulagu Khan|1256—1265|1256–1265
aba|1|1|m|阿八哈|Abaqa Khan|1265—1282|1265–1282
teg|3|1|m|帖古迭儿|Ahmad Tegüder|1282—1284|1282–1284
arg|1|2|m|阿鲁浑|Arghun|1284—1291|1284–1291
gha|0|3|m|合赞|Ghazan|1295—1304|1295–1304
olj|2|3|m|完者都|Öljaitü|1304—1316|1304–1316
abu|2|4|m|不赛因|Abu Sa'id|1316—1335|1316–1335
ras|4|3|p|拉施特丁|Rashid al-Din|宰相史家|vizier-historian''',
'''hul|aba|parent||
hul|teg|parent||
aba|arg|parent||
arg|teg|killed|推翻处死|overthrew him
arg|gha|parent||
arg|olj|parent||
olj|abu|parent||
ras|olj|kin|辅政|served'''),
('gsaf','萨法维王室','The Safavid line','从伊斯玛仪到苏丹侯赛因。','From Ismail to Sultan Husayn.',
'''ism|1|0|m|伊斯玛仪一世|Ismail I|1501—1524|1501–1524
tah|1|1|m|太美斯普一世|Tahmasp I|1524—1576|1524–1576
is2|0|2|m|伊斯玛仪二世|Ismail II|1576—1577|1576–1577
kho|2|2|m|胡大班达|Mohammad Khodabanda|1578—1587|1578–1587
abb|2|3|m|阿巴斯大帝|Abbas I|1588—1629|1588–1629
saf|2|4|m|萨菲一世|Safi|1629—1642|1629–1642
ab2|2|5|m|阿巴斯二世|Abbas II|1642—1666|1642–1666
sul|2|6|m|苏莱曼一世|Suleiman I of Persia|1666—1694|1666–1694
hus|2|7|m|苏丹侯赛因|Sultan Husayn|1694—1722|1694–1722''',
'''ism|tah|parent||
tah|is2|parent||
tah|kho|parent||
kho|abb|parent||
abb|saf|kin|祖孙|grandson
saf|ab2|parent||
ab2|sul|parent||
sul|hus|parent||'''),
('gqaj','卡扎尔王室与改革','Qajars and reformers','沙阿与那位首相。','The shahs and one famous premier.',
'''agh|0|0|m|阿迦·穆罕默德汗|Agha Mohammad Khan|1789—1797|1789–1797
fat|1|1|m|法特赫-阿里沙|Fath-Ali Shah|1797—1834|1797–1834
moh|1|2|m|穆罕默德沙|Mohammad Shah Qajar|1834—1848|1834–1848
nas|1|3|m|纳赛尔丁沙|Naser al-Din Shah|1848—1896|1848–1896
ami|3|3|p|阿米尔·卡比尔|Amir Kabir|首相|premier
moz|1|4|m|穆扎法尔丁沙|Mozaffar al-Din Shah|1896—1907|1896–1907
mal|1|5|m|穆罕默德-阿里沙|Mohammad Ali Shah|1907—1909|1907–1909
ahm|1|6|m|艾哈迈德沙|Ahmad Shah|1909—1925|1909–1925''',
'''agh|fat|kin|叔侄|uncle
fat|moh|kin|祖孙|grandson
moh|nas|parent||
nas|ami|killed|下令处死|ordered his death
nas|moz|parent||
moz|mal|parent||
mal|ahm|parent||'''),
('gmod','从巴列维到伊斯兰共和国','Pahlavis to the Islamic Republic','二十世纪以来的关键人物。','Key figures since the twentieth century.',
'''rez|1|0|m|礼萨沙|Reza Shah|1925—1941|1925–1941
moh|1|1|m|穆罕默德-礼萨沙|Mohammad Reza Shah|1941—1979|1941–1979
mos|0|1|m|摩萨台|Mohammad Mosaddegh|首相|premier
kho|3|1|m|霍梅尼|Ruhollah Khomeini|最高领袖|leader
kha|3|2|m|阿里·哈梅内伊|Ali Khamenei|最高领袖|leader
moj|3|3|m|穆杰塔巴·哈梅内伊|Mojtaba Khamenei|最高领袖|leader
raf|4|2|m|拉夫桑贾尼|Akbar Hashemi Rafsanjani|总统|president''',
'''rez|moh|parent||
moh|mos|rival|1953年政变|the 1953 coup
kho|moh|rival|革命推翻|revolution
kho|kha|succ|继任|succeeded
kha|moj|parent||
raf|kha|kin|革命同侪|fellow revolutionaries'''),
]
