# Ready2Send — 2차 도구 20개 정의 (build.py가 exec로 읽어요)
# 각 항목: f, ic, name, card, group, title, h1, lead, meta, work, qs, steps, tips, deep, scripts, promise

CARD = 'class="panel" style="display:grid;gap:4px;align-content:start"'
GRID = '<div class="tools" style="margin-top:18px;grid-template-columns:repeat(auto-fit,minmax(min(100%,380px),1fr))">'
TA = 'style="width:100%;font:inherit;font-size:16px;line-height:1.7;padding:12px;border:1px solid var(--line);border-radius:14px;background:var(--bg);color:var(--ink);resize:vertical"'


def inp(id, label, val='', typ='number', extra=''):
    return f'<label class="f">{label}<input type="{typ}" id="{id}" value="{val}" {extra}></label>'


MORE = []


def T(**k):
    k.setdefault('promise', False)
    k.setdefault('scripts', [k['f'].replace('.html', '.js')])
    MORE.append(k)


# ───────────── 글
T(f='roman.html', ic='🔤', name='이름 영문 표기 (로마자)', group='text',
  card='한글 이름을 여권·카드용 영문으로. 국어의 로마자 표기법과 흔히 쓰는 성 표기를 함께.',
  title='한글 이름 영문 변환 · 여권 영문 이름 · 로마자 표기 — Ready2Send', h1='이름 영문 표기 (로마자 변환)',
  lead='한글 이름과 주소·낱말을 국어의 로마자 표기법에 맞춰 영문으로 바꿔요.',
  meta='한글 이름을 영문으로 바꾸는 로마자 변환기. 여권 영문 이름, 성씨별 흔한 표기(Kim, Lee, Park), 주소·낱말 로마자 표기를 무료로.',
  work=GRID + f'''<div {CARD}><h3>👤 이름</h3>{inp('name', '한글 이름 (성 포함)', '홍길동', 'text', 'maxlength="10" autocomplete="off"')}<div id="out" aria-live="polite"></div></div>
<div {CARD}><h3>📍 주소·낱말</h3>{inp('word', '한글 낱말 (예: 종로, 한국어)', '신라 종로 한국어', 'text', 'autocomplete="off"')}<div id="wout" aria-live="polite"></div>
<p class="small mut" style="margin:8px 0 0">낱말은 소리 나는 대로(연음·비음화 등 기본 규칙) 바꿔요. 도로명 주소의 공식 영문은 도로명주소 안내 누리집에서 확인하세요.</p></div></div>''',
  qs=[('여권 영문 이름은 아무렇게나 정해도 되나요?', '처음 여권을 만들 때 정하는데, 한 번 정하면 바꾸기가 매우 까다로워요. 가족과 성 철자를 맞추고, 이미 쓰는 영문 이름(유학·해외 계좌 등)이 있다면 그것과 같게 하는 게 좋아요.'),
      ('왜 "이"가 I로 나와요?', '국어의 로마자 표기법대로 바꾸면 "이"는 I예요. 하지만 실제로는 Lee, Yi, Rhee를 훨씬 많이 써요. 그래서 성은 "흔히 쓰는 표기"를 함께 보여 줘요.'),
      ('이름에도 소리 나는 대로 적나요?', '아니요. 표기법에 따라 사람 이름은 음운 변화를 반영하지 않고 글자마다 적어요. 예를 들어 "복남"은 Bongnam이 아니라 Boknam이에요.')],
  steps=['한글 이름을 성까지 붙여 넣어요.', '표준 표기, 붙임표 표기, 여권식 대문자 표기가 나와요.', '성은 "흔히 쓰는 표기"도 함께 보고, 가족이 쓰는 철자와 맞춰요.', '마음에 드는 줄의 "복사"를 눌러요.'],
  tips=['로마자 표기법은 2000년에 바뀌었어요. 그 전에는 김을 Kim, 부산을 Pusan으로 적는 방식(매큔-라이샤워식)을 썼는데, 지금도 성은 예전 표기가 많이 남아 있어요. 그래서 같은 성이라도 사람마다 철자가 다른 경우가 흔해요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>여권을 처음 만들 때 영문 이름을 정할 때</li><li>해외 직구·호텔 예약·항공권에 영문 이름을 넣을 때</li><li>영문 이력서·명함·논문 저자명을 정할 때</li><li>가게 이름·지명을 영문 간판·메뉴판에 적을 때</li></ul>
<h2>꼭 같아야 하는 곳</h2>
<p>항공권의 영문 이름은 <b>여권과 한 글자도 달라서는 안 돼요</b>. 철자가 다르면 탑승이 거절될 수 있어요. 해외 송금·비자·국제운전면허도 여권 철자를 기준으로 맞추세요. 이 도구의 결과는 참고용이고, 이미 여권이 있다면 여권에 적힌 철자가 정답이에요.</p>
<h2>붙여 쓸까, 붙임표를 넣을까</h2>
<p>표기법은 이름을 붙여 쓰는 것을 원칙으로 하고, 음절 사이에 붙임표(-)를 넣는 것도 허용해요(예: Gildong, Gil-dong). 외국에서는 붙임표를 이름 두 개로 오해하거나 시스템이 빼 버리는 경우가 있어 요즘은 붙여 쓰는 사람이 많아요. 자세한 내용은 <a href="guide/passport-name.html">여권 영문 이름 정하는 법</a>에 정리했어요.</p>''')

T(f='num2kor.html', ic='💴', name='금액 한글로 쓰기', group='text',
  card='1,234,000 → "금 일백이십삼만사천원정". 계약서·영수증용 한글·한자 금액.',
  title='금액 한글 변환 · 숫자 한글로 · 계약서 금액 표기 (일금 원정) — Ready2Send', h1='금액 한글로 쓰기',
  lead='숫자 금액을 계약서·영수증에 쓰는 한글·한자 표기로 바꿔요.',
  meta='숫자를 한글 금액으로 바꾸는 변환기. "금 일백이십삼만원정", 한자 갖은자(壹貳參), 숫자+한글 단위를 계약서·영수증·차용증용으로 바로 복사.',
  work='''<div class="work" style="margin-top:18px"><div class="panel"><div class="row"><label class="f">금액 (숫자)<input type="text" id="n" inputmode="numeric" value="12,345,000" autocomplete="off" style="font-size:20px"></label>
<label class="f" style="flex:0 1 120px">단위<select id="unit"><option>원</option><option value="">없음</option></select></label></div><div id="out" aria-live="polite"></div></div>
<div class="panel"><h3>계약서 금액 쓰는 요령</h3><ul class="small" style="padding-left:18px;margin:0"><li>숫자와 한글을 <b>함께</b> 적어요: 금 일천만원정(₩10,000,000)</li><li>"일백", "일천"처럼 <b>일</b>을 붙여 앞에 글자를 끼워 넣지 못하게 해요.</li><li>끝에 <b>정</b>을 붙여 뒤에 숫자를 덧붙이지 못하게 해요.</li><li>숫자와 한글이 다르면 다툼이 생기니 두 번 확인하세요.</li></ul></div></div>''',
  qs=[('"금"과 "일금"은 뭐가 달라요?', '둘 다 "돈"이라는 뜻으로 금액 앞에 붙여요. "일금"은 "모두 합쳐"라는 느낌으로 영수증·차용증에 많이 쓰고, 계약서는 "금"을 많이 써요. 뜻은 같아서 어느 쪽을 써도 돼요.'),
      ('끝의 "정"은 꼭 붙여야 하나요?', '법으로 정해진 건 아니지만, 금액이 거기서 끝난다는 뜻이라 뒤에 숫자를 덧붙이는 변조를 막아 줘요. 계약서·영수증에는 붙이는 게 좋아요.'),
      ('한자 갖은자는 언제 써요?', '壹·貳·參처럼 획이 많은 한자는 一·二·三에 획을 더해 고치는 것을 막으려고 써요. 수표·어음·옛 양식 계약서에서 볼 수 있어요.')],
  steps=['금액을 숫자로 넣어요. 쉼표는 자동으로 붙어요.', '계약서용, 일금, 한자, 숫자+한글 단위 표기가 한 번에 나와요.', '필요한 줄의 "복사"를 눌러 문서에 붙여 넣어요.'],
  tips=['한글 금액은 네 자리마다 만·억·조로 끊어 읽어요. 1,2345,6789처럼 네 자리씩 보면 "일억 이천삼백사십오만 육천칠백팔십구"가 쉽게 읽혀요. 숫자 쉼표(세 자리)와 한글 단위(네 자리)가 달라서 헷갈리기 쉬운 부분이에요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>전세·월세 계약서, 차용증, 공사 계약서에 금액을 쓸 때</li><li>손으로 쓰는 영수증·간이 영수증을 만들 때</li><li>축의금·부의금 봉투에 금액을 적을 때</li><li>큰 숫자를 한글로 어떻게 읽는지 확인할 때</li></ul>
<h2>자주 틀리는 금액 표기</h2>
<ul><li><b>10,000,000원</b>은 "금 일천만원정"이에요. "금 천만원정"보다 "일천"이 변조를 막는 데 좋아요.</li>
<li><b>1,500,000원</b>은 "금 일백오십만원정". 백만 단위의 "일"을 빼먹기 쉬워요.</li>
<li><b>100,000,000원</b>은 "금 일억원정". 만 단위가 0이면 "만"을 쓰지 않아요.</li></ul>
<p>계약서 쓰는 요령은 <a href="guide/contract-amount.html">계약서·차용증 금액 쓰는 법</a>에 더 자세히 정리했어요.</p>''')

T(f='case.html', ic='🔠', name='글자 바꾸기 (대소문자·초성)', group='text',
  card='영문 대문자·소문자·첫 글자, 전각↔반각, 한글 초성·자모 분리, 띄어쓰기 없애기.',
  title='대소문자 변환 · 초성 추출 · 전각 반각 변환 · 자모 분리 — Ready2Send', h1='글자 바꾸기',
  lead='영문 대소문자, 전각·반각, 한글 초성 뽑기, 자모 분리를 한 번에 해요.',
  meta='영어 대문자·소문자·첫 글자 대문자 변환, 전각↔반각, 한글 초성 추출, 자모 분리, 띄어쓰기 제거, camelCase·snake_case 변환 무료 도구.',
  work=f'''<div class="row" style="margin-top:18px;align-items:stretch"><label class="f" style="min-width:min(100%,300px)">바꿀 글<textarea id="src" rows="8" {TA}>Hello World! 안녕하세요 Ready2Send</textarea></label>
<label class="f" style="min-width:min(100%,300px)">결과<textarea id="dst" rows="8" readonly {TA}></textarea></label></div>
<div class="chips" id="ops" style="margin-top:4px"><button type="button" class="chip" data-op="up">ABC 대문자</button><button type="button" class="chip" data-op="lo">abc 소문자</button><button type="button" class="chip" data-op="title">Abc 단어 첫 글자</button><button type="button" class="chip" data-op="sent">Abc. 문장 첫 글자</button><button type="button" class="chip" data-op="swap">aBC 뒤집기</button>
<button type="button" class="chip" data-op="half">ＡＢ→AB 반각</button><button type="button" class="chip" data-op="full">AB→ＡＢ 전각</button><button type="button" class="chip" data-op="cho">ㅎㄱ 초성</button><button type="button" class="chip" data-op="jamo">ㅎㅏㄴ 자모 분리</button><button type="button" class="chip" data-op="nosp">띄어쓰기 없애기</button><button type="button" class="chip" data-op="camel">camelCase</button><button type="button" class="chip" data-op="snake">snake_case</button></div>
<div class="row" style="margin-top:10px"><button type="button" class="btn" id="copy" style="flex:0 0 auto">결과 복사</button><button type="button" class="btn ghost" id="back" style="flex:0 0 auto">결과를 다시 원문으로</button></div>''',
  qs=[('전각·반각이 뭐예요?', '전각은 한글 한 글자와 같은 폭(ＡＢＣ), 반각은 그 절반 폭(ABC)이에요. 엑셀·쇼핑몰에서 붙여 넣은 영문·숫자가 ＡＢＣ처럼 넓게 보이면 반각으로 바꾸면 돼요.'),
      ('초성은 어디에 써요?', '초성 퀴즈를 만들거나, 이름을 초성으로만 표시(ㅎㄱㄷ)할 때, 검색어를 초성으로 만들 때 써요.'),
      ('바꾼 글이 저장되나요?', '아니요. 모두 이 브라우저 안에서 바꾸고 어디에도 보내지 않아요.')],
  steps=['바꿀 글을 왼쪽에 붙여 넣어요.', '아래 단추 중 원하는 변환을 눌러요. 결과가 오른쪽에 바로 나와요.', '"결과 복사"로 가져가거나, "결과를 다시 원문으로"로 여러 변환을 이어서 해요.'],
  tips=['"단어 첫 글자"는 제목·이름에, "문장 첫 글자"는 마침표 뒤 첫 글자만 대문자로 할 때 써요. 영어 제목 규칙(전치사는 소문자 등)까지는 따지지 않으니, 공식 제목은 한 번 더 확인하세요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>CAPS LOCK으로 잘못 친 영문을 소문자로 되돌릴 때</li><li>영문 이름·주소를 모두 대문자로 적어야 하는 서식(여권, 해외 배송)에 맞출 때</li><li>엑셀·PDF에서 복사한 전각 숫자(１２３)를 계산되는 숫자로 바꿀 때</li><li>초성 퀴즈·수업 자료를 만들 때</li><li>개발할 때 변수 이름을 camelCase·snake_case로 맞출 때</li></ul>
<h2>한글은 어떻게 나뉘나요</h2>
<p>한글 한 글자는 초성(첫소리)·중성(가운뎃소리)·종성(받침)으로 이루어져 있어요. "한"은 ㅎ + ㅏ + ㄴ이에요. 컴퓨터는 11,172개의 완성된 글자에 번호를 붙여 저장하는데, 이 번호를 계산하면 어느 초성·중성·종성으로 되어 있는지 알 수 있어요. 이 도구는 그 방법으로 초성을 뽑고 자모를 나눠요.</p>''')

T(f='lines.html', ic='📋', name='줄 정리 (중복 제거·정렬)', group='text',
  card='명단·목록의 중복 줄 지우기, 가나다 정렬, 빈 줄 지우기, 번호 붙이기, 쉼표↔줄 바꾸기.',
  title='중복 제거 · 가나다 정렬 · 줄 번호 · 명단 정리 도구 — Ready2Send', h1='줄 정리 (중복 제거·정렬)',
  lead='명단·목록을 붙여 넣고 중복 지우기, 정렬, 번호 붙이기를 바로 해요.',
  meta='텍스트 줄 정리 도구: 중복 줄 제거, 가나다·숫자 정렬, 빈 줄 삭제, 줄 번호 붙이기, 쉼표로 이어 붙이기, 무작위 섞기. 명단·키워드 정리에.',
  work=f'''<div class="work wl" style="margin-top:18px"><div><textarea id="ta" rows="14" {TA}>사과
바나나
사과
귤
딸기

바나나
10번
2번</textarea><p class="small mut" id="st" style="margin:6px 0 0" aria-live="polite"></p></div>
<div class="panel"><h3>정리하기</h3><div class="chips" id="ops"><button type="button" class="chip" data-op="dedup">중복 지우기</button><button type="button" class="chip" data-op="blank">빈 줄 지우기</button><button type="button" class="chip" data-op="trim">앞뒤 공백 지우기</button>
<button type="button" class="chip" data-op="sort">가나다 정렬</button><button type="button" class="chip" data-op="rsort">거꾸로 정렬</button><button type="button" class="chip" data-op="len">짧은 순</button><button type="button" class="chip" data-op="rev">순서 뒤집기</button><button type="button" class="chip" data-op="shuffle">섞기</button>
<button type="button" class="chip" data-op="num">번호 붙이기</button><button type="button" class="chip" data-op="unnum">번호·글머리 지우기</button><button type="button" class="chip" data-op="comma">쉼표로 잇기</button><button type="button" class="chip" data-op="split">쉼표 → 줄</button></div>
<label class="small" style="display:block;margin-top:10px"><input type="checkbox" id="ci" checked> 중복 찾을 때 영문 대소문자 무시</label>
<div class="btns"><button type="button" class="btn wide" id="copy">복사</button><button type="button" class="btn ghost wide" id="undo" disabled>되돌리기</button></div></div></div>''',
  qs=[('정렬 순서는 어떻게 되나요?', '한국어 사전 순서(가나다)를 따르고, 숫자는 크기대로 정렬해요. 그래서 "2번"이 "10번"보다 앞에 와요.'),
      ('엑셀에서 복사해도 되나요?', '네. 엑셀의 한 열을 복사해 붙이면 한 칸이 한 줄이 돼요. 정리한 뒤 복사해서 다시 엑셀에 붙여 넣으면 돼요.'),
      ('명단이 서버에 남나요?', '아니요. 붙여 넣은 글은 이 브라우저 안에서만 정리돼요.')],
  steps=['정리할 목록을 붙여 넣어요. 한 줄에 하나씩이에요.', '오른쪽 단추로 원하는 정리를 눌러요. 여러 개를 차례로 눌러도 돼요.', '잘못 눌렀으면 "되돌리기", 다 됐으면 "복사"를 눌러요.'],
  tips=['출석부·참가자 명단처럼 여러 사람이 각자 적은 목록을 합칠 때는 "앞뒤 공백 지우기 → 중복 지우기 → 가나다 정렬" 순서로 누르면 깔끔해져요. 띄어쓰기 하나만 달라도 다른 줄로 보니, 이름 사이 공백이 섞여 있다면 먼저 맞춰 주세요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>여러 사람이 낸 참가 신청 명단에서 겹치는 이름을 지울 때</li><li>블로그·쇼핑몰 키워드 목록을 정리할 때</li><li>단어장·재료 목록을 가나다순으로 정렬할 때</li><li>"사과, 배, 귤"처럼 쉼표로 이어진 글을 한 줄씩 나눌 때(또는 그 반대)</li><li>발표 순서를 무작위로 섞을 때 (<a href="pick.html">제비뽑기</a>도 있어요)</li></ul>
<h2>중복은 어떻게 판단하나요</h2>
<p>줄 앞뒤의 공백은 무시하고 비교해요. "영문 대소문자 무시"를 켜면 Apple과 apple을 같은 줄로 봐요. 처음 나온 줄을 남기고 뒤에 나온 같은 줄을 지워서, 원래 순서는 그대로 유지돼요.</p>''')

T(f='tts.html', ic='🔊', name='글 읽어 주기 (TTS)', group='text',
  card='붙여 넣은 글을 소리 내어 읽어 줘요. 빠르기·목소리 조절, 기기 음성으로 안전하게.',
  title='글 읽어주기 · 텍스트 음성 변환(TTS) 무료 · 한국어 — Ready2Send', h1='글 읽어 주기',
  lead='글을 붙여 넣으면 브라우저가 소리 내어 읽어 줘요. 원고 연습, 눈 쉬기, 듣기 공부에.',
  meta='한국어 텍스트 음성 변환(TTS) 무료 도구. 글을 붙여 넣으면 읽어 주고, 빠르기·높낮이·목소리를 고를 수 있어요. 기기 음성을 쓰면 글이 밖으로 나가지 않아요.',
  work=f'''<div class="work wl" style="margin-top:18px"><div><textarea id="ta" rows="12" {TA}>안녕하세요. Ready2Send 글 읽어 주기입니다. 원고를 붙여 넣고 읽기 단추를 누르면 소리 내어 읽어 드려요.</textarea><p class="small mut" id="len" style="margin:6px 0 0"></p></div>
<div class="panel" id="vw"><label class="f">목소리<select id="voice"><option>목소리를 불러오는 중…</option></select></label><p class="small" id="vnote" style="margin:0 0 10px"></p>
<label class="f">빠르기 <span class="mut" id="ratev">1.0</span><input type="range" id="rate" min="0.5" max="2" step="0.1" value="1"></label>
<label class="f">높낮이 <span class="mut" id="pitchv">1.0</span><input type="range" id="pitch" min="0.5" max="1.5" step="0.1" value="1"></label>
<div class="btns"><button type="button" class="btn wide" id="play">▶ 읽기</button><button type="button" class="btn ghost wide" id="pause">⏯ 잠시 멈춤/계속</button><button type="button" class="btn ghost wide" id="stop">■ 멈춤</button></div><p class="small" id="state" aria-live="polite" style="margin:10px 0 0"></p></div></div>''',
  qs=[('소리 파일(MP3)로 저장할 수 있나요?', '브라우저의 읽어 주기 기능은 소리를 바로 내보낼 뿐 파일로 저장하는 기능을 주지 않아요. 저장이 꼭 필요하면 휴대폰 화면 녹화의 소리 녹음을 쓰세요.'),
      ('목소리 목록이 사람마다 달라요.', '목소리는 휴대폰·컴퓨터에 깔린 음성을 그대로 써서 기기마다 달라요. 한국어 목소리가 없다면 기기 설정의 "텍스트 음성 변환"에서 한국어 음성을 내려받으세요.'),
      ('글이 밖으로 나가나요?', '"기기 음성"은 글을 밖으로 보내지 않아요. 크롬의 Google 목소리처럼 "온라인 음성"이라고 표시된 것은 브라우저 회사 서버에서 소리를 만들 수 있어서, 개인정보가 든 글에는 기기 음성을 고르세요.')],
  steps=['읽을 글을 붙여 넣어요.', '목소리를 고르고 빠르기·높낮이를 맞춰요. "기기 음성"이 개인정보에 안전해요.', '"읽기"를 눌러요. 중간에 잠시 멈추거나 멈출 수 있어요.'],
  tips=['발표 원고를 귀로 들어 보면 눈으로 읽을 때 못 찾던 어색한 문장과 너무 긴 문장이 잘 들려요. 빠르기 1.0 기준으로 걸린 시간이 실제 발표 시간과 비슷해요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>발표·면접 원고를 귀로 들으며 다듬을 때</li><li>긴 글을 눈 대신 귀로 들을 때 (눈이 피곤하거나 다른 일을 하며)</li><li>아이에게 동화·받아쓰기 문장을 읽어 줄 때</li><li>외국어 문장의 발음을 들어 볼 때 (그 언어의 목소리를 고르세요)</li></ul>
<h2>잘 읽게 하는 요령</h2>
<p>숫자·기호는 목소리마다 읽는 방법이 달라요. "3/4"는 "4분의 3"처럼 원하는 읽기로 적어 두면 정확해요. 문장 끝에 마침표를 꼭 찍으면 쉬는 곳이 자연스러워지고, 긴 글은 문장 단위로 나눠 차례로 읽어요.</p>''')

T(f='pick.html', ic='🎲', name='제비뽑기·조 나누기', group='text',
  card='명단에서 당첨자 뽑기, 무작위 조 편성, 발표 순서, 숫자 추첨. 공정한 암호용 난수.',
  title='제비뽑기 · 랜덤 뽑기 · 조 나누기 · 순서 정하기 무료 — Ready2Send', h1='제비뽑기·조 나누기',
  lead='명단을 넣고 당첨자 뽑기, 조 나누기, 순서 정하기, 숫자 추첨을 공정하게 해요.',
  meta='온라인 제비뽑기와 랜덤 조 편성 도구. 이름 명단에서 당첨자 추첨, 무작위 조 나누기, 발표 순서 정하기, 숫자 추첨을 암호용 난수로 공정하게.',
  work=f'''<div class="work wl" style="margin-top:18px"><div><label class="f">명단 (한 줄에 한 명, 또는 쉼표로)<textarea id="ta" rows="10" {TA} placeholder="김하늘&#10;이바다&#10;박구름"></textarea></label>
<button type="button" class="btn ghost" id="ex">예시 명단</button><div class="panel" id="out" hidden aria-live="polite" style="margin-top:14px"></div></div>
<div class="panel"><h3>🎉 당첨자 뽑기</h3><div class="row">{inp('k', '몇 명', 1, 'number', 'min="1"')}<button type="button" class="btn" id="bPick" style="flex:0 0 auto">뽑기</button></div>
<h3>👥 조 나누기</h3><div class="row">{inp('g', '몇 조', 2, 'number', 'min="2"')}<button type="button" class="btn" id="bGroup" style="flex:0 0 auto">나누기</button></div>
<h3>🔢 순서 정하기</h3><button type="button" class="btn" id="bOrder">순서 섞기</button>
<h3>🎱 숫자 추첨</h3><div class="row">{inp('na', '부터', 1)}{inp('nb', '까지', 45)}{inp('nk', '개', 1, 'number', 'min="1"')}</div><label class="small"><input type="checkbox" id="nu" checked> 같은 숫자 안 나오게</label><button type="button" class="btn" id="bNum" style="margin-top:8px">숫자 뽑기</button></div></div>''',
  qs=[('정말 공정한가요?', '브라우저의 암호용 난수(crypto.getRandomValues)를 쓰고, 특정 결과로 치우치지 않게 고르는 방법(거부 샘플링, 피셔-예이츠 섞기)을 써요. 운영자도 결과를 미리 알거나 조정할 수 없어요.'),
      ('조 인원이 딱 나누어 떨어지지 않으면요?', '섞은 뒤 1조부터 차례로 한 명씩 넣어서, 조끼리 인원 차이가 최대 한 명이 되게 해요.'),
      ('결과를 남길 수 있나요?', '결과 아래에 뽑은 시각이 함께 나와요. 화면을 캡처해 두면 기록으로 쓸 수 있어요.')],
  steps=['명단을 한 줄에 한 명씩 넣어요. 엑셀 열을 복사해도 돼요.', '당첨자 뽑기, 조 나누기, 순서 정하기 중 하나를 눌러요.', '숫자만 필요하면 "숫자 추첨"에서 범위를 정해 뽑아요.'],
  tips=['여럿이 지켜보는 추첨이라면 화면을 함께 보면서 누르고, 결과를 바로 캡처해 공유하면 뒷말이 없어요. 같은 이름이 두 번 들어가면 당첨 확률이 두 배가 되니 먼저 <a href="lines.html">줄 정리</a>로 중복을 지우세요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>수업 시간 발표 순서·모둠을 정할 때</li><li>회사·동아리 경품 추첨, 이벤트 당첨자를 뽑을 때</li><li>당번·청소 구역을 정할 때</li><li>단체 여행 방 배정을 할 때</li></ul>
<h2>"무작위"를 컴퓨터는 어떻게 만들까</h2>
<p>흔히 쓰는 Math.random은 빠르지만 예측할 수 있는 방식이라 추첨에는 아쉬워요. 이 도구는 보안용으로 만든 난수(Web Crypto)를 쓰고, 0부터 n-1까지 고를 때 나머지 계산 때문에 앞 번호가 조금 더 잘 나오는 문제(치우침)를 없애는 방법으로 골라요. 섞기는 카드 섞기의 표준인 피셔-예이츠 방법이에요.</p>''')

# ───────────── 돈 계산
T(f='loan.html', ic='🏦', name='대출 이자 계산기', group='money',
  card='원리금균등·원금균등·만기일시 상환. 매달 낼 돈, 총 이자, 회차별 상환표.',
  title='대출 이자 계산기 · 원리금균등 원금균등 만기일시 상환표 — Ready2Send', h1='대출 이자 계산기',
  lead='대출 금액·금리·기간을 넣으면 상환 방식별 매달 낼 돈과 총 이자를 계산해요.',
  meta='대출 이자 계산기: 원리금균등상환, 원금균등상환, 만기일시상환별 월 상환액·총 이자·회차별 상환표. 거치기간 반영. 주택담보·신용대출 비교에.',
  work='''<div class="work" style="margin-top:18px"><div class="panel"><div class="row"><label class="f">대출 금액 (만원)<input type="number" id="P" value="10000" min="0"></label><label class="f">연 금리 (%)<input type="number" id="rate" value="4.5" step="0.01" min="0"></label></div>
<div class="row"><label class="f">상환 기간 (개월)<input type="number" id="n" value="360" min="1"></label><label class="f">거치 기간 (개월)<input type="number" id="grace" value="0" min="0"></label></div>
<label class="f">상환 방식<select id="type"><option value="equal">원리금균등 (매달 같은 돈)</option><option value="principal">원금균등 (원금을 똑같이)</option><option value="bullet">만기일시 (이자만 내다 끝에 원금)</option></select></label><div id="out" aria-live="polite"></div></div>
<div class="panel"><h3>회차별 상환표</h3><div class="tbl" id="tb" style="max-height:420px;overflow:auto"></div></div></div>''',
  qs=[('원리금균등과 원금균등 중 뭐가 이자가 적어요?', '원금균등이 총 이자가 적어요. 원금을 빨리 갚아 남은 원금이 빨리 줄기 때문이에요. 대신 처음 몇 년은 매달 내는 돈이 원리금균등보다 많아요.'),
      ('은행 계산과 조금 달라요.', '이 계산기는 한 달을 1/12년으로 보고 계산해요. 은행은 실제 일수(한 달 28~31일)로 이자를 계산하고 원 단위를 처리하는 방법이 달라 몇 원~몇백 원 차이가 날 수 있어요.'),
      ('거치 기간은 뭐예요?', '처음 일정 기간 동안 원금은 갚지 않고 이자만 내는 기간이에요. 거치 기간이 길수록 총 이자는 늘어나요.')],
  steps=['대출 금액을 만원 단위로, 연 금리를 %로 넣어요.', '상환 기간을 개월로 넣어요. 30년은 360개월이에요.', '상환 방식을 바꿔 가며 매달 낼 돈과 총 이자를 비교해요.', '오른쪽 표에서 회차별로 원금·이자·남은 원금을 확인해요.'],
  tips=['같은 금리라도 상환 방식에 따라 총 이자가 크게 달라져요. 1억 원을 연 4.5%로 30년 빌리면, 원리금균등은 총 이자가 약 8,240만 원, 원금균등은 약 6,770만 원이에요. 이 계산기는 이해를 돕는 참고용이며, 실제 조건은 금융회사의 상품 설명서를 확인하세요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>주택담보대출·전세자금대출의 매달 낼 돈을 미리 가늠할 때</li><li>상환 방식이나 기간을 바꾸면 이자가 얼마나 달라지는지 비교할 때</li><li>중도에 갚으면 얼마나 줄어드는지 감을 잡을 때 (남은 원금 열을 보세요)</li><li>신용대출·자동차 할부의 총 비용을 확인할 때</li></ul>
<h2>세 가지 상환 방식</h2>
<ul><li><b>원리금균등</b>: 원금과 이자를 합한 금액이 매달 같아요. 처음엔 이자 비중이 크고 갈수록 원금 비중이 커져요. 매달 나가는 돈이 일정해서 계획 세우기 쉬워요.</li>
<li><b>원금균등</b>: 원금을 매달 똑같이 나눠 갚고, 이자는 남은 원금에 붙어요. 처음 부담이 크지만 갈수록 줄고, 총 이자가 가장 적어요.</li>
<li><b>만기일시</b>: 기간 동안 이자만 내고 마지막에 원금을 한꺼번에 갚아요. 매달 부담은 가장 작지만 총 이자는 가장 많아요.</li></ul>
<p>더 자세한 비교는 <a href="guide/loan-types.html">대출 상환 방식 비교</a>에 정리했어요.</p>''')

T(f='saving.html', ic='🐷', name='예금·적금 이자 계산기', group='money',
  card='정기예금·적금의 세전·세후 이자. 단리·월복리, 이자 세금 15.4%·비과세 비교.',
  title='적금 이자 계산기 · 예금 이자 계산기 · 세후 이자 (15.4%) — Ready2Send', h1='예금·적금 이자 계산기',
  lead='맡기는 돈, 금리, 기간을 넣으면 만기에 받는 돈을 세금까지 빼서 계산해요.',
  meta='정기예금·정기적금 이자 계산기. 단리·월복리, 일반과세 15.4%·세금우대 9.5%·비과세별 세후 이자와 만기 수령액을 바로 계산.',
  work='''<div class="work" style="margin-top:18px"><div class="panel"><label class="f">종류<select id="kind"><option value="ins">적금 (매달 넣기)</option><option value="dep">예금 (한 번에 맡기기)</option></select></label>
<div class="row"><label class="f" id="amtL">매달 넣는 돈 (만원)<input type="number" id="amt" value="50" min="0"></label><label class="f">연 이율 (%)<input type="number" id="rate" value="3.5" step="0.01" min="0"></label></div>
<div class="row"><label class="f">기간 (개월)<input type="number" id="n" value="12" min="1"></label><label class="f">이자 계산<select id="comp"><option value="s">단리</option><option value="c">월복리</option></select></label></div>
<label class="f">이자 세금<select id="tax"><option value="15.4">일반과세 15.4%</option><option value="9.5">세금우대 9.5%</option><option value="1.4">농특세만 1.4%</option><option value="0">비과세 0%</option></select></label></div>
<div class="panel"><div id="out" aria-live="polite"></div></div></div>''',
  qs=[('연 5% 적금인데 이자가 왜 이렇게 적어요?', '적금은 첫 달에 넣은 돈만 12개월 이자를 받고, 마지막 달에 넣은 돈은 1개월 이자만 받아요. 그래서 실제 받는 이자는 "전체 원금 × 5%"의 절반 정도예요.'),
      ('이자 세금 15.4%는 뭐예요?', '이자소득세 14%에 지방소득세 1.4%(소득세의 10%)를 더한 값이에요. 은행이 이자를 줄 때 미리 떼고 줘요.'),
      ('단리와 월복리 차이가 커요?', '기간이 짧으면 차이가 작아요. 1년 적금은 몇백 원~몇천 원 정도이고, 기간이 길고 금액이 클수록 차이가 커져요.')],
  steps=['적금인지 예금인지 골라요.', '금액(만원), 연 이율, 기간(개월)을 넣어요.', '상품 설명서에 적힌 대로 단리·월복리를 고르고, 이자 세금 종류를 골라요.', '세후에 받는 돈과 실제 수익률을 확인해요.'],
  tips=['적금 금리는 "연 이율"로 적지만, 실제 원금 대비 수익률은 그 절반 정도라는 점을 기억하세요. 같은 돈이라면 이율이 조금 낮은 예금이 적금보다 이자를 더 받는 경우도 많아요. 이 계산은 이해를 돕는 참고용이고, 실제 이자는 은행의 계산 방식에 따라 조금 다를 수 있어요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>적금 상품 여러 개를 놓고 만기에 실제로 받는 돈을 비교할 때</li><li>"연 10% 특판 적금"이 실제로 얼마를 주는지 확인할 때</li><li>예금과 적금 중 어느 쪽이 나은지 비교할 때</li><li>세금우대·비과세 계좌로 하면 얼마나 더 받는지 볼 때</li></ul>
<h2>적금 이자 계산법 (단리)</h2>
<p>매달 a원씩 n개월 넣으면, 첫 달 돈은 n개월, 둘째 달 돈은 n−1개월… 마지막 달 돈은 1개월 이자를 받아요. 그래서 이자 = a × 연이율/12 × n(n+1)/2예요. 매달 50만 원을 연 3.5%로 12개월 넣으면 세전 이자는 50만 × 0.035/12 × 78 = 113,750원이에요.</p>
<p>세금 종류와 상품 고르는 법은 <a href="guide/saving-interest.html">예금·적금 이자와 세금</a>에 정리했어요.</p>''')

T(f='wage.html', ic='⏱️', name='시급·주휴수당 계산기', group='money',
  card='시급과 근무 시간으로 주휴수당, 한 주·한 달 예상 급여. 최저임금 확인까지.',
  title='주휴수당 계산기 · 시급 월급 계산 · 2026 최저임금 — Ready2Send', h1='시급·주휴수당 계산기',
  lead='시급과 일하는 시간을 넣으면 주휴수당과 한 주·한 달 급여를 계산해요.',
  meta='주휴수당 계산기: 시급과 주당 근무시간으로 주휴수당, 주급, 월급(세전)을 계산. 2026년 최저임금 10,320원 기준 확인. 아르바이트·단시간 근로자용.',
  work='''<div class="work" style="margin-top:18px"><div class="panel"><div class="row"><label class="f">시급 (원)<input type="number" id="h" value="10320" min="0"></label><label class="f">최저임금 (원)<input type="number" id="min" value="10320" min="0"></label></div>
<button type="button" class="chip" id="useMin">최저임금을 시급으로</button>
<div class="row" style="margin-top:10px"><label class="f">한 주 근무일<input type="number" id="days" value="5" min="0" max="7" step="1"></label><label class="f">하루 근무시간 (쉬는 시간 뺀)<input type="number" id="per" value="4" min="0" max="24" step="0.5"></label></div><p class="small" id="wk"></p></div>
<div class="panel"><div id="out" aria-live="polite"></div></div></div>''',
  qs=[('주휴수당은 누구나 받나요?', '한 주에 정해진 근무시간(소정근로시간)이 15시간 이상이고, 그 주에 정해진 날을 모두 나왔다면 받을 수 있어요. 아르바이트·단시간 근로자도 마찬가지예요.'),
      ('주휴수당은 어떻게 계산해요?', '(한 주 근무시간 ÷ 40) × 8 × 시급이에요. 주 40시간 이상 일하면 8시간분이 최대예요. 주 20시간 일하면 4시간분이 주휴수당이에요.'),
      ('한 달 월급이 왜 4주가 아니에요?', '한 달은 평균 약 4.345주(365일 ÷ 7 ÷ 12)라서 4주로 계산하면 적게 나와요. 주 40시간 근무의 월 유급시간이 209시간인 것도 이렇게 계산한 거예요.')],
  steps=['시급을 넣어요. "최저임금을 시급으로"를 누르면 올해 최저임금이 들어가요.', '한 주에 며칠, 하루 몇 시간 일하는지 넣어요. 쉬는 시간은 빼요.', '주휴수당, 한 주 합계, 한 달 예상 급여를 확인해요.'],
  tips=['2026년 최저임금은 시간당 10,320원이에요(주 40시간 기준 월 2,156,880원). 계산 결과는 세금·4대보험을 빼기 전 금액이고, 야간·연장·휴일 근무 가산(5인 이상 사업장)은 넣지 않았어요. 정확한 판단은 고용노동부 상담(국번 없이 1350)에 확인하세요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>아르바이트 면접 전에 한 달에 얼마 받을지 계산할 때</li><li>받은 급여에 주휴수당이 들어갔는지 확인할 때</li><li>근무 시간을 늘리거나 줄이면 급여가 어떻게 바뀌는지 볼 때</li><li>사장님이 아르바이트생 인건비를 미리 계산할 때</li></ul>
<h2>주휴수당 계산 예시</h2>
<p>시급 10,320원, 주 5일 하루 4시간(주 20시간) 일하면 한 주 근무 급여는 206,400원이에요. 주휴시간은 20 ÷ 40 × 8 = 4시간이라 주휴수당은 41,280원, 한 주 합계는 247,680원이에요. 한 달로 치면 (20 + 4) × 4.345 ≈ 104.3시간, 약 107만 6천 원이에요.</p>
<p>조건과 예외는 <a href="guide/weekly-holiday-pay.html">주휴수당 조건과 계산법</a>에 자세히 정리했어요.</p>''')

T(f='split.html', ic='🧾', name='더치페이·모임 정산', group='money',
  card='총액 N빵, 그리고 여러 명이 나눠 낸 돈을 "누가 누구에게 얼마" 보낼지 자동 정산.',
  title='더치페이 계산기 · N빵 · 모임 회비 정산 (누가 누구에게) — Ready2Send', h1='더치페이·모임 정산',
  lead='총액을 나누거나, 여럿이 나눠 낸 돈을 "누가 누구에게 얼마" 보낼지 정리해요.',
  meta='더치페이 계산기와 모임 정산 도구. 총액 N빵, 반올림 단위, 여러 사람이 나눠 결제한 금액을 누가 누구에게 얼마 보낼지 최소 송금으로 자동 계산.',
  work=GRID + f'''<div {CARD}><h3>➗ 총액 나누기 (N빵)</h3><div class="row">{inp('tot', '총액 (원)', 87000)}{inp('ppl', '사람 수', 4, 'number', 'min="1"')}<label class="f">올림 단위<select id="round"><option value="10">10원</option><option value="100" selected>100원</option><option value="1000">1,000원</option></select></label></div><div id="o1" aria-live="polite"></div></div>
<div {CARD}><h3>🔁 나눠 낸 돈 정산</h3><label class="f">"이름 낸 돈"을 한 줄씩 (안 낸 사람은 0)<textarea id="paid" rows="6" {TA}>민수 120000
지영 45000
현우 0
수진 35000</textarea></label><div id="o2" aria-live="polite"></div><button type="button" class="btn ghost" id="copy">정산 결과 복사</button></div></div>''',
  qs=[('정산은 어떤 방법으로 짝지어요?', '모두가 낸 돈을 더해 사람 수로 나눈 "한 사람 몫"을 구하고, 덜 낸 사람이 더 낸 사람에게 보내도록 큰 금액부터 짝지어요. 대부분 송금 횟수가 가장 적게 나와요.'),
      ('1원 단위까지 딱 맞나요?', '보내기 편하게 10원 단위로 반올림해서, 정산 뒤에 몇 원 차이가 날 수 있어요.'),
      ('술 안 마신 사람은 덜 내게 할 수 있나요?', '지금은 모두 같은 몫으로 나눠요. 따로 계산할 항목은 먼저 빼고 남은 금액을 나누세요.')],
  steps=['한 사람이 다 냈다면 왼쪽 "총액 나누기"에 총액과 사람 수를 넣어요.', '여러 사람이 나눠 냈다면 오른쪽에 "이름 금액"을 한 줄씩 적어요.', '누가 누구에게 얼마를 보내면 되는지 나와요. "정산 결과 복사"로 단체방에 붙여 넣어요.'],
  tips=['여행처럼 결제를 여러 번 한 경우, 사람마다 낸 돈을 합쳐 한 줄로 적으면 돼요. 같은 이름을 두 줄로 적으면 다른 사람으로 보니, 한 사람은 한 줄에 합계로 적어 주세요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>회식·모임 밥값을 나눌 때</li><li>여행에서 숙소는 A가, 식사는 B가, 기름값은 C가 낸 걸 한 번에 정리할 때</li><li>동아리·반 모임 회비 정산을 공지할 때</li><li>룸메이트끼리 공과금·장보기 비용을 나눌 때</li></ul>
<h2>정산 예시</h2>
<p>민수 12만, 지영 4만 5천, 현우 0, 수진 3만 5천 원을 냈다면 총 20만 원, 한 사람 몫은 5만 원이에요. 현우는 5만 원, 수진은 1만 5천 원, 지영은 5천 원이 모자라고, 민수는 7만 원을 더 냈어요. 그래서 세 사람이 모두 민수에게 보내면 끝나요.</p>
<p>깔끔한 정산 요령은 <a href="guide/group-settle.html">모임 회비 깔끔하게 정산하는 법</a>에 있어요.</p>''')

T(f='fuel.html', ic='⛽', name='기름값(유류비) 계산기', group='money',
  card='거리·연비·리터당 가격으로 기름값. 왕복, 통행료, 몇 명이 나눌지까지.',
  title='유류비 계산기 · 기름값 계산 · 연비 왕복 통행료 — Ready2Send', h1='기름값(유류비) 계산기',
  lead='가는 거리, 차 연비, 기름값을 넣으면 드는 기름과 비용을 계산해요.',
  meta='유류비 계산기: 거리(km), 연비(km/L), 리터당 유가로 기름값과 필요한 연료량 계산. 왕복·통행료·동승자 나누기까지. 여행·출퇴근 비용 계산에.',
  work='''<div class="work" style="margin-top:18px"><div class="panel"><div class="row"><label class="f">거리 (km, 편도)<input type="number" id="d" value="400" min="0"></label><label class="f">연비 (km/L)<input type="number" id="e" value="12" step="0.1" min="0"></label></div>
<div class="row"><label class="f">기름값 (원/L)<input type="number" id="p" value="1650" min="0"></label><label class="f">통행료 (원, 편도)<input type="number" id="toll" value="19000" min="0"></label></div>
<div class="row"><label class="f">나눌 사람<input type="number" id="k" value="2" min="1"></label><label class="small" style="align-self:center"><input type="checkbox" id="rt" checked> 왕복</label></div></div>
<div class="panel"><div id="out" aria-live="polite"></div></div></div>''',
  qs=[('내 차 연비는 어떻게 알아요?', '계기판의 평균 연비를 보거나, 기름을 가득 넣은 뒤 다음에 가득 넣을 때까지 달린 거리를 넣은 기름 양으로 나누면 실제 연비예요. 자동차 등록증·제원표의 "복합 연비"는 실제보다 조금 높게 나오는 편이에요.'),
      ('전기차는요?', '연비 칸에 "km/kWh"(전비), 기름값 칸에 "원/kWh"(충전 요금)를 넣으면 똑같이 계산돼요.'),
      ('고속도로와 시내 연비가 달라요.', '고속도로 정속 주행이 연비가 가장 좋고, 막히는 시내는 훨씬 나빠요. 섞여 있다면 평균 연비를 조금 낮춰 잡는 게 안전해요.')],
  steps=['편도 거리를 km로 넣어요. 지도 앱 길찾기의 거리를 쓰면 돼요.', '차 연비와 리터당 기름값을 넣어요.', '통행료와 왕복 여부, 나눌 사람 수를 정해요.'],
  tips=['기름값은 주유소마다 리터당 100~200원씩 차이 나기도 해요. 장거리 여행이면 미리 싼 주유소를 찾아 두는 것만으로 몇천 원을 아낄 수 있어요. 오피넷(한국석유공사)에서 지역별 기름값을 볼 수 있어요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>여행·귀성길 차량 비용을 미리 계산할 때</li><li>카풀·동승자와 기름값을 나눌 때</li><li>자가용 출퇴근과 대중교통 비용을 비교할 때</li><li>출장 유류비를 정산할 때</li></ul>
<h2>계산식</h2>
<p>필요한 기름(L) = 거리 ÷ 연비, 기름값 = 필요한 기름 × 리터당 가격이에요. 400km를 연비 12km/L 차로 가면 약 33.3L, 리터당 1,650원이면 약 55,000원이에요. 왕복이면 두 배, 여기에 통행료를 더해요.</p>''')

# ───────────── 생활 계산
T(f='bmi.html', ic='⚖️', name='BMI 계산기', group='calc',
  card='키와 몸무게로 체질량지수(BMI)와 비만 단계. 대한비만학회 기준, 정상 체중 범위.',
  title='BMI 계산기 · 비만도 계산 · 정상 체중 범위 (대한비만학회 기준) — Ready2Send', h1='BMI 계산기',
  lead='키와 몸무게로 체질량지수(BMI)와 한국 기준 비만 단계를 확인해요.',
  meta='BMI(체질량지수) 계산기. 키·몸무게로 BMI와 대한비만학회 기준 비만 단계(저체중·정상·비만 전 단계·1~3단계 비만), 내 키의 정상 체중 범위를 계산.',
  work='''<div class="work" style="margin-top:18px"><div class="panel"><div class="row"><label class="f">키 (cm)<input type="number" id="h" value="170" step="0.1" min="0"></label><label class="f">몸무게 (kg)<input type="number" id="w" value="65" step="0.1" min="0"></label></div>
<div class="tbl small"><table><tr><th>BMI</th><th>단계 (대한비만학회)</th></tr><tr><td>18.5 미만</td><td>저체중</td></tr><tr><td>18.5 ~ 22.9</td><td>정상</td></tr><tr><td>23 ~ 24.9</td><td>비만 전 단계</td></tr><tr><td>25 ~ 29.9</td><td>1단계 비만</td></tr><tr><td>30 ~ 34.9</td><td>2단계 비만</td></tr><tr><td>35 이상</td><td>3단계 비만</td></tr></table></div></div>
<div class="panel"><div id="out" aria-live="polite"></div></div></div>''',
  qs=[('외국 기준과 왜 달라요?', '세계보건기구(WHO) 기준은 25부터 과체중, 30부터 비만이에요. 아시아인은 같은 BMI에서도 당뇨·고혈압 위험이 더 높다는 연구가 많아, 대한비만학회는 23부터 비만 전 단계, 25부터 비만으로 정해요.'),
      ('근육이 많으면요?', 'BMI는 키와 몸무게만 보기 때문에 근육과 지방을 구분하지 못해요. 운동을 많이 하는 사람은 BMI가 높게 나올 수 있어요. 허리둘레(남성 90cm, 여성 85cm 이상이면 복부비만)를 함께 보면 좋아요.'),
      ('어린이도 쓸 수 있나요?', '아니요. 만 18세 이하는 성장 단계에 따라 기준이 달라서 성별·나이별 성장도표의 백분위를 봐야 해요.')],
  steps=['키를 cm, 몸무게를 kg으로 넣어요.', 'BMI 숫자와 단계, 막대 위 내 위치가 나와요.', '내 키에서 "정상" 범위의 몸무게도 함께 확인해요.'],
  tips=['BMI = 몸무게(kg) ÷ 키(m)²이에요. 키 170cm, 몸무게 65kg이면 65 ÷ 1.7² = 22.5예요. BMI는 건강을 가늠하는 간단한 지표일 뿐 진단이 아니에요. 건강이 걱정된다면 건강검진이나 의료진 상담을 받으세요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>건강검진 결과의 BMI가 어느 단계인지 확인할 때</li><li>다이어트 목표 몸무게를 정할 때 (정상 범위 참고)</li><li>가족의 비만도를 간단히 확인할 때</li></ul>
<h2>BMI의 한계</h2>
<p>BMI는 계산이 쉬워 널리 쓰지만, 같은 BMI라도 근육량·체지방 분포·나이에 따라 건강 상태가 달라요. 특히 배에 지방이 많은 복부비만은 BMI가 정상이어도 위험할 수 있어요. 자세한 내용은 <a href="guide/bmi-guide.html">BMI와 비만 기준 알기</a>에 정리했어요.</p>''')

T(f='gpa.html', ic='🎓', name='학점(평점) 계산기', group='calc',
  card='과목별 학점·성적으로 평점. 4.5·4.3 만점 서로 환산, P/F 과목 처리.',
  title='학점 계산기 · 평점 계산 · 4.5 4.3 환산 — Ready2Send', h1='학점(평점) 계산기',
  lead='과목별 학점과 성적을 넣으면 평점을 계산하고 4.5·4.3·100점 만점으로 환산해요.',
  meta='대학 학점(평점 평균) 계산기. 과목별 이수학점과 성적(A+~F, P)으로 평점 계산, 4.5 만점 ↔ 4.3 만점 ↔ 100점 비례 환산. 취업 지원서 학점 입력에.',
  work='''<div class="work" style="margin-top:18px"><div class="panel"><label class="f">만점 기준<select id="scale"><option value="4.5">4.5 만점 (A+ 4.5, A0 4.0 …)</option><option value="4.3">4.3 만점 (A+ 4.3, A0 4.0, A- 3.7 …)</option></select></label>
<div class="tbl"><table><thead><tr><th>과목</th><th>학점</th><th>성적</th><th></th></tr></thead><tbody id="rows"></tbody></table></div><button type="button" class="btn ghost" id="add">+ 과목 추가</button></div>
<div class="panel"><div id="out" aria-live="polite"></div></div></div>''',
  qs=[('평점은 어떻게 계산해요?', '과목마다 "학점 × 성적 점수"를 더한 뒤, 전체 학점으로 나눠요. 3학점 A+(4.5)와 1학점 B0(3.0)이면 (13.5 + 3) ÷ 4 = 4.125예요.'),
      ('4.5를 4.3으로 바꾸는 공식이 있나요?', '정해진 하나의 공식은 없어요. 이 계산기는 단순 비례(평점 ÷ 4.5 × 4.3)로 바꿔요. 기업·대학원이 따로 환산표를 주면 그것을 따르세요.'),
      ('재수강·F 과목은요?', 'F는 0점으로 평점에 들어가요. 재수강은 학교마다 이전 성적을 지우는 방식이 달라서, 성적표에 남는 과목만 넣으세요.')],
  steps=['학교의 만점 기준(4.5 또는 4.3)을 골라요.', '과목마다 학점과 성적을 넣어요. "+ 과목 추가"로 줄을 늘려요.', '평점과 다른 만점으로 바꾼 값을 확인해요.'],
  tips=['성적표의 평점은 대부분 소수 둘째 자리에서 버림 또는 반올림해요. 학교마다 방식이 달라 이 계산과 0.01 정도 차이 날 수 있으니, 지원서에는 성적표에 적힌 숫자를 그대로 쓰세요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>이번 학기 성적이 나오기 전에 예상 평점을 계산할 때</li><li>장학금·조기졸업 기준까지 몇 점이 필요한지 볼 때</li><li>취업 지원서에 4.5/4.3 만점 학점을 입력할 때</li></ul>
<h2>목표 평점 맞추기</h2>
<p>지금까지 90학점에 평점 3.6이고, 다음 학기 18학점으로 전체 3.7을 만들고 싶다면, 필요한 학기 평점은 (3.7 × 108 − 3.6 × 90) ÷ 18 = 4.2예요. 남은 학점이 적을수록 평점을 올리기 어려우니 일찍 관리하는 게 좋아요. 자세한 내용은 <a href="guide/gpa-convert.html">학점 4.5와 4.3 환산</a>에 있어요.</p>''')

T(f='discharge.html', ic='🎖️', name='군 전역일 계산기', group='calc',
  card='입대일과 군별 복무기간으로 전역 예정일, 복무한 날, 남은 날, 진행률.',
  title='전역일 계산기 · 군 복무기간 · 육군 해군 공군 해병대 사회복무 — Ready2Send', h1='군 전역일 계산기',
  lead='입대일과 군을 고르면 전역 예정일과 남은 날, 진행률을 보여 줘요.',
  meta='군 전역일 계산기: 입대일과 육군·해병대(18개월), 해군(20개월), 공군·사회복무요원(21개월) 복무기간으로 전역 예정일, 복무일수, 남은 날, 진행률 계산.',
  work='''<div class="work" style="margin-top:18px"><div class="panel"><label class="f">입대일<input type="date" id="s" value="2026-03-03"></label>
<label class="f">복무<select id="kind"><option value="18">육군·해병대 (18개월)</option><option value="20">해군 (20개월)</option><option value="21">공군 (21개월)</option><option value="21">사회복무요원 (21개월)</option><option value="0">직접 입력</option></select></label>
<label class="f" id="monw" hidden>복무 개월<input type="number" id="mon" value="18" min="1"></label></div>
<div class="panel"><div id="out" aria-live="polite"></div></div></div>''',
  qs=[('전역일은 어떻게 계산해요?', '입대일에 복무 개월을 더한 날의 하루 전이에요. 2026년 3월 3일에 육군으로 입대하면 18개월 뒤인 2027년 9월 3일의 하루 전, 2027년 9월 2일이 전역 예정일이에요.'),
      ('실제 전역일과 다를 수 있나요?', '네. 군 영창·징계, 복무기간 단축 제도 변경, 휴가 사용 방식 등에 따라 달라질 수 있어요. 정확한 날짜는 소속 부대나 병무청에서 확인하세요.'),
      ('복무기간은 앞으로 바뀌나요?', '복무기간은 병역법 시행령으로 정해져 있어 바뀔 수 있어요. 바뀌면 "직접 입력"에 개월 수를 넣어 계산하세요.')],
  steps=['입대일(입영일)을 골라요.', '군 종류를 고르거나 "직접 입력"으로 개월 수를 넣어요.', '전역 예정일, D-day, 진행률을 확인해요.'],
  tips=['현재 병사 복무기간은 육군·해병대 18개월, 해군 20개월, 공군 21개월, 사회복무요원 21개월이에요(2026년 기준). 산업기능요원·전문연구요원 등 대체복무는 기간이 달라요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>입대를 앞두고 전역 뒤 복학·취업 계획을 세울 때</li><li>가족·연인이 전역까지 남은 날을 셀 때</li><li>입대 시기를 정할 때 학기·계절에 맞춰 전역일을 비교할 때</li></ul>
<h2>입대 시기 고르기</h2>
<p>복학을 생각한다면 전역일이 학기 시작(3월·9월) 직전이 되도록 입대일을 고르면 공백이 줄어요. 육군 기준으로 9월 초에 입대하면 다음다음 해 3월 초에 전역해서 1학기 복학에 맞출 수 있어요. 자세한 내용은 <a href="guide/military-service.html">군 복무기간과 전역일</a>에 있어요.</p>''')

T(f='ratio.html', ic='📏', name='비율 계산기', group='calc',
  card='a:b = c:x 비례식, 화면·사진 비율(16:9), 레시피 인분 늘리기·줄이기.',
  title='비율 계산기 · 비례식 · 화면 비율 · 레시피 인분 계산 — Ready2Send', h1='비율 계산기',
  lead='비례식, 화면·사진 비율, 레시피 양 늘리기를 한 화면에서 계산해요.',
  meta='비율 계산기: a:b = c:x 비례식 풀기, 가로세로 픽셀로 화면 비율(16:9, 4:3) 구하기, 레시피 재료를 인분에 맞춰 늘리고 줄이기.',
  work=GRID + f'''<div {CARD}><h3>🔗 비례식 a : b = c : x</h3><div class="row">{inp('a', 'a', 3)}{inp('b', 'b', 4)}{inp('c', 'c', 12)}</div><p id="o1" aria-live="polite" style="margin:0"></p></div>
<div {CARD}><h3>🖥 화면·사진 비율</h3><div class="row">{inp('w', '가로 (픽셀)', 1920)}{inp('h', '세로 (픽셀)', 1080)}</div><div id="o2" aria-live="polite"></div></div>
<div {CARD}><h3>🍳 레시피 양 바꾸기</h3><div class="row">{inp('s0', '원래 몇 인분', 2)}{inp('s1', '재료 양', 300)}{inp('s2', '만들 인분', 5)}</div><p id="o3" aria-live="polite" style="margin:0"></p></div></div>''',
  qs=[('16:9와 1920×1080은 같은 건가요?', '1920×1080을 최대공약수 120으로 나누면 16:9예요. 비율이 같은 크기는 1280×720, 3840×2160 등 여러 가지가 있어요.'),
      ('레시피는 그냥 곱하면 되나요?', '재료는 대체로 비례해서 늘리면 되지만, 소금·향신료는 조금 적게 시작해 맛을 보며 더하는 게 안전해요. 굽는 시간은 비례하지 않아요.'),
      ('비례식은 어떻게 풀어요?', 'a : b = c : x이면 a × x = b × c라서 x = b × c ÷ a예요.')],
  steps=['필요한 계산 칸을 찾아 숫자를 넣어요.', '결과가 바로 바뀌어요.'],
  tips=['사진 비율을 바꿀 때는 <a href="crop.html">사진 자르기</a>에서 1:1, 4:5, 16:9 같은 비율로 바로 자를 수 있어요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>모니터·TV·영상의 화면 비율을 확인할 때</li><li>디자인 시안을 같은 비율로 키우거나 줄일 때</li><li>2인분 레시피로 5인분을 만들 때</li><li>지도 축척, 농도, 배합비를 계산할 때</li></ul>''')

T(f='unit.html', ic='🔁', name='단위 변환기', group='calc',
  card='길이·무게·넓이·부피·온도·속도·데이터. 근·돈·자·평 같은 전통 단위도.',
  title='단위 변환기 · 근 돈 평 자 · 인치 파운드 화씨 변환 — Ready2Send', h1='단위 변환기',
  lead='길이, 무게, 넓이, 부피, 온도, 속도, 데이터 단위를 한 번에 바꿔요.',
  meta='단위 변환기: cm·인치·피트, kg·파운드·근·돈·냥, ㎡·평, L·갤런·되, 섭씨·화씨, km/h·mph, MB·GB를 한 번에 변환. 한국 전통 단위 포함.',
  work='''<div class="work" style="margin-top:18px"><div class="panel"><div class="row"><label class="f">종류<select id="cat"></select></label><label class="f">값<input type="number" id="v" value="1" step="any"></label></div><label class="f">단위<select id="from"></select></label>
<p class="small mut" style="margin:0">값을 넣으면 같은 종류의 모든 단위로 한꺼번에 바꿔 보여 줘요.</p></div>
<div class="panel"><div id="out" aria-live="polite"></div></div></div>''',
  qs=[('고기 한 근과 채소 한 근이 달라요?', '네. 관습적으로 고기는 600g, 채소·과일은 375g을 한 근으로 쳐요. 법정 단위가 아니라서 가게마다 다를 수 있으니 g으로 확인하는 게 정확해요.'),
      ('금 한 돈은 몇 g이에요?', '3.75g이에요. 열 돈이 한 냥(37.5g)이에요.'),
      ('1GB는 1000MB예요, 1024MB예요?', '둘 다 쓰여요. 컴퓨터 운영체제는 보통 1024, 저장장치 제조사는 1000을 써서 "1TB 하드가 931GB로 보이는" 일이 생겨요.')],
  steps=['종류(길이·무게 등)를 골라요.', '바꿀 값과 그 단위를 골라요.', '아래 표에 같은 종류의 모든 단위 값이 나와요.'],
  tips=['우리나라 법정 계량 단위는 미터법이라 거래·광고에서는 g, ㎡ 등을 써야 해요. 근·돈·평은 생활에서 쓰는 참고 단위로 알아 두세요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>해외 직구 상품의 인치·파운드를 cm·kg으로 바꿀 때</li><li>외국 레시피의 컵·온스·화씨 온도를 바꿀 때</li><li>금 시세의 "돈"과 g을 비교할 때</li><li>데이터 요금·저장 용량 단위를 비교할 때</li></ul>
<h2>전통 단위 한눈에</h2>
<div class="tbl"><table><tr><th>단위</th><th>값</th></tr><tr><td>1자(尺)</td><td>약 30.3cm</td></tr><tr><td>1치(寸)</td><td>약 3.03cm (1/10자)</td></tr><tr><td>1근 (고기)</td><td>600g</td></tr><tr><td>1근 (채소·과일)</td><td>375g</td></tr><tr><td>1돈</td><td>3.75g</td></tr><tr><td>1냥</td><td>37.5g</td></tr><tr><td>1관</td><td>3.75kg</td></tr><tr><td>1평</td><td>약 3.3058㎡</td></tr><tr><td>1되</td><td>약 1.8L</td></tr></table></div>
<p>자세한 내용은 <a href="guide/korean-units.html">근·돈·평·되, 전통 단위 정리</a>에 있어요.</p>''')

T(f='time.html', ic='🕘', name='시간 계산기 (근무시간 합계)', group='calc',
  card='출퇴근 시각으로 근무시간 합계(휴게 빼기, 야간 시간), 시각 더하기, 소수 시간 변환.',
  title='근무시간 계산기 · 시간 더하기 · 시간 합계 · 야간근무 — Ready2Send', h1='시간 계산기',
  lead='출퇴근 시각을 넣어 근무시간을 합치고, 시각을 더하고 빼고, 소수 시간을 바꿔요.',
  meta='근무시간 계산기: 출퇴근 시각과 휴게시간으로 하루·주간 근무시간 합계, 야간(22~6시) 시간, 시급 곱하기. 시각 더하기·빼기, 1.5시간 → 1시간 30분 변환.',
  work=GRID + f'''<div {CARD} style="grid-column:1/-1"><h3>🗓 근무시간 합계</h3><div class="tbl"><table><thead><tr><th>시작</th><th>끝</th><th>쉰 시간(분)</th><th>근무</th><th></th></tr></thead><tbody id="rows"></tbody></table></div>
<div class="row"><button type="button" class="btn ghost" id="add" style="flex:0 0 auto">+ 하루 추가</button>{inp('hw', '시급 (선택)', '', 'number', 'placeholder="원"')}</div><div id="out" aria-live="polite"></div></div>
<div {CARD}><h3>➕ 시각 더하기·빼기</h3><div class="row"><label class="f">시각<input type="time" id="t0" value="09:30"></label><label class="f">더하기/빼기<select id="sg"><option value="+">더하기</option><option value="-">빼기</option></select></label></div><div class="row">{inp('dh', '시간', 2)}{inp('dm', '분', 45)}</div><p id="o2" aria-live="polite" style="margin:0"></p></div>
<div {CARD}><h3>🔄 소수 시간 → 시:분</h3>{inp('dec', '시간 (예: 7.75)', 7.75, 'number', 'step="any"')}<p id="o3" aria-live="polite" style="margin:0"></p></div></div>''',
  qs=[('밤을 넘겨 일하면요?', '끝 시각이 시작 시각보다 이르면 다음 날로 계산해요. 22:00~06:00이면 8시간이에요.'),
      ('휴게시간은 꼭 빼야 하나요?', '근로기준법상 휴게시간은 근로시간에 들어가지 않아요. 4시간 일하면 30분 이상, 8시간 일하면 1시간 이상 쉬는 시간을 줘야 해요.'),
      ('7.5시간은 7시간 50분인가요?', '아니요. 0.5시간은 30분이라 7.5시간은 7시간 30분이에요. 소수 시간에 60을 곱하면 분이 나와요.')],
  steps=['하루마다 시작·끝 시각과 쉰 시간(분)을 넣어요. "+ 하루 추가"로 줄을 늘려요.', '합계 시간, 소수 시간, 야간 시간이 나와요. 시급을 넣으면 금액도 계산해요.', '오른쪽 아래에서 시각 더하기, 소수 시간 바꾸기도 할 수 있어요.'],
  tips=['5명 이상 사업장에서 밤 10시~아침 6시 사이 일한 시간은 야간근로로 통상임금의 50%를 더 받아요. 이 계산기는 야간 시간을 따로 보여 주니 급여 명세서와 비교해 보세요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>아르바이트 근무 기록으로 한 달 근무시간을 합칠 때</li><li>급여 명세서의 근무시간이 맞는지 확인할 때</li><li>회의·일정이 몇 시에 끝나는지 계산할 때</li><li>엑셀의 7.75시간 같은 소수 시간을 시:분으로 바꿀 때</li></ul>
<h2>근무시간 기록 요령</h2>
<p>출퇴근 시각은 휴대폰 메모나 캘린더에 그날그날 적어 두세요. 임금 문제가 생겼을 때 본인이 남긴 기록도 중요한 자료가 돼요. 급여 계산은 <a href="wage.html">시급·주휴수당 계산기</a>와 함께 쓰면 편해요.</p>''')

# ───────────── 서류
T(f='pdfnum.html', ic='🔢', name='PDF 쪽 번호 넣기', group='doc',
  card='PDF 모든 쪽에 쪽 번호를. 위치·모양(1, - 1 -, 1/10)·시작 번호·첫 쪽 빼기.',
  title='PDF 쪽 번호 넣기 · 페이지 번호 추가 무료 (업로드 없음) — Ready2Send', h1='PDF 쪽 번호 넣기',
  lead='PDF 모든 쪽에 쪽 번호를 넣어요. 파일은 이 기기 안에서만 처리돼요.',
  meta='PDF에 쪽 번호(페이지 번호)를 넣는 무료 도구. 아래 가운데·오른쪽·위, 1 / - 1 - / 1/10 모양, 시작 번호, 표지 빼기. 서버 업로드 없이 브라우저에서.',
  work='''<div class="work" style="margin-top:18px"><div><div class="drop" id="drop" role="button" tabindex="0" aria-label="PDF 고르기"><div><div class="ic">🔢</div><b>PDF를 끌어다 놓거나 눌러서 고르기</b><p class="mut small" style="margin:4px 0 0">한 개씩</p></div></div>
<input type="file" id="file" accept="application/pdf,.pdf" hidden><p class="small" id="sum" style="margin:10px 0 0" aria-live="polite"></p></div>
<div class="panel"><div class="row"><label class="f">위치<select id="pos"><option value="bc">아래 가운데</option><option value="br">아래 오른쪽</option><option value="bl">아래 왼쪽</option><option value="tc">위 가운데</option><option value="tr">위 오른쪽</option></select></label>
<label class="f">모양<select id="fmt"><option value="n">1</option><option value="dash">- 1 -</option><option value="of">1 / 10</option><option value="p">p. 1</option></select></label></div>
<div class="row"><label class="f">글자 크기<input type="number" id="size" value="10" min="6" max="24"></label><label class="f">시작 번호<input type="number" id="start" value="1" min="0"></label></div>
<label class="small"><input type="checkbox" id="skip"> 첫 쪽(표지)에는 넣지 않기</label>
<div class="btns"><button type="button" class="btn wide" id="go" disabled>쪽 번호 넣고 저장</button></div></div></div>''',
  scripts=['vendor/pdf-lib.min.js', 'pdfnum.js'], promise=True,
  qs=[('원래 내용이 바뀌나요?', '아니요. 각 쪽 위에 번호만 덧그려요. 글자·그림·서명은 그대로예요.'),
      ('한글로 "쪽"을 붙일 수 있나요?', '지금은 숫자와 기호만 넣을 수 있어요. 한글 글꼴을 PDF에 넣으면 파일이 크게 커지기 때문이에요.'),
      ('표지는 빼고 2쪽부터 1로 하고 싶어요.', '"첫 쪽에는 넣지 않기"를 켜고 시작 번호를 1로 두면, 둘째 쪽이 1번이 돼요.')],
  steps=['PDF를 넣어요.', '위치, 모양, 글자 크기, 시작 번호를 정해요.', '표지가 있으면 "첫 쪽에는 넣지 않기"를 켜요.', '"쪽 번호 넣고 저장"을 눌러요.'],
  tips=['여러 PDF를 합친 뒤 번호를 넣으려면 먼저 <a href="pdfedit.html">PDF 합치기</a>로 하나로 만들고 여기서 번호를 넣으세요. 제출 서류는 "1 / 10"처럼 전체 쪽수를 함께 적으면 빠진 쪽이 없는지 받는 쪽에서 확인하기 쉬워요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>여러 증빙 서류를 합친 PDF에 번호를 매겨 제출할 때</li><li>보고서·과제 PDF에 쪽 번호를 빠뜨렸을 때</li><li>계약서 쪽마다 번호를 넣어 빠지거나 바뀐 쪽이 없게 할 때</li></ul>
<h2>쪽 번호 위치 고르기</h2>
<p>보고서·논문은 아래 가운데가 가장 흔하고, 양면 인쇄할 책자는 바깥쪽(오른쪽)이 넘기며 보기 좋아요. 아래쪽에 이미 바닥글이 있는 문서라면 위 오른쪽을 고르면 겹치지 않아요.</p>''')

T(f='barcode.html', ic='▮', name='바코드 만들기', group='doc',
  card='Code 128(영문·숫자), EAN-13(상품 번호, 검증 숫자 자동). PNG·SVG 저장.',
  title='바코드 만들기 · 바코드 생성기 Code128 EAN-13 무료 — Ready2Send', h1='바코드 만들기',
  lead='영문·숫자는 Code 128로, 13자리 상품 번호는 EAN-13으로 바코드를 만들어요.',
  meta='무료 바코드 생성기: Code 128(영문·숫자·기호), EAN-13(상품 바코드, 검증 숫자 자동 계산). 인쇄용 SVG와 PNG로 저장. 재고 관리·도서 정리·라벨에.',
  work='''<div class="work" style="margin-top:18px"><div class="panel"><label class="f">종류<select id="type"><option value="c128">Code 128 (영문·숫자·기호)</option><option value="ean">EAN-13 (상품 번호 13자리)</option></select></label>
<label class="f">내용<input type="text" id="v" value="R2S-2026-001" autocomplete="off"></label><p class="warn small" id="err" aria-live="polite" style="margin:0"></p>
<div class="row"><label class="f">막대 굵기<select id="mod"><option value="1">가늘게</option><option value="2" selected>보통</option><option value="3">굵게</option></select></label><label class="f">높이<input type="number" id="h" value="80" min="20" max="300"></label></div>
<label class="small"><input type="checkbox" id="txt" checked> 아래에 글자 표시</label>
<div class="btns"><button type="button" class="btn wide" id="png">PNG 저장</button><button type="button" class="btn ghost wide" id="svg">SVG 저장 (인쇄용)</button></div></div>
<div class="panel"><div id="pv" style="overflow:auto;background:#fff;padding:10px;border-radius:12px"></div></div></div>''',
  qs=[('여기서 만든 EAN-13을 상품에 써도 되나요?', '바코드 그림은 누구나 만들 수 있지만, 마트·온라인몰에서 쓰는 상품 번호(GTIN)는 GS1 Korea(대한상공회의소 유통물류진흥원)에서 회원으로 가입해 받아야 해요. 받은 번호를 넣어 그림만 만드는 데 쓰세요.'),
      ('바코드가 안 읽혀요.', '막대 양옆의 흰 여백을 자르지 말고, 너무 작게 인쇄하지 마세요. 흰 바탕에 검정 막대가 가장 잘 읽혀요. 막대 굵기를 "굵게"로 하면 저가 스캐너에서도 잘 읽혀요.'),
      ('QR 코드와 뭐가 달라요?', '바코드는 가로 한 줄에 숫자·짧은 글을 담고, QR은 가로·세로 두 방향으로 훨씬 많은 내용(링크 등)을 담아요. 링크는 <a href="qr.html">QR 코드</a>가 알맞아요.')],
  steps=['바코드 종류를 골라요. 사내 관리용은 Code 128, 상품 번호는 EAN-13이에요.', '내용을 넣어요. EAN-13은 12자리만 넣으면 마지막 검증 숫자를 자동으로 붙여요.', '굵기·높이를 정하고 PNG 또는 인쇄용 SVG로 저장해요.'],
  tips=['Code 128은 숫자만 4자리 이상 짝수 개면 숫자 전용 방식(C 세트)으로 자동으로 바꿔 바코드가 더 짧아져요. 라벨 프린터로 인쇄할 때는 SVG를 쓰면 크기를 키워도 막대가 흐려지지 않아요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>가게·창고의 재고 관리 라벨을 만들 때</li><li>도서관·학급문고 책에 관리 번호 바코드를 붙일 때</li><li>행사 입장권·회원증에 번호 바코드를 넣을 때</li><li>받은 상품 번호(GTIN)로 포장 디자인용 바코드 그림을 만들 때</li></ul>
<h2>EAN-13 검증 숫자</h2>
<p>EAN-13의 마지막 숫자는 앞 12자리로 계산한 검증 숫자예요. 홀수 번째 숫자는 1배, 짝수 번째 숫자는 3배 해서 모두 더한 뒤, 10의 배수가 되려면 얼마를 더해야 하는지가 검증 숫자예요. 한 자리만 잘못 읽어도 계산이 틀어져 스캐너가 오류를 알아채요. 자세한 내용은 <a href="guide/barcode-types.html">바코드 종류와 쓰임</a>에 있어요.</p>''')

# ───────────── 사진·이미지
T(f='color.html', ic='🎨', name='색상 코드 변환·추출', group='photo',
  card='HEX·RGB·HSL·CMYK 변환, 글자 대비(접근성) 검사, 사진에서 색 뽑기.',
  title='색상 코드 변환 · HEX RGB HSL · 사진에서 색 추출 · 명도 대비 — Ready2Send', h1='색상 코드 변환·추출',
  lead='색상 코드를 HEX·RGB·HSL로 바꾸고, 글자 대비를 검사하고, 사진에서 색을 뽑아요.',
  meta='색상 코드 변환기: HEX ↔ RGB ↔ HSL ↔ CMYK, 흰·검정 글자 명도 대비(WCAG) 검사, 밝기 단계 색, 사진을 눌러 색 추출(스포이드). 업로드 없음.',
  work='''<div class="work" style="margin-top:18px"><div class="panel"><div class="row"><label class="f">색 코드 (HEX·rgb·hsl)<input type="text" id="in" autocomplete="off"></label><label class="f" style="flex:0 0 70px">고르기<input type="color" id="pick" style="height:44px;padding:2px"></label></div>
<div id="sw" style="height:80px;border-radius:14px;border:1px solid var(--line)"></div><div id="codes" style="margin-top:12px"></div><h3>밝기 단계</h3><div class="row" id="tints" style="flex-wrap:wrap;gap:6px"></div></div>
<div class="panel"><h3>글자 대비 (접근성)</h3><div id="con"></div><h3>🖼 사진에서 색 뽑기</h3>
<div class="drop" id="drop" role="button" tabindex="0" aria-label="사진 고르기" style="min-height:90px"><div><b>사진 넣기</b><p class="mut small" style="margin:4px 0 0">넣은 뒤 사진을 누르면 그 색을 뽑아요</p></div></div><input type="file" id="file" accept="image/*" hidden>
<div id="cvw" hidden style="margin-top:10px"><canvas id="cv" style="max-width:100%;border-radius:10px;cursor:crosshair" aria-label="누르면 색을 뽑아요"></canvas></div></div></div>''',
  qs=[('HEX와 RGB는 같은 색인가요?', '네. #FF0000과 rgb(255, 0, 0)은 같은 빨강이에요. HEX는 RGB 세 값을 16진수 두 자리씩 붙여 쓴 거예요.'),
      ('CMYK 값을 인쇄소에 줘도 되나요?', '화면 색(RGB)을 단순 계산으로 바꾼 대략값이라 실제 인쇄 색과 달라요. 정확한 인쇄 색은 인쇄소의 색상표나 별색(팬톤) 번호로 맞추세요.'),
      ('대비 4.5:1은 무슨 뜻이에요?', '웹 접근성 기준(WCAG)에서 일반 글자는 배경과 4.5:1 이상(AA), 큰 글자는 3:1 이상이면 대부분 사람이 읽기 쉽다고 봐요.')],
  steps=['색 코드를 넣거나 색 고르기를 눌러요.', 'HEX·RGB·HSL·CMYK 값을 복사해요.', '흰 글자·검정 글자 중 어느 쪽이 더 잘 읽히는지 대비를 확인해요.', '사진을 넣고 원하는 곳을 누르면 그 색을 뽑아요.'],
  tips=['로고·간판 색을 맞출 때 사진에서 뽑은 색은 조명에 따라 실제보다 어둡거나 밝게 나와요. 여러 곳을 눌러 비슷한 값을 고르고, 공식 색 코드가 있으면 그것을 쓰세요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>블로그·쇼핑몰·PPT의 색을 브랜드 색과 맞출 때</li><li>디자이너가 준 HEX 코드를 다른 프로그램의 RGB 칸에 넣을 때</li><li>배너 글자색이 잘 읽히는지 확인할 때</li><li>마음에 드는 사진의 색을 뽑아 색 조합을 만들 때</li></ul>
<h2>색 코드 읽는 법</h2>
<p>RGB는 빛의 삼원색인 빨강·초록·파랑을 0~255로 섞어요. HSL은 색상(0~360도 색상환), 채도(%), 밝기(%)로 나타내서, 같은 색의 밝은 버전·어두운 버전을 만들 때 편해요. 자세한 내용은 <a href="guide/color-codes.html">색상 코드 HEX·RGB·HSL 이해하기</a>에 있어요.</p>''')

# ───────────── 내 링크 페이지 (3차)
T(f='mylink.html', ic='🔗', name='내 링크 페이지 만들기', group='text',
  card='인스타 프로필·명함에 넣을 링크 모음 페이지. 가입·서버 저장 없이 주소 하나로.',
  title='내 링크 페이지 만들기 · 인스타 프로필 링크 모음 · 무료 링크트리 — Ready2Send', h1='내 링크 페이지 만들기',
  lead='이름, 소개, 인스타·가게·포트폴리오 링크를 넣으면 공유할 수 있는 링크 페이지 주소가 바로 생겨요.',
  meta='무료 링크 모음 페이지 만들기. 인스타그램 프로필 링크, 명함 QR, 가게 안내에 쓰는 한 장짜리 페이지를 회원가입 없이 만들고 QR 코드와 HTML 파일로 저장. 내용은 서버에 저장하지 않아요.',
  work='''<div class="work" style="margin-top:18px"><div class="panel">
<h3>1. 나를 소개해요</h3>
<label class="f">이름·가게 이름<input type="text" id="n" maxlength="40" autocomplete="off"></label>
<label class="f">한 줄 소개 (줄바꿈 가능, 300자까지)<textarea id="b" rows="3" maxlength="300" style="width:100%;font:inherit;font-size:16px;padding:10px;border:1px solid var(--line);border-radius:12px;background:var(--bg);color:var(--ink);resize:vertical"></textarea></label>
<div class="row"><label class="f">프로필 이모지<input type="text" id="emo" maxlength="8" placeholder="🙂" autocomplete="off"></label><label class="f">색 테마<select id="t"></select></label></div>
<div class="btns" style="margin-top:0"><button type="button" class="btn ghost" id="ph">🖼 프로필 사진 넣기</button><button type="button" class="btn ghost" id="phx" hidden>사진 빼기</button></div>
<input type="file" id="phf" accept="image/*" hidden><p class="small mut" id="phinfo" style="margin:6px 0 0"></p>
<h3 style="margin-top:20px">2. 링크를 넣어요 <span class="small mut">(12개까지)</span></h3>
<div id="links"></div>
<div class="btns" style="margin-top:4px"><button type="button" class="btn ghost" id="add">+ 링크 추가</button><button type="button" class="btn ghost" id="reset">모두 지우기</button></div>
<p class="small mut" style="margin:8px 0 0">주소 칸에는 웹 주소(instagram.com/아이디), 이메일, 전화번호를 넣을 수 있어요. 빨간 테두리는 쓸 수 없는 주소예요.</p>
<h3 style="margin-top:20px">3. 공유해요</h3>
<label class="f">내 링크 페이지 주소<input type="text" id="url" readonly onclick="this.select()" style="font-size:13px"></label>
<p class="small" id="len" aria-live="polite" style="margin:0"></p>
<div class="btns"><button type="button" class="btn wide" id="copy">링크 복사</button><a class="btn ghost" id="open" target="_blank" rel="noopener">새 창에서 보기</a><button type="button" class="btn ghost" id="share" hidden>공유하기</button></div>
<div style="display:flex;gap:14px;align-items:center;flex-wrap:wrap;margin-top:14px"><canvas id="qr" style="width:132px;height:132px;image-rendering:pixelated;border:1px solid var(--line);border-radius:10px" aria-label="링크 QR 코드"></canvas>
<div style="flex:1;min-width:180px"><p class="small mut" id="qri" style="margin:0 0 8px"></p><div class="btns" style="margin:0"><button type="button" class="btn ghost" id="qrs">QR 저장</button><button type="button" class="btn ghost" id="html">HTML 파일 저장</button></div></div></div>
<details style="margin-top:16px"><summary class="small"><b>예전에 만든 링크 고치기</b></summary>
<div class="row" style="margin-top:8px"><label class="f">만들었던 링크 붙여 넣기<input type="text" id="load" placeholder="https://ready2send.pe.kr/me.html#1…" autocomplete="off"></label><button type="button" class="btn ghost" id="loadbtn" style="align-self:end">불러오기</button></div></details>
</div>
<div><p class="small mut" style="margin:0 0 6px">미리 보기 · 휴대폰에서는 이렇게 보여요</p><div style="border:1px solid var(--line);border-radius:22px;overflow:hidden;max-height:720px;overflow-y:auto"><div id="pv"></div></div></div></div>''',
  scripts=['qrgen.js', 'linkpage.js', 'mylink.js'],
  qs=[('내 정보가 서버에 저장되나요?', '아니요. 입력한 내용은 링크 주소의 # 뒤에 압축해서 담겨요. # 뒤 부분은 브라우저가 서버로 보내지 않기 때문에, 링크를 연 사람의 브라우저가 직접 풀어서 화면을 그려요. 운영자도 어떤 페이지가 만들어졌는지 알 수 없어요.'),
      ('고치면 예전 링크도 바뀌나요?', '아니요. 내용이 주소 안에 들어 있어서, 고치면 새 주소가 생겨요. 인스타 프로필처럼 링크를 걸어 둔 곳에 새 주소로 바꿔 넣어 주세요. 예전 링크는 "예전에 만든 링크 고치기"에 붙여 넣으면 다시 불러올 수 있어요.'),
      ('주소가 왜 이렇게 길어요?', '내용이 주소 안에 들어 있기 때문이에요. 사진을 넣으면 특히 길어져요. 이모지 프로필을 쓰면 보통 300~600자로 짧아지고, 그래도 길면 단축 URL 서비스로 줄이거나 QR 코드로 나눠 주세요.'),
      ('맨 아래 Ready2Send 문구는 뺄 수 있나요?', '이 사이트 주소(me.html)로 여는 페이지에는 항상 들어가요. 대신 무료이고 가입이 필요 없어요. "HTML 파일 저장"으로 받은 파일을 내 호스팅에 올릴 때도 작은 안내 문구가 함께 들어가요.'),
      ('어떤 링크는 넣을 수 없나요?', 'http·https 웹 주소, 이메일, 전화번호만 넣을 수 있어요. 스크립트(javascript:)나 파일 주소(data:)처럼 위험할 수 있는 주소는 자동으로 빠져요. 다른 사람을 속이는 페이지, 불법 정보를 담은 페이지는 신고를 받아 차단해요.')],
  steps=['이름과 한 줄 소개를 쓰고, 프로필 이모지나 사진, 색 테마를 골라요.', '버튼 이름과 주소를 넣어요. 인스타·블로그·스마트스토어·네이버 지도·카카오톡 채널·이메일·전화번호 모두 돼요.', '↑↓로 순서를 바꾸고, 오른쪽 미리 보기에서 모양을 확인해요.', '"링크 복사"로 주소를 복사해 인스타 프로필·카톡 프로필·블로그에 붙여요.', '"QR 저장"으로 명함·전단·가게 계산대에 붙일 QR 코드를 받아요.'],
  tips=['많이 누를 링크를 맨 위에 두세요. 사람들은 보통 위에서 두세 번째 버튼까지만 눌러요.',
        '버튼 이름은 "인스타그램"보다 "신메뉴 사진 보기", "예약하기"처럼 누르면 무엇을 하는지 쓰면 더 많이 눌러요.',
        '프로필 사진은 112×112픽셀로 작게 줄여 주소에 넣어요. 주소를 짧게 하려면 이모지가 가장 좋아요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>인스타그램 프로필에 링크를 하나만 걸 수 있어서, 여러 곳을 한 번에 안내하고 싶을 때</li><li>가게 계산대·전단·명함에 QR 하나로 메뉴·지도·예약·전화번호를 모아 보여 주고 싶을 때</li><li>프리랜서·작가가 포트폴리오, 블로그, 연락처를 한 장에 모을 때</li><li>동아리·모임 안내(신청서, 단톡방, 공지)를 한 주소로 나눌 때</li></ul>
<h2>서버 없이 어떻게 페이지가 열려요?</h2>
<p>보통 링크 페이지 서비스는 내 정보를 그 회사 서버에 저장하고, 주소를 열면 서버가 그 정보를 꺼내 보여 줘요. 이 도구는 반대로 <b>내용 자체를 주소 안에 담아요</b>. 입력한 글과 링크를 압축(deflate)한 뒤 주소에 쓸 수 있는 글자(base64url)로 바꿔 <code>me.html#</code> 뒤에 붙여요.</p>
<p>주소의 # 뒤 부분(프래그먼트)은 브라우저가 서버에 요청할 때 보내지 않는 부분이에요. 그래서 링크를 여는 사람의 브라우저가 # 뒤를 직접 풀어 화면을 그리고, 서버에는 "me.html을 주세요"라는 요청만 가요. 회원가입이 필요 없고, 운영자가 내 페이지 내용을 모으거나 볼 수 없는 이유예요.</p>
<h2>장점과 한계</h2>
<div class="tbl"><table><tr><th>좋은 점</th><th>한계</th></tr>
<tr><td>가입·로그인 없이 바로 만들어요</td><td>고치면 주소가 바뀌어요</td></tr>
<tr><td>서버에 내 정보가 남지 않아요</td><td>주소가 길어요 (사진을 넣으면 더 길어요)</td></tr>
<tr><td>사이트가 사라져도 HTML 파일로 받아 둘 수 있어요</td><td>방문자 수 통계는 볼 수 없어요</td></tr></table></div>
<h2>안전하게 쓰는 법</h2>
<p>링크 페이지의 버튼 아래에는 실제로 이동할 주소가 작게 표시돼요. 누가 보낸 링크 페이지든 버튼 이름만 믿지 말고 이 작은 주소를 확인하는 습관을 들이세요. 은행·택배·공공기관을 사칭해 로그인을 요구하는 페이지는 피싱일 가능성이 높아요. 이런 페이지를 보면 아래의 "신고하기"를 눌러 알려 주세요. 신고 번호를 확인해 차단하면, 그 주소로는 더 이상 페이지가 열리지 않아요.</p>
<p>자세한 사용법과 예시는 <a href="guide/link-page.html">링크 하나로 나를 소개하는 법</a>에 있어요.</p>''')
