# Adapts the India page's app.js and index.html to this page.
app = open(IN + 'app.js', encoding='utf-8').read()
def sub(old, new, count=1):
    global app
    n = app.count(old)
    assert n == count, (n, count, old[:60])
    app = app.replace(old, new)
def cut(start, end, new):
    global app
    a = app.index(start); b = app.index(end, a)
    app = app[:a] + new + app[b:]
sub("'in-lang'", "'ir-lang'", 2); sub("'in-theme'", "'ir-theme'", 2)
sub("const nYrs = n => ", "const nYrs = n => n === 0 ? (LANG === 'en' ? 'under 1 yr' : '不足1年') : ")
cut("const KR = {};", "const kN = k =>", """const KR = {}; for (const [k, ids] of Object.entries({
  west:'iranian media buyid fragment turkmen', south:'elam buyid fragment zand', east:'bactria tahirid saffarid samanid ghaz khwarazm timurid', north:'alamut',
  all:'neo media ach alex sel parthia sas rashidun abbasid seljuk ilkhan timurid safavid hotaki afshar qajar1 qajar2 constit reza mrp1 mrp2 khomeini khamenei mojtaba'})) for (const id of ids.split(' ')) (KR[id] = KR[id] || []).push(k);
const KN = {all:['全伊朗性政权', 'All Iran'], west:['西部与西北', 'West & Northwest'], south:['西南与南部', 'Southwest & South'], east:['东部与中亚', 'East & Central Asia'], north:['北部山区', 'Northern mountains']};
""")
sub("const PV = 0;", "", 0)
sub("const pmEn = new Map(PMS.map(p => [p.en, p]));", "const pmEn = new Map(PMS.map(p => [p.en, p]));\nconst prEn = new Map(PR.map(p => [p.en, p]));")
sub("d.id === 'modi'", "d.id === 'mojtaba'", app.count("d.id === 'modi'"))
# overview
cut("const LINE = [", "const drawOverview", "const LINE = ['neo', 'elam', 'media', 'ach', 'sel', 'parthia', 'sas', 'rashidun', 'abbasid', 'samanid', 'seljuk', 'ilkhan', 'timurid', 'safavid', 'afshar', 'zand', 'qajar1', 'qajar2', 'constit', 'reza', 'mrp1', 'mrp2', 'khomeini', 'khamenei', 'mojtaba'];\n")
sub("[PMS.filter(p => p.no).length + '+' + PR.filter(p => p.no).length, '总理＋总统', 'PMs + presidents']", "[PR.length + '+' + PMS.filter(p => p.no).length, '最高领袖＋总统', 'leaders + presidents']")
sub("'位君主与总督', 'rulers & governors'", "'位君主', 'rulers'")
cut("  const curP = PMS.find", "  $('groups').innerHTML", """  const curP = PMS.find(p => p.cur), curR = PR.find(p => p.cur);
  $('today').innerHTML = `<h3>${T('今日伊朗', 'Iran today')}</h3><div class="facts">
<div><span>${T('国名', 'Country')}</span>${NB('伊朗伊斯兰共和国', 'Islamic Republic of Iran')}</div><div><span>${T('首都', 'Capital')}</span>${NB('德黑兰', 'Tehran')}</div>
<div><span>${T('最高领袖', 'Supreme Leader')}</span><button type="button" class="lnk" data-n="${curR.i}">${NB(curR.n, curR.en)}</button>（${T('2026年3月起', 'since March 2026')}）</div>
<div><span>${T('总统', 'President')}</span><button type="button" class="lnk" data-p="${curP.i}">${NB(curP.n, curP.en)}</button>（${T('2024年7月起', 'since July 2024')}）</div>
<div class="w"><span>${T('当前局势', 'Situation')}</span>${T('2026年2月起与美国、以色列的冲突尚未正式结束；美国仍在封锁伊朗航运，霍尔木兹海峡周边时有交火。', 'The conflict with the US and Israel that began in February 2026 has not formally ended; a US blockade of Iranian shipping continues, with sporadic fire around the Strait of Hormuz.')}</div></div>
<p class="small">${T('核对于2026年12月26日，局势随时可能变化。', 'Checked 26 December 2026; the situation may change quickly.')}</p>`;
""")
sub("g.id === 'anc', true))} ·", "g.id === 'anc', true))} ·")
# timeline
cut("const SEG = [", "const Y = y =>", "const SEG = [[-8000, -3000, .025], [-3000, -550, .12], [-550, 651, .55], [651, 1501, .65], [1501, 1796, 1.1], [1796, 1925, 1.7], [1925, NOW + 1, 4]];\n")
cut("const REG = [", "const LANES = [];", """const REG = [[['主要政权', 'Main line'], 'neo media ach alex sel parthia sas rashidun abbasid seljuk ilkhan timurid safavid afshar qajar1 qajar2 constit reza mrp1 mrp2 khomeini khamenei mojtaba'],
  [['西与南', 'West & south'], 'elam iranian buyid fragment turkmen hotaki zand'], [['东部', 'East'], 'bactria tahirid saffarid samanid ghaz khwarazm'], [['北部', 'North'], 'alamut']];
""")
cut("const TICKS = [", "const drawGantt", "const TICKS = [-8000, -3000, -550, -247, 224, 651, 1040, 1256, 1501, 1796, 1925, 1979, 2000];\n")
# leaders tab
sub("const P0 = 1947, P1", "const P0 = 1980, P1")
sub("[1947, 1970, 1990, 2010].map", "[1980, 1990, 2000, 2010, 2020].map")
sub("T('全部政党', 'All parties')", "T('全部派系', 'All camps')")
sub("""  $('vptable').tBodies[0].innerHTML = VPS.map(v => `<tr><td>${v[0]}</td><td class="name"><button type="button" data-wl="${LANG === 'en' ? 'en' : 'zh'}" data-wt="${esc(LANG === 'en' ? v[2] : v[1])}">${NB(v[1], v[2])}</button></td><td>${fdate(v[3])} — ${v[4] ? fdate(v[4]) : T('今', 'present')}</td></tr>`).join('');""",
"""  $('vptable').tBodies[0].innerHTML = VPS.map(v => `<tr><td class="name"><button type="button" data-wl="${LANG === 'en' ? 'en' : 'zh'}" data-wt="${esc(LANG === 'en' ? v[1] : v[0].replace(/（.*?）/, ''))}">${NB(v[0], v[1])}</button></td><td>${v[2] === v[3] ? v[2] : v[2] + '—' + v[3]}</td></tr>`).join('');""")
sub("T(`共 ${list.length} 位（含代理）`", "T(`共 ${list.length} 位（含代理）`")
sub("Indira", "Indira", app.count("Indira"))
# stories and videos
sub("IN_CLAUDE ? `<div class=\"note\">", "IN_CLAUDE ? `<div class=\"note\">", app.count("IN_CLAUDE ? `<div class=\"note\">"))
sub("在本页的 GitHub 网页版可以直接播放。", "本页发布成独立网页后可以直接播放。")
sub("or use the GitHub version of this page.')}</div>` : '') +", "or open this page as a standalone website.')}</div>` : '') +")
# charts
sub("const OFF = ['company', 'raj', 'europe'];", "const OFF = [];")
sub("RL.filter(r => (r.p === 'mughal1' || r.p === 'mughal2') &&", "RL.filter(r => r.p === 'sas' &&")
# graphs link supreme leaders too
sub("const nodeAttr = n => { const r = byEn.get(n.en);", "const nodeAttr = n => { const s = prEn.get(n.en); if (s) return `data-n=\"${s.i}\"`; const r = byEn.get(n.en);")
sub("const lk = byEn.get(n.en) || pmEn.get(n.en) || ppEn.get(n.en);", "const lk = prEn.get(n.en) || byEn.get(n.en) || pmEn.get(n.en) || ppEn.get(n.en);")
sub("锡克师尊", "锡克师尊", app.count("锡克师尊"))
# world tab
sub("$('wg').value || 'mug'", "$('wg').value || 'saf'")
sub("`印度大事 ${", "`伊朗大事 ${"); sub("Indian events, ${", "Iranian events, ${")
sub("${T('印度', 'India')}</span>", "${T('伊朗', 'Iran')}</span>")
# map
cut("const MODERN = [", "const LAND =", """const MODERN = [['德黑兰', 'Tehran', 51.39, 35.69], ['伊斯法罕', 'Isfahan', 51.67, 32.65], ['设拉子', 'Shiraz', 52.54, 29.61], ['大不里士', 'Tabriz', 46.29, 38.07], ['马什哈德', 'Mashhad', 59.61, 36.3], ['巴格达', 'Baghdad', 44.37, 33.31], ['安卡拉', 'Ankara', 32.86, 39.93], ['喀布尔', 'Kabul', 69.21, 34.56], ['巴库', 'Baku', 49.87, 40.41], ['利雅得', 'Riyadh', 46.72, 24.71], ['迪拜', 'Dubai', 55.3, 25.27], ['开罗', 'Cairo', 31.24, 30.04], ['塔什干', 'Tashkent', 69.24, 41.3]];
""")
sub("k === 'India' ? ' in' : ''", "k === 'Iran' ? ' in' : ''")
# pop-ups
sub("d.s >= 1947 ? pmAt(d.s, e) : [], prs = d.s >= 1947 ? prAt(d.s, e) : []", "d.s >= 1979 ? pmAt(d.s, e) : [], prs = d.s >= 1979 ? prAt(d.s, e) : []")
sub("sec('君主与总督', 'Rulers', rs, rChip)}${sec('总理', 'Prime ministers', pms, pChip)}${sec('总统', 'Presidents', prs, nChip)}", "sec('君主', 'Rulers', rs, rChip)}${sec('最高领袖', 'Supreme leaders', prs, nChip)}${sec('总统', 'Presidents', pms, pChip)}")
sub("EV.filter(e => e.s >= 1947 && inT(e.s)), ls = LW.filter(l => l.y >= 1947 && inT(l.y))", "EV.filter(e => e.s >= 1979 && inT(e.s)), ls = LW.filter(l => l.y >= 1979 && inT(l.y))")
sub("T(`第${p.no}位总理`, `${ord(p.no)} prime minister`) : T('代理总理', 'Acting prime minister')", "T(`第${p.no}任总统`, `${ord(p.no)} president`) : T('代理总统', 'Acting president')")
sub("sec('任内总统', 'Presidents at the time', prs, nChip)", "sec('任内最高领袖', 'Supreme leaders at the time', prs, nChip)")
sub(""", `<a class="alt" href="https://www.pmindia.gov.in/en/" target="_blank" rel="noopener">${T('印度总理办公室', 'PM’s Office')} ↗</a>`""", "")
sub("T(`第${p.no}任总统`, `${ord(p.no)} president`) : T('代理总统', 'Acting president')}</div>\n<div class=\"facts\"><div class=\"w\"><span>${T('任期', 'Term')}", "T(`第${p.no}任最高领袖`, `${ord(p.no)} Supreme Leader`) : ''}</div>\n<div class=\"facts\"><div class=\"w\"><span>${T('任期', 'Term')}")
sub("sec('任内总理', 'Prime ministers at the time',", "sec('任内总统', 'Presidents at the time',")
sub("EV.filter(e => e.s >= 1947 && e.s >= p.s && e.s <= p.e)", "EV.filter(e => e.s >= 1979 && e.s >= p.s && e.s <= p.e)")
sub(""", `<a class="alt" href="https://presidentofindia.gov.in/" target="_blank" rel="noopener">${T('印度总统府', 'President of India')} ↗</a>`""", "")
sub("const who = e.s < 1947 ? rulersAt(e.s, ye, e.p).slice(0, 8) : [];", "const who = e.s < 1979 ? rulersAt(e.s, ye, e.p).slice(0, 8) : [];")
sub("const pms = e.s >= 1947 ? pmAt(e.s, ye) : [];", "const pms = e.s >= 1979 ? pmAt(e.s, ye) : [];")
sub("sec('当时的总理', 'Prime ministers at the time', pms, pChip)", "sec('当时的总统', 'Presidents at the time', pms, pChip)", 2)
sub("const who = l.y < 1947 ? rulersAt(l.y, l.y, l.p).slice(0, 8) : [], pms = l.y >= 1947 ? pmAt(l.y, l.y) : [];", "const who = l.y < 1979 ? rulersAt(l.y, l.y, l.p).slice(0, 8) : [], pms = l.y >= 1979 ? pmAt(l.y, l.y) : [];")
sub(""", l.y >= 1836 ? `<a class="alt" href="https://www.indiacode.nic.in/" target="_blank" rel="noopener">India Code ↗</a>` : ''""", "")
sub("a < 1947 ? sec('生前在位的统治者'", "a < 1979 ? sec('生前在位的统治者'")
sub("sec('生前的总理', 'Prime ministers in their lifetime'", "sec('生前的总统', 'Presidents in their lifetime'")
sub("sec('君主与总督', 'Rulers', rs, rChip)", "sec('君主与总督', 'Rulers', rs, rChip)", 0)
# static title
sub("document.title = T('印度历代全史', 'A Complete History of India');", "document.title = T('波斯历代全史', 'A Complete History of Persia');")
# sources
cut("const SRC = [", "// ===== 弹窗 =====", r"""const SRC = [
  ['伊朗百科全书', 'Encyclopaedia Iranica', 'https://www.iranicaonline.org/'],
  ['英文维基百科：伊朗历史', 'Wikipedia: History of Iran', 'https://en.wikipedia.org/wiki/History_of_Iran'],
  ['中文维基百科：伊朗历史', 'Chinese Wikipedia: History of Iran', wikiUrl('zh', '伊朗历史')],
  ['大英百科全书：伊朗', 'Britannica: Iran', 'https://www.britannica.com/search?query=history+of+Iran'],
  ['维基百科：2026年的伊朗', 'Wikipedia: 2026 in Iran', 'https://en.wikipedia.org/wiki/2026_in_Iran'],
  ['《伊朗政策观察》2026年12月', 'Iran Policy Watch, December 2026 (Ali Vaez)', 'https://vaezali.substack.com/p/iran-policy-watch-december-2026'],
  ['英国政府：2025—2026年伊朗抗议简报', 'UK government bulletin: Iran protests 2025–26', 'https://www.gov.uk/government/publications/iran-country-policy-and-information-notes/country-bulletin-iran-protests-of-december-2025-to-january-2026-accessible'],
  ['联合国教科文组织：伊朗世界遗产', 'UNESCO World Heritage: Iran', 'https://whc.unesco.org/en/statesparties/ir'],
  ['Natural Earth（地图底图，公共领域）', 'Natural Earth (base map, public domain)', 'https://www.naturalearthdata.com/']
];
const drawSources = () => {
  const rows = [['时期与王朝', 'Periods & dynasties', PER.length, '从扎格罗斯早期村落到2026年', 'Early Zagros villages to 2026'],
    ['君主', 'Rulers', RL.length, '阿契美尼德、萨珊、伊儿汗、萨法维、卡扎尔、巴列维力求收全；其他王朝收主要人物', 'Near complete for the Achaemenids, Sasanians, Ilkhans, Safavids, Qajars and Pahlavis; main figures elsewhere'],
    ['最高领袖 / 总统 / 首相', 'Leaders / presidents / PMs', PR.length + ' / ' + PMS.length + ' / ' + VPS.length, '1979年以来全部最高领袖与总统（含一位代理）；首相只收主要人物', 'All leaders and presidents since 1979 (one acting); main prime ministers only'],
    ['大事 / 故事 / 关系图', 'Events / stories / charts', `${EV.length} / ${ST.length} / ${GR.length}`, '传说故事已标明', 'Legends are marked'],
    ['法律 / 名人 / 同期世界', 'Laws / people / world', `${LW.length} / ${PP.length} / ${WD.length}`, '名人不含君主与总统', 'People exclude rulers and presidents'],
    ['古今地名 / 时代地图', 'Place names / maps', `${PL.length} / ${MAPS.length}`, '地图范围为手绘示意', 'Map extents are approximate'],
    ['视频', 'Videos', MD.length, '链接与标题取自网页搜索，没有播放试看', 'Links and titles from web search; not watched']];
  const table = `<div class="scroll"><table><thead><tr><th>${T('内容', 'Content')}</th><th>${T('数量', 'Count')}</th><th>${T('说明', 'Notes')}</th></tr></thead><tbody>${rows.map(r => `<tr><td>${esc(T(r[0], r[1]))}</td><td>${r[2]}</td><td>${esc(T(r[3], r[4]))}</td></tr>`).join('')}</tbody></table></div>`;
  const zh = `<div class="note"><b>核对情况与较薄弱的部分：</b><br>
· 2025—2026年的时事对照了维基百科“2026年的伊朗”、《伊朗政策观察》和英国政府的抗议简报（2026年12月26日查阅）。<br>
· 更早的年代、君主生卒、人物、大事、故事和法律条目依据通行历史知识整理，没有逐条与资料核对。<br>
· 埃兰、米底、安息的许多年代是约数或有争议。<br>
· 抗议死亡人数、战争经过与当代政治各方说法不同，本页只陈述事实与分歧。<br>
· 页内维基阅读、维基图片和视频播放需要联网，在 Claude 预览里会被拦截。</div>`;
  const en = `<div class="note"><b>How it was checked:</b> 2025–26 events were compared with Wikipedia’s “2026 in Iran”, Iran Policy Watch and a UK government bulletin (read 26 December 2026). Earlier dates, biographies, events, stories and laws follow standard accounts and were not checked one by one. Many Elamite, Median and Parthian dates are approximate. Accounts of protest deaths, the war and current politics differ. The in-page Wikipedia reader, pictures and videos are blocked inside the Claude preview.</div>`;
  $('srcBody').innerHTML = `<h3>${T('本页收录范围', 'What this page covers')}</h3>${table}${LANG === 'en' ? en : zh}<h3>${T('资料链接', 'Sources')}</h3><ul class="srcs">${SRC.map(([z, e, u]) => `<li><a href="${u}" target="_blank" rel="noopener">${esc(T(z, e))}</a></li>`).join('')}</ul>`;
};

""")
w('app.js', app)
left = [l.strip()[:120] for l in app.split('\n') if re.search('印度|India(?!n\\b)|莫卧儿|总督|1947', l)]
print('check these leftovers:', len(left)); [print('  ', x) for x in left]

html = open(IN + 'index.html', encoding='utf-8').read()
style = html[html.index('<style>'):html.index('</style>')+8]
style = style.replace('#8a3b12', '#0e5a6b').replace('#138808', '#c9972b').replace('#f0a878', '#6fd0dc')
tail = html[html.index('<div id="modal"'):]
head = '''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>波斯历代全史</title>
<meta name="claude:search" content="一个中英文切换的波斯（伊朗）通史网页，从埃兰、阿契美尼德帝国到2026年，分时期、君主、最高领袖与总统、大事、故事、人物关系图、古今地图、法律、名人和同期中国与世界等标签页。点开任何条目都有弹窗详情。明亮的青蓝色调，适合手机阅读。">
<meta name="description" content="波斯历代全史：从埃兰到今日伊朗的时期、王朝、领袖、大事、故事、关系图、古今地图，中英文对照。A bilingual history of Persia and Iran.">
<meta name="theme-color" content="#0e5a6b">
<link rel="manifest" href="manifest.webmanifest">
<link rel="icon" href="icon-192.png">
<link rel="apple-touch-icon" href="apple-touch-icon.png">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="波斯史">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Noto+Serif+SC:wght@600;900&family=Noto+Sans+SC:wght@400;500;700&display=swap">
'''
page = head + style + '\n</head>\n<body>\n' + open(SRC + '/body.html', encoding='utf-8').read() + tail
w('index.html', page)

files = ['./','index.html','manifest.webmanifest','icon-192.png','icon-512.png','app.js','lib/geo.js'] + sorted(f for f in os.listdir(OUT) if re.match(r'(data|en)-.*\.js$', f))
sw = open(IN + 'sw.js', encoding='utf-8').read().replace('india-history-v1', 'persia-history-v1')
sw = re.sub(r'const CORE = \[.*?\];', 'const CORE = ' + J(files) + ';', sw)
w('sw.js', sw)
man = json.load(open(IN + 'manifest.webmanifest', encoding='utf-8'))
man.update(name='波斯历代全史', short_name='波斯史', theme_color='#0e5a6b')
w('manifest.webmanifest', json.dumps(man, ensure_ascii=False, indent=2))

from PIL import Image, ImageDraw
import math
def icon(size, scale, path):
    S = 1024; im = Image.new('RGB', (S, S), '#0e5a6b'); d = ImageDraw.Draw(im); c = S/2
    def star(r, color):
        for off in (0, 45):
            d.polygon([(c + r*math.cos(math.radians(a+off)), c + r*math.sin(math.radians(a+off))) for a in range(45, 360, 90)], fill=color)
    R = S*.42*scale
    star(R, '#e3b341'); star(R*.72, '#0e5a6b'); star(R*.52, '#38b2b8'); star(R*.30, '#fdf6e3')
    d.ellipse([c-R*.11, c-R*.11, c+R*.11, c+R*.11], fill='#e3b341')
    im.resize((size, size), Image.LANCZOS).save(os.path.join(OUT, path))
icon(192, 1, 'icon-192.png'); icon(512, 1, 'icon-512.png'); icon(512, .82, 'icon-mask-512.png'); icon(180, 1, 'apple-touch-icon.png')
