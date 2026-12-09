"""Ready2Send 페이지 생성기. data/site.json을 고친 뒤 `python tools/build.py`"""
import json, os, html
from datetime import date

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
S = json.load(open(os.path.join(ROOT, 'data', 'site.json'), encoding='utf-8'))
URL = S['url'].rstrip('/')
TODAY = date.today().isoformat()
PAGES = []

NAV = [('photo.html', '증명사진'), ('shrink.html', '용량 줄이기'), ('hide.html', '가리기'), ('pdf.html', 'PDF'), ('index.html#all', '전체 도구'), ('guide/', '안내')]


def layout(path, title, desc, body, scripts=(), ld=None, fonts=''):
    depth = path.count('/')
    up = '../' * depth
    tool = next((t for t in TOOLS if t[0] == path), None)
    if tool:  # 도구 페이지 아래에 사용법 + 같은 묶음의 다른 도구
        body += howto(path)
        same = [t for t in TOOLS if t[4] == tool[4]]; k = same.index(tool); oth = [t for t in TOOLS if t[4] != tool[4]]; j = TOOLS.index(tool)
        rel = [same[(k + q) % len(same)] for q in range(1, min(4, len(same)))] + [oth[(j * 5 + q * 7) % len(oth)] for q in range(3)]
        body += ('<section class="band" style="padding-top:0"><div class="wrap"><h2>다른 도구</h2><div class="tools">'
                 + ''.join(f'<a class="tool" href="{up}{h}"><div class="ic">{i}</div><h3>{t}</h3><p>{d}</p></a>' for h, i, t, d, _ in rel) + '</div></div></section>')
    canon = f"{URL}/{path.replace('index.html', '')}"
    nav = ''.join(f'<a href="{up}{h}"{" aria-current=page" if path.startswith(h.rstrip("/")) else ""}>{t}</a>' for h, t in NAV)
    lds = ''.join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    d = S.get('donate', {})
    links = [(d.get('toss'), '토스로 후원'), (d.get('kakaopay'), '카카오페이로 후원'), (d.get('bmc'), 'Buy me a coffee')]
    links = [(u, t) for u, t in links if u]
    donate = ('<section class="wrap"><div class="donate"><p><b>도움이 되셨나요?</b> <span class="mut">이 사이트는 광고와 후원으로 서버비를 냅니다.</span></p><div class="row" style="flex:0 1 auto">'
              + ''.join(f'<a class="btn ghost" href="{html.escape(u)}" target="_blank" rel="noopener">{t}</a>' for u, t in links)
              + '</div></div></section>') if links else ''
    full = f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{html.escape(title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{canon}">
<meta property="og:type" content="website"><meta property="og:site_name" content="{S['name']}">
<meta property="og:title" content="{html.escape(title)}"><meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{canon}"><meta property="og:image" content="{URL}/og.png">
<meta name="theme-color" content="#d63d1a">
<link rel="icon" href="{up}icon.svg" type="image/svg+xml"><link rel="manifest" href="{up}manifest.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com"><link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=IBM+Plex+Sans+KR:wght@500;700&family=Noto+Sans+KR:wght@400;500;700{fonts}&display=swap" rel="stylesheet">
<link rel="stylesheet" href="{up}css/app.css">{lds}{f'<meta name="google-adsense-account" content="{S["adsenseClient"]}">' if S.get('adsenseClient') else ''}{f'<meta name="naver-site-verification" content="{S["naverVerify"]}">' if S.get('naverVerify') else ''}
</head><body>
<header class="top"><div class="wrap"><a class="brand" href="{up}index.html"><i>R</i>Ready2Send</a><nav class="nav" aria-label="도구">{nav}</nav></div></header>
<main>{body}</main>
<div class="ad" data-slot="bottom"></div>
{donate}
<footer class="foot"><div class="wrap">
<nav><a href="{up}about.html">소개</a><a href="{up}privacy.html">개인정보처리방침</a><a href="{up}terms.html">이용약관</a><a href="{up}contact.html">문의</a></nav>
<p>사진과 서류는 서버로 보내지 않고, 지금 쓰는 기기 안에서만 처리합니다.</p>
<p>운영자 {html.escape(S.get('owner',''))} · 문의 <a href="mailto:{S.get('email','')}">{S.get('email','')}</a> · © {date.today().year} {S['name']}</p>
</div></footer>
<script src="{up}js/config.js"></script><script src="{up}js/common.js"></script>{''.join(f'<script src="{up}js/{s}"></script>' for s in scripts)}
</body></html>'''
    out = os.path.join(ROOT, path)
    os.makedirs(os.path.dirname(out), exist_ok=True)
    open(out, 'w', encoding='utf-8', newline='\n').write(full)
    PAGES.append(path)


def faq_ld(qs):
    return {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [{"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in qs]}


def faq_html(qs):
    return '<div class="faq">' + ''.join(f'<details><summary>{q}</summary><p>{a}</p></details>' for q, a in qs) + '</div>'


def app_ld(name, desc, path):
    return {"@context": "https://schema.org", "@type": "WebApplication", "name": name, "description": desc, "url": f"{URL}/{path}",
            "applicationCategory": "MultimediaApplication", "operatingSystem": "Web", "offers": {"@type": "Offer", "price": "0", "priceCurrency": "KRW"}}


PROMISE = '<span class="promise">🔒 <b>서버로 안 보내요</b> 파일은 이 기기 안에서만 처리돼요</span>'
DROP = '''<div class="drop" id="drop" role="button" tabindex="0" aria-label="사진 고르기">
  <div><div class="ic">{ic}</div><b>{t}</b><p class="mut small" style="margin:4px 0 0">{s}</p></div></div>
<input type="file" id="file" accept="image/*,.heic,.heif" {multi} hidden>'''

TOOLS = [  # (파일, 아이콘, 이름, 설명, 묶음)
    ('photo.html', '🪪', '증명사진 규격 맞추기', '여권·주민증·이력서·자격시험 규격으로 자르고, 용량 제한까지 맞춰요. 편의점 인화용 4×6 한 장도.', 'photo'),
    ('shrink.html', '🗜️', '사진 용량 줄이기', '"200KB 이하" 같은 제한에 맞춰 여러 장을 한 번에 줄여요. 위치 정보도 같이 지워요.', 'photo'),
    ('resize.html', '📐', '사진 크기·형식 바꾸기', '정확한 픽셀로 맞추거나 %로 줄이고, JPG·PNG·WEBP로 바꿔요. 여러 장 한 번에.', 'photo'),
    ('crop.html', '✂️', '사진 자르기·돌리기', '1:1, 16:9, 3:4 같은 비율로 자르고, 돌리고, 뒤집어요. 화질은 그대로.', 'photo'),
    ('merge.html', '🧩', '사진 이어붙이기', '여러 장을 세로·가로·바둑판으로 한 장에. 캡처 여러 장을 하나로 보낼 때.', 'photo'),
    ('mark.html', '💧', '워터마크 넣기', '가게 이름·블로그 주소·로고를 여러 사진에 한 번에. 중고거래·쇼핑몰 사진 보호.', 'photo'),
    ('adjust.html', '🌤️', '사진 밝기·색 보정', '어둡거나 누렇게 나온 사진을 밝기·대비·채도·색온도로 바로잡아요. 자동 보정도.', 'photo'),
    ('exif.html', '📍', '사진 위치 정보 확인·지우기', '사진에 숨어 있는 촬영 위치·날짜·기기 정보를 보고, 화질 손실 없이 지워요.', 'photo'),
    ('scan.html', '🧾', '서류 스캔하기', '비스듬히 찍은 서류 사진을 네 모서리 맞춰 반듯하게 펴고, 그림자를 지워 하얗게.', 'doc'),
    ('hide.html', '🙈', '개인정보 가리기', '신분증·통장 사본의 주민번호를 가리고 "○○ 제출용" 워터마크를 넣어요.', 'doc'),
    ('pdf.html', '📄', '사진 → PDF', '서류 사진 여러 장을 PDF 하나로. 신분증 앞뒤를 한 쪽에 넣을 수도 있어요.', 'doc'),
    ('pdfedit.html', '📚', 'PDF 합치기·나누기', '여러 PDF를 하나로, 한 PDF를 쪽마다 나누거나 원하는 쪽만 뽑아요. 쪽 돌리기·빼기도.', 'doc'),
    ('qr.html', '🔳', 'QR 코드 만들기', '링크·와이파이·전화번호를 QR 코드로. PNG와 인쇄용 SVG로 저장해요.', 'doc'),
    ('sign.html', '✍️', '전자서명 만들기', '손가락으로 쓰거나 종이 서명 사진에서 배경을 지워, 문서에 붙일 투명 서명 파일로.', 'doc'),
    ('stamp.html', '🔴', '이름 도장 만들기', '이름을 넣으면 원형·사각 도장 이미지(투명 PNG)를 만들어요. 전자 문서용.', 'doc'),
    ('count.html', '🔢', '글자 수 세기', '자기소개서·원서 글자 수를 공백 포함/제외·바이트로. 제한까지 남은 글자도.', 'text'),
    ('mask.html', '🔏', '글 속 개인정보 가리기', '붙여 넣은 글에서 주민번호·전화번호·계좌·이메일을 찾아 자동으로 *** 처리해요.', 'text'),
    ('date.html', '📅', '만 나이·D-day 계산기', '만 나이, D-day, 두 날짜 사이 기간, 며칠 뒤 날짜를 한곳에서.', 'text'),
    ('diff.html', '🔍', '글 비교하기', '두 글에서 바뀐 곳을 색으로. 자기소개서 첨삭, 계약서 수정본 비교에.', 'text'),
    ('pct.html', '➗', '퍼센트·할인·부가세 계산기', '몇 %인지, 몇 % 올랐는지, 할인가·부가세까지 한 화면에서.', 'text'),
    ('area.html', '🏠', '평수 계산기', '㎡ ↔ 평 바꾸기, 방 크기 계산, 아파트 전용면적별 평수 표.', 'text'),
    ('pw.html', '🔑', '비밀번호 만들기', '추측하기 어려운 랜덤 비밀번호를 기기 안에서 바로. 길이·글자 종류 선택.', 'text'),
]
GROUPS = [('photo', '사진'), ('doc', '서류·PDF'), ('text', '글·계산')]


def build_index():
    qs = [
        ('사진이 정말 서버에 안 올라가나요?', '네. 모든 처리는 브라우저 안에서 이뤄지고, 사진을 받는 서버 자체가 없습니다. 페이지를 연 뒤 인터넷을 끊어도 그대로 작동해요.'),
        ('돈이 드나요?', '아니요. 회원가입도 없고 모두 무료입니다. 광고와 후원으로 서버비를 냅니다.'),
        ('휴대폰에서도 되나요?', '네. 아이폰·안드로이드 브라우저에서 바로 쓸 수 있고, 홈 화면에 추가하면 앱처럼 열려요.'),
        ('아이폰 사진(HEIC)이 안 열려요.', '사파리에서 열면 됩니다. 크롬에서는 사진 앱에서 공유할 때 "JPEG" 또는 "가장 호환성 높은"으로 보내 주세요.'),
    ]
    cards = ''.join(f'<h2 class="grp">{gn}</h2><div class="tools">' + ''.join(f'<a class="tool" href="{h}"><div class="ic">{i}</div><h3>{t}</h3><p>{d}</p></a>' for h, i, t, d, g in TOOLS if g == gk) + '</div>' for gk, gn in GROUPS)
    body = f'''<section class="hero band"><div class="wrap">
<h1>사진·서류, 보내기 전에<br>내 폰에서 딱 맞게</h1>
<p class="lead">원서 접수 사진 규격, "200KB 이하" 용량 제한, 신분증 사본 가리기, 서류 스캔, 전자서명·도장, 그리고 대출·적금·주휴수당·평수 계산기까지 {len(TOOLS)}가지. 회원가입 없이, 파일을 어디에도 올리지 않고 끝내세요.</p>
{PROMISE}
<div id="all">{cards}</div></div></section>
<div class="ad" data-slot="top"></div>
<section class="band"><div class="wrap grid">
<h2>왜 "안 올리는" 게 중요할까요</h2>
<p class="prose">신분증·통장·증명사진은 한 번 남의 서버에 올라가면 어디에 남는지 알 수 없어요. Ready2Send는 사진을 받는 서버가 아예 없습니다. 처리는 모두 지금 보고 있는 브라우저 안에서 하고, 저장 단추를 누르면 결과가 바로 기기에 저장돼요.</p>
<h2 style="margin-top:28px">자주 묻는 질문</h2>{faq_html(qs)}
</div></section>'''
    layout('index.html', f"{S['name']} — 증명사진 규격·사진 용량 줄이기·개인정보 가리기 무료 도구",
           '증명사진 규격 맞추기, 사진 용량 줄이기, 신분증 사본 개인정보 가리기, 사진 PDF 변환을 무료로. 사진을 서버에 올리지 않고 내 기기에서 처리합니다.',
           body, ld=[{"@context": "https://schema.org", "@type": "WebSite", "name": S['name'], "url": URL + '/'}, faq_ld(qs)])


def build_photo():
    qs = [
        ('여권 사진도 여기서 만들 수 있나요?', '크기(3.5×4.5cm)와 얼굴 위치는 맞출 수 있어요. 다만 여권은 배경·표정·조명 기준이 엄격하고, 6개월 이내 촬영본이어야 해서 사진관 촬영을 권해요. 이 도구는 이미 찍은 사진 파일을 규격에 맞추는 용도예요.'),
        ('픽셀은 몇으로 해야 하나요?', '3.5×4.5cm를 300DPI로 만들면 413×531픽셀이에요. 접수 사이트가 픽셀을 따로 정해 두었다면 "직접 입력"에서 픽셀로 넣으세요.'),
        ('용량 제한은요?', '오른쪽 "용량 제한"에서 고르면 그 아래로 맞춰 저장돼요. 크기(픽셀)는 그대로 두고 화질만 조절해요.'),
        ('편의점에서 인화하려면?', '"인화용 4×6 저장"을 누르면 10×15cm 한 장에 여러 장이 배치된 파일이 나와요. 인화기에서 4×6(4R) 크기로 뽑아 선을 따라 자르면 돼요.'),
    ]
    body = f'''<section class="band"><div class="wrap">
<h1>증명사진 규격 맞추기</h1>
<p class="mut" style="margin-top:8px">사진을 넣고, 규격을 고르고, 끌어서 얼굴을 맞추면 끝. {PROMISE}</p>
<div class="work" style="margin-top:18px">
<div>
{DROP.format(ic='🪪', t='사진을 끌어다 놓거나 눌러서 고르기', s='JPG·PNG·WEBP · 붙여넣기(Ctrl+V)도 돼요', multi='')}
<div id="stage" hidden><div class="stage"><canvas id="view" aria-label="사진 맞추기. 끌어서 옮기고, 휠이나 두 손가락으로 확대해요"></canvas></div>
<p class="hint">끌어서 옮기고, 마우스 휠·두 손가락으로 확대해요. 키보드 화살표로 미세 조정. 노란 선에 정수리, 노란 띠 안에 턱이 오게 맞추세요.</p></div>
</div>
<div class="panel">
<h3>1. 규격</h3><div class="chips" id="presets"></div>
<div id="custom" hidden style="margin-top:10px"><div class="row">
<label class="f">가로<input type="number" id="cw" value="3.5" step=".1" min=".1"></label>
<label class="f">세로<input type="number" id="ch" value="4.5" step=".1" min=".1"></label>
<label class="f">단위<select id="cu"><option value="cm">cm</option><option value="px">픽셀</option></select></label></div></div>
<p class="small mut" id="spec" style="margin:8px 0 0"></p>
<h3>2. 맞추기</h3>
<div id="tools" hidden>
<label class="f">확대<input type="range" id="zoom" min="-1.5" max="3" step=".01" value="0"></label>
<label class="f">기울기 바로잡기 <span id="rotv" class="mut">0°</span><input type="range" id="rot" min="-15" max="15" step=".5" value="0"></label>
<div class="row"><label class="small"><input type="checkbox" id="guide" checked> 얼굴 위치 안내선</label><button type="button" class="chip" id="fit">처음 크기로</button></div>
</div>
<div class="row" style="margin-top:10px">
<label class="f">해상도<select id="dpi"><option value="300">300DPI (인화·접수)</option><option value="200">200DPI</option><option value="150">150DPI</option><option value="100">100DPI</option></select></label>
<label class="f">빈 곳 색<select id="bg"><option value="#ffffff">흰색</option><option value="#eaf1fb">연하늘</option><option value="#e9e9e9">연회색</option></select></label></div>
<label class="f">용량 제한<select id="maxkb"><option value="0">제한 없음</option><option value="100">100KB 이하</option><option value="200">200KB 이하</option><option value="300">300KB 이하</option><option value="500">500KB 이하</option><option value="1024">1MB 이하</option></select></label>
<h3>3. 저장</h3>
<div class="btns"><button type="button" class="btn wide" id="save">사진 저장 (JPG)</button>
<button type="button" class="btn ghost wide" id="sheet">인화용 4×6 저장</button>
<button type="button" class="btn ghost wide" id="again">다른 사진</button></div>
<div class="out" id="out" hidden aria-live="polite"></div>
</div></div></div></section>
<section class="band" style="padding-top:0"><div class="wrap prose">
<div class="note">접수처마다 규격이 조금씩 달라요. 꼭 <b>시험 공고문이나 접수 화면의 사진 안내</b>를 먼저 확인하고 그 숫자대로 맞추세요. 자주 쓰는 규격은 <a href="guide/photo-size.html">증명사진 규격 정리</a>에 모아 두었어요.</div>
<h2>자주 묻는 질문</h2>{faq_html(qs)}</div></section>'''
    desc = '증명사진 규격 변환: 여권·신분증·이력서 사진을 3.5×4.5cm, 3×4cm 반명함 등 규격 크기·픽셀과 용량 제한(200KB 등)에 맞춰 무료로 자르고, 편의점 인화용 4×6 한 장으로 만들어요. 서버 업로드 없음.'
    layout('photo.html', '증명사진 규격 변환 · 증명사진 크기 맞추기 (여권·신분증·이력서) — Ready2Send', desc, body, ['photo.js'], [app_ld('증명사진 규격 맞추기', desc, 'photo.html'), faq_ld(qs)])


def build_shrink():
    qs = [
        ('"파일이 너무 큽니다"가 뜰 때는?', '목표 용량을 접수처 제한보다 조금 낮게(예: 200KB 제한이면 180KB) 고르세요. 화질을 먼저 낮추고, 그래도 크면 크기를 줄여 맞춰요.'),
        ('화질이 많이 나빠지나요?', '휴대폰 사진은 보통 3~10MB인데, 긴 쪽 1600픽셀·500KB 정도로 줄여도 화면에서는 차이를 거의 못 느껴요.'),
        ('위치 정보도 지워지나요?', '네. 새로 저장하면서 촬영 위치·기기 같은 숨은 정보(EXIF)가 모두 빠져요.'),
    ]
    chips = [('200', '1600', '원서 접수 200KB'), ('500', '1600', '이메일·제출 500KB'), ('1024', '2400', '1MB'), ('0', '1280', '카톡·블로그용 (1280px)')]
    body = f'''<section class="band"><div class="wrap">
<h1>사진 용량 줄이기</h1>
<p class="mut" style="margin-top:8px">여러 장을 한 번에. 목표 용량을 정하면 그 아래로 맞춰 드려요. {PROMISE}</p>
<div class="work" style="margin-top:18px">
<div>{DROP.format(ic='🗜️', t='사진을 끌어다 놓거나 눌러서 고르기', s='여러 장 한 번에 · JPG·PNG·WEBP', multi='multiple')}
<p class="small mut" id="sum" style="margin:10px 0 0"></p><div class="list" id="list" aria-live="polite"></div></div>
<div class="panel">
<h3>빠른 선택</h3><div class="chips" id="presetKB">{''.join(f'<button type="button" class="chip" data-kb="{k}" data-px="{p}" aria-pressed="{str(i == 1).lower()}">{t}</button>' for i, (k, p, t) in enumerate(chips))}</div>
<h3>직접 정하기</h3>
<div class="row"><label class="f">목표 용량(KB)<input type="number" id="kbv" value="500" min="0" step="10"></label>
<label class="f">긴 쪽 최대(픽셀)<input type="number" id="pxv" value="1600" min="0" step="100"></label></div>
<p class="small mut" style="margin-top:-4px">0으로 두면 그 조건은 쓰지 않아요.</p>
<label class="f">파일 형식<select id="fmt"><option value="image/jpeg">JPG (어디서나 됨)</option><option value="image/webp">WEBP (더 작음)</option></select></label>
<div class="btns"><button type="button" class="btn wide" id="all">모두 저장</button><button type="button" class="btn ghost wide" id="redo">바꾼 설정으로 다시 줄이기</button></div>
<p class="small mut" style="margin:10px 0 0">여러 장은 zip 하나로 저장돼요.</p>
</div></div></div></section>
<section class="band" style="padding-top:0"><div class="wrap prose"><h2>자주 묻는 질문</h2>{faq_html(qs)}</div></section>'''
    desc = '사진 용량을 200KB, 500KB 등 원하는 크기 이하로 여러 장 한 번에 무료로 줄여요. 원서 접수 "파일이 너무 큽니다" 해결. 서버 업로드 없이 내 기기에서 처리.'
    layout('shrink.html', '사진 용량 줄이기 · 200KB 이하로 한 번에 — Ready2Send', desc, body, ['shrink.js'], [app_ld('사진 용량 줄이기', desc, 'shrink.html'), faq_ld(qs)])


def build_hide():
    qs = [
        ('모자이크랑 검정 칠, 뭐가 안전해요?', '검정 칠이 가장 안전해요. 모자이크는 글자 크기에 따라 흐릿하게 읽힐 수 있어요. 주민번호 뒷자리·계좌 비밀번호 같은 건 검정으로 가리세요.'),
        ('워터마크는 왜 넣어요?', '"○○은행 제출용"처럼 용도를 적어 두면, 사본이 새어 나가도 다른 곳에 쓰기 어려워요. 신분증 사본을 보낼 때 권하는 방법이에요.'),
        ('가린 부분을 되살릴 수 있나요?', '저장한 파일은 가린 부분이 사진 자체에 칠해져 있어서 되살릴 수 없어요. 원본은 그대로 남아 있으니 원본은 따로 잘 보관하세요.'),
    ]
    body = f'''<section class="band"><div class="wrap">
<h1>개인정보 가리기 · 제출용 워터마크</h1>
<p class="mut" style="margin-top:8px">신분증·통장·등본 사진에서 가릴 곳을 끌어서 칠하세요. {PROMISE}</p>
<div class="work" style="margin-top:18px">
<div>{DROP.format(ic='🙈', t='사진을 끌어다 놓거나 눌러서 고르기', s='신분증·통장 사본·서류 사진', multi='')}
<div id="stage" hidden><div class="stage"><canvas id="cv" aria-label="가릴 곳을 끌어서 상자로 칠해요"></canvas></div>
<p class="hint">가릴 곳을 끌어서 상자를 그리세요. 여러 군데 칠할 수 있어요.</p></div></div>
<div class="panel">
<h3>1. 가리는 방법</h3>
<div class="chips" id="modes"><button type="button" class="chip" data-mode="black" aria-pressed="true">⬛ 검정 칠 (가장 안전)</button><button type="button" class="chip" data-mode="mosaic" aria-pressed="false">▦ 모자이크</button></div>
<div class="row" style="margin-top:10px"><button type="button" class="btn ghost" id="undo">되돌리기</button><button type="button" class="btn ghost" id="clear">모두 지우기</button></div>
<h3>2. 제출용 워터마크</h3>
<label class="f">문구<input type="text" id="wm" maxlength="40" placeholder="예: ○○은행 계좌 개설용"></label>
<div class="chips" id="wmq"><button type="button" class="chip" data-t="제출용 외 사용 금지">제출용 외 사용 금지</button><button type="button" class="chip" data-t="본인 확인용">본인 확인용</button><button type="button" class="chip" data-t="">없음</button></div>
<label class="f" style="margin-top:10px">진하기<input type="range" id="wmo" min=".12" max=".6" step=".02" value=".28"></label>
<label class="small"><input type="checkbox" id="wmdate" checked> 오늘 날짜 붙이기</label>
<h3>3. 저장</h3>
<div class="btns"><button type="button" class="btn wide" id="save">저장 (JPG)</button><button type="button" class="btn ghost wide" id="again">다른 사진</button></div>
<div class="out" id="out" hidden aria-live="polite"></div>
</div></div></div></section>
<section class="band" style="padding-top:0"><div class="wrap prose">
<div class="note">신분증 사본을 보낼 때 무엇을 가려야 하는지는 <a href="guide/id-copy.html">신분증 사본 안전하게 보내는 법</a>에 정리했어요.</div>
<h2>자주 묻는 질문</h2>{faq_html(qs)}</div></section>'''
    desc = '신분증·통장 사본 사진의 주민등록번호 뒷자리 등 개인정보를 검정 칠·모자이크로 가리고 "제출용" 워터마크를 넣는 무료 도구. 서버 업로드 없음.'
    layout('hide.html', '신분증 사본 개인정보 가리기 · 제출용 워터마크 — Ready2Send', desc, body, ['hide.js'], [app_ld('개인정보 가리기', desc, 'hide.html'), faq_ld(qs)])


def build_pdf():
    qs = [
        ('신분증 앞뒤를 한 장에 넣으려면?', '앞면·뒷면 사진을 넣고 "한 쪽에 2장(위아래)"을 고르세요. A4 한 쪽에 위아래로 들어가요.'),
        ('순서를 바꿀 수 있나요?', '목록의 ↑ 단추로 위로 올릴 수 있어요. ↻ 단추로 옆으로 누운 사진을 바로 세울 수 있어요.'),
        ('PDF 용량이 너무 커요.', '화질을 "보통"으로 두면 한 장에 300KB 안팎이에요. 그래도 크면 먼저 사진 용량 줄이기를 거쳐 오세요.'),
    ]
    body = f'''<section class="band"><div class="wrap">
<h1>사진 → PDF 만들기</h1>
<p class="mut" style="margin-top:8px">서류 사진 여러 장을 PDF 하나로. 순서·회전도 바로잡아요. {PROMISE}</p>
<div class="work" style="margin-top:18px">
<div>{DROP.format(ic='📄', t='사진을 끌어다 놓거나 눌러서 고르기', s='여러 장 한 번에 · 넣은 순서대로 쪽이 돼요', multi='multiple')}
<p class="small mut" id="sum" style="margin:10px 0 0"></p><div class="list" id="list"></div></div>
<div class="panel">
<label class="f">파일 이름<input type="text" id="pname" placeholder="사진모음" maxlength="60"></label>
<div class="row"><label class="f">종이<select id="page"><option value="a4">A4</option><option value="fit">사진 크기 그대로</option></select></label>
<label class="f">한 쪽에<select id="per"><option value="1">1장</option><option value="2">2장 (위아래)</option></select></label></div>
<div class="row"><label class="f">여백<select id="margin"><option value="28">보통</option><option value="0">없음</option><option value="56">넓게</option></select></label>
<label class="f">화질<select id="q"><option value="std">보통 (가벼움)</option><option value="hi">높음 (인쇄용)</option></select></label></div>
<div class="btns"><button type="button" class="btn wide" id="make">PDF 만들기</button></div>
<div class="out" id="out" hidden aria-live="polite"></div>
</div></div></div></section>
<section class="band" style="padding-top:0"><div class="wrap prose"><h2>자주 묻는 질문</h2>{faq_html(qs)}</div></section>'''
    desc = '사진 여러 장을 PDF 하나로 무료 변환. 신분증 앞뒤를 A4 한 장에, 서류 사진 순서·회전 정리까지. 서버 업로드 없이 내 기기에서 처리.'
    layout('pdf.html', '사진 PDF 변환 · 여러 장 합치기 · 신분증 앞뒤 한 장 — Ready2Send', desc, body, ['pdf.js'], [app_ld('사진 PDF 변환', desc, 'pdf.html'), faq_ld(qs)])


GUIDES = [
    ('photo-size.html', '증명사진 규격 정리 (cm·픽셀)', '여권·주민등록증·이력서·반명함·미국 비자 등 자주 쓰는 증명사진 크기를 cm와 픽셀로 정리했어요.', '''
<p>증명사진은 "몇 cm"로 말하지만, 온라인 접수는 "몇 픽셀"을 봅니다. 같은 3.5×4.5cm라도 해상도(DPI)에 따라 픽셀이 달라져요. 아래 표는 자주 쓰는 크기를 300DPI 기준으로 바꾼 값이에요.</p>
<div class="tbl"><table><tr><th>이름</th><th>크기</th><th>300DPI 픽셀</th><th>주로 쓰는 곳</th></tr>
<tr><td>3.5×4.5</td><td>3.5×4.5cm</td><td>413×531</td><td>여권, 주민등록증, 운전면허, 각종 자격시험, 이력서</td></tr>
<tr><td>반명함판</td><td>3×4cm</td><td>354×472</td><td>이력서, 학생증, 각종 신청서</td></tr>
<tr><td>명함판</td><td>2.5×3cm</td><td>295×354</td><td>작은 증명, 일부 신청서</td></tr>
<tr><td>큰 증명</td><td>5×7cm</td><td>591×827</td><td>일부 원서, 액자용</td></tr>
<tr><td>미국 비자</td><td>5.08×5.08cm(2×2인치)</td><td>600×600</td><td>미국 비자 신청 (ESTA는 사진 불필요)</td></tr>
</table></div>
<div class="note"><b>꼭 확인하세요.</b> 접수처마다 픽셀·용량·파일 형식을 다르게 정해 두는 경우가 많아요. 이 표는 일반적인 기준이고, 실제 제출할 때는 <b>시험 공고문이나 접수 화면의 사진 안내</b>가 우선이에요.</div>
<h2>픽셀 계산하는 법</h2>
<p>픽셀 = cm ÷ 2.54 × DPI. 예를 들어 3.5cm를 300DPI로 하면 3.5 ÷ 2.54 × 300 ≈ 413픽셀이에요. Ready2Send의 증명사진 도구는 이 계산을 자동으로 해 줘요.</p>
<h2>여권 사진 얼굴 크기</h2>
<p>여권 사진은 3.5×4.5cm 안에서 머리(정수리~턱) 길이가 3.2~3.6cm여야 한다고 안내돼요. 증명사진 도구의 노란 안내선이 이 범위를 보여 줘요. 다만 여권은 배경·조명·표정 기준이 엄격하고 최근 6개월 안에 찍은 사진이어야 해서, 사진관에서 여권용으로 찍는 것을 권해요.</p>
<p><a class="btn" href="../photo.html">증명사진 규격 맞추러 가기</a></p>'''),
    ('id-copy.html', '신분증 사본 안전하게 보내는 법', '신분증·통장 사본을 보낼 때 가려야 할 곳, 워터마크 넣는 법, 보내고 난 뒤 할 일을 정리했어요.', '''
<p>중고거래, 아르바이트 서류, 계좌 개설… 신분증 사본을 보낼 일은 생각보다 많아요. 사본이 엉뚱한 데 쓰이지 않게 세 가지만 지키세요.</p>
<h2>1. 필요 없는 곳은 가리기</h2>
<ul><li><b>주민등록번호 뒷자리</b> — 생년월일과 성별만 필요하다면 뒷자리 첫 숫자 이후는 가리세요.</li>
<li><b>운전면허 번호·발급 번호</b> — 확인용이 아니라면 가리세요.</li>
<li><b>주소</b> — 받는 쪽이 주소를 꼭 요구하지 않는다면 가려도 돼요.</li>
<li>모자이크보다 <b>검정 칠</b>이 안전해요. 모자이크는 흐릿하게 읽힐 수 있어요.</li></ul>
<div class="note">받는 곳이 "가리지 않은 사본"을 꼭 요구한다면, 왜 필요한지 먼저 물어보세요. 공공기관·금융기관은 대부분 이유를 안내해 줘요.</div>
<h2>2. "제출용" 워터마크 넣기</h2>
<p>"○○은행 계좌 개설용 · 2026.12.5"처럼 <b>받는 곳과 날짜</b>를 사진 위에 비스듬히 적어 두면, 사본이 새어 나가도 다른 곳에 쓰기 어려워요.</p>
<h2>3. 보내고 나서</h2>
<ul><li>메신저로 보냈다면 대화방에서 사진을 지우세요(상대방 쪽은 남을 수 있어요).</li>
<li>휴대폰 갤러리에 남은 사본도 정리하세요.</li>
<li>신분증을 잃어버렸거나 사본이 유출된 것 같다면 정부24·각 발급기관에서 분실 신고를 하세요.</li></ul>
<p><a class="btn" href="../hide.html">개인정보 가리러 가기</a></p>'''),
    ('print-4x6.html', '증명사진 편의점·사진관에서 싸게 인화하는 법', '직접 맞춘 증명사진을 4×6 인화지 한 장에 여러 장 넣어 편의점·사진관 인화기로 뽑는 방법이에요.', '''
<p>증명사진 파일이 이미 있다면, 사진관 촬영 대신 <b>4×6(10×15cm) 인화 한 장</b>으로 여러 장을 얻을 수 있어요. 3.5×4.5 크기는 한 장에 6장이 들어가요.</p>
<h2>1. 인화용 파일 만들기</h2>
<p>증명사진 도구에서 규격을 맞춘 뒤 <b>"인화용 4×6 저장"</b>을 누르세요. 300DPI, 4×6인치 크기에 사진이 실제 크기대로 배치되고 자를 선이 연하게 그려져요.</p>
<h2>2. 인화하기</h2>
<ul><li>편의점·사진관·대형마트의 셀프 인화기에서 <b>4×6(4R)</b> 크기를 고르세요.</li>
<li>"사진 크기에 맞춤", "꽉 채우기"처럼 <b>잘라 내는 설정은 끄세요</b>. 잘리면 실제 크기가 달라져요.</li>
<li>휴대폰에서 바로 보내거나 USB에 담아 가면 돼요.</li></ul>
<h2>3. 자르기</h2>
<p>회색 선을 따라 자르세요. 자를 대고 칼로 자르면 훨씬 깔끔해요.</p>
<div class="note">여권처럼 기준이 엄격한 서류는 인화 품질·배경 때문에 반려될 수 있어요. 이력서·자격시험 원서·각종 신청서용으로 쓰기 좋아요.</div>
<p><a class="btn" href="../photo.html">증명사진 만들러 가기</a></p>'''),
]


GUIDES += [
    ('image-formats.html', 'JPG·PNG·WEBP·HEIC 차이, 언제 무엇을 쓸까', '사진 파일 형식마다 잘하는 일이 달라요. 접수·블로그·인쇄할 때 어떤 형식을 고르면 되는지 정리했어요.', '''
<p>같은 사진도 어떤 형식으로 저장하느냐에 따라 용량과 화질, 쓸 수 있는 곳이 달라져요. 자주 만나는 네 가지만 알면 충분해요.</p>
<div class="tbl"><table><tr><th>형식</th><th>잘하는 것</th><th>아쉬운 점</th><th>이럴 때</th></tr>
<tr><td>JPG</td><td>사진을 작게. 어디서나 열림</td><td>투명 배경 없음. 다시 저장할수록 조금씩 흐려짐</td><td>원서 접수, 이메일, 카톡</td></tr>
<tr><td>PNG</td><td>글자·선이 또렷함. 투명 배경</td><td>사진은 용량이 큼</td><td>캡처, 서명·도장, 로고</td></tr>
<tr><td>WEBP</td><td>JPG보다 20~30% 작음. 투명도 됨</td><td>오래된 프로그램·일부 접수 사이트에서 안 받음</td><td>블로그, 홈페이지</td></tr>
<tr><td>HEIC</td><td>아이폰 기본. 작고 화질 좋음</td><td>윈도·많은 사이트에서 안 열림</td><td>아이폰 안에서 보관</td></tr></table></div>
<h2>접수 사이트가 "JPG만"이라고 할 때</h2>
<p>PNG나 WEBP를 JPG로 바꾸면 돼요. 투명한 부분은 흰색으로 채워져요. 아이폰 HEIC는 사진 앱에서 공유할 때 "가장 호환성 높은" 형식을 고르거나, 설정 → 카메라 → 포맷에서 "높은 호환성"을 고르면 처음부터 JPG로 찍혀요.</p>
<h2>JPG를 여러 번 저장하면 왜 흐려질까</h2>
<p>JPG는 사람 눈에 덜 띄는 정보를 버려서 용량을 줄이는 방식이에요. 저장할 때마다 조금씩 더 버리기 때문에, 편집할 때는 원본에서 한 번에 작업하고 마지막에만 JPG로 저장하는 게 좋아요.</p>
<p><a class="btn" href="../resize.html">형식 바꾸러 가기</a></p>'''),
    ('dpi-pixel.html', '픽셀·DPI·cm, 사진 크기 단위 한 번에 이해하기', '"413×531픽셀", "300DPI", "3.5×4.5cm"가 서로 어떻게 이어지는지 계산법과 함께 설명해요.', '''
<p>화면 속 사진은 <b>픽셀</b>(작은 점)의 개수로 크기를 말하고, 종이에 뽑은 사진은 <b>cm</b>로 말해요. 둘을 이어 주는 숫자가 <b>DPI</b>(1인치, 약 2.54cm 안에 점을 몇 개 찍느냐)예요.</p>
<h2>계산법</h2>
<ul><li>픽셀 = cm ÷ 2.54 × DPI</li><li>cm = 픽셀 ÷ DPI × 2.54</li></ul>
<p>3.5cm를 300DPI로 뽑으려면 3.5 ÷ 2.54 × 300 ≈ 413픽셀이 필요해요. 그래서 3.5×4.5cm 증명사진 파일은 보통 413×531픽셀이에요.</p>
<h2>DPI만 바꾸면 사진이 선명해질까</h2>
<p>아니요. DPI는 "이 사진을 몇 cm로 뽑을지"를 적어 둔 메모에 가까워요. 픽셀 수가 그대로면 담긴 정보도 그대로라서, DPI 숫자만 키우면 인쇄 크기가 작아질 뿐 더 선명해지지 않아요.</p>
<h2>접수 사이트가 해상도를 볼 때</h2>
<p>일부 사이트는 파일에 적힌 DPI 값이나 최소 픽셀을 확인해요. Ready2Send 증명사진 도구는 고른 DPI를 파일에 함께 기록해서, 사이트와 인화기가 크기를 바르게 읽을 수 있게 해요.</p>
<p><a class="btn" href="../photo.html">증명사진 규격 맞추러 가기</a></p>'''),
    ('photo-location.html', '사진에 남은 위치 정보(EXIF), 올리기 전에 지우는 법', '휴대폰 사진에는 찍은 장소의 좌표가 들어 있을 수 있어요. 확인하는 법과 지우는 법, 앞으로 안 남게 하는 설정을 정리했어요.', '''
<p>휴대폰으로 찍은 사진 파일에는 사진 말고도 <b>EXIF</b>라는 정보가 함께 저장돼요. 찍은 날짜와 시간, 휴대폰 기종, 그리고 위치 기능이 켜져 있으면 <b>찍은 곳의 위도·경도</b>까지 들어가요.</p>
<h2>왜 조심해야 할까</h2>
<p>집에서 찍은 중고거래 사진, 아이 사진을 원본 파일 그대로 올리면, 파일을 내려받은 사람이 좌표로 대략의 장소를 알 수 있어요. 많은 SNS는 올릴 때 이 정보를 지우지만, 파일 첨부·원본 전송·일부 카페와 블로그는 그대로 남기는 경우가 있어요.</p>
<h2>확인하고 지우기</h2>
<ol><li>사진 위치 정보 도구에 사진을 넣으면 위치·날짜·기기가 표로 나와요.</li><li>"숨은 정보 모두 지우기"를 누르면 정보를 뺀 사진을 받아요.</li><li>올릴 때는 새로 받은 사진을 쓰세요.</li></ol>
<h2>앞으로 안 남게 하려면</h2>
<ul><li><b>아이폰</b>: 설정 → 개인정보 보호 및 보안 → 위치 서비스 → 카메라 → "안 함"</li><li><b>갤럭시</b>: 카메라 앱 → 설정 → "위치 태그" 끄기</li></ul>
<p>메뉴 이름은 휴대폰 버전에 따라 조금 다를 수 있어요.</p>
<p><a class="btn" href="../exif.html">위치 정보 확인하러 가기</a></p>'''),
    ('e-signature.html', '서명 이미지·도장 이미지, 어디에 쓰고 어디엔 못 쓸까', '손글씨 서명을 이미지로 만들어 문서에 붙이는 법과, 쓸 수 있는 곳·쓰면 안 되는 곳을 정리했어요.', '''
<p>견적서, 영수증, 동의서처럼 PDF나 한글 문서로 주고받는 서류에 손글씨 서명이나 이름 도장을 붙이고 싶을 때가 많아요. 서명·도장을 <b>배경이 투명한 PNG</b>로 만들어 두면 문서 위에 자연스럽게 올릴 수 있어요.</p>
<h2>문서에 붙이는 법</h2>
<ul><li><b>한글</b>: 입력 → 그림 → 서명 파일 선택 → 그림 속성에서 "글 앞으로"</li><li><b>워드</b>: 삽입 → 그림 → 레이아웃 옵션 "텍스트 앞"</li><li><b>PDF</b>: PDF 편집기의 "이미지 추가"나 "서명" 기능에서 PNG 불러오기</li></ul>
<h2>쓸 수 있는 곳</h2>
<p>회사 내부 결재, 거래처와 주고받는 견적서·거래명세서, 학교·학원 동의서처럼 <b>상대방이 이미지 서명을 받아 주는 경우</b>에 흔히 써요.</p>
<h2>못 쓰거나 조심할 곳</h2>
<ul><li><b>인감이 필요한 서류</b>: 인감은 주민센터에 등록한 실물 도장이어야 해요.</li><li><b>공인 전자서명·본인 인증이 필요한 곳</b>: 은행·관공서 전자 계약은 별도의 인증 절차를 거쳐요.</li><li>서명 이미지 파일은 남에게 넘어가면 악용될 수 있어요. 보낸 문서는 PDF로 고정해서 보내고, 서명 파일 자체는 함부로 보내지 마세요.</li></ul>
<p>법적 효력은 문서 종류와 당사자 사이의 합의에 따라 달라요. 중요한 계약은 상대방이나 전문가에게 확인하세요.</p>
<p><a class="btn" href="../sign.html">서명 만들기</a> <a class="btn ghost" href="../stamp.html">도장 만들기</a></p>'''),
    ('resume-length.html', '자기소개서 글자 수, 공백 포함일까 바이트일까', '채용 사이트마다 다른 글자 수 세는 법과, 제한에 딱 맞추는 요령을 정리했어요.', '''
<p>"1,000자 이내"라는 자기소개서 문항을 보면 공백을 세는지, 줄바꿈은 어떻게 치는지 헷갈려요. 대부분의 채용 사이트는 <b>공백 포함</b>으로 세지만, 일부는 <b>바이트</b>로 세요.</p>
<h2>세는 방법별 차이</h2>
<div class="tbl"><table><tr><th>기준</th><th>한글 한 자</th><th>영문·숫자·공백</th></tr>
<tr><td>공백 포함</td><td>1</td><td>1</td></tr><tr><td>공백 제외</td><td>1</td><td>공백은 0</td></tr>
<tr><td>바이트(한글 2)</td><td>2</td><td>1</td></tr><tr><td>바이트(UTF-8)</td><td>3</td><td>1</td></tr></table></div>
<p>같은 글이라도 "2,000바이트"는 한글로 1,000자 안팎, UTF-8 기준이면 700자 안팎밖에 안 돼요. 문항 옆 글자 수 표시나 안내문을 꼭 확인하세요.</p>
<h2>제한에 맞추는 요령</h2>
<ul><li>제한의 90~95%를 채우면 성의 있어 보이면서도 넘칠 걱정이 없어요.</li><li>줄바꿈을 글자로 세는 사이트가 있어서, 붙여 넣은 뒤 사이트의 숫자를 마지막으로 확인하세요.</li><li>워드나 한글에서 복사하면 따옴표 모양(“ ”)이 바뀌어 글자가 깨지는 경우가 있어요. 글자 수 도구의 "따옴표 통일"로 정리할 수 있어요.</li></ul>
<p><a class="btn" href="../count.html">글자 수 세러 가기</a></p>'''),
    ('scan-tips.html', '휴대폰으로 서류 깔끔하게 찍는 법 5가지', '스캐너 없이 휴대폰으로 계약서·증명서를 찍어 보낼 때 잘 나오게 하는 요령이에요.', '''
<p>요즘은 서류를 스캐너 대신 휴대폰으로 찍어 보내는 일이 많아요. 몇 가지만 지켜도 받는 쪽에서 읽기 쉬운 "스캔본"이 돼요.</p>
<ol><li><b>어두운 바탕에 놓기</b> — 흰 종이를 짙은 책상 위에 두면 종이 모서리를 찾기 쉬워요.</li>
<li><b>그림자 피하기</b> — 천장 조명 바로 아래에서 찍으면 휴대폰 그림자가 생겨요. 창가의 고른 빛이 가장 좋아요.</li>
<li><b>위에서 수평으로</b> — 너무 비스듬하면 펴도 글자가 늘어나 보여요. 가능한 한 종이와 평행하게 찍으세요.</li>
<li><b>네 모서리가 다 보이게</b> — 모서리가 잘리면 반듯하게 펼 수 없어요.</li>
<li><b>플래시는 끄기</b> — 코팅지·광택지는 플래시 빛이 반사돼 글자가 지워져 보여요.</li></ol>
<h2>찍은 뒤에는</h2>
<p>서류 스캔 도구로 네 모서리를 맞춰 펴고 "선명하게"를 고르면 종이 바탕이 하얗게 정리돼요. 여러 장이면 사진 → PDF로 묶어 보내면 받는 사람이 보기 편해요. 주민번호처럼 필요 없는 정보는 개인정보 가리기로 먼저 가리세요.</p>
<p><a class="btn" href="../scan.html">서류 스캔하러 가기</a></p>'''),
    ('pdf-tips.html', 'PDF 합치기·나누기·용량 줄이기 요령', '서류를 PDF 하나로 묶어 내야 할 때, 쪽 순서 정리와 용량 줄이는 방법을 정리했어요.', '''
<p>입사 서류, 장학금 신청, 보험 청구처럼 "PDF 파일 하나로 제출"하라는 곳이 많아요. 순서와 용량만 잘 맞추면 반려될 일이 줄어요.</p>
<h2>합치기 전에</h2>
<ul><li>제출 안내에 적힌 <b>서류 순서</b>대로 쪽을 정리하세요. 합치기 도구에서 ↑ 단추로 쪽을 옮길 수 있어요.</li><li>옆으로 누운 쪽은 ↻로 바로 세우세요. 받는 쪽에서 고개를 돌려 읽지 않아도 돼요.</li><li>필요 없는 빈 쪽은 ✕로 빼세요.</li></ul>
<h2>사진이 섞여 있을 때</h2>
<p>사진으로 찍은 서류는 먼저 사진 → PDF로 PDF를 만든 뒤, 다른 PDF와 함께 합치면 돼요.</p>
<h2>용량이 너무 클 때</h2>
<p>PDF 용량은 대부분 안에 든 사진 때문에 커져요. 사진 → PDF에서 화질을 "보통"으로 고르거나, 사진 용량 줄이기를 먼저 거친 뒤 PDF로 만들면 크게 줄어요.</p>
<p><a class="btn" href="../pdfedit.html">PDF 합치러 가기</a></p>'''),
    ('age-law.html', '만 나이 통일, 무엇이 바뀌었나', '2023년 6월부터 나이 세는 법이 만 나이로 통일됐어요. 달라진 점과 예외를 쉽게 정리했어요.', '''
<p>2023년 6월 28일부터 행정·민사 분야의 나이는 원칙적으로 <b>만 나이</b>로 세요. 법령, 계약서, 공문서에 나이가 나오면 특별한 규정이 없는 한 만 나이로 해석해요.</p>
<h2>세 가지 나이</h2>
<ul><li><b>만 나이</b>: 태어난 날 0살, 생일마다 한 살씩</li><li><b>연 나이</b>: 현재 연도 − 출생 연도 (생일과 상관없이 1월 1일에 한 살)</li><li><b>세는 나이</b>: 태어나자마자 1살, 해가 바뀌면 한 살 (예전에 일상에서 쓰던 방식)</li></ul>
<h2>예외로 연 나이를 쓰는 곳</h2>
<p>병역, 청소년 보호(술·담배 구매 나이) 등 일부 법은 따로 정한 기준에 따라 연 나이를 써요. 정확한 기준이 필요하면 해당 기관의 안내를 확인하세요.</p>
<h2>헷갈릴 때</h2>
<p>만 나이 계산기에 생년월일만 넣으면 만 나이·연 나이·세는 나이를 한 번에 보여 줘요.</p>
<p><a class="btn" href="../date.html">만 나이 계산하러 가기</a></p>'''),
]


exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'content.py'), encoding='utf-8').read())
def _more(f, body):
    x = GUIDE_MORE.get(f)
    if not x:
        return body
    i = body.rfind('<p><a class="btn')
    return body[:i] + x + body[i:] if i >= 0 else body + x
GUIDES = [(f, t, d, _more(f, b)) for f, t, d, b in GUIDES] + NEW_GUIDES


def build_guides():
    cards = ''.join(f'<a class="tool" href="{f}"><h3>{t}</h3><p>{d}</p></a>' for f, t, d, _ in GUIDES)
    layout('guide/index.html', '안내 — Ready2Send', '증명사진 규격, 신분증 사본 안전하게 보내는 법, 증명사진 인화하는 법 안내.',
           f'<section class="band"><div class="wrap"><h1>안내</h1><p class="mut" style="margin-top:8px">사진·서류 보내기 전에 알아 두면 좋은 것들.</p><div class="tools">{cards}</div></div></section>')
    for f, t, d, body in GUIDES:
        ld = {"@context": "https://schema.org", "@type": "Article", "headline": t, "description": d, "dateModified": TODAY, "inLanguage": "ko"}
        layout(f'guide/{f}', f'{t} — Ready2Send', d, f'<section class="band"><div class="wrap prose"><p class="small"><a href="./">안내</a></p><h1>{t}</h1><p class="mut" style="margin-top:8px">{d}</p>{body}</div></section>', ld=[ld])


def build_info():
    mail, owner, name = S.get('email', ''), S.get('owner', ''), S['name']
    m = f'<a href="mailto:{html.escape(mail)}">{html.escape(mail)}</a>' if mail else '(문의 이메일 미등록)'
    pages = {
        'about.html': ('소개', f'''<p>{name}는 원서·서류를 낼 때마다 부딪히는 "사진 규격", "용량 제한", "신분증 사본", "PDF 하나로 제출" 같은 문제를 한곳에서 해결하려고 만든 무료 도구 모음입니다. 지금 {len(TOOLS)}가지 도구와 {len(GUIDES)}편의 안내 글이 있어요.</p>
<h2>원칙 세 가지</h2>
<ol><li><b>파일을 서버로 보내지 않습니다.</b> 사진·PDF·글은 모두 이용자의 브라우저 안에서 처리되고, 운영자는 파일을 받거나 저장하는 서버를 두지 않습니다. 페이지를 연 뒤 인터넷을 끊어도 도구가 그대로 작동하는 것으로 확인할 수 있어요.</li>
<li><b>회원가입·설치가 없습니다.</b> 휴대폰과 컴퓨터 브라우저에서 바로 쓰고, 원하면 홈 화면에 추가해 앱처럼 쓸 수 있어요.</li>
<li><b>쉬운 말로 안내합니다.</b> 규격과 기준은 공개된 자료를 바탕으로 정리하되, 제출처마다 다를 수 있다는 점을 늘 함께 알려 드려요.</li></ol>
<h2>운영자</h2>
<div class="tbl"><table><tr><th style="width:8em">운영자</th><td>{html.escape(owner)} (ssayuz)</td></tr><tr><th>이메일</th><td>{m}</td></tr>
<tr><th>소스 코드</th><td><a href="https://github.com/ssayuz/ready2send" rel="noopener">github.com/ssayuz/ready2send</a></td></tr></table></div>
<p>소스 코드가 공개되어 있어, 파일을 어디로도 보내지 않는다는 점을 누구나 확인할 수 있어요. 운영비(도메인·호스팅)는 광고와 이용자 후원으로 충당합니다. 필요한 도구나 고칠 점이 있으면 <a href="contact.html">문의</a>로 알려 주세요.</p>'''+ABOUT_MORE),

        'privacy.html': ('개인정보처리방침', f'''<p>{name}(이하 "사이트")를 운영하는 {html.escape(owner)}(이하 "운영자")는 「개인정보 보호법」 등 관련 법령을 지키며, 이용자의 개인정보를 보호하기 위해 다음과 같이 개인정보처리방침을 둡니다.</p>
<p class="mut small">시행일: 2026-12-05</p>
<h2>제1조 (사진·파일·글의 처리)</h2>
<p>사이트의 모든 도구(증명사진, 용량 줄이기, 개인정보 가리기, PDF, 서명·도장, 글자 수 세기 등)는 이용자가 넣은 사진·PDF·글을 <b>이용자 기기의 브라우저 안에서만</b> 처리합니다. 이 파일과 글은 운영자의 서버를 포함해 어떤 곳으로도 전송되지 않으며, 운영자는 이를 열람·수집·저장하지 않습니다.</p>
<h2>제2조 (처리하는 개인정보 항목과 목적)</h2>
<p>사이트는 회원가입이 없으며, 도구 이용을 위해 이름·연락처 등 개인정보를 요구하지 않습니다. 다만 다음의 경우에 한해 개인정보를 처리합니다.</p>
<div class="tbl"><table><tr><th>구분</th><th>항목</th><th>목적</th><th>보유 기간</th></tr>
<tr><td>이메일 문의</td><td>이메일 주소, 이름(적은 경우), 문의 내용</td><td>문의 확인과 답변</td><td>답변 완료 후 1년 이내 파기 (분쟁이 있으면 해결 시까지)</td></tr>
<tr><td>자동 생성 정보</td><td>접속 IP, 접속 시각, 브라우저 종류 (호스팅 업체 기록)</td><td>사이트 보안·장애 대응</td><td>호스팅 업체의 보관 정책에 따름</td></tr>
<tr><td>광고 쿠키</td><td>쿠키, 광고 식별자</td><td>광고 게재·측정 (애드센스 사용 시)</td><td>이용자가 삭제하거나 쿠키 만료 시까지</td></tr></table></div>
<h2>제3조 (개인정보의 제3자 제공)</h2>
<p>운영자는 이용자의 개인정보를 제3자에게 제공하지 않습니다. 다만 법령에 따라 수사기관 등이 적법한 절차로 요청하는 경우는 예외로 합니다.</p>
<h2>제4조 (처리 위탁 및 외부 서비스)</h2>
<div class="tbl"><table><tr><th>업체</th><th>내용</th></tr>
<tr><td>GitHub, Inc. (GitHub Pages)</td><td>사이트 파일 호스팅. 접속 기록을 보안 목적으로 처리할 수 있음</td></tr>
<tr><td>Google LLC (Google Fonts)</td><td>글꼴 파일 제공. 글꼴을 내려받을 때 접속 IP가 Google에 전달될 수 있음</td></tr>
<tr><td>Google LLC (애드센스, 사용 시)</td><td>광고 게재. 쿠키를 이용해 맞춤 광고를 보여 줄 수 있음</td></tr></table></div>
<h2>제5조 (광고와 쿠키)</h2>
<p>사이트는 Google 애드센스 광고를 게재할 수 있습니다. Google을 비롯한 제3자 공급업체는 쿠키를 사용하여 이용자가 이 사이트나 다른 웹사이트를 방문한 기록을 바탕으로 광고를 게재합니다. Google은 광고 쿠키를 사용하여 이용자의 방문 기록에 근거한 광고를 게재할 수 있습니다.</p>
<p>이용자는 <a href="https://adssettings.google.com" rel="noopener">Google 광고 설정</a>에서 맞춤 광고를 끌 수 있고, <a href="https://www.aboutads.info/choices/" rel="noopener">aboutads.info</a>에서 제3자 공급업체의 맞춤 광고 쿠키를 끌 수 있습니다. 브라우저 설정에서 쿠키 저장을 거부할 수도 있으며, 이 경우에도 사이트의 도구는 모두 정상적으로 쓸 수 있습니다.</p>
<h2>제6조 (이용자 기기에 저장되는 정보)</h2>
<p>글자 수 세기 도구에 쓴 글과 링크 페이지 만들기의 초안은 다음에 이어 쓸 수 있도록 이용자 브라우저의 저장소(localStorage)에만 저장되며 운영자에게 전송되지 않습니다. "모두 지우기"를 누르거나 브라우저의 사이트 데이터를 지우면 삭제됩니다. 또한 홈 화면 추가·오프라인 사용을 위해 사이트 파일(HTML·CSS·스크립트)을 브라우저에 저장(서비스 워커 캐시)할 수 있습니다.</p>
<h2>제7조 (개인정보의 파기)</h2>
<p>보유 기간이 지나거나 처리 목적이 달성된 개인정보는 지체 없이 파기합니다. 전자 파일은 복구할 수 없는 방법으로 삭제합니다.</p>
<h2>제8조 (정보주체의 권리)</h2>
<p>이용자는 운영자가 처리하는 자신의 개인정보(문의 메일 등)에 대해 열람·정정·삭제·처리 정지를 요구할 수 있습니다. 아래 이메일로 요청하면 지체 없이 처리합니다.</p>
<h2>제9조 (안전성 확보 조치)</h2>
<p>운영자는 사진·파일을 서버로 받지 않는 구조로 사이트를 만들어 유출 위험 자체를 줄였습니다. 사이트는 HTTPS로 암호화되어 전송되며, 문의 메일은 운영자만 열람합니다.</p>
<h2>제10조 (개인정보 보호책임자)</h2>
<div class="tbl"><table><tr><th style="width:8em">성명</th><td>{html.escape(owner)}</td></tr><tr><th>직위</th><td>운영자</td></tr><tr><th>이메일</th><td>{m}</td></tr></table></div>
<p>개인정보 침해에 대한 신고나 상담은 개인정보침해신고센터(privacy.kisa.or.kr, 국번 없이 118), 개인정보분쟁조정위원회(www.kopico.go.kr, 1833-6972)에도 문의할 수 있습니다.</p>
<h2>제11조 (방침의 변경)</h2>
<p>이 방침이 바뀌면 시행 7일 전부터 이 페이지에 알립니다.</p>'''),

        'terms.html': ('이용약관', f'''<p class="mut small">시행일: 2026-12-05</p>
<h2>제1조 (목적)</h2><p>이 약관은 {html.escape(owner)}(이하 "운영자")가 운영하는 {name}(이하 "사이트")의 이용 조건과 절차, 운영자와 이용자의 권리·의무를 정합니다.</p>
<h2>제2조 (서비스 내용)</h2><p>사이트는 증명사진 규격 맞추기, 사진 용량·크기 바꾸기, 개인정보 가리기, PDF 만들기·합치기·나누기, 전자서명·도장 이미지, QR 코드, 글자 수 세기, 날짜 계산 등 도구와 관련 안내 글을 무료로 제공합니다. 모든 파일 처리는 이용자 기기의 브라우저 안에서 이루어집니다.</p>
<h2>제3조 (약관의 효력과 변경)</h2><p>이 약관은 사이트에 게시함으로써 효력이 생깁니다. 운영자는 관련 법령을 어기지 않는 범위에서 약관을 바꿀 수 있으며, 바뀐 약관은 시행 7일 전부터 이 페이지에 알립니다.</p>
<h2>제4조 (이용자의 의무)</h2>
<p>이용자는 다음 행위를 해서는 안 됩니다.</p>
<ol><li>타인의 사진·신분증·서류를 당사자의 동의 없이 편집하거나 사용하는 행위</li>
<li>공문서·사문서·신분증·도장·서명을 위조·변조하거나 이를 돕는 행위</li>
<li>만든 도장·서명 이미지를 본인이 아닌 사람의 것으로 쓰거나, 인감 등 법적 효력이 필요한 곳에 속여 쓰는 행위</li>
<li>사이트의 정상적인 운영을 방해하는 행위</li></ol>
<h2>제5조 (결과물과 책임)</h2>
<p>도구로 만든 결과물의 권리와 사용 책임은 이용자에게 있습니다. 증명사진 규격, 글자 수 기준, 나이 계산 기준 등 안내 정보는 일반적인 기준이며 실제 제출처의 기준과 다를 수 있으므로, 제출 전 반드시 제출처의 공고·안내를 확인해야 합니다.</p>
<p>운영자는 무료로 제공하는 서비스와 관련하여 고의 또는 중대한 과실이 없는 한, 결과물의 반려·오류·데이터 손실 등으로 생긴 손해에 대해 책임을 지지 않습니다. 이용자는 원본 파일을 따로 보관해야 합니다.</p>
<h2>제6조 (서비스의 변경·중단)</h2><p>운영자는 사이트의 도구와 내용을 바꾸거나, 운영상·기술상 필요에 따라 서비스를 중단할 수 있습니다.</p>
<h2>제7조 (광고)</h2><p>사이트에는 운영비 마련을 위해 광고가 게재될 수 있습니다. 광고를 통해 이루어지는 거래는 이용자와 광고주 사이의 일이며, 운영자는 이에 관여하지 않습니다.</p>
<h2>제7조의2 (이용자가 만든 링크 페이지)</h2><p>"내 링크 페이지 만들기"로 만든 페이지의 내용은 운영자 서버에 저장되지 않고 링크 주소 안에 담기며, 그 내용에 대한 책임은 페이지를 만든 이용자에게 있습니다. 이용자는 다른 사람·기관을 사칭하거나, 개인정보·금융정보를 속여 얻으려 하거나, 불법 정보·음란물·저작권 침해물로 연결하는 페이지를 만들어서는 안 됩니다. 운영자는 신고를 받거나 이런 페이지를 알게 되면 미리 알리지 않고 해당 페이지가 사이트 주소로 열리지 않도록 차단할 수 있습니다. 링크 페이지 아래의 "Ready2Send로 만들기" 안내 문구는 무료 제공 조건이므로 사이트 주소로 여는 페이지에서는 뺄 수 없습니다.</p>
<h2>제8조 (저작권)</h2><p>사이트의 글·디자인·코드에 대한 권리는 운영자에게 있습니다. 소스 코드는 GitHub에 공개되어 있으며, 사이트에 포함된 외부 라이브러리(pdf-lib 등)는 각 라이선스를 따릅니다.</p>
<h2>제9조 (분쟁 해결)</h2><p>이 약관과 관련한 분쟁은 대한민국 법을 따르며, 분쟁이 생기면 운영자와 이용자가 성실히 협의하여 해결합니다.</p>
<h2>문의</h2><p>약관에 대한 문의: {m}</p>'''),

        'contact.html': ('문의', f'''<p>오류 제보, 필요한 도구·규격 추가 요청, 광고·제휴 문의를 받습니다.</p>
<div class="tbl"><table><tr><th style="width:8em">운영자</th><td>{html.escape(owner)}</td></tr>
<tr><th>이메일</th><td>{m}</td></tr>
<tr><th>GitHub 이슈</th><td><a href="https://github.com/ssayuz/ready2send/issues" rel="noopener">github.com/ssayuz/ready2send/issues</a> <span class="mut small">(공개 게시판이라 개인정보는 쓰지 마세요)</span></td></tr></table></div>
<h2>이렇게 보내 주시면 빨리 해결돼요</h2>
<ul><li>어떤 도구에서, 무엇을 하다가, 어떤 문제가 생겼는지</li><li>쓰는 기기와 브라우저 (예: 아이폰 사파리, 갤럭시 크롬, 윈도 엣지)</li><li>새 규격 요청이라면 제출처와 안내 문구 (예: "○○시험 원서 사진, 200KB 이하 413×531")</li></ul>
<p class="note"><b>사진·신분증·서류 파일은 보내지 마세요.</b> 문제를 확인하는 데 실제 개인 파일은 필요하지 않아요.</p>
<p>보통 일주일 안에 답장하거나 고쳐 둡니다.</p>'''+CONTACT_MORE),
    }
    for f, (t, b) in pages.items():
        layout(f, f'{t} — Ready2Send', f"{S['name']} {t}", f'<section class="band"><div class="wrap prose"><h1>{t}</h1><div style="margin-top:16px">{b}</div></div></section>')


def build_meta():
    cfg = {k: S.get(k) for k in ('adsenseClient', 'adsenseSlots')}
    open(os.path.join(ROOT, 'js', 'config.js'), 'w', encoding='utf-8', newline='\n').write(f'window.TT_CONFIG={json.dumps(cfg, ensure_ascii=False)};\n')
    pri = lambda p: '1.0' if p == 'index.html' else '0.9' if any(t[0] == p for t in TOOLS) else '0.6'
    sm = ''.join(f'<url><loc>{URL}/{p.replace("index.html", "")}</loc><lastmod>{TODAY}</lastmod><priority>{pri(p)}</priority></url>' for p in PAGES)
    open(os.path.join(ROOT, 'sitemap.xml'), 'w', encoding='utf-8').write(f'<?xml version="1.0" encoding="UTF-8"?><urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">{sm}</urlset>\n')
    host = URL.split('://', 1)[-1]
    cname = os.path.join(ROOT, 'CNAME')
    if '/' not in host and not host.endswith(('example.com', 'github.io')):  # GitHub Pages 사용자 도메인
        open(cname, 'w', encoding='utf-8').write(host + '\n')
    elif os.path.exists(cname):
        os.remove(cname)
    open(os.path.join(ROOT, '.nojekyll'), 'w').close()
    open(os.path.join(ROOT, 'robots.txt'), 'w', encoding='utf-8').write(f'User-agent: *\nAllow: /\nSitemap: {URL}/sitemap.xml\n')
    pub = S.get('adsenseClient', '').replace('ca-', '')
    open(os.path.join(ROOT, 'ads.txt'), 'w', encoding='utf-8').write(f'google.com, {pub}, DIRECT, f08c47fec0942fa0\n' if pub else '# 애드센스 승인 후 site.json에 adsenseClient를 넣고 build하면 채워집니다\n')
    man = {"name": S['name'], "short_name": S['name'], "description": S['tagline'], "start_url": "./", "display": "standalone",
           "background_color": "#ffffff", "theme_color": "#d63d1a", "lang": "ko", "icons": [{"src": "icon.svg", "sizes": "any", "type": "image/svg+xml"}]}
    open(os.path.join(ROOT, 'manifest.webmanifest'), 'w', encoding='utf-8').write(json.dumps(man, ensure_ascii=False, indent=1))
    files = ['./'] + PAGES + ['css/app.css', 'js/config.js', 'js/common.js', 'icon.svg'] + [f'js/{t[0].replace(".html", ".js")}' for t in TOOLS] + ['js/qrgen.js', 'js/vendor/pdf-lib.min.js', 'js/linkpage.js', 'js/me.js', 'me.html']
    sw = f'''const V='r2s-{TODAY}';const F={json.dumps(files)};
self.addEventListener('install',e=>{{e.waitUntil(caches.open(V).then(c=>c.addAll(F)).then(()=>self.skipWaiting()))}});
self.addEventListener('activate',e=>{{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))}});
self.addEventListener('fetch',e=>{{const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
e.respondWith(fetch(r).then(res=>{{const c=res.clone();caches.open(V).then(x=>x.put(r,c));return res}}).catch(()=>caches.match(r,{{ignoreSearch:true}})))}});
'''
    open(os.path.join(ROOT, 'sw.js'), 'w', encoding='utf-8', newline='\n').write(sw)
    open(os.path.join(ROOT, 'icon.svg'), 'w', encoding='utf-8').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#d63d1a"/><path d="M20 46V18h13a9 9 0 0 1 0 18H20m13 0 11 10" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')


HOWTO = {
    'photo.html': (['사진을 끌어다 놓거나 눌러서 골라요. 휴대폰이면 앨범에서 바로 고르면 돼요.', '규격을 골라요. 접수처 안내에 픽셀이 적혀 있으면 "직접 입력"에서 픽셀로 넣어요.', '사진을 끌어서 옮기고 확대해 노란 선에 정수리, 노란 띠 안에 턱이 오게 맞춰요.', '용량 제한이 있으면 고르고 "사진 저장"을 눌러요. 인화할 거면 "인화용 4×6 저장"을 눌러요.'],
                   ['증명사진 규격은 "종이 크기(cm)"와 "파일 크기(픽셀)" 두 가지로 말해요. 종이 크기를 픽셀로 바꿀 때 쓰는 숫자가 해상도(DPI)이고, 인화·접수용은 보통 300DPI를 써요. 3.5×4.5cm를 300DPI로 만들면 413×531픽셀이에요.',
                    '저장한 JPG에는 해상도 값(DPI)도 함께 기록돼요. 그래서 인화기나 접수 사이트가 사진의 실제 크기를 바르게 읽어요. 여권처럼 기준이 엄격한 서류는 배경·표정·조명까지 보므로, 이 도구로는 크기만 맞추고 사진은 기준에 맞게 찍은 것을 쓰세요.']),
    'shrink.html': (['줄일 사진을 여러 장 한꺼번에 넣어요.', '"원서 접수 200KB"처럼 빠른 선택을 누르거나, 목표 용량과 긴 쪽 픽셀을 직접 정해요.', '목록에서 줄어든 용량을 확인하고 하나씩 받거나 "모두 저장"으로 zip 하나에 받아요.'],
                    ['사진 용량은 픽셀 수와 압축 정도로 정해져요. 이 도구는 먼저 화질(압축)을 조금씩 낮춰 목표 용량 아래가 되는 가장 좋은 화질을 찾고, 그래도 크면 크기를 15%씩 줄여 다시 찾아요.',
                     '휴대폰 사진에는 찍은 위치(GPS)가 들어 있는 경우가 많아요. 여기서 새로 저장한 사진에는 이런 숨은 정보가 남지 않아요. 원본 사진을 그대로 올리기 전에 한 번 거치면 안전해요.']),
    'resize.html': (['사진을 넣어요. 여러 장도 돼요.', '바꾸는 방법(가로 픽셀, 긴 쪽 픽셀, 가로×세로, 퍼센트)을 고르고 숫자를 넣어요.', '저장할 형식(JPG·PNG·WEBP)과 화질을 고른 뒤 "바꾼 설정으로 다시 만들기"를 눌러요.', '하나씩 받거나 "모두 저장"으로 한 번에 받아요.'],
                    ['JPG는 사진에, PNG는 글자·도표·투명 배경에, WEBP는 웹에 올릴 때 가장 작아요. 가로×세로를 정확히 맞출 때 원래 비율과 다르면 "꽉 채우고 자르기", "다 보이게 넣고 여백 채우기", "늘리기" 중에서 고를 수 있어요.']),
    'crop.html': (['사진을 넣어요.', '비율(자유, 1:1, 4:3, 16:9, 3:4 등)을 골라요.', '네 모서리의 노란 점을 끌어 크기를 정하고, 안쪽을 끌어 위치를 옮겨요. 빈 곳을 끌면 새로 그려요.', '필요하면 돌리기·뒤집기를 누르고 저장해요.'],
                  ['인스타그램 피드는 1:1이나 4:5, 유튜브 썸네일은 16:9, 증명사진은 3:4 비율이 흔해요. 자른 사진은 원본 화질 그대로 잘라서 저장돼요.']),
    'merge.html': (['붙일 사진을 순서대로 넣어요. ↑ 단추로 순서를 바꿀 수 있어요.', '세로·가로·바둑판 중 하나를 골라요.', '결과 너비와 간격, 색을 정하고 저장해요.'],
                   ['대화 캡처 여러 장을 한 장으로 보낼 때는 세로 + 간격 없음, 비교 사진은 가로, 여러 장을 한눈에 보여 줄 때는 바둑판이 좋아요. 결과가 너무 길면 자동으로 줄여서 12,000픽셀을 넘지 않게 해요.']),
    'mark.html': (['워터마크를 넣을 사진을 여러 장 넣어요.', '글자(가게 이름, 블로그 주소)를 쓰거나 로고 그림을 골라요.', '위치(아홉 군데 또는 바둑판), 크기, 진하기를 정해요. 첫 사진에서 미리 볼 수 있어요.', '"모두 넣고 저장"을 누르면 zip 하나로 받아요.'],
                  ['중고거래·쇼핑몰 사진은 오른쪽 아래, 무단 사용을 막고 싶은 사진은 바둑판이 효과적이에요. 로고는 배경이 투명한 PNG가 가장 깔끔해요.']),
    'scan.html': (['종이를 어두운 책상 위에 놓고, 그림자가 지지 않게 위에서 찍은 사진을 넣어요.', '노란 점 네 개가 종이 모서리에 맞는지 보고, 어긋나면 끌어서 맞춰요.', '결과 모양(선명하게·흑백·원래 색)을 고르고 "반듯하게 펴기"를 눌러요.', '저장한 뒤 여러 장이면 사진 → PDF에서 묶어요.'],
                  ['비스듬히 찍은 사진은 원근 때문에 위아래 폭이 달라 보여요. 네 모서리를 기준으로 사다리꼴을 직사각형으로 되돌리고, 사진의 큰 밝기 변화(그림자·조명)를 계산해 나눠서 종이 바탕을 하얗게 만들어요. 스캔 앱을 깔지 않아도 되고, 계약서 같은 서류 사진이 어디에도 올라가지 않아요.']),
    'hide.html': (['신분증·통장·서류 사진을 넣어요.', '가릴 곳을 끌어서 상자로 칠해요. 검정 칠이 가장 안전해요.', '"○○ 제출용" 워터마크 문구를 쓰고 날짜를 붙여요.', '저장한 사진을 보내요.'],
                  ['사본을 받는 곳은 보통 이름과 생년월일만 확인하면 돼요. 주민번호 뒷자리, 발급 번호, 필요 없는 주소는 가려도 되는 경우가 많아요. 다만 꼭 원본 그대로를 요구하는 곳(금융기관 등)도 있으니 받는 곳의 안내를 따르세요.']),
    'pdf.html': (['PDF로 묶을 사진을 순서대로 넣어요.', '↑로 순서를, ↻로 방향을 바로잡아요.', '종이 크기, 한 쪽에 몇 장, 여백, 화질을 고르고 "PDF 만들기"를 눌러요.'],
                 ['"한 쪽에 2장"을 고르면 신분증 앞면·뒷면이 A4 한 장 위아래로 들어가요. 화질 "보통"은 이메일·접수용, "높음"은 인쇄용이에요.']),
    'pdfedit.html': (['합치거나 나눌 PDF를 넣어요. 여러 개를 넣으면 넣은 순서대로 쪽이 이어져요.', '목록에서 ↑로 쪽 순서를 바꾸고, ↻로 돌리고, ✕로 필요 없는 쪽을 빼요.', '"PDF 하나로 합치기", "쪽마다 나누기", "원하는 쪽만 뽑기" 중에서 골라요.'],
                     ['원하는 쪽만 뽑을 때는 "1-3,5,8"처럼 써요. 쪽 번호는 지금 목록에 보이는 순서예요. 비밀번호가 걸린 PDF는 열 수 없어요. 처리는 모두 브라우저 안에서 해서 회사 서류도 밖으로 나가지 않아요.']),
    'sign.html': (['서명 칸에 손가락이나 마우스로 서명해요. 점선 위에 크게 쓰면 깔끔해요.', '펜 색과 굵기를 고르고, 마음에 안 들면 되돌리기를 눌러요.', '종이에 쓴 서명이 있으면 "서명 사진 가져오기"로 넣고 배경 지우는 정도를 맞춰요.', '투명 PNG로 저장해서 문서에 붙여요.'],
                  ['투명 PNG는 배경이 없어서 문서 위에 올리면 서명 글씨만 보여요. 한글·워드에서는 그림으로 넣은 뒤 "글 앞으로"를 고르면 원하는 자리에 놓을 수 있어요.']),
    'stamp.html': (['이름(1~4자)을 넣어요. 필요하면 "인"을 붙여요.', '모양(원형·타원·사각)과 글씨(명조·굵은 고딕·붓글씨)를 골라요.', '색, 테두리 굵기, 찍은 느낌을 정하고 저장해요.'],
                   ['전통 도장은 오른쪽 줄 위에서부터 읽어요. 두 글자는 위아래, 세 글자는 성이 오른쪽 한 줄, 네 글자는 오른쪽 두 칸 → 왼쪽 두 칸 순서예요. 견적서·영수증·사내 결재 같은 전자 문서에 쓰는 이미지이며, 주민센터에 등록하는 인감을 대신할 수는 없어요.']),
    'qr.html': (['링크·글, 와이파이, 전화·문자 중 무엇을 담을지 골라요.', '내용을 넣으면 바로 QR 코드가 만들어져요.', '색과 오류 복원 수준, 크기를 고르고 PNG나 SVG로 저장해요.'],
                ['오류 복원 수준이 높을수록 일부가 가려지거나 더러워져도 읽히지만 칸이 촘촘해져요. 인쇄물에는 "M" 이상, 로고를 위에 덮을 거면 "H"를 쓰세요. 색을 바꿀 때는 어두운 무늬 + 밝은 바탕을 지켜야 잘 읽혀요. 와이파이 QR을 붙여 두면 손님이 비밀번호를 치지 않고 바로 연결할 수 있어요.']),
    'exif.html': (['확인할 사진을 넣어요. 여러 장도 돼요.', '사진마다 촬영 위치, 날짜, 기기 같은 숨은 정보가 표로 나와요.', '"숨은 정보 모두 지우기"를 누르면 정보를 뺀 사진을 받아요.'],
                  ['EXIF는 사진 파일 안에 함께 저장되는 촬영 정보예요. 휴대폰 위치 기능이 켜져 있으면 집 주소 근처 좌표가 남아 있을 수 있어요. JPG는 사진 데이터는 건드리지 않고 정보 부분만 떼어 내서 화질이 그대로예요. 다만 사진 방향 정보만 있는 경우에는 사진이 돌아가지 않도록 다시 그려서 저장해요.']),
    'mask.html': (['가릴 글을 붙여 넣어요.', '주민번호·전화번호·계좌·카드·이메일 중 가릴 것을 골라요.', '가린 결과를 확인하고 "가린 글 복사"를 눌러 붙여 넣어요.'],
                  ['카페·게시판에 환불 요청이나 문의 글을 올릴 때, 메신저로 서류 내용을 옮길 때 쓰기 좋아요. 자동으로 찾는 방식이라 모양이 특이한 번호는 못 찾을 수 있으니, 보내기 전에 결과를 한 번 꼭 읽어 보세요.']),
    'count.html': (['글을 붙여 넣거나 바로 써요.', '공백 포함·제외, 바이트, 원고지 매수가 바로 나와요.', '제한 글자 수를 정하면 남은 글자를 막대로 보여 줘요.'],
                   ['채용 사이트마다 세는 방법이 달라요. 대부분 공백 포함이지만, 바이트로 세는 곳은 한글을 2바이트 또는 3바이트로 쳐요. 쓴 글은 이 브라우저에만 저장돼 다음에 열어도 이어서 쓸 수 있어요.']),
    'date.html': (['만 나이는 생년월일과 기준일을 넣어요.', 'D-day는 목표 날짜를 고르면 남은 날이 나와요.', '두 날짜 사이 기간이나 며칠 뒤 날짜도 바로 계산해요.'],
                  ['2023년 6월 28일부터 법령과 계약서의 나이는 원칙적으로 만 나이로 셉니다. 만 나이는 생일이 지나야 한 살이 늘고, 연 나이는 해가 바뀌면 늘어요. 사귄 날·입사일처럼 첫날을 1일로 세려면 "당일 포함"을 켜세요.']),
    'adjust.html': (['보정할 사진을 넣어요.', '먼저 "자동 보정"을 눌러 보고, 밝기·대비·채도·색온도를 조금씩 움직여요.', '"누르는 동안 원본"을 누르고 있으면 보정 전과 비교할 수 있어요.', '"보정한 사진 저장"을 눌러요. 원래 크기 그대로 저장돼요.'],
                    ['실내 형광등 아래서 찍은 사진은 푸르게, 백열등 아래서는 누렇게 나와요. 색온도를 반대쪽으로 옮기면 흰 종이가 하얗게 돌아와요. 중고거래 사진은 밝기 +10~20, 채도 +10 정도면 실물과 비슷하게 보여요.']),
    'pw.html': (['길이를 정해요. 중요한 계정은 16자 이상이 좋아요.', '넣을 글자 종류를 고르면 후보 다섯 개가 바로 만들어져요.', '마음에 드는 것을 "복사"해서 쓰고, 비밀번호 관리 앱에 저장해요.'],
                ['좋은 비밀번호는 길고, 사이트마다 달라야 해요. 한 곳에서 새어 나간 비밀번호로 다른 사이트에 로그인을 시도하는 공격이 흔하기 때문이에요. 외우기 어려우면 휴대폰·브라우저의 비밀번호 관리 기능에 저장하세요.']),
    'pct.html': (['필요한 계산 칸을 찾아 숫자를 넣어요.', '숫자를 바꾸면 결과가 바로 바뀌어요.'],
                 ['증감률은 (나중 값 − 처음 값) ÷ 처음 값 × 100이에요. 50% 내린 값을 원래대로 되돌리려면 50%가 아니라 100%를 올려야 하는 것처럼, 오른 비율과 내린 비율은 대칭이 아니에요.']),
    'area.html': (['㎡나 평 중 아는 쪽에 숫자를 넣으면 다른 쪽이 바로 바뀌어요.', '방 크기를 알면 가로·세로를 미터로 넣어요.', '아파트는 아래 표에서 전용면적별 평수를 확인해요.'],
                  ['1평은 사방 6자(약 1.818m) 정사각형 넓이로, 400/121㎡예요. 집 광고와 계약서에는 ㎡가 법정 단위라 함께 쓰이고, 아파트의 "34평형" 같은 말은 공용면적까지 더한 공급면적 기준이에요.']),
    'diff.html': (['왼쪽에 원래 글, 오른쪽에 고친 글을 붙여 넣어요.', '아래에 더한 곳은 초록, 지운 곳은 빨간 줄로 표시돼요.', '긴 글은 "줄 단위"로 먼저 보고, 자세히 볼 땐 "글자 단위"로 바꿔요.'],
                  ['한국어는 조사·어미가 붙어서 낱말 단위보다 글자 단위가 더 정확하게 차이를 보여 줘요. ↵ 표시는 줄바꿈이 더해지거나 지워진 곳이에요.']),
}


def howto(path):
    h = HOWTO.get(path)
    if not h:
        return ''
    steps, tips = h
    return ('<section class="band" style="padding-top:0"><div class="wrap prose"><h2>이렇게 쓰세요</h2><ol>' + ''.join(f'<li>{s}</li>' for s in steps) + '</ol>'
            '<h2>알아 두면 좋은 것</h2>' + ''.join(f'<p>{t}</p>' for t in tips) + DEEP.get(path, '') + '</div></section>')


def partner_box(path):
    """애드픽 등 제휴 링크: site.json "partners" = [{"tools": ["idphoto.html", ...] 또는 ["*"], "name", "desc", "url", "cta"}]
    링크가 있는 도구 페이지에만 추천 상자를 넣고, 수수료 안내(공정위 추천·보증 심사지침)를 꼭 붙여요."""
    items = [p for p in S.get('partners', []) if p.get('url') and (path in p.get('tools', []) or '*' in p.get('tools', []))][:3]
    if not items: return ''
    cards = ''.join(f'<a class="pcard" href="{html.escape(p["url"])}" target="_blank" rel="sponsored nofollow noopener"><b>{html.escape(p["name"])}</b><span>{html.escape(p.get("desc", ""))}</span><em>{html.escape(p.get("cta", "자세히 보기"))} →</em></a>' for p in items)
    return f'<aside class="partner" aria-label="추천 제휴 링크"><p class="small mut">추천 · 광고</p><div class="pcards">{cards}</div><p class="small mut">이 링크로 가입하거나 구매하면 Ready2Send가 일정 수수료를 받을 수 있어요. 가격은 그대로예요.</p></aside>'


def tool_page(path, title, h1, lead, work, qs, script, desc, fonts='', promise=True, note=''):
    body = f'''<section class="band"><div class="wrap">
<h1>{h1}</h1>
<p class="mut" style="margin-top:8px">{lead} {PROMISE if promise else ''}</p>
{work}{partner_box(path)}</div></section>
<section class="band" style="padding-top:0"><div class="wrap prose">{note}<h2>자주 묻는 질문</h2>{faq_html(qs)}</div></section>'''
    layout(path, title, desc, body, script if isinstance(script, list) else [script], [app_ld(h1, desc, path), faq_ld(qs)], fonts)


def build_resize():
    work = f'''<div class="work" style="margin-top:18px">
<div>{DROP.format(ic='📐', t='사진을 끌어다 놓거나 눌러서 고르기', s='여러 장 한 번에 · JPG·PNG·WEBP', multi='multiple')}<div class="list" id="list" aria-live="polite"></div></div>
<div class="panel">
<label class="f">바꾸는 방법<select id="mode"><option value="w">가로 픽셀 정하기 (비율 유지)</option><option value="long">긴 쪽 픽셀 정하기 (비율 유지)</option><option value="wh">가로×세로 정확히</option><option value="pct">퍼센트(%)로</option></select></label>
<div class="row"><label class="f" id="pw">가로(긴 쪽) 픽셀<input type="number" id="w" value="1080" min="1" step="1"></label>
<label class="f" id="ph" hidden>세로 픽셀<input type="number" id="h" value="1080" min="1" step="1"></label>
<label class="f" id="pp" hidden>퍼센트<input type="number" id="pct" value="50" min="1" max="400" step="1"></label></div>
<div id="fitw" hidden><label class="f">비율이 다를 때<select id="fit"><option value="cover">꽉 채우고 넘치는 곳 자르기</option><option value="contain">다 보이게 넣고 여백 채우기</option><option value="stretch">늘려서 맞추기</option></select></label>
<label class="small"><input type="checkbox" id="padw" checked> 여백은 흰색으로</label></div>
<label class="f" style="margin-top:10px">파일 형식<select id="fmt"><option value="image/jpeg">JPG</option><option value="image/png">PNG (투명 유지)</option><option value="image/webp">WEBP (가장 작음)</option></select></label>
<label class="f" id="qw">화질 <span class="mut" id="qv">90</span><input type="range" id="q" min="40" max="100" value="90"></label>
<div class="btns"><button type="button" class="btn wide" id="all">모두 저장</button><button type="button" class="btn ghost wide" id="redo">바꾼 설정으로 다시 만들기</button></div>
<p class="small mut" style="margin:10px 0 0">여러 장은 zip 하나로 저장돼요.</p></div></div>'''
    qs = [('PNG를 JPG로 바꾸면 투명한 곳은요?', 'JPG는 투명을 지원하지 않아서 흰색으로 채워요. 투명을 유지하려면 PNG나 WEBP로 저장하세요.'),
          ('인스타그램·블로그용 크기는?', '인스타그램은 가로 1080픽셀이 기준이에요. "가로 픽셀 정하기"에 1080을 넣으면 비율은 그대로 두고 맞춰요.'),
          ('사진을 크게 키우면 선명해지나요?', '아니요. 크기만 커지고 흐려 보여요. 접수처가 최소 픽셀을 요구할 때만 키우세요.')]
    tool_page('resize.html', '사진 크기 변경 · 픽셀 맞추기 · JPG PNG WEBP 변환 — Ready2Send', '사진 크기·형식 바꾸기', '정확한 픽셀로 맞추거나 비율대로 줄이고, 파일 형식도 바꿔요.', work, qs, 'resize.js',
              '사진 크기를 픽셀·퍼센트로 바꾸고 JPG·PNG·WEBP로 변환하는 무료 도구. 여러 장을 한 번에, 서버 업로드 없이 내 기기에서 처리.')


def build_merge():
    work = f'''<div class="work" style="margin-top:18px">
<div>{DROP.format(ic='🧩', t='사진을 끌어다 놓거나 눌러서 고르기', s='여러 장 · 넣은 순서대로 붙어요', multi='multiple')}
<div id="pvw" hidden style="margin-top:14px"><div class="stage"><canvas id="pv" aria-label="이어붙인 미리보기"></canvas></div><p class="hint" id="pinfo"></p></div>
<div class="list" id="list"></div></div>
<div class="panel">
<h3>붙이는 방향</h3><div class="chips" id="dir"><button type="button" class="chip" data-v="v" aria-pressed="true">⬇ 세로로</button><button type="button" class="chip" data-v="h" aria-pressed="false">➡ 가로로</button><button type="button" class="chip" data-v="grid" aria-pressed="false">▦ 바둑판</button></div>
<label class="f" id="colsw" hidden style="margin-top:10px">한 줄에<select id="cols"><option value="2">2장</option><option value="3" selected>3장</option><option value="4">4장</option></select></label>
<div class="row" style="margin-top:10px"><label class="f">결과 너비<select id="size"><option value="1080">1080px (SNS·카톡)</option><option value="1440">1440px</option><option value="2160">2160px (크게)</option><option value="720">720px (가볍게)</option></select></label>
<label class="f">사이 간격<select id="gap"><option value="0">없음</option><option value="8">좁게</option><option value="24">넓게</option></select></label></div>
<label class="f">간격·여백 색<select id="bg"><option value="#ffffff">흰색</option><option value="#000000">검정</option><option value="#f1f3f5">연회색</option></select></label>
<div class="btns"><button type="button" class="btn wide" id="save">저장 (JPG)</button><button type="button" class="btn ghost wide" id="saveP">PNG로 저장</button></div>
<div class="out" id="out" hidden aria-live="polite"></div></div></div>'''
    qs = [('캡처 여러 장을 긴 한 장으로 만들려면?', '"세로로"를 고르고 간격을 "없음"으로 두면 대화 캡처처럼 이어진 한 장이 돼요.'),
          ('순서를 바꾸려면?', '목록의 ↑ 단추로 앞으로 옮길 수 있어요.'),
          ('바둑판은 사진이 잘리나요?', '네. 칸을 정사각형으로 꽉 채우려고 가운데를 기준으로 가장자리를 조금 잘라요. 자르지 않으려면 세로나 가로를 쓰세요.')]
    tool_page('merge.html', '사진 이어붙이기 · 여러 장 한 장으로 합치기 — Ready2Send', '사진 이어붙이기', '여러 장을 세로·가로·바둑판으로 한 장에 붙여요.', work, qs, 'merge.js',
              '사진·캡처 여러 장을 세로, 가로, 바둑판으로 한 장에 이어붙이는 무료 도구. 서버 업로드 없이 내 기기에서 처리.')


def build_scan():
    work = f'''<div class="work" style="margin-top:18px">
<div>{DROP.format(ic='🧾', t='서류 사진을 끌어다 놓거나 눌러서 고르기', s='어두운 책상 위에 놓고 찍으면 종이를 자동으로 찾아요', multi='')}
<div id="stage" hidden><div class="stage"><canvas id="cv" aria-label="노란 점 네 개를 종이 모서리로 끌어 맞추세요"></canvas></div>
<p class="hint">노란 점 네 개를 종이의 네 모서리로 끌어 맞추세요.</p></div>
<div id="resw" hidden style="margin-top:14px"><h3>결과 <span class="mut small" id="rinfo"></span></h3><div class="stage" style="background:#fff"><canvas id="res" aria-label="펴진 결과"></canvas></div></div></div>
<div class="panel">
<h3>1. 모서리 맞추기</h3><button type="button" class="chip" id="reset">사진 전체로</button>
<h3>2. 결과 모양</h3>
<div class="chips" id="modes"><button type="button" class="chip" data-m="clean" aria-pressed="true">✨ 선명하게</button><button type="button" class="chip" data-m="bw" aria-pressed="false">⚫ 흑백 스캔</button><button type="button" class="chip" data-m="color" aria-pressed="false">🎨 원래 색</button></div>
<label class="f" style="margin-top:10px">종이 비율<select id="paper"><option value="a4">A4에 맞추기</option><option value="auto">찍힌 모양 그대로</option></select></label>
<div class="btns"><button type="button" class="btn wide" id="go">반듯하게 펴기</button><button type="button" class="btn ghost wide" id="save">저장 (JPG)</button><button type="button" class="btn ghost wide" id="again">다른 사진</button></div>
<div class="out" id="out" hidden aria-live="polite"></div></div></div>'''
    qs = [('잘 나오게 찍는 법은?', '종이보다 어두운 책상 위에 놓고, 그림자가 지지 않게 위에서 찍으세요. 네 모서리가 모두 사진 안에 들어오면 돼요.'),
          ('"선명하게"와 "흑백 스캔"은 뭐가 달라요?', '선명하게는 색은 살리고 종이 바탕만 하얗게 만들어요. 흑백 스캔은 글자만 또렷하게 남겨 팩스·복사본처럼 보여요.'),
          ('여러 장을 한 파일로 보내려면?', '한 장씩 펴서 저장한 뒤, 사진 → PDF에서 묶으면 돼요.')]
    tool_page('scan.html', '서류 스캔 앱 없이 · 사진을 스캔본처럼 반듯하게 — Ready2Send', '서류 스캔하기', '비스듬히 찍은 서류를 반듯하게 펴고, 그림자를 지워 스캔본처럼 만들어요.', work, qs, 'scan.js',
              '휴대폰으로 찍은 서류 사진을 네 모서리 기준으로 반듯하게 펴고 그림자를 지워 스캔본처럼 만드는 무료 도구. 앱 설치·업로드 없음.')


def build_sign():
    work = '''<div class="work" style="margin-top:18px">
<div><div class="stage" style="position:relative;background:#fff"><canvas id="pad" aria-label="여기에 서명하세요"></canvas>
<p id="ph" style="position:absolute;inset:0;display:grid;place-items:center;margin:0;color:#9aa0a6;pointer-events:none;font-size:18px">여기에 손가락이나 마우스로 서명하세요</p></div>
<p class="hint">점선 위에 크게 쓰면 깔끔해요. 저장할 때 빈 곳은 자동으로 잘라요.</p></div>
<div class="panel">
<h3>펜</h3><div class="chips" id="pc"><button type="button" class="chip" data-c="#111111" aria-pressed="true">⚫ 검정</button><button type="button" class="chip" data-c="#1a3fb0" aria-pressed="false">🔵 파랑</button></div>
<label class="f" style="margin-top:10px">굵기<input type="range" id="pw" min="2" max="14" value="5"></label>
<div class="row"><button type="button" class="btn ghost" id="undo">되돌리기</button><button type="button" class="btn ghost" id="clear">모두 지우기</button></div>
<h3>종이에 쓴 서명이 있다면</h3>
<button type="button" class="btn ghost wide" id="imp">서명 사진 가져오기</button><input type="file" id="file" accept="image/*" hidden>
<label class="f" id="thw" hidden style="margin-top:10px">배경 지우는 정도<input type="range" id="th" min="80" max="230" value="170"></label>
<h3>저장</h3>
<div class="btns"><button type="button" class="btn wide" id="savePng">투명 PNG 저장</button><button type="button" class="btn ghost wide" id="saveJpg">흰 배경 JPG 저장</button></div>
<div class="out" id="out" hidden aria-live="polite"></div></div></div>'''
    qs = [('PDF나 한글 문서에 어떻게 넣어요?', '투명 PNG로 저장한 뒤 문서 프로그램에서 그림으로 넣고 "글 앞으로"로 놓으면 서명만 보여요.'),
          ('종이 서명 사진은 어떻게 찍어요?', '흰 종이에 검은 펜으로 크게 쓰고 그림자 없이 찍으세요. "배경 지우는 정도"를 움직여 종이 얼룩이 사라지게 맞추면 돼요.'),
          ('이 서명이 법적으로 효력이 있나요?', '서명 이미지 자체는 손으로 한 서명을 옮긴 것일 뿐이에요. 계약 효력은 상대방과의 합의와 문서 종류에 따라 달라요. 공인 전자서명이 필요한 곳에는 쓸 수 없어요.')]
    tool_page('sign.html', '전자서명 만들기 · 투명 서명 이미지 PNG — Ready2Send', '전자서명 만들기', '손으로 쓴 서명을 문서에 붙일 수 있는 투명 이미지로 만들어요.', work, qs, 'sign.js',
              '손가락·마우스로 서명하거나 종이 서명 사진의 배경을 지워 투명 PNG 서명 이미지를 만드는 무료 도구. 서버 업로드 없음.', promise=True)


def build_stamp():
    work = '''<div class="work" style="margin-top:18px">
<div><div class="stage" style="max-width:420px;margin:0 auto"><canvas id="cv" aria-label="도장 미리보기"></canvas></div>
<p class="hint" style="text-align:center">글자는 오른쪽 줄부터 위→아래로 놓여요. 배경은 투명해요.</p></div>
<div class="panel">
<label class="f">이름 (1~4자)<input type="text" id="nm" value="홍길동" maxlength="4" autocomplete="off"></label>
<label class="small"><input type="checkbox" id="in"> 끝에 "인" 붙이기</label>
<h3>모양</h3><div class="chips" id="shape"><button type="button" class="chip" data-v="circle" aria-pressed="true">⚪ 원형</button><button type="button" class="chip" data-v="oval" aria-pressed="false">⬭ 타원</button><button type="button" class="chip" data-v="square" aria-pressed="false">⬜ 사각</button></div>
<h3>글씨</h3><div class="chips" id="font"><button type="button" class="chip" data-v="serif" aria-pressed="true">명조</button><button type="button" class="chip" data-v="gothic" aria-pressed="false">굵은 고딕</button><button type="button" class="chip" data-v="brush" aria-pressed="false">붓글씨</button></div>
<div class="row" style="margin-top:12px"><label class="f">색<select id="col"><option value="#d1251f">인주 빨강</option><option value="#b0161a">진한 빨강</option><option value="#1a3fb0">파랑</option><option value="#111111">검정</option></select></label>
<label class="f">테두리<input type="range" id="bw" min="1.5" max="6" step=".5" value="3"></label></div>
<label class="f">찍은 느낌<input type="range" id="rough" min="0" max="1" step=".1" value=".3"></label>
<div class="btns"><button type="button" class="btn wide" id="save">도장 저장 (600px PNG)</button><button type="button" class="btn ghost wide" id="saveS">작게 저장 (300px)</button></div>
<div class="out" id="out" hidden aria-live="polite"></div></div></div>'''
    qs = [('인감도장 대신 쓸 수 있나요?', '아니요. 인감은 주민센터에 등록한 실물 도장이어야 해요. 이 도장 이미지는 견적서·영수증·내부 결재처럼 전자 문서에 이름 도장을 찍는 용도예요.'),
          ('문서에 어떻게 찍어요?', '투명 PNG라서 한글·워드·PDF 편집기에서 그림으로 넣고 이름 옆에 겹쳐 놓으면 돼요.'),
          ('글자 순서가 왜 이래요?', '전통 도장은 오른쪽 줄 위에서부터 읽어요. 세 글자면 성이 오른쪽 한 줄, 이름이 왼쪽 두 칸에 들어가요.')]
    tool_page('stamp.html', '이름 도장 만들기 · 전자 도장 이미지 무료 — Ready2Send', '이름 도장 만들기', '이름을 넣으면 문서에 찍을 도장 이미지(투명 PNG)가 나와요.', work, qs, 'stamp.js',
              '이름을 넣으면 원형·타원·사각 도장 이미지를 배경 투명 PNG로 만들어 주는 무료 전자 도장 만들기. 견적서·영수증·전자 문서용.',
              fonts='&family=Noto+Serif+KR:wght@900&family=Black+Han+Sans&family=Nanum+Brush+Script', promise=False)


def build_count():
    work = '''<div class="work wl" style="margin-top:18px">
<div><textarea id="ta" rows="16" placeholder="여기에 글을 붙여 넣거나 쓰세요. 쓴 글은 이 기기에만 저장돼요." style="width:100%;font:inherit;font-size:16px;line-height:1.7;padding:14px;border:1px solid var(--line);border-radius:14px;background:var(--bg);color:var(--ink);resize:vertical;min-height:320px"></textarea>
<div class="row" style="margin-top:8px" id="tidy"><button type="button" class="chip" data-t="sp">겹친 띄어쓰기 정리</button><button type="button" class="chip" data-t="nl">빈 줄 정리</button><button type="button" class="chip" data-t="join">줄바꿈 없애기</button><button type="button" class="chip" data-t="quote">따옴표 통일</button></div>
<div class="row" style="margin-top:8px"><button type="button" class="btn" id="copy">글 복사</button><button type="button" class="btn ghost" id="wipe">모두 지우기</button></div></div>
<div class="panel">
<div class="cnt"><div><span>공백 포함</span><b id="cAll">0</b></div><div><span>공백 제외</span><b id="cNo">0</b></div>
<div><span>바이트 (한글 2)</span><b id="cB2">0</b></div><div><span>바이트 (UTF-8)</span><b id="cB3">0</b></div>
<div><span>단어</span><b id="cW">0</b></div><div><span>문단</span><b id="cP">0</b></div>
<div><span>원고지 (200자)</span><b id="cPg">0</b></div><div><span>읽는 시간</span><b id="cT">0분</b></div></div>
<h3>글자 수 제한</h3>
<div class="chips" id="chips"><button type="button" class="chip" data-l="500" data-b="all">500자</button><button type="button" class="chip" data-l="1000" data-b="all">1000자</button><button type="button" class="chip" data-l="1500" data-b="all">1500자</button><button type="button" class="chip" data-l="2000" data-b="b2">2000바이트</button></div>
<div class="row" style="margin-top:10px"><label class="f">제한<input type="number" id="lim" value="" min="0" placeholder="없음"></label>
<label class="f">기준<select id="basis"><option value="all">공백 포함</option><option value="nosp">공백 제외</option><option value="b2">바이트 (한글 2)</option><option value="b3">바이트 (UTF-8)</option></select></label></div>
<div id="limw" hidden><div style="height:10px;border-radius:99px;background:var(--line);overflow:hidden"><div id="bar" style="height:100%;width:0"></div></div><p class="small" id="left" style="margin:8px 0 0" aria-live="polite"></p></div>
</div></div>'''
    qs = [('자기소개서는 어떤 기준으로 세요?', '대부분 "공백 포함"이에요. 일부 채용 사이트는 바이트로 세는데, 이때는 한글 한 글자를 2바이트로 치는 곳이 많아요. 지원하는 사이트의 안내를 꼭 확인하세요.'),
          ('줄바꿈도 글자로 세나요?', '이 도구의 "공백 포함"은 줄바꿈을 빼고 세요. 바이트(한글 2)는 줄바꿈을 2바이트로 쳐요. 사이트마다 달라서 여유를 두고 쓰는 게 안전해요.'),
          ('쓴 글이 어디 저장되나요?', '지금 쓰는 브라우저에만 저장돼요. 다른 사람이 볼 수 없고, "모두 지우기"를 누르면 사라져요.')]
    note = '<div class="note">이 페이지는 글자 수만 세요. 맞춤법은 <a href="https://nara-speller.co.kr/speller/" rel="noopener" target="_blank">바른 한국어 맞춤법 검사기</a> 같은 곳에서 따로 확인하세요.</div>'
    tool_page('count.html', '글자 수 세기 · 자기소개서 공백 포함/제외 · 바이트 — Ready2Send', '글자 수 세기', '자기소개서·원서 글자 수를 공백 포함/제외, 바이트로 바로 세요.', work, qs, 'count.js',
              '자기소개서·원서 글자 수 세기. 공백 포함·제외, 바이트(한글 2/UTF-8), 원고지 매수, 제한까지 남은 글자를 바로 보여 주는 무료 도구.', promise=False, note=note)


def build_crop():
    work = f'''<div class="work" style="margin-top:18px">
<div>{DROP.format(ic='✂️', t='사진을 끌어다 놓거나 눌러서 고르기', s='JPG·PNG·WEBP', multi='')}
<div id="stage" hidden><div class="stage"><canvas id="cv" aria-label="자를 곳을 정해요. 모서리를 끌어 크기, 안쪽을 끌어 위치"></canvas></div><p class="hint">노란 모서리를 끌어 크기를, 안쪽을 끌어 위치를 정해요. <span id="info"></span></p></div></div>
<div class="panel">
<h3>비율</h3><div class="chips" id="ratios">{''.join(f'<button type="button" class="chip" data-r="{r}" aria-pressed="{str(r == "0:0").lower()}">{t}</button>' for r, t in [('0:0', '자유'), ('1:1', '1:1 정사각'), ('4:5', '4:5 인스타'), ('3:4', '3:4 증명'), ('4:3', '4:3'), ('16:9', '16:9 유튜브'), ('9:16', '9:16 쇼츠')])}</div>
<h3>돌리기·뒤집기</h3><div class="row"><button type="button" class="btn ghost" id="rl" aria-label="왼쪽으로 돌리기">⟲ 왼쪽</button><button type="button" class="btn ghost" id="rr" aria-label="오른쪽으로 돌리기">⟳ 오른쪽</button></div>
<div class="row" style="margin-top:8px"><button type="button" class="btn ghost" id="fh">↔ 좌우 뒤집기</button><button type="button" class="btn ghost" id="fv">↕ 상하 뒤집기</button></div>
<label class="f" style="margin-top:12px">저장 형식<select id="fmt"><option value="image/jpeg">JPG</option><option value="image/png">PNG</option><option value="image/webp">WEBP</option></select></label>
<div class="btns"><button type="button" class="btn wide" id="save">잘라서 저장</button><button type="button" class="btn ghost wide" id="again">다른 사진</button></div>
<div class="out" id="out" hidden aria-live="polite"></div></div></div>'''
    qs = [('셀카가 좌우 반대로 나와요.', '"좌우 뒤집기"를 누르면 거울처럼 바뀐 사진을 바로잡을 수 있어요.'),
          ('자르면 화질이 떨어지나요?', '고른 부분의 원래 픽셀을 그대로 옮겨 저장해서 화질은 거의 그대로예요. JPG로 저장할 때만 약간 다시 압축돼요.'),
          ('아주 큰 사진도 되나요?', '긴 쪽 6000픽셀까지 그대로 다루고, 더 크면 6000픽셀로 줄여서 열어요.')]
    tool_page('crop.html', '사진 자르기 · 회전 · 좌우 반전 · 비율 맞추기 — Ready2Send', '사진 자르기·돌리기', '원하는 비율로 자르고, 돌리고, 뒤집어요.', work, qs, 'crop.js',
              '사진을 1:1, 4:5, 16:9 등 원하는 비율로 자르고 회전·좌우 반전하는 무료 도구. 서버 업로드 없이 내 기기에서 처리.')


def build_mark():
    pos = [('tl', '↖'), ('tc', '↑'), ('tr', '↗'), ('ml', '←'), ('mc', '●'), ('mr', '→'), ('bl', '↙'), ('bc', '↓'), ('br', '↘')]
    work = f'''<div class="work" style="margin-top:18px">
<div>{DROP.format(ic='💧', t='사진을 끌어다 놓거나 눌러서 고르기', s='여러 장 한 번에', multi='multiple')}
<div id="pvw" hidden style="margin-top:14px"><div class="stage"><canvas id="pv" aria-label="첫 사진 미리보기"></canvas></div><p class="hint">첫 사진으로 미리 보여 줘요. 모든 사진에 같은 자리·비율로 들어가요.</p></div>
<div class="list" id="list"></div></div>
<div class="panel">
<label class="f">글자<input type="text" id="txt" value="© Ready2Send" maxlength="60"></label>
<div class="row"><span class="small">로고: <b id="logoName">없음</b></span><button type="button" class="chip" id="logoBtn">로고 그림 고르기</button><button type="button" class="chip" id="logoClear" hidden>빼기</button></div>
<input type="file" id="logoFile" accept="image/*" hidden>
<h3>위치</h3>
<div id="posg" style="display:grid;grid-template-columns:repeat(3,44px);gap:4px">{''.join(f'<button type="button" class="ib" data-p="{p}" aria-pressed="{str(p == "br").lower()}" aria-label="{p}">{t}</button>' for p, t in pos)}</div>
<div class="row" style="margin-top:8px"><button type="button" class="chip" id="tileBtn">▦ 바둑판으로 가득</button></div>
<div class="row" style="margin-top:10px"><label class="f">크기<input type="range" id="size" min="3" max="20" value="7"></label><label class="f">진하기<input type="range" id="op" min=".15" max="1" step=".05" value=".7"></label></div>
<div class="row"><label class="f">글자 색<select id="col"><option value="#ffffff">흰색</option><option value="#111111">검정</option><option value="#d63d1a">주황</option></select></label><label class="f">저장 형식<select id="fmt"><option value="image/jpeg">JPG</option><option value="image/png">PNG</option><option value="image/webp">WEBP</option></select></label></div>
<label class="small"><input type="checkbox" id="shadow" checked> 글자 그림자 (어느 배경에서도 잘 보이게)</label>
<div class="btns"><button type="button" class="btn wide" id="all">모두 넣고 저장</button></div>
<div class="out" id="out" hidden aria-live="polite"></div></div></div>'''
    qs = [('로고 배경이 하얗게 나와요.', '로고 파일 자체에 흰 배경이 있어서예요. 배경이 투명한 PNG 로고를 쓰거나, 전자서명 도구의 "서명 사진 가져오기"로 배경을 지운 뒤 쓰세요.'),
          ('사진마다 크기가 다르면요?', '워터마크 크기와 여백은 사진의 짧은 쪽을 기준으로 비율로 정해져서, 큰 사진이든 작은 사진이든 비슷하게 보여요.'),
          ('원본 화질은요?', '원본 크기 그대로 저장해요. JPG·WEBP는 화질 92%로 다시 압축돼요.')]
    tool_page('mark.html', '사진 워터마크 넣기 · 여러 장 한 번에 · 로고 — Ready2Send', '워터마크 넣기', '여러 사진에 글자나 로고를 한 번에 넣어요.', work, qs, 'mark.js',
              '여러 사진에 글자·로고 워터마크를 한 번에 넣는 무료 도구. 위치·크기·투명도 조절, 바둑판 워터마크, 서버 업로드 없음.')


def build_exif():
    work = f'''<div style="margin-top:18px;max-width:860px">
{DROP.format(ic='📍', t='사진을 끌어다 놓거나 눌러서 고르기', s='여러 장 한 번에 · 휴대폰 원본 사진일수록 정보가 많아요', multi='multiple')}
<p id="sum" style="margin:12px 0 0" aria-live="polite"></p>
<div class="list" id="list" style="gap:12px"></div>
<div class="btns" style="max-width:420px"><button type="button" class="btn wide" id="clean">숨은 정보 모두 지우고 저장</button></div>
<div class="out" id="out" hidden aria-live="polite"></div></div>'''
    qs = [('카톡으로 보내면 위치가 지워지지 않나요?', '일반 화질로 보내면 대부분 지워지지만, "원본"으로 보내거나 파일로 보내면 남을 수 있어요. 블로그·카페·중고거래에 올리는 원본 파일도 마찬가지예요.'),
          ('앞으로 위치가 안 남게 하려면?', '휴대폰 카메라 설정에서 "위치 태그" 또는 "위치 정보 저장"을 끄면 새로 찍는 사진에는 위치가 들어가지 않아요.'),
          ('화질이 떨어지나요?', 'JPG는 사진 데이터는 그대로 두고 정보 부분만 떼어 내서 화질 손실이 없어요. 방향 정보가 있는 사진과 PNG 등은 다시 그려서 저장해요.')]
    tool_page('exif.html', '사진 위치 정보 확인·삭제 · EXIF 보기·지우기 — Ready2Send', '사진 위치 정보 확인·지우기', '사진에 숨은 촬영 위치·날짜·기기 정보를 확인하고 지워요.', work, qs, 'exif.js',
              '사진 파일에 숨은 GPS 촬영 위치, 날짜, 휴대폰 기종 같은 EXIF 정보를 확인하고 화질 손실 없이 지우는 무료 도구. 서버 업로드 없음.')


def build_qr():
    work = '''<div class="work" style="margin-top:18px">
<div><div class="stage" style="max-width:420px;margin:0 auto;background:#fff"><canvas id="cv" aria-label="QR 코드 미리보기"></canvas></div><p class="hint" id="info" style="text-align:center"></p>
<p class="small warn" id="cwarn" hidden style="text-align:center">무늬와 바탕 색 차이가 작아서 안 읽힐 수 있어요.</p></div>
<div class="panel">
<h3>무엇을 담을까요</h3><div class="chips" id="kind"><button type="button" class="chip" data-k="text" aria-pressed="true">🔗 링크·글</button><button type="button" class="chip" data-k="wifi" aria-pressed="false">📶 와이파이</button><button type="button" class="chip" data-k="tel" aria-pressed="false">📞 전화·문자</button></div>
<div id="ktext" style="margin-top:10px"><label class="f">링크나 글<textarea id="txt" rows="3" style="font:inherit;font-size:16px;padding:9px 11px;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:var(--ink);width:100%">https://ssayuz.github.io/ready2send/</textarea></label></div>
<div id="kwifi" hidden style="margin-top:10px"><label class="f">와이파이 이름<input type="text" id="ssid" autocomplete="off"></label><label class="f">비밀번호<input type="text" id="wpw" autocomplete="off"></label>
<div class="row"><label class="f">보안<select id="wsec"><option value="WPA">WPA/WPA2/WPA3</option><option value="WEP">WEP</option><option value="nopass">비밀번호 없음</option></select></label><label class="small"><input type="checkbox" id="whid"> 숨긴 와이파이</label></div></div>
<div id="ktel" hidden style="margin-top:10px"><label class="f">전화번호<input type="tel" id="tel" placeholder="010-1234-5678"></label><label class="f">문자 내용 (비우면 전화 걸기)<input type="text" id="sms"></label></div>
<div class="row" style="margin-top:6px"><label class="f">무늬 색<input type="color" id="fg" value="#111111"></label><label class="f">바탕 색<input type="color" id="bgc" value="#ffffff"></label></div>
<div class="row"><label class="f">오류 복원<select id="ecl"><option value="L">L 7%</option><option value="M" selected>M 15%</option><option value="Q">Q 25%</option><option value="H">H 30% (로고 덮을 때)</option></select></label>
<label class="f">PNG 크기<select id="px"><option value="512">512px</option><option value="1024" selected>1024px</option><option value="2048">2048px (인쇄)</option></select></label></div>
<div class="btns"><button type="button" class="btn wide" id="png">PNG 저장</button><button type="button" class="btn ghost wide" id="svg">SVG 저장 (인쇄용)</button></div>
<div class="out" id="out" hidden aria-live="polite"></div></div></div>'''
    qs = [('만든 QR 코드에 유효기간이 있나요?', '없어요. 내용이 QR 무늬 자체에 들어 있어서, 이 사이트가 없어져도 계속 읽혀요. 단, 담은 링크의 페이지가 없어지면 그 페이지는 열리지 않아요.'),
          ('글자가 많으면요?', '글자가 많을수록 칸이 촘촘해져서 작게 뽑으면 안 읽힐 수 있어요. 긴 주소는 짧게 줄이거나 인쇄 크기를 키우세요.'),
          ('한글도 되나요?', '네. 한글은 UTF-8로 담아서 요즘 휴대폰 카메라에서 바로 읽혀요.')]
    tool_page('qr.html', 'QR 코드 만들기 무료 · 와이파이 QR · 유효기간 없음 — Ready2Send', 'QR 코드 만들기', '링크·와이파이·전화번호를 QR 코드로 바로 만들어요. 유효기간 없음.', work, qs, ['qrgen.js', 'qr.js'],
              '링크, 와이파이, 전화·문자를 QR 코드로 만드는 무료 생성기. 회원가입·유효기간 없음, PNG·SVG 저장, 색·오류 복원 수준 선택.', promise=False)


def build_mask():
    box = 'width:100%;font:inherit;font-size:16px;line-height:1.7;padding:14px;border:1px solid var(--line);border-radius:14px;background:var(--bg);color:var(--ink);resize:vertical'
    work = f'''<div class="work" style="margin-top:18px">
<div><label class="f">가릴 글<textarea id="src" rows="10" style="{box}" placeholder="주민번호·전화번호·계좌번호·이메일이 들어 있는 글을 붙여 넣으세요."></textarea></label>
<button type="button" class="chip" id="ex">예시 글 넣기</button></div>
<div class="panel"><h3>무엇을 가릴까요</h3><div id="rules"></div>
<h3>결과</h3><div id="hl" class="out" style="min-height:120px;line-height:1.8;word-break:break-all"></div>
<p class="small" id="cnt" style="margin:8px 0 0" aria-live="polite"></p>
<textarea id="dst" hidden></textarea>
<div class="btns"><button type="button" class="btn wide" id="copy">가린 글 복사</button></div></div></div>'''
    qs = [('어떤 모양을 찾나요?', '주민등록번호(900101-1234567), 휴대폰·일반 전화(010-1234-5678, 02-123-4567), 하이픈이 있는 계좌번호, 16자리 카드번호, 이메일 주소를 찾아요.'),
          ('글이 어디로 가나요?', '아무 데도 가지 않아요. 붙여 넣은 글은 이 화면 안에서만 바뀌고 저장되지도 않아요.'),
          ('다 찾아 주나요?', '모양이 흔하지 않은 번호(하이픈 없는 계좌번호 등)는 못 찾을 수 있어요. 올리기 전에 결과를 꼭 읽어 보세요.')]
    tool_page('mask.html', '개인정보 자동 가리기 · 주민번호 전화번호 마스킹 — Ready2Send', '글 속 개인정보 가리기', '글을 붙여 넣으면 주민번호·전화번호·계좌·이메일을 찾아 가려요.', work, qs, 'mask.js',
              '글에 들어 있는 주민등록번호, 전화번호, 계좌번호, 카드번호, 이메일을 자동으로 찾아 *** 처리하는 무료 개인정보 마스킹 도구.', promise=False)


def build_date():
    card = 'class="panel" style="display:grid;gap:4px;align-content:start"'
    work = f'''<div class="tools" style="margin-top:18px;grid-template-columns:repeat(auto-fit,minmax(min(100%,420px),1fr))">
<div {card}><h3>🎂 만 나이</h3><div class="row"><label class="f">생년월일<input type="date" id="birth"></label><label class="f">기준일<input type="date" id="base"></label></div><div id="ageOut" aria-live="polite"></div></div>
<div {card}><h3>⏳ D-day</h3><label class="f">날짜<input type="date" id="dday"></label><label class="small"><input type="checkbox" id="incl"> 지난 날은 당일을 1일로 (사귄 날·입사일)</label><div id="ddOut" aria-live="polite"></div></div>
<div {card}><h3>📏 두 날짜 사이</h3><div class="row"><label class="f">시작<input type="date" id="a"></label><label class="f">끝<input type="date" id="b"></label></div><label class="small"><input type="checkbox" id="incl2"> 시작일 포함</label><div id="bwOut" aria-live="polite"></div></div>
<div {card}><h3>➕ 며칠 뒤</h3><div class="row"><label class="f">기준<input type="date" id="from"></label><label class="f">더할 수<input type="number" id="plus" value="100"></label><label class="f">단위<select id="unit"><option value="d">일</option><option value="w">주</option><option value="m">개월</option><option value="y">년</option></select></label></div><div id="addOut" aria-live="polite"></div></div>
</div>'''
    qs = [('만 나이는 어떻게 세요?', '태어난 날을 0살로 하고, 생일이 지날 때마다 한 살씩 더해요. 올해 생일이 아직 안 지났으면 "현재 연도 − 출생 연도 − 1", 지났으면 "현재 연도 − 출생 연도"예요.'),
          ('100일은 언제예요?', '"며칠 뒤"에 시작한 날을 넣고 99일을 더하세요. 첫날을 1일로 세면 100일째는 99일 뒤예요.'),
          ('평일 수에 공휴일도 빠지나요?', '아니요. 월~금만 세고 공휴일은 따로 빼지 않아요.')]
    tool_page('date.html', '만 나이 계산기 · D-day 계산기 · 날짜 계산 — Ready2Send', '만 나이·D-day 계산기', '만 나이, D-day, 기간, 며칠 뒤 날짜를 한 번에 계산해요.', work, qs, 'date.js',
              '만 나이 계산기, D-day 계산기, 두 날짜 사이 일수, 100일·N개월 뒤 날짜 계산을 한곳에서. 만 나이 통일법 기준 안내 포함.', promise=False)


def build_pdfedit():
    work = '''<div class="work" style="margin-top:18px">
<div><div class="drop" id="drop" role="button" tabindex="0" aria-label="PDF 고르기"><div><div class="ic">📚</div><b>PDF를 끌어다 놓거나 눌러서 고르기</b><p class="mut small" style="margin:4px 0 0">여러 개 한 번에 · 넣은 순서대로 이어져요</p></div></div>
<input type="file" id="file" accept="application/pdf,.pdf" multiple hidden>
<p class="small mut" id="sum" style="margin:10px 0 0"></p><div class="list" id="list"></div></div>
<div class="panel">
<label class="f">파일 이름<input type="text" id="pname" placeholder="합친문서" maxlength="60"></label>
<div class="btns"><button type="button" class="btn wide" id="merge">PDF 하나로 합치기</button><button type="button" class="btn ghost wide" id="split">쪽마다 나누기 (zip)</button><button type="button" class="btn ghost wide" id="rotall">모든 쪽 오른쪽으로 돌리기 ↻</button></div>
<p class="small mut" style="margin:8px 0 0">쪽마다 ↻ 돌리기 · ✕ 지우기 · ↑↓ 순서 바꾸기를 하고 합치면 그대로 저장돼요.</p>
<h3>원하는 쪽만 뽑기</h3><div class="row"><input type="text" id="rng" placeholder="예: 1-3,5,8" aria-label="뽑을 쪽 번호"><button type="button" class="btn ghost" id="range" style="flex:0 0 auto">뽑기</button></div>
<div class="out" id="out" hidden aria-live="polite"></div></div></div>'''
    qs = [('PDF가 서버로 올라가나요?', '아니요. PDF를 읽고 합치는 일을 모두 브라우저 안에서 해요. 회사 서류나 계약서도 밖으로 나가지 않아요.'),
          ('글자나 서명이 깨지지 않나요?', '쪽을 통째로 옮겨서 글꼴·서명·이미지는 그대로예요. 다만 입력 칸(서식)이 있는 PDF는 칸 기능이 사라질 수 있어요.'),
          ('비밀번호 걸린 PDF는요?', '열 수 없어요. 비밀번호를 푼 PDF로 다시 저장한 뒤 넣어 주세요.')]
    tool_page('pdfedit.html', 'PDF 합치기 · 나누기 · 쪽 지우기 · 돌리기 무료 (업로드 없음) — Ready2Send', 'PDF 합치기·나누기·쪽 편집', '여러 PDF를 하나로 합치고, 쪽을 미리 보며 나누고·지우고·돌리고·순서를 바꿔요.', work, qs, ['vendor/pdf-lib.min.js', 'vendor/pdfjs/pdf.min.js', 'pdfedit.js'],
              'PDF 여러 개를 하나로 합치고, 쪽마다 나누고, 원하는 쪽만 뽑고, 쪽을 돌리거나 빼는 무료 PDF 편집 도구. 파일을 서버에 올리지 않아요.')


def build_adjust():
    work = f'''<div class="work" style="margin-top:18px">
<div>{DROP.format(ic='🌤️', t='사진을 끌어다 놓거나 눌러서 고르기', s='JPG·PNG·WEBP', multi='')}
<div id="stage" hidden style="margin-top:14px"><div class="stage"><canvas id="cv" aria-label="보정 미리보기"></canvas></div><p class="hint" id="info"></p></div></div>
<div class="panel">
<div class="row"><button type="button" class="chip" id="auto" aria-pressed="false">✨ 자동 보정</button><button type="button" class="chip" id="orig">👁 누르는 동안 원본</button></div>
<label class="f" style="margin-top:12px">밝기 <span class="mut" id="brv">0</span><input type="range" id="br" min="-100" max="100" value="0"></label>
<label class="f">대비 <span class="mut" id="ctv">0</span><input type="range" id="ct" min="-100" max="100" value="0"></label>
<label class="f">채도 <span class="mut" id="satv">0</span><input type="range" id="sat" min="-100" max="100" value="0"></label>
<label class="f">색온도 (차갑게 ↔ 따뜻하게) <span class="mut" id="wmv">0</span><input type="range" id="wm" min="-100" max="100" value="0"></label>
<label class="small"><input type="checkbox" id="bw"> 흑백으로</label>
<div class="btns"><button type="button" class="btn wide" id="save">보정한 사진 저장</button><button type="button" class="btn ghost wide" id="reset">처음으로</button></div></div></div>'''
    qs = [('어두운 사진이 밝아지나요?', '"자동 보정"을 누르면 가장 어두운 곳과 밝은 곳을 기준으로 밝기 범위를 넓혀 줘요. 그다음 밝기·대비를 조금씩 올려 보세요. 너무 어두운 곳은 잡티가 보일 수 있어요.'),
          ('증명사진에 써도 되나요?', '밝기·색 정도의 가벼운 보정은 괜찮지만, 여권처럼 기준이 엄격한 사진은 실제와 다르게 보이면 반려될 수 있어요.'),
          ('화질이 떨어지나요?', '원래 크기 그대로 다시 저장해요. JPG는 높은 화질(92)로 저장해서 눈으로는 차이가 거의 없어요.')]
    tool_page('adjust.html', '사진 밝기 조절 · 대비 · 채도 · 색온도 보정 — Ready2Send', '사진 밝기·색 보정', '어둡거나 누렇게 나온 사진을 밝기·대비·채도·색온도로 바로잡아요.', work, qs, 'adjust.js',
              '어둡게 나온 사진을 밝게, 누런 사진을 하얗게. 밝기·대비·채도·색온도·자동 보정·흑백을 무료로, 사진을 서버에 올리지 않고 처리해요.')


def build_pw():
    work = '''<div class="work wl" style="margin-top:18px">
<div><div class="list" id="list" aria-live="polite"></div>
<div style="height:10px;border-radius:99px;background:var(--line);overflow:hidden;margin-top:14px"><div id="bar"></div></div>
<p class="small" id="str" style="margin:8px 0 0"></p></div>
<div class="panel">
<label class="f">길이 <span class="mut"><b id="lv">16</b>자</span><input type="range" id="len" min="6" max="64" value="16"></label>
<h3>넣을 글자</h3>
<label class="small" style="display:block;margin-bottom:6px"><input type="checkbox" id="lo" checked> 소문자 a-z</label>
<label class="small" style="display:block;margin-bottom:6px"><input type="checkbox" id="up" checked> 대문자 A-Z</label>
<label class="small" style="display:block;margin-bottom:6px"><input type="checkbox" id="dg" checked> 숫자 0-9</label>
<label class="small" style="display:block;margin-bottom:6px"><input type="checkbox" id="sy" checked> 특수문자 !@#$%^&amp;*-_=+?</label>
<label class="small" style="display:block;margin-bottom:6px"><input type="checkbox" id="sim" checked> 헷갈리는 글자 빼기 (I l 1 O 0 o)</label>
<div class="btns"><button type="button" class="btn wide" id="again">새로 만들기</button></div></div></div>'''
    qs = [('만든 비밀번호가 어디 저장되나요?', '아무 데도 저장되지 않아요. 브라우저의 암호용 난수(crypto.getRandomValues)로 이 기기 안에서 만들고, 페이지를 닫으면 사라져요.'),
          ('몇 자가 안전해요?', '중요한 계정은 16자 이상을 권해요. 길이가 늘어날수록 경우의 수가 크게 늘어 추측하기 어려워져요.'),
          ('사이트에서 특수문자를 못 쓰게 해요.', '"특수문자"를 끄고 길이를 조금 늘리면 비슷한 강도를 얻을 수 있어요.')]
    tool_page('pw.html', '비밀번호 생성기 · 안전한 랜덤 비밀번호 만들기 — Ready2Send', '비밀번호 만들기', '추측하기 어려운 랜덤 비밀번호를 길이·글자 종류를 골라 바로 만들어요.', work, qs, 'pw.js',
              '안전한 랜덤 비밀번호 생성기. 길이와 대소문자·숫자·특수문자를 고르고, 헷갈리는 글자를 뺄 수 있어요. 기기 안에서만 만들어 어디에도 저장되지 않아요.', promise=False)


def build_pct():
    card = 'class="panel" style="display:grid;gap:4px;align-content:start"'
    def box(i, h, la, lb, va, vb):
        return f'<div {card}><h3>{h}</h3><div class="row"><label class="f">{la}<input type="number" inputmode="decimal" id="a{i}" value="{va}"></label><label class="f">{lb}<input type="number" inputmode="decimal" id="b{i}" value="{vb}"></label></div><p id="o{i}" aria-live="polite" style="margin:0"></p></div>'
    work = f'''<div class="tools" style="margin-top:18px;grid-template-columns:repeat(auto-fit,minmax(min(100%,360px),1fr))">
{box(1, '🔹 A의 B%는?', '전체 값 A', '퍼센트 B (%)', 50000, 15)}
{box(2, '🔹 A는 B의 몇 %?', '부분 값 A', '전체 값 B', 36, 120)}
{box(3, '📈 몇 % 올랐나·내렸나', '처음 값', '나중 값', 12000, 15000)}
{box(4, '↕ A에서 B% 올리면·내리면', '값', '퍼센트 (%)', 2500000, 5)}
{box(5, '🏷 할인가 계산', '정가 (원)', '할인율 (%)', 39000, 30)}
{box(6, '🏷 할인율 거꾸로 계산', '정가 (원)', '판매가 (원)', 59000, 41300)}
<div {card}><h3>🧾 부가세 (10%)</h3><div class="row"><label class="f">금액 (원)<input type="number" inputmode="numeric" id="va" value="110000"></label><label class="f">이 금액은<select id="vm"><option value="in">부가세 포함</option><option value="ex">부가세 별도</option></select></label></div><p id="vo" aria-live="polite" style="margin:0"></p></div>
</div>'''
    qs = [('퍼센트와 퍼센트포인트는 어떻게 달라요?', '금리가 3%에서 5%로 오르면 "2%포인트 올랐다"고 하고, 비율로는 (5−3)÷3 = 약 66.7% 오른 거예요. 비율끼리의 차이는 %p로 말해요.'),
          ('30% 할인 뒤 다시 20% 할인이면 50% 할인인가요?', '아니요. 0.7 × 0.8 = 0.56이라 정가의 56%를 내는 셈이고, 실제 할인율은 44%예요.'),
          ('부가세 포함 금액에서 공급가액은?', '포함 금액을 1.1로 나누면 공급가액이에요. 원 단위는 반올림했고, 세금계산서 발행 프로그램과 1원 차이가 날 수 있어요.')]
    tool_page('pct.html', '퍼센트 계산기 · 할인율 · 증감률 · 부가세 계산 — Ready2Send', '퍼센트·할인·부가세 계산기', '몇 %인지, 몇 % 올랐는지, 할인가와 부가세를 한 화면에서 계산해요.', work, qs, 'pct.js',
              '퍼센트 계산기: A의 B%, 비율, 증감률, 할인가와 할인율, 부가세 포함·별도 계산을 한곳에서. 무료, 바로 계산.', promise=False)


def build_area():
    card = 'class="panel" style="display:grid;gap:4px;align-content:start"'
    work = f'''<div class="tools" style="margin-top:18px;grid-template-columns:repeat(auto-fit,minmax(min(100%,380px),1fr))">
<div {card}><h3>🏠 ㎡ ↔ 평 바꾸기</h3><div class="row"><label class="f">제곱미터 (㎡)<input type="number" inputmode="decimal" id="m2" min="0" step="any"></label><label class="f">평<input type="number" inputmode="decimal" id="py" min="0" step="any"></label></div><div id="o1" aria-live="polite"></div></div>
<div {card}><h3>📐 방 크기로 계산</h3><div class="row"><label class="f">가로 (m)<input type="number" inputmode="decimal" id="rw" value="3.6" step="any"></label><label class="f">세로 (m)<input type="number" inputmode="decimal" id="rh" value="3" step="any"></label></div><p id="o2" aria-live="polite" style="margin:0"></p></div>
</div>
<div class="prose" style="margin-top:20px"><h2>아파트 전용면적별 평수</h2><div class="tbl" id="tbl"></div>
<p class="small mut">공급면적(평형)은 전용면적에 계단·복도 같은 주거 공용면적을 더한 값이라 단지마다 달라요. 표의 평형은 흔히 부르는 대략값이에요.</p></div>'''
    qs = [('1평은 몇 ㎡예요?', '1평은 400/121㎡, 약 3.3058㎡예요. ㎡를 평으로 바꿀 때는 3.3058로 나누고(또는 0.3025를 곱하고), 평을 ㎡로 바꿀 때는 3.3058을 곱해요.'),
          ('84㎡는 몇 평이에요?', '전용면적 84㎡는 약 25.4평이에요. 흔히 "34평형"이라고 부르는 건 공용면적까지 더한 공급면적 기준이에요.'),
          ('계약서에는 평을 써도 되나요?', '법정 계량 단위는 ㎡라서 공식 문서와 광고에는 ㎡를 써야 해요. 평은 이해를 돕는 참고용으로 쓰세요.')]
    tool_page('area.html', '평수 계산기 · 제곱미터 평 변환 · 아파트 평형 — Ready2Send', '평수 계산기', '㎡와 평을 서로 바꾸고, 방 가로·세로로 넓이를 계산해요.', work, qs, 'area.js',
              '평수 계산기: 제곱미터(㎡)를 평으로, 평을 ㎡로 바로 변환. 방 크기 계산과 아파트 전용면적 59·84㎡ 평수 표까지.', promise=False)


def build_diff():
    work = '''<div class="row" style="margin-top:18px;align-items:stretch">
<label class="f" style="min-width:min(100%,300px)">원래 글<textarea id="ta" class="tarea" rows="9" placeholder="고치기 전 글"></textarea></label>
<label class="f" style="min-width:min(100%,300px)">고친 글<textarea id="tb" class="tarea" rows="9" placeholder="고친 뒤 글"></textarea></label></div>
<div class="row" style="margin-top:4px"><label class="f" style="flex:0 1 220px;margin:0">비교 단위<select id="mode"><option value="char">글자 단위</option><option value="word">낱말 단위</option><option value="line">줄 단위</option></select></label>
<button type="button" class="btn ghost" id="swap" style="flex:0 0 auto">⇄ 서로 바꾸기</button><button type="button" class="btn ghost" id="ex" style="flex:0 0 auto">예시 넣기</button></div>
<div class="panel" style="margin-top:14px"><p class="small" id="sum" style="margin:0 0 10px" aria-live="polite"></p><div class="diff" id="out"></div></div>'''
    qs = [('어디에 쓰면 좋아요?', '자기소개서를 첨삭받은 뒤 무엇이 바뀌었는지, 계약서 수정본에서 어떤 문장이 달라졌는지, 과제 두 버전을 비교할 때 써요.'),
          ('글이 저장되거나 전송되나요?', '아니요. 비교는 이 브라우저 안에서만 하고, 페이지를 닫으면 사라져요.'),
          ('긴 글은 느려요.', '글이 길고 많이 다르면 "줄 단위"로 먼저 보고, 바뀐 문단만 글자 단위로 비교하면 빨라요.')]
    tool_page('diff.html', '글 비교하기 · 두 문서 차이 찾기 · 텍스트 비교 — Ready2Send', '글 비교하기', '두 글을 넣으면 더한 곳은 초록, 지운 곳은 빨강으로 바로 보여 줘요.', work, qs, 'diff.js',
              '두 글의 다른 곳을 글자·낱말·줄 단위로 찾아 색으로 보여 주는 무료 텍스트 비교 도구. 자기소개서 첨삭, 계약서 수정본 비교에. 서버 전송 없음.', promise=False)


def build_og():
    out = os.path.join(ROOT, 'og.png')
    try:
        from PIL import Image, ImageDraw, ImageFont
    except ImportError:
        return
    fb = next((f for f in ['C:/Windows/Fonts/malgunbd.ttf', '/System/Library/Fonts/AppleSDGothicNeo.ttc', '/usr/share/fonts/truetype/nanum/NanumGothicBold.ttf'] if os.path.exists(f)), None)
    if not fb:
        return
    im = Image.new('RGB', (1200, 630), '#ffffff'); d = ImageDraw.Draw(im)
    d.rectangle([0, 0, 1200, 630], fill='#eef3ff'); d.rounded_rectangle([80, 80, 176, 176], 24, fill='#d63d1a')
    d.text((128, 128), 'R', font=ImageFont.truetype(fb, 64), fill='#fff', anchor='mm')
    d.text((200, 128), S['name'], font=ImageFont.truetype(fb, 56), fill='#16181b', anchor='lm')
    d.text((80, 300), '증명사진 규격 · 용량 줄이기', font=ImageFont.truetype(fb, 64), fill='#16181b')
    d.text((80, 390), '개인정보 가리기 · 사진→PDF', font=ImageFont.truetype(fb, 64), fill='#16181b')
    d.text((80, 520), '무료 · 회원가입 없음 · 사진을 서버로 보내지 않아요', font=ImageFont.truetype(fb, 34), fill='#d63d1a')
    im.save(out, optimize=True)


_here = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(_here, 'more.py'), encoding='utf-8').read())
exec(open(os.path.join(_here, 'more3.py'), encoding='utf-8').read())
exec(open(os.path.join(_here, 'more4.py'), encoding='utf-8').read())
exec(open(os.path.join(_here, 'guides2.py'), encoding='utf-8').read())
exec(open(os.path.join(_here, 'guides3.py'), encoding='utf-8').read())
_regroup = {'date.html': 'calc', 'area.html': 'calc', 'pct.html': 'money'}
TOOLS[:] = [(f, i, n, d, _regroup.get(f, g)) for f, i, n, d, g in TOOLS] + [(m['f'], m['ic'], m['name'], m['card'], m['group']) for m in MORE]
GROUPS[:] = [('photo', '사진·이미지'), ('doc', '서류·PDF'), ('text', '글'), ('money', '돈 계산'), ('calc', '생활 계산')]
for m in MORE:
    HOWTO[m['f']] = (m['steps'], m['tips'])
    DEEP[m['f']] = m['deep']
GUIDES += NEW_GUIDES2 + NEW_GUIDES3


def build_me():
    # 이용자 링크 페이지 보기 화면: 검색 제외, 광고 없음, 내용은 # 뒤에서만 읽음
    mail = html.escape(S.get('email', ''))
    open(os.path.join(ROOT, 'me.html'), 'w', encoding='utf-8', newline='\n').write(f'''<!DOCTYPE html>
<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>링크 페이지 — {S['name']}</title><meta name="robots" content="noindex,nofollow"><meta name="referrer" content="no-referrer">
<meta property="og:title" content="링크 페이지"><meta property="og:description" content="Ready2Send로 만든 링크 모음 페이지"><meta property="og:image" content="{URL}/og.png">
<link rel="icon" href="icon.svg" type="image/svg+xml">
<style>html,body{{margin:0;height:100%}}#lp{{min-height:100%}}.lp-err{{display:grid;place-items:center;min-height:100%;padding:24px;text-align:center;font-family:system-ui,'Malgun Gothic',sans-serif;color:#333;line-height:1.6}}.lp-err h1{{font-size:20px}}.lp-err a{{color:#d63d1a;font-weight:700}}</style>
</head><body data-mail="{mail}"><div id="lp"></div><noscript>이 페이지를 보려면 자바스크립트를 켜 주세요.</noscript>
<script src="js/linkpage.js"></script><script src="js/me.js"></script></body></html>
''')
    bl = os.path.join(ROOT, 'blocked.txt')
    if not os.path.exists(bl):
        open(bl, 'w', encoding='utf-8', newline='\n').write('# 신고로 차단한 링크 페이지 번호 (한 줄에 하나)\n')


def build_more():
    for m in MORE:
        sc = m['scripts']
        tool_page(m['f'], m['title'], m['h1'], m['lead'], m['work'], m['qs'], sc if len(sc) > 1 else sc[0], m['meta'], promise=m['promise'])


build_og(); build_index(); build_photo(); build_shrink(); build_hide(); build_pdf()
build_resize(); build_merge(); build_scan(); build_sign(); build_stamp(); build_count()
build_crop(); build_mark(); build_exif(); build_qr(); build_mask(); build_date(); build_pdfedit(); build_more(); build_me(); build_adjust(); build_pw(); build_pct(); build_area(); build_diff(); build_guides(); build_info(); build_meta()
print(f'{len(PAGES)} pages built')
