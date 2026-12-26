# Builds the page from the files in src/. Run: python3 src/gen.py
import json, re, os, shutil, subprocess
SRC = os.path.dirname(os.path.abspath(__file__)); OUT = os.path.dirname(SRC)
IN = '/mnt/project-files/india-history/'; TK = '/mnt/project-files/turkey-history/'
J = lambda x: json.dumps(x, ensure_ascii=False, separators=(',', ':'))
def rows(f, n):
    out = []
    for l in open(os.path.join(SRC, f), encoding='utf-8'):
        l = l.rstrip('\n')
        if not l or l.startswith('# '): continue
        if l.startswith('#'): out.append(l); continue
        p = [x.strip() for x in l.split('|')]
        assert len(p) == n, (f, l[:40], len(p))
        out.append(p)
    return out
def py(f):
    g = {}; exec(open(os.path.join(SRC, f), encoding='utf-8').read(), g); return g
num = lambda s: int(s) if s else None
def w(name, text): open(os.path.join(OUT, name), 'w', encoding='utf-8').write(text)
HEAD = 'var EN = window.EN = window.EN || {};\n'

# periods
GROUPS = [('anc','史前与埃兰','Prehistory and Elam','#8c6a2f'),('cla','古波斯诸帝国','The ancient empires','#c2410c'),('isl','哈里发与伊朗诸王朝','Caliphs and Iranian dynasties','#0f766e'),('tur','突厥与蒙古时代','Turkic and Mongol ages','#1d4ed8'),('saf','萨法维到赞德','Safavids to Zands','#15803d'),('qaj','卡扎尔时代','The Qajar age','#9f1239'),('pah','巴列维时代','The Pahlavi age','#a16207'),('rep','伊斯兰共和国','The Islamic Republic','#6b4c9a')]
PER, ENPER = [], {}
for p in rows('periods.txt', 20):
    i,g,s,e,fl,n,ne,full,fe,cap,cape,f,fe2,la,lae,d,de,h,he,q = p
    PER.append(dict(id=i,n=n,full=full,en=fe,s=int(s),e=num(e),approx=1 if 'a' in fl else 0,period=1 if 'p' in fl else 0,g=g,cap=cap,f=f,l=la,d=d,h=h.split(';'),q=q))
    ENPER[i] = dict(n=ne,full=fe,cap=cape,f=fe2,l=lae,d=de,h=he.split(';'))
    assert len(h.split(';')) == len(he.split(';')), i
ids = [p['id'] for p in PER]
w('data-periods.js', 'window.GROUPS=' + J([dict(id=a,n=b,c=d) for a,b,c_,d in GROUPS]) + ';\nwindow.PER=' + J(PER) + ';\n')
w('en-periods.js', HEAD + 'EN.GROUPS=' + J({a:c for a,b,c,d in GROUPS}) + ';\nEN.PER=' + J(ENPER) + ';\n')

# rulers + leaders
RUL, ENRUL, cur = {}, {}, None
for r in rows('rulers.txt', 10):
    if isinstance(r, str): cur = r[1:]; assert cur in ids, cur; RUL[cur] = []; ENRUL[cur] = []; continue
    zh,en,s,e,ap,b,dd,q,note,ne = r
    RUL[cur].append([zh,en,num(s),num(e),note,int(ap or 0),q or zh,num(b),num(dd)]); ENRUL[cur].append([en,ne])
L = py('leaders.py')
PARTIES = {k:dict(n=v[0],c=v[2]) for k,v in L['PARTIES'].items()}
PM = [[a,b,c,d,[list(t) for t in e],f,g,h,q] for a,b,c,d,e,f,g,h,q,ne in L['PM']]
PRES = [[a,b,c,s,e,f,g,h,q] for a,b,c,s,e,f,g,h,q,ne in L['PRES']]
w('data-rulers.js', 'window.RUL=' + J(RUL) + ';\n')
w('data-pms.js', 'window.PARTIES=%s;\nwindow.PM=%s;\nwindow.PRES=%s;\nwindow.VPS=%s;\n' % (J(PARTIES), J(PM), J(PRES), J([list(v) for v in L['VPS']])))
w('en-rulers.js', HEAD + 'EN.RUL=%s;\nEN.PARTIES=%s;\nEN.PM=%s;\nEN.PRES=%s;\n' % (J(ENRUL), J({k:v[1] for k,v in L['PARTIES'].items()}), J([p[-1] for p in L['PM']]), J([p[-1] for p in L['PRES']])))

# events
LOC = {'Kermanshah':['克尔曼沙汗',47.07,34.31],'Urmia':['乌尔米耶',45.07,37.55],'Susa':['苏萨',48.25,32.19],'Ur':['乌尔',46.1,30.96],'Chogha Zanbil':['乔加赞比尔',48.52,32.01],'Hamadan':['哈马丹',48.52,34.8],'Nineveh':['尼尼微',43.15,36.36],'Sivas':['哈里斯河一带',34.9,39.5],'Sardis':['萨迪斯',28.04,38.49],'Babylon':['巴比伦',44.42,32.54],'Memphis':['孟斐斯',31.25,29.85],'Behistun':['贝希斯敦',47.44,34.39],'Persepolis':['波斯波利斯',52.89,29.94],'Miletus':['米利都',27.28,37.53],'Marathon':['马拉松',23.95,38.15],'Salamis':['萨拉米斯',23.5,37.95],'Bactra (Balkh)':['巴尔赫',66.9,36.76],'Nisa':['尼萨',58.21,37.95],'Zeugma':['幼发拉底河渡口',37.87,37.06],'Carrhae':['卡莱',39.03,36.87],'Gor (Firuzabad)':['菲鲁扎巴德',52.57,28.85],'Ctesiphon':['泰西封',44.58,33.09],'Edessa':['埃德萨',38.79,37.16],'Gundeshapur':['贡迪沙普尔',48.51,32.29],'Antioch':['安条克',36.16,36.2],'Jerusalem':['耶路撒冷',35.22,31.78],'Qadisiyyah':['卡迪西亚',44.6,31.8],'Nahavand':['尼哈旺德',48.37,34.19],'Merv':['梅尔夫',62.19,37.66],'Zaranj':['扎兰季',61.86,30.96],'Karbala':['卡尔巴拉',44.03,32.62],'Talas':['怛罗斯',71.37,42.9],'Baghdad':['巴格达',44.37,33.32],'Nishapur':['内沙布尔',58.8,36.21],'Bukhara':['布哈拉',64.42,39.77],'Tus':['图斯',59.52,36.48],'Isfahan':['伊斯法罕',51.67,32.65],'Manzikert':['曼齐刻尔特',42.54,39.14],'Alamut':['阿剌模忒',50.59,36.44],'Samarkand':['撒马尔罕',66.98,39.65],'Rayy':['雷伊',51.44,35.59],'Otrar':['讹答剌',68.3,42.85],'Maragheh':['马拉盖',46.24,37.39],'Konya':['科尼亚',32.49,37.87],'Tabriz':['大不里士',46.29,38.07],'Shiraz':['设拉子',52.54,29.61],'Herat':['赫拉特',62.2,34.35],'Chaldiran':['查尔迪兰',44.4,39.06],'Hormuz':['霍尔木兹海峡',56.46,26.8],'Zuhab':['席林堡一带',45.6,34.5],'Delhi':['德里',77.21,28.61],'Quchan':['库昌',58.51,37.11],'Kerman':['克尔曼',57.08,30.28],'Golestan (Karabakh)':['古利斯坦',46.9,40.4],'Tehran':['德黑兰',51.39,35.69],'Kashan':['卡尚',51.41,33.98],'Masjed Soleyman':['马斯吉德苏莱曼',49.3,31.94],'Ahvaz':['阿瓦士',48.68,31.32],'Abadan':['阿巴丹',48.3,30.34],'Qom':['库姆',50.88,34.64],'Khorramshahr':['霍拉姆沙赫尔',48.18,30.44],'Bam':['巴姆',58.36,29.1],'Natanz':['纳坦兹',51.73,33.72]}
CATS = ['政治','战争','宗教','文化','科技','经济','对外交流']
EVT, ENEVT = [], []
for r in rows('events.txt', 10):
    s,e,t,p,c,d,te,de,q,pl = r
    assert p in ids and c in CATS, (t,p,c)
    if pl == 'Luoyang': pl = ''
    assert not pl or pl in LOC, pl
    EVT.append([int(s),num(e),t,p,c,d,q,pl]); ENEVT.append([te,de])
w('data-events.js', 'window.CATS=%s;\nwindow.EVT=%s;\n' % (J(CATS), J(EVT)))
w('data-loc.js', 'window.LOC=' + J(LOC) + ';\n')
LAWCATS = ['君权与诏令','宪政与选举','宗教与社会改革','司法与人权','土地与经济','教育与语言','联邦与边疆']
LCE = ['Crown & decrees','Constitution & elections','Religion & social reform','Justice & rights','Land & economy','Education & language','Defence & borders']
LAWS, ENLAW = [], []
for r in sorted(rows('laws.txt', 8), key=lambda r:int(r[0])):
    y,zh,en,c,p,d,de,q = r; assert c in LAWCATS and p in ids, (zh,c,p)
    LAWS.append([int(y),zh,en,c,p,d,q]); ENLAW.append(de)
w('data-laws.js', 'window.LAWCATS=%s;\nwindow.LAWS=%s;\n' % (J(LAWCATS), J(LAWS)))
w('en-events.js', HEAD + 'EN.CATS=%s;\nEN.LAWCATS=%s;\nEN.EVT=%s;\nEN.LAWS=%s;\n' % (J(dict(zip(CATS,['Politics','War','Religion','Culture','Science & technology','Economy','Foreign contacts']))), J(dict(zip(LAWCATS,LCE))), J(ENEVT), J(ENLAW)))

# people
start = {p['id']:p['s'] for p in PER}
ppl = rows('people.txt', 9)
def key(r): return int(r[2]) if r[2] else (int(r[3])-50 if r[3] else start[r[5]])
PCE = {'宗教与哲人':'Religion & philosophy','科学与数学':'Science & mathematics','诗人与作家':'Poets & writers','艺术与音乐':'Art & music','电影与体育':'Film & sport','建筑与工程':'Architecture & engineering','军人与抵抗者':'Soldiers & rebels','政治家':'Statesmen','社会改革者':'Reformers','企业家与经济学家':'Business & economics','旅行家与外来观察者':'Travellers & observers'}
PEOPLE, ENPP = [], []
for r in sorted(ppl, key=key):
    zh,en,b,dd,c,p,d,de,q = r; assert c in PCE and p in ids, (zh,c,p)
    PEOPLE.append([zh,en,num(b),num(dd),c,p,d,q]); ENPP.append(de)
w('data-people.js', 'window.PCATS=%s;\nwindow.PEOPLE=%s;\n' % (J(list(PCE)), J(PEOPLE)))
w('en-people.js', HEAD + 'EN.PCATS=%s;\nEN.PEOPLE=%s;\n' % (J(PCE), J(ENPP)))

# world (reuse the India page's China/world list, minus the entries about Iran)
js = 'global.window=global;require("%sdata-world.js");require("%sen-world.js");process.stdout.write(JSON.stringify([WREG,WORLD,EN.WORLD,EN.WREG]))' % (IN, IN)
WREG, WORLD, ENW, ENWREG = json.loads(subprocess.check_output(['node','-e',js]))
pairs = [(a,b) for a,b in zip(WORLD,ENW) if not (re.search('波斯|伊朗|萨珊|安息|马拉松', a[2]) and a[1] != '中国')]
pairs += [([-321,'亚洲其他','印度孔雀王朝建立','孔雀王朝'],'The Maurya Empire is founded in India'),([320,'亚洲其他','印度笈多王朝兴起','笈多王朝'],'The Gupta dynasty rises in India'),([1526,'亚洲其他','巴布尔建立印度莫卧儿帝国','莫卧儿帝国'],'Babur founds the Mughal Empire'),([1947,'亚洲其他','印度与巴基斯坦独立','印度独立'],'India and Pakistan become independent')]
pairs.sort(key=lambda x: x[0][0])
w('data-world.js', 'window.WREG=%s;\nwindow.WORLD=%s;\n' % (J(WREG), J([a for a,b in pairs])))
w('en-world.js', HEAD + 'EN.WREG=%s;\nEN.WORLD=%s;\n' % (J(ENWREG), J([b for a,b in pairs])))
shutil.copy(IN + 'data-china.js', OUT + '/data-china.js')

# places and maps
PL, ENPL = [], []
for r in rows('places.txt', 9):
    old,orig,mz,me,lon,lat,pids,d,de = r
    assert all(x in ids for x in pids.split(',')), (old,pids)
    PL.append([old,orig,mz,me,float(lon),float(lat),pids,d]); ENPL.append([orig,me,de])
M = py('maps.py')['MAPS']
MAPS, ENM = [], {}
for i,n,ne,t,te,per,year,d,de,areas,marks,pts in M:
    assert per in ids and all(x in ids for x in pts.split(',')), i
    MAPS.append(dict(id=i,n=n,t=t,per=per,year=year,d=d,areas=areas,marks=marks,lines=[],pts=pts)); ENM[i] = dict(n=ne,t=te,d=de)
w('data-places.js', 'window.PL=%s;\nwindow.MAPS=%s;\nwindow.LINES={};\n' % (J(PL), J(MAPS)))
w('en-places.js', HEAD + 'EN.PL=%s;\nEN.MAPS=%s;\nEN.LINES={};\n' % (J(ENPL), J(ENM)))

# stories, graphs, media
S = py('stories.py')['S']
people_names = {r[1] for r in ppl} | {x[1] for v in RUL.values() for x in v}
ST = []
for i,p,y,zh,en,leg,who,q,qen,tz,te in S:
    assert p in ids, p
    for n in who:
        if n not in people_names: print('story person not listed:', n)
    ST.append(dict(id=i,p=p,y=y,zh=zh,en=en,legend=leg,people=who,q=q,qen=qen,tzh=tz,ten=te))
w('data-stories.js', 'window.STORIES=' + J(ST) + ';\n')
GR = []
for gid,zh,en,dz,de,nodes,edges in py('graphs.py')['G']:
    N = []
    for l in nodes.split('\n'):
        a,x,y,k,z,e,sz,se = l.split('|'); N.append(dict(id=a,x=int(x),y=int(y),k=k,zh=z,en=e,szh=sz,sen=se))
    E = []
    for l in edges.split('\n'):
        a,b,t,z,e = l.split('|'); assert {a,b} <= {n['id'] for n in N}, (gid,a,b); E.append(dict(a=a,b=b,t=t,zh=z,en=e))
    assert len({(n['x'],n['y']) for n in N}) == len(N), gid
    GR.append(dict(id=gid,zh=zh,en=en,dzh=dz,den=de,nodes=N,edges=E))
w('data-graphs.js', 'window.GRAPHS=' + J(GR) + ';\n')
w('data-media.js', 'window.MEDIA=' + J([list(m) for m in py('media.py')['M']]) + ';\n')

# base map: Natural Earth countries from the Turkey page, reprojected to lon 20–80, lat 12–48
base = json.loads(subprocess.check_output(['node','-e','global.window=global;require("%smap-base.js");process.stdout.write(JSON.stringify([MAPK,BASE]))' % TK]))
mk, BASE = base
K, LON0, LAT1 = 0.85, 20, 48
W, H = round(60*K*30), 36*30
NAMES = {'IRN':'Iran'}
paths = {}
for code, zh, d in BASE:
    hit = [False]
    def conv(m):
        lon, lat = float(m.group(2))/mk, -float(m.group(3))
        if 15 <= lon <= 85 and 8 <= lat <= 52: hit[0] = True
        return '%s%d,%d' % (m.group(1), round((lon-LON0)*K*30), round((LAT1-lat)*30))
    nd = re.sub(r'([ML])(-?[\d.]+),(-?[\d.]+)', conv, d)
    if hit[0]: paths[NAMES.get(code, code)] = nd
assert 'Iran' in paths
os.makedirs(OUT + '/lib', exist_ok=True)
w('lib/geo.js', '// Natural Earth countries (public domain), equirectangular, lon×%s, 30 px per degree\nwindow.GEO=%s;\n' % (K, J(dict(k=K,w=W,h=H,minLon=LON0,maxLat=LAT1,p=paths))))
exec(open(SRC + '/shell.py', encoding='utf-8').read())
