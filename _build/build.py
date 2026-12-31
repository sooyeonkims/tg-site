# -*- coding: utf-8 -*-
# 교통사고합의금.kr 정적 사이트 생성기. python3 _build/build.py 로 실행하면 루트에 페이지를 만든다.
import json, os, html, datetime
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HOST = 'xn--299a8h5so01dbuhz8px8f.kr'
BASE = 'https://' + HOST
NAME = '교통사고합의금'
GA = os.environ.get('GA_ID', 'G-4P7QL0FDZ0')
GO = 'http://hello-dm.kr/marketing/go.php?aid=a250120bH00512204Y'
TODAY = datetime.date(2026, 12, 30).isoformat()
VERIFY = []  # (name, content) 메타 인증 태그

import sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from content import PAGES, MAIN, ABOUT, VERIFY_META
VERIFY = VERIFY_META

FAV = "data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' rx='7' fill='%232c2e31'/%3E%3Cpath d='M16 6 L27 25 L5 25 Z' fill='none' stroke='%23ffc61a' stroke-width='3' stroke-linejoin='round'/%3E%3C/svg%3E"
TRI = '<svg width="28" height="25" viewBox="0 0 30 27" aria-hidden="true"><path d="M15 2 L28 25 L2 25 Z" fill="none" stroke="#e8402c" stroke-width="3.5" stroke-linejoin="round"/></svg>'
E = html.escape

def head(title, desc, path, ld, ogtype='article', noindex=False):
    url = BASE + path
    v = ''.join(f'<meta name="{n}" content="{c}">\n' for n, c in VERIFY)
    return f'''<!doctype html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(title)}</title>
<meta name="description" content="{E(desc)}">
<meta name="robots" content="{'noindex' if noindex else 'index, follow, max-image-preview:large, max-snippet:-1, max-video-preview:-1'}">
<link rel="canonical" href="{url}">
<meta property="og:type" content="{ogtype}">
<meta property="og:locale" content="ko_KR">
<meta property="og:site_name" content="{NAME}">
<meta property="og:title" content="{E(title)}">
<meta property="og:description" content="{E(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{BASE}/images/og.png">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:alt" content="교통사고 합의금, 서명하기 전에 30초만 확인하세요">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:image" content="{BASE}/images/og.png">
{v}<meta name="theme-color" content="#2c2e31">
<link rel="icon" href="{FAV}">
<link rel="apple-touch-icon" href="/apple-touch-icon.png">
<link rel="alternate" type="application/rss+xml" title="{NAME}" href="{BASE}/rss.xml">
<link rel="stylesheet" href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard@v1.3.9/dist/web/variable/pretendardvariable-dynamic-subset.min.css">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link rel="stylesheet" href="https://fonts.googleapis.com/css2?family=Share+Tech+Mono&display=swap">
<link rel="stylesheet" href="/assets/site.css?v=5">
{''.join('<script type="application/ld+json">' + json.dumps(x, ensure_ascii=False) + '</script>' for x in ld)}
<script async src="https://www.googletagmanager.com/gtag/js?id={GA}"></script><script>try{{if(/[?&]me=1/.test(location.search))localStorage.setItem("tg_me","1");if(localStorage.getItem("tg_me")==="1")window["ga-disable-{GA}"]=true}}catch(e){{}}window.dataLayer=window.dataLayer||[];function gtag(){{dataLayer.push(arguments)}}gtag("js",new Date());gtag("config","{GA}");document.addEventListener("click",function(e){{var a=e.target.closest&&e.target.closest("a[data-cta],a[href*='hello-dm.kr']");if(!a)return;gtag("event",a.href.indexOf("hello-dm.kr")>-1?"affiliate_click":"cta_click",{{cta:a.getAttribute("data-cta")||"link",page:location.pathname}})}});</script>
</head>
'''

def topbar():
    return f'''<div class="disc">이 페이지는 법무법인 윤중 상담 신청 링크가 들어간 <b>유료광고</b>를 포함하고 있습니다.</div>
'''

def header(nav=True):
    n = '<nav class="nav" aria-label="바로가기"><a href="/#items">합의금 항목</a><a href="/#chk">30초 체크</a><a href="/#signs">상황별로 보기</a></nav>' if nav else ''
    return f'''<header class="wrap hdr"><a class="logo" href="/">{TRI}{NAME}</a>{n}<a class="hchk" href="#chk" data-cta="hdr-chk">30초 체크</a></header>'''

CAM = '''<div class="cam"><div class="cam-f"><div class="cam-s">
<svg viewBox="0 0 520 320" role="img" aria-label="블랙박스 화면 속 앞차가 브레이크등을 켠 도로">
<rect width="520" height="320" fill="#1b1e22"/><rect width="520" height="150" fill="#2a3038"/>
<path d="M0 150 L520 150 L520 132 L430 120 L360 136 L300 112 L240 130 L170 108 L90 126 L0 116 Z" fill="#20252b"/>
<path d="M215 150 L305 150 L620 320 L-100 320 Z" fill="#3a3d41"/>
<path d="M258 150 L246 320" stroke="#f2b705" stroke-width="4"/><path d="M263 150 L262 320" stroke="#f2b705" stroke-width="4"/>
<path d="M282 150 L420 320" stroke="#eeeeea" stroke-width="4" stroke-dasharray="22 20"/>
<path d="M232 150 L90 320" stroke="#eeeeea" stroke-width="3" stroke-dasharray="22 20" opacity=".7"/>
<path d="M305 150 L620 320" stroke="#eeeeea" stroke-width="4"/>
<rect x="290" y="168" width="70" height="44" rx="6" fill="#4a4f56"/><rect x="296" y="160" width="58" height="16" rx="5" fill="#3b4046"/>
<rect x="294" y="186" width="14" height="8" rx="2" fill="#ff3b2f"/><rect x="342" y="186" width="14" height="8" rx="2" fill="#ff3b2f"/>
<rect x="310" y="196" width="30" height="9" rx="1" fill="#e8e6df"/>
<ellipse cx="300" cy="190" rx="22" ry="10" fill="#ff3b2f" opacity=".18"/><ellipse cx="350" cy="190" rx="22" ry="10" fill="#ff3b2f" opacity=".18"/>
</svg>
<div class="cam-l" style="left:12px;top:10px"><span class="dot"></span>REC  18:42:07</div>
<div class="cam-l fr" style="right:12px;top:10px">FRONT · 38 km/h</div>
<div class="cam-l y" style="left:12px;bottom:10px">충격 감지</div>
</div></div>
<div class="sms"><p class="f">문자 · ○○손해보험 대인담당 · 지금</p><p>치료 경과 확인 후 합의금 <b>○○○만 원</b>으로 종결을 제안드립니다. 이번 주 안에 회신 부탁드립니다.</p></div>
<p class="cap">※ 이해를 돕기 위한 예시 화면입니다</p></div>'''

ITEMS = [('치료비','지금까지 낸 치료비와, 앞으로 더 받아야 할 치료비','향후 치료 포함'),('휴업손해','다쳐서 일을 못 한 기간에 못 번 소득','일 못 한 기간 소득'),('위자료','다쳐서 겪은 정신적 고통에 대한 배상','정신적 고통 배상'),('후유장해 손해','장해가 남았다면 앞으로 줄어드는 일할 능력','장해가 남았다면'),('간병비','입원 중 누군가 곁에서 돌봐야 했다면','입원 중 돌봄'),('교통비 등','병원을 오가며 든 비용','병원 오간 비용')]

def items_box():
    lis = ''.join(f'<li><button type="button" class="it" data-i="{i}" aria-pressed="false"><span class="bx" aria-hidden="true"></span><span><b>{a}</b><span class="d">{b}</span><span class="s">{c}</span></span></button></li>' for i,(a,b,c) in enumerate(ITEMS))
    return f'''<section id="items" class="wrap m12 sec"><div class="box items">
<div class="items-t"><p class="kick">합의금은 이렇게 정해져요</p><h2>금액보다 먼저,<br>이 항목이 다 들어갔는지 보세요</h2>
<p>금액은 다친 정도, 소득, 과실비율에 따라 사람마다 달라서 표로 정해 말하면 오히려 틀려요. 대신 <b>빠진 항목이 있는지</b>는 제안서만 봐도 확인할 수 있어요. <b>제안서에 있는 항목을 눌러 보세요.</b></p>
<p class="sm">항목이 안 적혀 있으면 보험사에 "어떤 항목으로 계산했는지 알려 달라"고 요청해 보세요. 내 과실비율이 있으면 금액이 그만큼 줄어들 수 있어요.</p>
<p class="xs">참고: 자동차보험 표준약관 대인배상 보험금 지급기준</p></div>
<div class="items-l"><ul>{lis}</ul><div class="tally" id="tally" data-dir="↓"></div></div>
</div></section>'''

def check_box(title='서명 전 30초 체크'):
    def q(n, label, key, opts, g2=False):
        b = ''.join(f'<button type="button" class="chip" data-q="{key}" data-v="{v}" aria-pressed="false">{t}</button>' for v, t in opts)
        return f'<div class="q"><p><span>{n}/4</span>{label}</p><div class="opts{" g2" if g2 else ""}">{b}</div></div>'
    return f'''<section id="chk" class="wrap m12 sec"><div class="box"><div class="tape" aria-hidden="true"></div><div class="chk">
<div class="chk-q"><h2>{title}</h2>
{q(1,'보험사 합의 제안을 받았나요?','q1',[('a','받았어요'),('b','아직 안 받았어요'),('c','이미 서명했어요')])}
{q(2,'치료는 어떤가요?','q2',[('a','치료 중이에요'),('b','치료가 끝났어요')])}
{q(3,'어떤 상황인가요?','q3',[('a','입원·수술했어요'),('b','통원 치료만 했어요'),('c','차만 부서졌어요'),('d','제가 가해자예요')],True)}
{q(4,'다른 로펌이나 변호사에게 맡겼나요?','q4',[('a','맡긴 곳 없어요'),('b','이미 맡겼어요')])}
</div><div class="res" id="res" aria-live="polite"></div>
</div></div></section>'''

FAQ_MAIN = [
 ('보험사가 "이번 주 안에 회신"하래요. 꼭 지켜야 하나요?', '보험사가 정한 회신 기한은 법으로 정해진 기한이 아니에요. 교통사고 손해배상 청구는 보통 손해와 가해자를 안 날부터 3년 안에 하면 됩니다. 기한에 쫓겨 서명할 필요는 없어요. (근거: 민법 제766조 제1항, 사고마다 예외가 있을 수 있어요)'),
 ('합의 안 하면 치료비가 끊기나요?', '보통 치료 중인 병원비는 합의와 따로, 보험사가 병원에 직접 냅니다. 합의를 서두르지 않는다고 치료비가 바로 끊기는 건 아니에요. 다만 보험사가 치료가 더 필요한지를 따지는 경우는 있어서, 그럴 때는 상담에서 확인하는 게 좋아요.'),
]

def faq_box(faqs, keep_flow=False):
    d = ''.join(f'<details><summary>{E(q)}</summary><p>{E(a)}</p></details>' for q, a in faqs)
    return f'''<section class="wrap m12 sec"><div class="two">
<div class="box faq"><p class="kick">자주 묻는 것</p>{d}<a href="#chk" style="align-self:flex-start;font-size:15px;font-weight:800">내 상황 30초 체크 ↑</a></div>
<div class="flow{' keep' if keep_flow else ''}"><p class="kick">상담 신청하면 이렇게 진행돼요</p>
<div class="st"><b>1</b><p>버튼을 누르면 윤중 신청 페이지가 열려요. 조금 내리면 나오는 칸에 이름 · 연락처 · 상담내용 한 줄을 적어요</p></div>
<div class="st"><b>2</b><p>법무법인 윤중에서 전화가 와요. <em>모르는 번호여도 꼭 받아 주세요</em></p></div>
<div class="st"><b>3</b><p>내 상황을 듣고 설명을 받은 뒤, 맡길지는 직접 정하면 돼요</p></div>
<p class="sm" style="color:#c9c7c1;margin:0">병원에 있어도 전화로 상담할 수 있어요. 가족이 대신 신청해도 되지만, 전화는 신청한 분이 직접 받아야 해요.</p>
<a class="btn-y" href="#chk" data-cta="flow-chk">30초 체크하고 신청하기 ↑</a></div>
</div></section>'''

def signs_box(current=None, title='지금 어느 길목에 있나요'):
    a = ''
    for p in PAGES:
        on = ' on' if p['slug'] == current else ''
        a += f'<a class="sign{on}" href="/{p["slug"]}/" data-cta="sign-{p["slug"]}"><span><span><b>{p["sign"][0]}</b><small>{p["sign"][1]}</small></span><i aria-hidden="true">→</i></span></a>'
    return f'''<section id="signs" class="wrap m12 sec" style="padding-bottom:56px"><h2>{title}</h2>
<p class="sm" style="margin:6px 0 18px">내 상황과 가까운 길을 고르면, 그 상황에서 서명 전에 볼 것만 모아 놨어요.</p>
<div class="signs">{a}</div></section>'''

def footer():
    links = ''.join(f'<a href="/{p["slug"]}/">{p["sign"][0]}</a>' for p in PAGES)
    return f'''<div class="cline2" aria-hidden="true"><i></i><i></i></div>
<footer class="ftr"><div class="wrap"><nav aria-label="사이트 안내"><a href="/">홈</a><a href="/about/">사이트 소개</a>{links}</nav>
<p style="margin:0">이 사이트는 법무법인이 아닌 개인이 운영하는 정보 사이트이며, 이 페이지의 내용은 법률 자문이 아닌 일반 정보입니다. 상담은 링크로 연결되는 법무법인 윤중에서 진행합니다. 상담 신청 링크는 헬로우드림 제휴(유료광고) 링크입니다.</p></div></footer>
<div class="sticky"><p>서명 전, 내 상황이 상담 대상인지 30초면 알 수 있어요</p><a href="#chk" data-cta="sticky">30초 체크</a></div>
<script src="/assets/check.js?v=5" defer></script>
</body></html>
'''

def faq_ld(faqs):
    return {"@context":"https://schema.org","@type":"FAQPage","mainEntity":[{"@type":"Question","name":q,"acceptedAnswer":{"@type":"Answer","text":a}} for q,a in faqs]}

def site_ld():
    return {"@context":"https://schema.org","@type":"WebSite","@id":BASE+"/#website","url":BASE+"/","name":NAME,"inLanguage":"ko-KR"}

def build_main():
    m = MAIN
    ld = [site_ld(), {"@context":"https://schema.org","@type":"WebPage","@id":BASE+"/","url":BASE+"/","name":m['title'],"description":m['desc'],"isPartOf":{"@id":BASE+"/#website"},"datePublished":TODAY,"dateModified":TODAY,"inLanguage":"ko-KR"}, faq_ld(FAQ_MAIN)]
    h = head(m['title'], m['desc'], '/', ld, 'website')
    h += '<body data-p="main">\n' + topbar()
    h += f'''<div class="road">{header()}
<section class="wrap hero"><div class="hero-t">
<p class="eyebrow">교통사고로 다친 분께</p>
<h1>교통사고 합의금,<br>서명하기 전에<br><em>30초</em>만 확인하세요</h1>
<p class="lead">보험사가 제시한 금액이 맞는지 혼자 판단하기 어렵다면, 아래 순서대로 하나씩 확인해 보세요. 서명하기 전이라면 아직 늦지 않았어요.</p>
<div class="ans"><p class="k">한 줄 답</p><p>교통사고 합의금은 정해진 표가 있는 게 아니라 치료비, 일 못 한 손해(휴업손해), 위자료, 장해가 남은 손해(후유장해) 같은 항목을 더해서 정해져요. 보험사 제안에 빠진 항목은 없는지, 치료가 끝났는지 먼저 확인하는 게 순서예요.</p></div>
<a class="btn-y" href="#chk" data-cta="hero-chk">서명 전 30초 체크 ↓</a>
</div>{CAM}</section>
<div class="lane" aria-hidden="true"></div><div class="cline" aria-hidden="true"><i></i><i></i></div></div>
'''
    h += '<main>' + items_box() + check_box() + faq_box(FAQ_MAIN) + signs_box() + '</main>' + footer()
    w('index.html', h)

import re as _re
def label_tables(body):
    def fix(m):
        t=m.group(0); ths=_re.findall(r'<th>(.*?)</th>',t)
        def row(r):
            i=[0]
            def td(x):
                k=i[0]; i[0]+=1
                return '<td data-label="'+_re.sub(r'<[^>]+>','',ths[k] if k<len(ths) else '')+'">'
            return _re.sub(r'<td>',td,r.group(0))
        return _re.sub(r'<tr>.*?</tr>',row,t,flags=_re.S)
    return _re.sub(r'<table>.*?</table>',fix,body,flags=_re.S)

def build_page(p):
    path = '/' + p['slug'] + '/'
    ld = [site_ld(),
          {"@context":"https://schema.org","@type":"Article","headline":p['h1'],"description":p['desc'],"mainEntityOfPage":BASE+path,"datePublished":p.get('pub',TODAY),"dateModified":p.get('mod',TODAY),"inLanguage":"ko-KR","image":BASE+"/images/og.png","author":{"@type":"Organization","name":NAME,"url":BASE+"/about/"},"publisher":{"@type":"Organization","name":NAME}},
          {"@context":"https://schema.org","@type":"BreadcrumbList","itemListElement":[{"@type":"ListItem","position":1,"name":NAME,"item":BASE+"/"},{"@type":"ListItem","position":2,"name":p['sign'][0],"item":BASE+path}]},
          faq_ld(p['faq'])]
    h = head(p['title'], p['desc'], path, ld)
    h += f'<body data-p="{p["slug"]}">\n' + topbar()
    h += f'''<div class="road">{header()}
<section class="wrap ahero"><p class="crumb"><a href="/">{NAME}</a> › {E(p['sign'][0])}</p>
<h1>{E(p['h1'])}</h1>
<div class="ans"><p class="k">한 줄 답</p><p>{p['answer']}</p></div>
<a class="btn-y" href="#chk" data-cta="hero-chk">내 상황 30초 체크 ↓</a>
</section><div class="lane" aria-hidden="true"></div><div class="cline" aria-hidden="true"><i></i><i></i></div></div>
<main><article class="wrap m12 sec art"><div class="box prose">
{label_tables(p['body'])}
<p class="upd">마지막 확인: {p.get('mod',TODAY)} · 이 글은 일반 정보이며 사고마다 달라질 수 있어요.</p>
</div></article>
'''
    h += check_box() + faq_box(p['faq'], keep_flow=False) + signs_box(p['slug'], '다른 길목도 보기') + '</main>' + footer()
    w(p['slug'] + '/index.html', h)

def build_about():
    a = ABOUT
    ld = [site_ld(), {"@context":"https://schema.org","@type":"AboutPage","url":BASE+"/about/","name":a['title'],"description":a['desc'],"inLanguage":"ko-KR"}]
    h = head(a['title'], a['desc'], '/about/', ld, 'website')
    h += '<body data-p="about">\n' + topbar()
    h += f'''<div class="road">{header()}<section class="wrap ahero"><p class="crumb"><a href="/">{NAME}</a> › 사이트 소개</p><h1>{E(a['h1'])}</h1></section>
<div class="lane" aria-hidden="true"></div><div class="cline" aria-hidden="true"><i></i><i></i></div></div>
<main><article class="wrap m12 sec art"><div class="box prose">{a['body']}</div></article>''' + signs_box(None, '상황별로 보기') + '</main>' + footer()
    w('about/index.html', h)

def build_404():
    h = head('페이지를 찾을 수 없어요', '요청한 페이지가 없어요. 교통사고 합의금 메인에서 다시 찾아보세요.', '/404.html', [], 'website', noindex=True)
    h += '<body data-p="404">\n' + topbar() + f'''<div class="road">{header()}<section class="wrap ahero"><h1>찾는 페이지가 없어요</h1><a class="btn-y" href="/">교통사고 합의금 메인으로 →</a></section><div class="lane"></div><div class="cline"><i></i><i></i></div></div><main>''' + signs_box(None, '상황별로 보기') + '</main>' + footer()
    w('404.html', h)

def w(rel, s):
    fp = os.path.join(ROOT, rel)
    os.makedirs(os.path.dirname(fp), exist_ok=True)
    open(fp, 'w', encoding='utf-8').write(s)

def build_meta():
    urls = [('/', TODAY), ('/about/', TODAY)] + [('/' + p['slug'] + '/', p.get('mod', TODAY)) for p in PAGES]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' + ''.join(f'  <url><loc>{BASE}{u}</loc><lastmod>{d}</lastmod></url>\n' for u, d in urls) + '</urlset>\n'
    w('sitemap.xml', sm)
    items = ''.join(f'<item><title>{E(p["title"])}</title><link>{BASE}/{p["slug"]}/</link><guid>{BASE}/{p["slug"]}/</guid><description>{E(p["desc"])}</description><pubDate>{datetime.datetime.strptime(p.get("pub",TODAY),"%Y-%m-%d").strftime("%a, %d %b %Y 09:00:00 +0900")}</pubDate></item>\n' for p in PAGES)
    rss = f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>{NAME}</title><link>{BASE}/</link><description>{E(MAIN["desc"])}</description><language>ko</language>\n{items}</channel></rss>\n'
    w('rss.xml', rss)
    robots = f'User-agent: *\nAllow: /\n\nSitemap: {BASE}/sitemap.xml\n'
    extra = os.path.join(ROOT, '_build', 'robots_extra.txt')
    if os.path.exists(extra): robots += '\n' + open(extra, encoding='utf-8').read()
    w('robots.txt', robots)
    llms = f'# {NAME}\n\n> 교통사고로 다친 사람이 보험사 합의 제안에 서명하기 전에 확인할 것(합의금 항목, 치료 종결, 후유장해, 과실비율, 합의서)을 자동차보험 표준약관·민법 기준으로 정리한 개인 운영 정보 사이트. 법무법인이 아니며 합의금 금액은 다루지 않는다. 상담은 헬로우드림 제휴(유료광고) 링크로 연결되는 법무법인 윤중에서 진행한다.\n\n- [{MAIN["title"]}]({BASE}/): {MAIN["desc"]}\n- [{ABOUT["title"]}]({BASE}/about/): {ABOUT["desc"]}\n\n## 상황별 글\n' + ''.join(f'- [{p["title"]}]({BASE}/{p["slug"]}/): {p["desc"]}\n' for p in PAGES)
    w('llms.txt', llms)

if __name__ == '__main__':
    build_main()
    for p in PAGES: build_page(p)
    build_about(); build_404(); build_meta()
    print('built', 3 + len(PAGES), 'pages')
