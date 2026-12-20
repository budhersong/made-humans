# index.html 생성 스크립트 (내용은 사용자가 수정한 A4 팜플렛 기준)
import html
E = html.escape
X = 'img/x/'

SECTIONS = [
 dict(id='origin', k='O', badge='源', no='원류', title='원류', en='Origins', tag='만들어진 존재의 다섯 가지 원형', deco='statue.jpg',
  intro='로봇이라는 말이 생기기 훨씬 전부터 사람들은 ‘사람이 만든 몸’을 상상했습니다. 신이 빚은 청동 거인, 주문으로 깨어나는 흙 인형, 플라스크 속 작은 인간, 태엽으로 움직이던 인형들. 계통도의 네 줄기는 모두 이 다섯 원형에서 뻗어 나옵니다.',
  steps=[('기원전 3세기','탈로스','청동 거인'),('3–6세기','골렘','명령으로 움직이는 몸'),('16세기','호문쿨루스','플라스크 속 인간'),('17–19세기','오토마톤','유럽의 자동인형'),('18세기~','카라쿠리','일본의 자동인형')],
  items=[('talos','탈로스 관련 도서','헤파이스토스가 청동으로 만든 크레타 섬의 수호 거인'),('golem','골렘 관련 도서','이마의 글자로 깨어나는 흙 인형, ‘피지컬 AI’의 원형'),('homunculus','호문쿨루스 관련 도서','연금술사가 플라스크에서 만든다고 믿은 작은 인간'),('automata','오토마타 작품','태엽과 톱니로 정해진 동작을 되풀이하는 기계 인형'),('karakuri','카라쿠리 · Gakken 키트','찻잔을 올리면 걸어가는 ‘차 나르는 인형’')],
  point='다섯 원형은 두 갈래입니다. 탈로스·골렘·호문쿨루스는 신과 주술, 연금술로 만든다고 믿은 ‘상상의 몸’, 오토마톤·카라쿠리는 장인이 실제로 만든 ‘태엽과 톱니의 몸’입니다.',
  q='옛사람들은 왜 ‘사람이 만든 몸’을 상상했을까요?'),
 dict(id='a', k='A', badge='A', no='섹션 A', title='안드로이드 · 휴머노이드', en='Android · Humanoid', tag='사람을 닮게 만든 존재들',
  intro='사람의 모습을 본떠 만든 몸, 그리고 그 몸에 깃든 마음의 이야기입니다. 1816년 소설 속 자동인형에서 오늘의 동반자 로봇까지, 계통도에서 가장 큰 줄기(47개 작품)입니다. SF 속 안드로이드와 함께, 실제로 사람의 몸을 돕는 오늘의 로봇 기술을 나란히 보여 줍니다.',
  steps=[('1816–1919','소설 속 인공인간',''),('1920–1949','‘로봇’의 탄생',''),('1950–1979','대중문화 속 친구',''),('1980–1999','인간과 기계의 경계',''),('2000–현재','곁에 사는 존재','')],
  items=[('frankenstein','프랑켄슈타인의 피조물','SF의 출발점, 메리 셸리의 소설 (1818)'),('rur','R.U.R.','‘로봇’이라는 말이 처음 쓰인 희곡 (1920)'),('maria','★ 마리아','〈메트로폴리스〉의 기계인간 (1927)'),('atom','★ 아톰','10만 마력과 사람의 마음을 가진 소년 로봇 (1952)'),('c3po','★ C-3PO','마리아에서 출발한 의전 드로이드 (1977)'),('ash','애시','〈에이리언〉, 사람인 줄 알았던 안드로이드 (1979)'),('k','케이','『종의 기원담』, 로봇이 묻는 ‘만든 자’ (2005)'),('updong','업동이','〈승리호〉, 사람 피부를 꿈꾸는 로봇 (2021)')],
  real='오늘의 기술 — ㈜만드로의 전자의수·로봇 손, 한국기계연구원 & SARTEXO의 의복형 웨어러블 로봇',
  point='마리아와 C-3PO를 나란히 보세요. C-3PO의 초기 디자인은 마리아에서 출발했습니다. 전자의수와 웨어러블 로봇은 ‘사람을 닮은 기계’가 이제 ‘사람의 몸이 되는 기계’로 나아가고 있음을 보여 줍니다.',
  q='사람과 똑같이 생기고 똑같이 말하면, 그것은 사람일까요?'),
 dict(id='b', k='B', badge='B', no='섹션 B', title='비인간형 로봇', en='Non-humanoid Robot', tag='사람을 닮지 않은 몸, 마음을 나누는 친구', deco='gear.png',
  intro='바퀴와 상자, 공과 고양이. 이 줄기의 로봇들은 사람 모양이 아닙니다. 그래도 관객은 삐빅 소리와 몸짓만으로 이들의 기쁨과 슬픔을 읽어 냅니다. 몸이 달라도 마음은 통할 수 있다는 것을 보여 주는 13개 작품입니다.',
  steps=[('1965–1979','사람 모양을 벗어나다',''),('1986–2009','표정 없이 감정을 전하다',''),('2010–2014','변신하는 자동차 친구',''),('2014–2016','우주와 일상의 동료','')],
  items=[('doraemon','★ 도라에몽','22세기에서 온 고양이형 로봇 (1969)'),('r2d2','★ R2-D2','소리와 몸짓으로 말하는 아스트로메크 드로이드 (1977)'),('walle','★ WALL-E','700년 동안 홀로 지구를 청소한 로봇 (2008)'),('tars','TARS','〈인터스텔라〉, 성격을 숫자로 조절하는 로봇 (2014)'),('bb8','BB-8','공처럼 굴러다니는 새 세대 드로이드 (2015)')],
  point='레고 R2-D2와 BB-8은 〈스타워즈〉 안에서 비인간형 드로이드의 역할이 어떻게 이어졌는지 보여 줍니다. 또봇·로보카 폴리·헬로 카봇처럼 자동차 모드는 B, 변신하면 사람 모양(A)이 되는 로봇도 계통도에서 찾아보세요.',
  q='얼굴이 없어도 로봇의 마음을 느낄 수 있을까요?'),
 dict(id='c', k='C', badge='C', no='섹션 C', title='거대로봇', en='Giant Robot', tag='사람이 조종하고, 사람이 올라탄 거인', deco='city.png',
  intro='빌딩만 한 로봇은 혼자 움직이지 않습니다. 리모컨을 든 소년, 조종석에 오른 주인공이 함께합니다. 1956년 일본 만화에서 시작해 1970년대 한국 로봇의 황금기를 거쳐 〈퍼시픽 림〉까지, 거대로봇은 기계의 힘을 쥔 사람의 책임을 묻습니다.',
  steps=[('1956–1968','조종받는 거인',''),('1972–1979','사람이 올라타다',''),('1976–1977','한국의 거대로봇',''),('1995–2013','병기, 생체, 다시 거인','')],
  items=[('tetsujin','★ 철인 28호','리모컨으로 조종하는 거대로봇의 원조 (1956)'),('mazinger','★ 마징가 Z','사람이 올라타는 탑승형 로봇의 시작 (1972)'),('jetjaguar','제트 재규어','스스로 판단해 거대해지는 로봇 (1973)'),('taekwonv','★ 로보트 태권V','태권도 동작을 따라 싸우는 한국 로봇 (1976)'),('kangtau','★ 철인 캉타우','이정문 화백 소장 원화 2점 · 피규어 2점 (1976)'),('robotking','로보트 킹','고유성, 1970년대 최고 인기 로봇 만화 (1977)'),('gundam','★ 건담','로봇을 ‘병기’로 그린 리얼 로봇 (1979)'),('eva','★ 에반게리온','생체로 만든 인조인간 병기 (1995)')],
  point='1976년 한 해에 태권V와 캉타우가, 1977년에 로보트 킹이 나왔습니다. 이정문 화백이 “순수하게 독창적으로” 그린 캉타우의 원화를 직접 볼 수 있습니다. 리모컨 → 탑승 → 태권도 동작으로 바뀌는 조종 방식도 눈여겨보세요.',
  q='거대한 힘을 조종하는 사람에게 필요한 것은 무엇일까요?'),
 dict(id='d', k='D', badge='D', no='섹션 D', title='인공지능', en='Artificial Intelligence', tag='몸 없이 생각하는 기계',
  intro='이 줄기의 존재들에게는 몸이 없습니다. 거대한 컴퓨터, 네트워크 속 의식, 목소리만 들리는 비서. ‘인공지능’이라는 말이 생기기 전인 1909년부터 SF는 생각하는 기계를 상상했고, 그 상상은 오늘 우리가 쓰는 AI와 점점 가까워지고 있습니다.',
  steps=[('1909–1955','생각하는 기계의 상상',''),('1966–1984','통제를 벗어난 컴퓨터',''),('1984–1999','네트워크 속 의식',''),('2008–현재','곁에서 말을 거는 AI','')],
  items=[('hal','★ HAL 9000','〈2001 스페이스 오디세이〉의 인공지능 (1968) · 피규어 · DVD'),('skynet','스카이넷','〈터미네이터〉, 인류와 전쟁을 벌인 AI (1984)'),('samantha','사만다','〈그녀〉, 목소리로 사랑에 빠진 AI (2013)')],
  real='함께 보기 — 1955 ‘AI’ 용어 제안 · 1956 다트머스 회의 · 1966 ELIZA · 2022 ChatGPT',
  point='붉은 렌즈 하나로 말하는 HAL 9000에게 인터랙티브 AI로 직접 질문해 보세요. 1968년 영화가 상상한 AI와 오늘 우리가 쓰는 AI가 무엇이 같고 무엇이 다른지 비교해 볼 수 있습니다.',
  q='몸이 없는 지능도 ‘만들어진 존재’라고 할 수 있을까요?'),
]

ARTISTS = [('고지현','메이커'),('권봉서','오토마타 작가, 메이커'),('낙지','메이커, 피규어 제작자'),('㈜만드로 이상호','로봇 기업'),
 ('송우주','메이커'),('송정현','기획자 · 수집가 · 메이커'),('유니언커스텀','커스텀 페인터, 메이커'),('이정문','만화가'),
 ('채유라','회화 작가'),('키킴','미술 작가'),('하비플렉스','피규어 제작'),('한국기계연구원&SARTEXO 박철훈','로봇 연구'),
 ('헬메이커 김도혁','메이커'),('6D','메이커'),('Ai Weiwei','현대미술가'),('Gakken','과학 키트 제조기업')]

def section(S):
    c = f'var(--{S["k"]})'; t = f'var(--t{S["k"]})'
    steps = ''.join(f'<div class="step"><span class="yr">{E(a)}</span><span class="dot"></span><b>{E(b)}</b>{f"<em>{E(cc)}</em>" if cc else ""}</div>' for a,b,cc in S['steps'])
    items = ''.join(f'<article class="item"><img src="{X}{f}.jpg" alt="{E(n.strip("★ "))}" loading="lazy"><div><b class="{"star" if n.startswith("★") else ""}">{E(n)}</b><p>{E(d)}</p></div></article>' for f,n,d in S['items'])
    deco = f'<img class="deco" src="{X}{S["deco"]}" alt="" aria-hidden="true">' if S.get('deco') and S['k']!='O' else ''
    real = f'<div class="real">{E(S["real"])}</div>' if S.get('real') else ''
    return f'''
<section id="{S['id']}" class="rel" style="--c:{c};--t:{t}">
  {deco}
  <div class="wrap rel">
    <div class="sec-h"><div class="badge" style="background:{c}">{S['badge']}</div>
      <div><div class="no" style="color:{c}">{E(S['no'])}</div><h2>{E(S['title'])}<small>{E(S['en'])}</small></h2></div></div>
    <p class="tag" style="color:{c}">{E(S['tag'])}</p>
    <p class="lead">{E(S['intro'])}</p>
    <div class="timeline">{steps}</div>
    <div class="items">{items}</div>
    {real}
    <div class="pq"><div class="point"><h4>관람 포인트</h4><p>{E(S['point'])}</p></div>
      <div class="ask"><h4>생각해 볼 질문</h4><p>{E(S['q'])}</p></div></div>
  </div>
</section>'''

artists = ''.join(f'<div class="artist"><b>{E(n)}</b><span>{E(r)}</span></div>' for n,r in ARTISTS)
flow = ''.join(f'<a href="#{s["id"]}" style="background:var(--{s["k"]})">{E(s["title"])}</a>' for s in SECTIONS)

HEAD = '''<!DOCTYPE html>
<html lang="ko">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<meta name="claude:search" content="SF 특별기획전 EP.2 「만들어진 인간」 전시 소개 홈페이지. 기획의도, 원류와 네 줄기(안드로이드·휴머노이드, 비인간형 로봇, 거대로봇, 인공지능) 전시 설명, 나만의 로봇 배틀 드로잉 월 소개, 어린이용·어른용 체험지 미션을 담았다. 양피지 톤의 전시 도록 같은 웹사이트.">
<meta name="description" content="{desc}">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{desc}">
<meta property="og:image" content="img/og.jpg">
<meta property="og:type" content="website">
<link rel="icon" href="data:image/svg+xml,<svg xmlns=%22http://www.w3.org/2000/svg%22 viewBox=%220 0 100 100%22><text y=%22.9em%22 font-size=%2290%22>🤖</text></svg>">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Noto+Sans+KR:wght@400;500;700;800;900&family=Noto+Serif+KR:wght@700;900&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/style.css">
</head>
<body>
<nav class="nav"><div class="wrap">
  <a class="brand" href="index.html"><small>SF 특별기획전 EP.2</small>만들어진 인간</a>
  <ul>{navlinks}</ul>
  <a class="cta" href="guide.html">체험지 시작 ▶</a>
</div></nav>
'''
DESC = 'SF 특별기획전 EP.2 「만들어진 인간 : SF가 묻는 인간의 조건」 2026.11.14–2027.1.10 갤러리 쿠아(QUA), 대전 유성구. 누구나 무료 관람.'
NAV = '<li><a class="l" href="index.html#intent">기획의도</a></li><li><a class="l" href="index.html#origin">원류</a></li><li><a class="l" href="index.html#a">A</a></li><li><a class="l" href="index.html#b">B</a></li><li><a class="l" href="index.html#c">C</a></li><li><a class="l" href="index.html#d">D</a></li><li><a class="l" href="index.html#wall">로봇 배틀</a></li><li><a class="l" href="index.html#artists">참여 작가</a></li><li><a class="l" href="index.html#visit">관람 안내</a></li>'
FOOT = '''<footer><div class="wrap">
  <b>SF 특별기획전 EP.2 「만들어진 인간 : SF가 묻는 인간의 조건」</b><br>
  2026. 11. 14 – 2027. 1. 10 · 갤러리 쿠아(QUA) · 대전 유성구 신성로61번안길 53<br>
  주최·주관 서울SF아카이브 · 과학카페 쿠아 · 문의 042-867-5897 · 인스타그램 <a href="https://www.instagram.com/sciencecafekorea/">@sciencecafekorea</a><br>
  <small>전시품 이미지는 전시 소개를 위한 참고 이미지이며, 각 저작권은 원저작자에게 있습니다.</small>
</div></footer>
'''

index = HEAD.format(title='만들어진 인간 — SF 특별기획전 EP.2 | 갤러리 쿠아', desc=DESC, navlinks=NAV) + f'''
<header class="hero">
  <img class="statue" src="{X}statue.jpg" alt="" aria-hidden="true">
  <div class="wrap">
    <div class="eyebrow">SF 특별기획전 EP.2</div>
    <div class="en">Made Humans — Genealogy of Artificial Beings</div>
    <h1>만들어진<br>인간</h1>
    <p class="sub">SF가 묻는 인간의 조건</p>
    <p class="q">사람이 만든 존재는 사람이 될 수 있을까?</p>
    <dl class="info">
      <dt>기간</dt><dd>2026. 11. 14 (토) – 2027. 1. 10 (일)</dd>
      <dt>장소</dt><dd>갤러리 쿠아(QUA) · 대전 유성구 신성로61번안길 53</dd>
      <dt>관람</dt><dd>누구나 무료 · 사전 신청 없음</dd>
      <dt>주최·주관</dt><dd>서울SF아카이브 · 과학카페 쿠아</dd>
    </dl>
    <div class="btns"><a class="btn fill" href="#intent">전시 둘러보기</a><a class="btn" href="guide.html">체험지로 탐험하기 ▶</a></div>
    <div class="lanes">
      <a class="lane" href="#a"><img src="{X}atom.jpg" alt="아톰"><span style="background:var(--A)">A 안드로이드·휴머노이드</span></a>
      <a class="lane" href="#b"><img src="{X}r2d2.jpg" alt="R2-D2"><span style="background:var(--B)">B 비인간형 로봇</span></a>
      <a class="lane" href="#c"><img src="{X}taekwonv.jpg" alt="로보트 태권V"><span style="background:var(--C)">C 거대로봇</span></a>
      <a class="lane" href="#d"><img src="{X}hal.jpg" alt="HAL 9000"><span style="background:var(--D)">D 인공지능</span></a>
    </div>
  </div>
</header>

<section id="intent"><div class="wrap intent">
  <div><div class="eyebrow">기획의도</div><h2>만들어진 존재의 계보는<br>인간이 스스로를<br>정의해 온 역사입니다</h2>
    <div class="flow">{flow}</div></div>
  <div class="body">
    <p>신화 속 청동 거인에서 오늘의 AI까지, 사람들은 늘 ‘만든 것’을 통해 ‘사람이란 무엇인가’를 물어 왔습니다. 흙으로 빚은 골렘, 태엽으로 움직이던 자동인형, 10만 마력의 소년 로봇, 붉은 렌즈 하나로 말하는 컴퓨터까지. 모습은 달라도 이야기는 늘 같은 질문으로 돌아옵니다.</p>
    <p class="quote">“사람이 만든 존재는 사람이 될 수 있을까?”</p>
    <p>이번 전시는 SF 속 ‘만들어진 존재’를 하나의 계보로 묶었습니다. 원류의 다섯 원형에서 출발해 사람을 닮은 몸(안드로이드·휴머노이드), 사람을 닮지 않은 몸(비인간형 로봇), 사람이 올라탄 몸(거대로봇), 그리고 몸이 없는 지능(인공지능)으로 뻗어 나가는 네 줄기를 대형 계통도로 펼쳤습니다. 사이보그나 개조된 인간은 사람으로 보고, 처음부터 ‘만들어진’ 존재만 다뤘습니다.</p>
    <p>계통도 곁에는 원화·도서·피규어와 함께, 실제로 사람의 몸을 돕는 오늘의 로봇 기술이 놓여 있습니다. 로봇이 실험실을 넘어 우리 곁으로 오는 지금, 상상과 현실을 나란히 보며 다시 묻고 싶었습니다. 무엇이 사람을 사람답게 할까요?</p>
    <p>아이들은 직접 로봇을 그려 화면 속 아레나로 출동시키고, 어른들은 계통도를 따라 질문을 쌓아 갑니다. 정답보다 각자의 답을 들고 돌아가는 전시가 되기를 바랍니다.</p>
    <p class="sign">기획 · 과학카페 쿠아 × 서울SF아카이브</p>
  </div>
</div></section>
''' + ''.join(section(s) for s in SECTIONS) + f'''

<section id="wall" class="wall"><div class="wrap">
  <div class="eyebrow">인터랙티브 드로잉 월 · 전시 연계 체험</div>
  <h2>나만의 로봇 배틀</h2>
  <p class="lead">종이나 태블릿에 그린 내 로봇이 프로젝터 속 아레나에 나타나 다른 친구들의 로봇과 대결합니다. 진열대에는 골렘·마리아·R2-D2·캉타우·철인 28호·HAL 9000이 서 있다가, 조명이 켜지면 소개 카드와 ‘생각해 봐요’ 질문이 떠오릅니다. 나도 ‘만들어진 존재’를 만드는 사람이 되어 보세요.</p>
  <div class="shots">
    <figure><img src="img/wall/arena2.jpg" alt="로봇 배틀 아레나 화면" loading="lazy"><figcaption>아레나 — 아이들이 그린 로봇들이 출동해 그린 무기로 대결합니다. 위쪽 진열대에는 전시 속 ‘만들어진 존재’들이 서 있어요.</figcaption></figure>
    <div class="stack">
      <figure><img src="img/wall/draw.jpg" alt="태블릿 그리기 화면" loading="lazy"><figcaption>태블릿 그리기 — 로봇 → 왼손 무기 → 오른손 무기 → 이름 → 출동!</figcaption></figure>
      <figure><img src="img/wall/sheet.jpg" alt="종이 로봇 설계도" loading="lazy" style="max-height:330px;object-fit:cover;object-position:top"><figcaption>종이 설계도 — 그려서 태블릿으로 찍으면 자동으로 읽어 들여요.</figcaption></figure>
    </div>
  </div>
  <ol class="howto">
    <li><span class="n">1</span><b>와이파이 연결</b><p>휴대폰·태블릿을 매장 와이파이에 연결해요. (데이터로는 접속되지 않아요)</p></li>
    <li><span class="n">2</span><b>QR 찍고 참여</b><p>아레나 화면 왼쪽 아래 QR을 찍으면 그리기 화면이 열려요.</p></li>
    <li><span class="n">3</span><b>로봇과 무기 그리기</b><p>로봇 몸은 한 칸에 통째로, 손에 쥘 무기는 따로 그리고 무기 종류를 골라요.</p></li>
    <li><span class="n">4</span><b>출동!</b><p>로봇 공장 문에서 내 로봇이 나와요. 지면 충전소에서 충전하고 다시 돌아와요.</p></li>
  </ol>
  <div class="rps"><span>⚔️ 근접</span>이기는 쪽 →<span>⚡ 원거리</span>→<span>🛡️ 방어</span>→<span>⚔️ 근접</span></div>
  <div class="btns" style="margin-top:28px"><a class="btn fill" href="http://192.168.0.8:8080/draw">🤖 로봇 만들고 배틀하기</a><a class="btn" href="robot_sheet.pdf" download>종이 설계도 내려받기 (A4)</a></div>
  <p style="margin-top:12px;font-size:14px;color:#BDB5A8">※ 갤러리 쿠아 매장 와이파이 <b style="color:#F3C26B">QUA5G</b>에 연결해야 열려요. (모바일 데이터로는 접속되지 않아요)</p>
</div></section>

<section id="artists"><div class="wrap">
  <div class="eyebrow">참여 작가</div>
  <h2 class="h2plain">연구자 · 기업 · 만화가 · 메이커 · 수집가 · 현대미술가 등 16명 출품</h2>
  <p class="lead">가나다순</p>
  <div class="artists">{artists}</div>
</div></section>

<section id="guide"><div class="wrap">
  <div class="guide-cta">
    <div><div class="eyebrow">전시 체험 가이드</div><h2>체험지 들고<br>전시 탐험을 떠나요</h2>
      <p class="lead">휴대폰으로 열고 전시장을 돌며 미션을 풀어 보세요. 다 풀면 탐험 완료 도장을 받을 수 있어요. 결과 화면을 직원에게 보여 주세요.</p></div>
    <div class="choose">
      <a class="kid" href="guide.html?mode=kid"><div class="ic">🧒</div><b>어린이용</b><span>초등·중학생 · 10개 미션</span></a>
      <a class="adult" href="guide.html?mode=adult"><div class="ic">🧑</div><b>어른용</b><span>청소년·성인 · 8개 질문</span></a>
    </div>
  </div>
</div></section>

<section id="visit" style="padding-top:20px"><div class="wrap">
  <div class="eyebrow">관람 안내</div>
  <h2 class="h2plain">갤러리 쿠아(QUA)에서 만나요</h2>
  <dl class="visit">
    <div><dt>기간</dt><dd>2026. 11. 14 (토) – 2027. 1. 10 (일)</dd></div>
    <div><dt>장소</dt><dd>갤러리 쿠아(QUA)<br>대전 유성구 신성로61번안길 53</dd></div>
    <div><dt>관람료</dt><dd>누구나 무료 · 사전 신청 없음</dd></div>
    <div><dt>문의</dt><dd>042-867-5897<br><a href="https://www.instagram.com/sciencecafekorea/">@sciencecafekorea</a></dd></div>
  </dl>
</div></section>
''' + FOOT + '</body></html>\n'

open('index.html','w').write(index)

# guide
guide = HEAD.format(title='체험 가이드 — 만들어진 인간 | 갤러리 쿠아', desc='SF 특별기획전 「만들어진 인간」 전시 체험지 — 어린이용·어른용 미션', navlinks=NAV) + '''
<main class="wrap">
  <div class="g-top">
    <div class="eyebrow">전시 체험 가이드</div>
    <h1>만들어진 인간 탐험 체험지</h1>
    <p class="lead">누가 체험하나요? 하나를 고르면 미션이 열려요. 답은 이 휴대폰에만 저장돼요.</p>
    <div class="modes no-print">
      <button class="kid" data-mode="kid" aria-pressed="false"><div class="ic">🧒</div><b>어린이용</b><span>초등·중학생 · 10개 미션</span></button>
      <button class="adult" data-mode="adult" aria-pressed="false"><div class="ic">🧑</div><b>어른용</b><span>청소년·성인 · 8개 질문</span></button>
    </div>
  </div>
  <div id="kid" class="panel kidp"></div>
  <div id="adult" class="panel"></div>
</main>
''' + FOOT + '<script src="assets/guide.js"></script>\n</body></html>\n'
open('guide.html','w').write(guide)
print('ok')
