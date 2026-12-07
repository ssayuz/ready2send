# Ready2Send — 4차 도구: PDF → 사진, HEIC → JPG, 사진 글자·말풍선 (build.py가 more3.py 다음에 exec로 읽어요)

PDROP = '''<div class="drop" id="drop" role="button" tabindex="0" aria-label="{al} 고르기"><div><div class="ic">{ic}</div><b>{t}</b><p class="mut small" style="margin:4px 0 0">{s}</p></div></div>
<input type="file" id="file" accept="{acc}" {multi} hidden>'''

T(f='pdf2img.html', ic='🖼️', name='PDF → 사진 (JPG·PNG)', group='doc',
  card='PDF를 쪽마다 JPG·PNG 사진으로. 화질을 고르고 원하는 쪽만, 여러 쪽은 zip 하나로.',
  title='PDF JPG 변환 · PDF를 사진으로 · PDF PNG 변환 무료 (업로드 없음) — Ready2Send', h1='PDF → 사진 (JPG·PNG) 변환',
  lead='PDF의 쪽마다 JPG나 PNG 사진으로 바꿔요. 메신저로 보내거나 블로그·과제에 붙일 때 편해요.',
  meta='무료 PDF JPG 변환기: PDF를 쪽마다 고화질 JPG·PNG 이미지로. 해상도(DPI)와 화질 선택, 원하는 쪽만, 여러 쪽은 zip으로 한 번에. 파일을 서버에 올리지 않아 계약서·서류도 안전.',
  scripts=['vendor/pdfjs/pdf.min.js', 'pdf2img.js'], promise=True,
  work=f'''<div class="work" style="margin-top:18px"><div>{PDROP.format(al='PDF', ic='🖼️', t='PDF를 끌어다 놓거나 눌러서 고르기', s='한 번에 하나 · 비밀번호 없는 PDF', acc='application/pdf,.pdf', multi='')}
<p class="small mut" id="sum" style="margin:10px 0 0"></p><div id="grid" style="display:grid;grid-template-columns:repeat(auto-fill,minmax(130px,1fr));gap:10px;margin-top:10px"></div></div>
<div class="panel"><div class="row"><label class="f">형식<select id="fmt"><option value="jpg">JPG (용량 작게)</option><option value="png">PNG (글자 선명)</option></select></label>
<label class="f">해상도<select id="dpi"><option value="96">보통 (96 DPI · 화면용)</option><option value="150" selected>좋게 (150 DPI)</option><option value="200">선명 (200 DPI)</option><option value="300">인쇄용 (300 DPI)</option></select></label></div>
<label class="f">바꿀 쪽 (비우면 모두)<input type="text" id="rng" placeholder="예: 1-3,5" autocomplete="off"></label>
<div class="btns"><button type="button" class="btn wide" id="go" disabled>사진으로 바꾸기</button><button type="button" class="btn ghost wide" id="zip" disabled>모두 저장 (zip)</button></div>
<p class="small mut" id="msg" aria-live="polite" style="margin:8px 0 0">사진을 누르면 그 쪽만 저장돼요.</p></div></div>''',
  qs=[('PDF가 서버로 올라가나요?', '아니요. PDF를 읽고 그림으로 그리는 일을 모두 이 브라우저 안에서 해요. 계약서·성적표·신분증 사본도 밖으로 나가지 않아요.'),
      ('JPG와 PNG 중 뭘 고르나요?', '사진이 많은 PDF는 JPG가 용량이 훨씬 작아요. 글자·표·도면처럼 선이 많은 문서는 PNG가 더 선명하지만 용량이 커요. 메신저로 보낼 거면 JPG 150 DPI면 충분해요.'),
      ('쪽이 많으면 오래 걸리나요?', '휴대폰에서는 300 DPI로 수십 쪽을 바꾸면 메모리가 모자랄 수 있어요. 필요한 쪽만 적거나 해상도를 낮춰 주세요.')],
  steps=['PDF를 끌어다 놓거나 눌러서 골라요. 쪽 미리보기가 나와요.', '형식(JPG·PNG)과 해상도를 골라요.', '필요하면 바꿀 쪽 번호를 적어요. (예: 1-3,5)', '「사진으로 바꾸기」 뒤 사진을 하나씩 누르거나 zip으로 한 번에 저장해요.'],
  tips=['카카오톡으로 보낼 문서는 JPG 150 DPI가 알맞아요. 너무 크면 카톡이 다시 줄여서 오히려 흐려져요.',
        '도면·악보처럼 가는 선이 많으면 PNG 200 DPI 이상을 고르세요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>PDF로 받은 안내문·청첩장을 카톡·문자에 사진으로 보낼 때</li><li>PDF 한 쪽을 블로그·SNS·발표 자료에 붙일 때</li><li>사진만 올릴 수 있는 접수 사이트에 서류 PDF를 내야 할 때</li></ul>
<h2>DPI는 무엇인가요?</h2>
<p>DPI는 1인치(2.54cm)에 점을 몇 개 찍는지예요. A4 한 쪽을 96 DPI로 바꾸면 약 794×1123 픽셀, 150 DPI는 1240×1754, 300 DPI는 2480×3508 픽셀이 돼요. 화면으로 볼 사진은 96~150, 인쇄할 사진은 300이 알맞아요.</p>
<p>반대로 사진 여러 장을 PDF 하나로 만들려면 <a href="pdf.html">사진 → PDF</a>, PDF를 합치거나 쪽을 지우려면 <a href="pdfedit.html">PDF 합치기·나누기</a>를 쓰세요.</p>''')

T(f='heic.html', ic='🍏', name='HEIC → JPG 변환', group='photo',
  card='아이폰 HEIC 사진을 JPG·PNG로. 여러 장 한 번에, 윈도우·안드로이드에서도.',
  title='HEIC JPG 변환 · 아이폰 사진 JPG로 바꾸기 무료 (업로드 없음) — Ready2Send', h1='HEIC → JPG 변환 (아이폰 사진)',
  lead='아이폰으로 찍은 HEIC 사진을 어디서나 열리는 JPG·PNG로 바꿔요. 여러 장도 한 번에.',
  meta='무료 HEIC JPG 변환기: 아이폰 HEIC·HEIF 사진을 JPG·PNG로. 여러 장 한 번에 zip 저장, 윈도우·안드로이드·크롬에서 사용, 사진을 서버에 올리지 않아요.',
  scripts=['vendor/heic2any.min.js', 'heic.js'], promise=True,
  work=f'''<div class="work" style="margin-top:18px"><div>{PDROP.format(al='HEIC 사진', ic='🍏', t='HEIC 사진을 끌어다 놓거나 눌러서 고르기', s='여러 장 한 번에 · .heic .heif', acc='.heic,.heif,image/heic,image/heif', multi='multiple')}
<p class="small mut" id="sum" style="margin:10px 0 0"></p><div class="list" id="list"></div></div>
<div class="panel"><div class="row"><label class="f">형식<select id="fmt"><option value="image/jpeg">JPG</option><option value="image/png">PNG</option></select></label>
<label class="f">화질 (JPG)<select id="q"><option value="0.95">아주 좋게</option><option value="0.9" selected>좋게</option><option value="0.8">보통 (용량 작게)</option></select></label></div>
<div class="btns"><button type="button" class="btn wide" id="zip" disabled>모두 저장 (zip)</button><button type="button" class="btn ghost" id="clear" disabled>목록 지우기</button></div>
<p class="small mut" style="margin:8px 0 0">바꾼 사진에는 촬영 위치 같은 위치 정보가 남지 않아요.</p></div></div>''',
  qs=[('사진이 서버로 올라가나요?', '아니요. HEIC를 푸는 프로그램(libheif)을 이 페이지가 받아 와서 브라우저 안에서 바꿔요. 사진은 기기 밖으로 나가지 않아요.'),
      ('처음에 조금 느려요.', 'HEIC를 푸는 프로그램이 커서 처음 한 번은 몇 초 걸려요. 사진 한 장마다 1~3초쯤 걸리고, 여러 장은 차례로 바꿔요.'),
      ('아이폰에서 아예 JPG로 찍을 수 없나요?', '설정 → 카메라 → 포맷에서 「높은 호환성」을 고르면 처음부터 JPG로 찍혀요. 대신 용량이 HEIC보다 1.5~2배 커져요.')],
  steps=['HEIC 사진을 여러 장 끌어다 놓거나 눌러서 골라요.', '형식(JPG·PNG)과 화질을 골라요. 바꾼 뒤에 골라도 다음 사진부터 반영돼요.', '다 바뀌면 하나씩 「저장」을 누르거나 「모두 저장 (zip)」으로 한 번에 받아요.'],
  tips=['라이브 포토나 연속 사진처럼 한 파일에 여러 장이 든 HEIC는 장마다 따로 저장돼요.',
        '바꾼 JPG를 용량 제한에 맞추려면 <a href="shrink.html">사진 용량 줄이기</a>로 이어서 줄이세요.'],
  deep='''<h2>HEIC는 왜 안 열리나요?</h2>
<p>HEIC(HEIF)는 아이폰이 2017년부터 기본으로 쓰는 사진 형식이에요. 같은 화질에서 JPG보다 용량이 절반쯤이라 좋지만, 윈도우·안드로이드·관공서 접수 사이트 상당수가 아직 열지 못해요. 그래서 이메일로 받은 아이폰 사진이 안 보이거나, 「JPG만 올릴 수 있어요」라는 말을 듣게 돼요.</p>
<h2>이럴 때 쓰세요</h2>
<ul><li>아이폰 사진을 윈도우 PC에서 열거나 문서에 붙일 때</li><li>JPG만 받는 접수·쇼핑몰·중고거래 사이트에 올릴 때</li><li>가족이 보낸 아이폰 사진을 안드로이드에서 볼 때</li></ul>''')

T(f='caption.html', ic='💬', name='사진에 글자·말풍선 넣기', group='photo',
  card='사진에 글자, 말풍선, 화살표, 네모 표시를 넣어요. 끌어서 옮기고 바로 저장.',
  title='사진에 글자 넣기 · 말풍선 넣기 · 화살표 표시 무료 (업로드 없음) — Ready2Send', h1='사진에 글자·말풍선 넣기',
  lead='사진 위에 글자, 말풍선, 화살표, 네모 표시를 넣어요. 손가락이나 마우스로 끌어서 옮겨요.',
  meta='사진에 글자 넣기 무료 도구: 말풍선, 화살표, 강조 네모, 테두리 글자를 사진에 넣고 끌어서 배치. 캡처 설명, 중고거래 사진, 단톡방 공지에. 사진을 서버에 올리지 않아요.',
  promise=True,
  work=f'''<div style="margin-top:18px">{PDROP.format(al='사진', ic='💬', t='사진을 끌어다 놓거나 눌러서 고르기', s='JPG·PNG·WEBP · 화면 캡처는 Ctrl+V로 붙여 넣기', acc='image/*', multi='')}</div>
<div id="wk" hidden class="work" style="margin-top:14px"><div><canvas id="cv" style="max-width:100%;touch-action:none;border-radius:12px;background:#eee" aria-label="사진 편집 화면. 고른 표시를 끌어서 옮겨요."></canvas><p class="small mut" id="n">사진을 누르면 그 자리에 넣어요. 넣은 것은 끌어서 옮기고, 누르면 골라져요.</p></div>
<div class="panel"><div class="btns" role="group" aria-label="넣을 것" id="kinds">
<button type="button" class="btn sm" data-k="text">가 글자</button><button type="button" class="btn ghost sm" data-k="bubble">💬 말풍선</button><button type="button" class="btn ghost sm" data-k="arrow">➜ 화살표</button><button type="button" class="btn ghost sm" data-k="box">▢ 네모</button></div>
<label class="f">글자<textarea id="txt" rows="2" style="width:100%;font:inherit;padding:8px;border:1px solid var(--line);border-radius:10px;background:var(--bg);color:var(--ink)">여기를 보세요!</textarea></label>
<div class="row"><label class="f">크기<input type="range" id="size" min="2" max="16" value="6"></label><label class="f" style="flex:0 0 64px">색<input type="color" id="col" value="#e8402a" style="height:40px;padding:2px"></label></div>
<label class="f">글자 모양<select id="sty"><option value="outline">흰 테두리 글자</option><option value="plain">테두리 없이</option><option value="band">띠 위에 흰 글자</option></select></label>
<div class="btns"><button type="button" class="btn ghost sm" id="del" disabled>고른 것 지우기</button><button type="button" class="btn ghost sm" id="undo">마지막 것 지우기</button></div>
<div class="btns"><button type="button" class="btn wide" id="save">저장 (JPG)</button><button type="button" class="btn ghost" id="png">PNG</button></div></div></div>''',
  qs=[('사진이 서버로 올라가나요?', '아니요. 글자를 그리고 저장하는 일을 모두 이 기기 브라우저 안에서 해요.'),
      ('저장하면 화질이 떨어지나요?', '원래 사진 크기 그대로 저장해요. JPG는 화질 92%로 저장하고, 화질 손실이 싫으면 PNG로 저장하세요.'),
      ('넣은 글자를 나중에 고칠 수 있나요?', '저장하기 전에는 언제든 골라서 글자·색·크기를 바꿀 수 있어요. 저장한 사진은 글자가 사진에 합쳐져서 다시 떼어낼 수 없어요.')],
  steps=['사진을 고르거나 화면 캡처를 Ctrl+V로 붙여 넣어요.', '넣을 것(글자·말풍선·화살표·네모)을 고르고 사진 위 원하는 곳을 눌러요.', '넣은 것은 끌어서 옮기고, 골라서 글자·크기·색을 바꿔요. 말풍선 꼬리와 화살표 끝은 작은 동그라미를 끌어요.', '「저장」을 눌러요.'],
  tips=['단톡방에 보낼 안내 캡처는 빨간 네모와 화살표 하나면 충분해요. 너무 많이 넣으면 오히려 안 보여요.',
        '밝은 배경엔 「흰 테두리 글자」, 복잡한 배경엔 「띠 위에 흰 글자」가 잘 읽혀요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>앱 사용법을 캡처해 부모님께 「여기를 누르세요」라고 알려 줄 때</li><li>중고거래 사진에 흠집 위치를 동그라미·화살표로 표시할 때</li><li>가게 사진에 가격·행사 문구를 넣어 SNS에 올릴 때</li><li>단톡방 공지 사진에 날짜·장소를 크게 적을 때</li></ul>
<p>얼굴이나 번호판을 가리려면 <a href="mosaic.html">사진 모자이크</a>, 로고를 여러 장에 한 번에 넣으려면 <a href="mark.html">워터마크 넣기</a>를 쓰세요.</p>''')
