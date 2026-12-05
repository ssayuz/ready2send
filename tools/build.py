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
    if tool:  # 도구 페이지 아래에 같은 묶음의 다른 도구
        rel = [t for t in TOOLS if t[0] != path and t[4] == tool[4]][:3] + [t for t in TOOLS if t[0] != path and t[4] != tool[4]][:3]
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
<link rel="stylesheet" href="{up}css/app.css">{lds}
</head><body>
<header class="top"><div class="wrap"><a class="brand" href="{up}index.html"><i>R</i>Ready2Send</a><nav class="nav" aria-label="도구">{nav}</nav></div></header>
<main>{body}</main>
<div class="ad" data-slot="bottom"></div>
{donate}
<footer class="foot"><div class="wrap">
<nav><a href="{up}about.html">소개</a><a href="{up}privacy.html">개인정보처리방침</a><a href="{up}terms.html">이용약관</a><a href="{up}contact.html">문의</a></nav>
<p>사진과 서류는 서버로 보내지 않고, 지금 쓰는 기기 안에서만 처리합니다. © {date.today().year} {S['name']}</p>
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


PROMISE = '<span class="promise">🔒 <b>서버로 안 보내요</b> 사진은 이 기기 안에서만 처리돼요</span>'
DROP = '''<div class="drop" id="drop" role="button" tabindex="0" aria-label="사진 고르기">
  <div><div class="ic">{ic}</div><b>{t}</b><p class="mut small" style="margin:4px 0 0">{s}</p></div></div>
<input type="file" id="file" accept="image/*,.heic,.heif" {multi} hidden>'''

TOOLS = [  # (파일, 아이콘, 이름, 설명, 묶음)
    ('photo.html', '🪪', '증명사진 규격 맞추기', '여권·주민증·이력서·자격시험 규격으로 자르고, 용량 제한까지 맞춰요. 편의점 인화용 4×6 한 장도.', 'photo'),
    ('shrink.html', '🗜️', '사진 용량 줄이기', '"200KB 이하" 같은 제한에 맞춰 여러 장을 한 번에 줄여요. 위치 정보도 같이 지워요.', 'photo'),
    ('resize.html', '📐', '사진 크기·형식 바꾸기', '정확한 픽셀로 맞추거나 %로 줄이고, JPG·PNG·WEBP로 바꿔요. 여러 장 한 번에.', 'photo'),
    ('merge.html', '🧩', '사진 이어붙이기', '여러 장을 세로·가로·바둑판으로 한 장에. 캡처 여러 장을 하나로 보낼 때.', 'photo'),
    ('scan.html', '🧾', '서류 스캔하기', '비스듬히 찍은 서류 사진을 네 모서리 맞춰 반듯하게 펴고, 그림자를 지워 하얗게.', 'doc'),
    ('hide.html', '🙈', '개인정보 가리기', '신분증·통장 사본의 주민번호를 가리고 "○○ 제출용" 워터마크를 넣어요.', 'doc'),
    ('pdf.html', '📄', '사진 → PDF', '서류 사진 여러 장을 PDF 하나로. 신분증 앞뒤를 한 쪽에 넣을 수도 있어요.', 'doc'),
    ('sign.html', '✍️', '전자서명 만들기', '손가락으로 쓰거나 종이 서명 사진에서 배경을 지워, 문서에 붙일 투명 서명 파일로.', 'doc'),
    ('stamp.html', '🔴', '이름 도장 만들기', '이름을 넣으면 원형·사각 도장 이미지(투명 PNG)를 만들어요. 전자 문서용.', 'doc'),
    ('count.html', '🔢', '글자 수 세기', '자기소개서·원서 글자 수를 공백 포함/제외·바이트로. 제한까지 남은 글자도.', 'text'),
]
GROUPS = [('photo', '사진'), ('doc', '서류'), ('text', '글')]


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
<p class="lead">원서 접수 사진 규격, "200KB 이하" 용량 제한, 신분증 사본 가리기, 서류 스캔, 전자서명·도장까지. 회원가입 없이, 사진을 어디에도 올리지 않고 끝내세요.</p>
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
    desc = '증명사진을 3.5×4.5cm, 3×4cm 반명함 등 규격 픽셀과 용량 제한(200KB 등)에 맞춰 무료로 자르고, 편의점 인화용 4×6 한 장으로 만들어요. 서버 업로드 없음.'
    layout('photo.html', '증명사진 규격 맞추기 · 사진 크기·용량 조절 — Ready2Send', desc, body, ['photo.js'], [app_ld('증명사진 규격 맞추기', desc, 'photo.html'), faq_ld(qs)])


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


def build_guides():
    cards = ''.join(f'<a class="tool" href="{f}"><h3>{t}</h3><p>{d}</p></a>' for f, t, d, _ in GUIDES)
    layout('guide/index.html', '안내 — Ready2Send', '증명사진 규격, 신분증 사본 안전하게 보내는 법, 증명사진 인화하는 법 안내.',
           f'<section class="band"><div class="wrap"><h1>안내</h1><p class="mut" style="margin-top:8px">사진·서류 보내기 전에 알아 두면 좋은 것들.</p><div class="tools">{cards}</div></div></section>')
    for f, t, d, body in GUIDES:
        ld = {"@context": "https://schema.org", "@type": "Article", "headline": t, "description": d, "dateModified": TODAY, "inLanguage": "ko"}
        layout(f'guide/{f}', f'{t} — Ready2Send', d, f'<section class="band"><div class="wrap prose"><p class="small"><a href="./">안내</a></p><h1>{t}</h1><p class="mut" style="margin-top:8px">{d}</p>{body}</div></section>', ld=[ld])


def build_info():
    mail = S.get('email') or '(문의 이메일을 data/site.json에 넣어 주세요)'
    pages = {
        'about.html': ('소개', f'''<p>{S['name']}는 원서·서류를 낼 때마다 부딪히는 "사진 규격", "용량 제한", "신분증 사본" 문제를 한곳에서 해결하려고 만든 무료 도구 모음입니다.</p>
<p>가장 중요한 원칙은 <b>사진을 서버로 보내지 않는 것</b>입니다. 모든 처리는 이용자의 브라우저 안에서 이뤄지고, 우리는 사진을 받거나 저장하는 서버를 두지 않습니다.</p>
<p>운영비(도메인·호스팅)는 광고와 이용자 후원으로 충당합니다.</p>'''),
        'privacy.html': ('개인정보처리방침', f'''<p>시행일: {TODAY}</p>
<h2>1. 사진·파일</h2><p>이용자가 넣은 사진과 파일은 이용자 기기의 브라우저 안에서만 처리되며, 운영자 서버를 포함해 어떤 곳으로도 전송·저장되지 않습니다.</p>
<h2>2. 수집하는 정보</h2><p>회원가입이 없으며 이름·연락처 등 개인정보를 수집하지 않습니다. 문의 메일을 보내는 경우 답장을 위해 이메일 주소를 사용하고, 답변 후 지체 없이 삭제합니다.</p>
<h2>3. 광고와 쿠키</h2><p>이 사이트는 Google 애드센스 광고를 게재할 수 있습니다. Google 등 제3자 공급업체는 쿠키를 사용해 이용자의 이전 방문 기록을 바탕으로 광고를 게재할 수 있습니다. 이용자는 <a href="https://adssettings.google.com" rel="noopener">Google 광고 설정</a>에서 맞춤 광고를 끌 수 있습니다.</p>
<h2>4. 접속 기록</h2><p>호스팅 업체(Cloudflare 등)가 보안과 운영을 위해 접속 IP·시간 등 기본 로그를 일시적으로 처리할 수 있습니다.</p>
<h2>5. 문의</h2><p>{html.escape(mail)}</p>'''),
        'terms.html': ('이용약관', f'''<p>시행일: {TODAY}</p>
<p>1. {S['name']}의 모든 도구는 무료로 제공되며, 결과물의 사용 책임은 이용자에게 있습니다.</p>
<p>2. 증명사진 규격 등 안내 정보는 일반적인 기준이며, 실제 제출처의 기준과 다를 수 있습니다. 제출 전 반드시 제출처의 공고·안내를 확인해 주세요.</p>
<p>3. 타인의 사진·신분증을 무단으로 편집하거나 위조·변조 목적으로 사용해서는 안 됩니다.</p>
<p>4. 서비스 내용은 예고 없이 바뀌거나 중단될 수 있습니다.</p>'''),
        'contact.html': ('문의', f'''<p>오류 제보, 필요한 규격 추가 요청, 제휴 문의는 아래 이메일로 보내 주세요.</p><p><b>{html.escape(mail)}</b></p>
<p class="mut">사진이나 신분증 파일은 보내지 마세요. 문제가 된 규격(예: "○○시험 원서 사진, 200KB 이하 413×531")만 적어 주시면 됩니다.</p>'''),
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
    files = ['./'] + PAGES + ['css/app.css', 'js/config.js', 'js/common.js', 'icon.svg'] + [f'js/{t[0].replace(".html", ".js")}' for t in TOOLS]
    sw = f'''const V='r2s-{TODAY}';const F={json.dumps(files)};
self.addEventListener('install',e=>{{e.waitUntil(caches.open(V).then(c=>c.addAll(F)).then(()=>self.skipWaiting()))}});
self.addEventListener('activate',e=>{{e.waitUntil(caches.keys().then(k=>Promise.all(k.filter(x=>x!==V).map(x=>caches.delete(x)))).then(()=>self.clients.claim()))}});
self.addEventListener('fetch',e=>{{const r=e.request;if(r.method!=='GET'||new URL(r.url).origin!==location.origin)return;
e.respondWith(fetch(r).then(res=>{{const c=res.clone();caches.open(V).then(x=>x.put(r,c));return res}}).catch(()=>caches.match(r,{{ignoreSearch:true}})))}});
'''
    open(os.path.join(ROOT, 'sw.js'), 'w', encoding='utf-8', newline='\n').write(sw)
    open(os.path.join(ROOT, 'icon.svg'), 'w', encoding='utf-8').write('<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 64 64"><rect width="64" height="64" rx="14" fill="#d63d1a"/><path d="M20 46V18h13a9 9 0 0 1 0 18H20m13 0 11 10" fill="none" stroke="#fff" stroke-width="6" stroke-linecap="round" stroke-linejoin="round"/></svg>')


def tool_page(path, title, h1, lead, work, qs, script, desc, fonts='', promise=True, note=''):
    body = f'''<section class="band"><div class="wrap">
<h1>{h1}</h1>
<p class="mut" style="margin-top:8px">{lead} {PROMISE if promise else ''}</p>
{work}</div></section>
<section class="band" style="padding-top:0"><div class="wrap prose">{note}<h2>자주 묻는 질문</h2>{faq_html(qs)}</div></section>'''
    layout(path, title, desc, body, [script], [app_ld(h1, desc, path), faq_ld(qs)], fonts)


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


build_og(); build_index(); build_photo(); build_shrink(); build_hide(); build_pdf()
build_resize(); build_merge(); build_scan(); build_sign(); build_stamp(); build_count(); build_guides(); build_info(); build_meta()
print(f'{len(PAGES)} pages built')
