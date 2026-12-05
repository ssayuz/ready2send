# Ready2Send — 3차 도구 18개 (build.py가 more.py 다음에 exec로 읽어요. T, inp, CARD, GRID, TA는 more.py에 있어요)

# ───────────── 돈 계산
T(f='salary.html', ic='💼', name='연봉 실수령액 계산기', group='money',
  card='2026년 4대보험 요율로 연봉에서 매달 통장에 들어오는 돈을 계산해요. 연봉별 표도.',
  title='연봉 실수령액 계산기 2026 · 월급 실수령액 · 4대보험 공제 — Ready2Send', h1='연봉 실수령액 계산기 (2026년)',
  lead='연봉을 넣으면 국민연금·건강보험·고용보험·소득세를 빼고 매달 받는 돈을 보여 줘요.',
  meta='2026년 연봉 실수령액 계산기. 국민연금 4.75%, 건강보험 3.595%, 장기요양 13.14%, 고용보험 0.9%, 소득세·지방소득세를 빼고 월 실수령액을 계산. 연봉 3000·4000·5000만 원 실수령액 표.',
  work='''<div class="work" style="margin-top:18px"><div class="panel">
<div class="row"><label class="f">연봉 (세전)<input type="text" id="a" value="4000" inputmode="numeric"></label><label class="f" style="flex:0 0 110px">단위<select id="unit"><option value="man">만 원</option><option value="won">원</option></select></label></div>
<label class="f">비과세 (월, 식대 등)<input type="text" id="nt" value="200000" inputmode="numeric"></label>
<div class="row"><label class="f">부양가족 수 (본인 포함)<input type="number" id="fam" value="1" min="1" max="11"></label><label class="f">8~20세 자녀 수<input type="number" id="kids" value="0" min="0" max="10"></label></div>
<p class="small mut" style="margin:0">퇴직금이 연봉에 포함된 계약이면 연봉을 13으로 나누고 12를 곱한 값을 넣으세요.</p></div>
<div class="panel"><div id="out" aria-live="polite"></div></div></div>
<h2 style="margin-top:28px">연봉별 실수령액 표 (비과세 20만 원, 부양가족 1명)</h2><div class="tbl"><table id="tbl"></table></div>''',
  qs=[('실제 월급명세서와 왜 조금 달라요?', '회사는 국세청 간이세액표로 매달 소득세를 미리 떼고, 1년 뒤 연말정산으로 맞춰요. 이 계산기는 연말정산 방식으로 1년 세금을 추정해 12로 나눴기 때문에 매달 떼는 금액과 몇천~몇만 원 차이가 날 수 있어요. 1년 전체로 보면 비슷해져요.'),
      ('식대 비과세는 꼭 넣어야 하나요?', '회사가 식대를 월급에 포함해 주고 있다면 월 20만 원까지 세금과 4대보험이 붙지 않아요. 계약서나 명세서에 "식대" 항목이 있으면 그 금액을, 없으면 0을 넣으세요.'),
      ('국민연금이 2026년에 올랐다던데 반영됐나요?', '네. 2026년부터 국민연금 보험료율이 9%에서 9.5%로 올라 근로자 부담이 4.75%예요. 건강보험도 7.19%(근로자 3.595%)로 올랐어요. 국민연금은 2026년 7월부터 월 소득 659만 원까지만 보험료를 매겨요.')],
  steps=['연봉을 만 원 단위로 넣어요. (예: 4000)', '월 비과세 금액(보통 식대 20만 원)을 넣어요.', '부양가족과 자녀 수를 넣으면 소득세가 줄어들어요.', '월 실수령액과 항목별 공제 금액을 확인해요.'],
  tips=['연봉 협상 때는 세전 연봉만 보지 말고 실수령액으로 비교해 보세요. 연봉이 300만 원 올라도 실수령은 그보다 20~30% 적게 늘어나요.',
        '부양가족 공제는 연 소득 100만 원 이하인 배우자·부모님·자녀를 넣을 수 있어요. 맞벌이라면 한 사람만 공제받을 수 있어요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>이직·입사 제안을 받고 실제 통장에 들어올 돈을 알고 싶을 때</li><li>연봉 협상 전 몇백만 원 차이가 실수령으로 얼마인지 볼 때</li><li>대출·월세 계획을 세울 때 매달 쓸 수 있는 돈을 계산할 때</li></ul>
<h2>월급에서 빠지는 6가지</h2>
<div class="tbl"><table><tr><th>항목</th><th>2026년 근로자 부담</th><th>계산 방법</th></tr>
<tr><td>국민연금</td><td>4.75%</td><td>월 소득(41만~659만 원 사이로 맞춤) × 4.75%</td></tr>
<tr><td>건강보험</td><td>3.595%</td><td>월 소득 × 3.595%</td></tr><tr><td>장기요양보험</td><td>건강보험료의 13.14%</td><td>건강보험료 × 13.14%</td></tr>
<tr><td>고용보험</td><td>0.9%</td><td>월 소득 × 0.9%</td></tr><tr><td>소득세</td><td>소득·가족 수에 따라</td><td>간이세액표 (이 계산기는 연말정산 방식 추정)</td></tr><tr><td>지방소득세</td><td>소득세의 10%</td><td>소득세 × 10%</td></tr></table></div>
<p>보험료는 회사도 같은 만큼(고용보험은 더 많이) 내요. 그래서 회사가 한 사람에게 쓰는 돈은 연봉보다 10% 정도 더 많아요. 자세한 설명은 <a href="guide/take-home-pay.html">연봉 실수령액 이해하기</a>에 있어요.</p>''')

T(f='severance.html', ic='🧳', name='퇴직금 계산기', group='money',
  card='입사일·퇴사일·최근 3개월 월급으로 법정 퇴직금을 계산해요. 상여금·연차수당 포함.',
  title='퇴직금 계산기 · 평균임금 · 퇴직금 계산 방법 — Ready2Send', h1='퇴직금 계산기',
  lead='입사일과 마지막 근무일, 최근 3개월 월급을 넣으면 법정 퇴직금(세전)을 계산해요.',
  meta='퇴직금 계산기: 1일 평균임금 × 30일 × 재직일수/365. 최근 3개월 임금, 상여금, 연차수당 반영. 1년 이상 근무·주 15시간 이상이면 받을 수 있어요.',
  work='''<div class="work" style="margin-top:18px"><div class="panel">
<div class="row"><label class="f">입사일<input type="date" id="s" value="2023-03-02"></label><label class="f">마지막 근무일<input type="date" id="e" value="2026-11-30"></label></div>
<div class="row"><label class="f">임금 입력 방법<select id="mode"><option value="m">월급 (세전, 한 달)</option><option value="t">최근 3개월 합계</option></select></label><label class="f">금액 (원)<input type="text" id="pay" value="3000000" inputmode="numeric"></label></div>
<div class="row"><label class="f">연간 상여금 (원)<input type="text" id="bonus" value="0" inputmode="numeric"></label><label class="f">연차수당 (원)<input type="text" id="leave" value="0" inputmode="numeric"></label></div>
<p class="small mut" style="margin:0">월급은 세금 떼기 전 금액이고, 식대·수당 등 매달 받는 돈을 모두 더해요.</p></div>
<div class="panel"><div id="out" aria-live="polite"></div></div></div>''',
  qs=[('알바도 퇴직금을 받나요?', '네. 한 사업장에서 1년 이상 일했고, 4주 평균으로 주 15시간 이상 일했다면 아르바이트·계약직도 퇴직금을 받아요.'),
      ('언제까지 받아야 하나요?', '퇴직한 날부터 14일 안에 받아야 해요. 회사와 합의하면 늦출 수 있지만, 늦어진 만큼 연 20% 지연 이자가 붙을 수 있어요. 받지 못하면 고용노동부에 진정할 수 있어요.'),
      ('퇴직연금(DC형)이면 이 계산이 맞나요?', '확정급여형(DB)은 이 계산과 거의 같아요. 확정기여형(DC)은 회사가 매년 연봉의 1/12 이상을 계좌에 넣고 그 운용 결과를 받기 때문에 금액이 달라요.')],
  steps=['입사일과 마지막으로 일한 날을 넣어요.', '최근 월급(세전)을 넣어요. 3개월 동안 월급이 달랐다면 "최근 3개월 합계"를 골라요.', '1년 동안 받은 상여금과 연차수당이 있으면 넣어요.', '예상 퇴직금과 1일 평균임금을 확인해요.'],
  tips=['퇴직 직전 3개월에 휴직·병가로 월급이 적었다면, 그 기간은 빼고 계산하도록 정해져 있어요. 정확한 금액은 회사 인사팀이나 고용노동부 퇴직금 계산기로 한 번 더 확인하세요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>퇴사를 앞두고 받을 퇴직금을 미리 알고 싶을 때</li><li>회사가 준 퇴직금이 맞게 계산됐는지 확인할 때</li><li>이직 시기를 정할 때 1년을 채우면 얼마가 달라지는지 볼 때</li></ul>
<h2>퇴직금 계산 공식</h2>
<p><b>퇴직금 = 1일 평균임금 × 30일 × (재직일수 ÷ 365)</b></p>
<p>1일 평균임금은 퇴직 전 3개월 동안 받은 임금 총액을 그 3개월의 날짜 수(89~92일)로 나눈 값이에요. 1년에 받은 상여금과 연차수당은 3개월치(3/12)만 더해요. 쉽게 말해 "1년 일할 때마다 한 달 치 월급"이 쌓인다고 보면 돼요.</p>
<p>퇴직금에서는 퇴직소득세가 빠지는데, 근속 연수가 길수록 공제가 커서 세금은 생각보다 적어요. 자세한 내용은 <a href="guide/severance-pay.html">퇴직금 받는 조건과 계산법</a>에 있어요.</p>''')

T(f='leave.html', ic='🏖️', name='연차 계산기', group='money',
  card='입사일로 지금까지 생긴 연차와 앞으로 생길 연차 날짜를 표로. 1년 미만 월차 포함.',
  title='연차 계산기 · 연차 발생 기준 · 1년 미만 연차 · 입사일 기준 — Ready2Send', h1='연차 계산기',
  lead='입사일을 넣으면 근로기준법에 따라 언제 몇 일의 연차가 생기는지 보여 줘요.',
  meta='연차 계산기: 입사일 기준 연차 발생일과 일수. 1년 미만 매월 1일(최대 11일), 1년 15일, 3년차부터 2년마다 1일 가산, 최대 25일. 근로기준법 제60조.',
  work=GRID + f'''<div {CARD}><h3>📅 날짜</h3>{inp('s', '입사일', '2024-03-04', 'date')}{inp('t', '기준일 (오늘)', '', 'date')}<p class="small mut" style="margin:0">80% 이상 출근했다고 보고 계산해요.</p></div><div {CARD}><div id="out" aria-live="polite"></div></div></div>''',
  qs=[('입사 1년이 되면 연차가 26일인가요?', '1년 미만일 때 매달 생긴 연차(최대 11일)와 1년이 되는 날 생기는 15일은 따로예요. 그래서 2년 동안 쓸 수 있는 연차가 최대 26일이에요. 다만 1년 미만 때 생긴 연차는 입사 1년이 되는 날까지 써야 하는 게 원칙이에요.'),
      ('5인 미만 회사도 연차가 있나요?', '상시 근로자 5명 미만 사업장에는 근로기준법의 연차 규정이 적용되지 않아요. 회사 규칙이나 계약서에 따로 정했다면 그걸 따라요.'),
      ('쓰지 못한 연차는 어떻게 되나요?', '1년 안에 쓰지 못한 연차는 연차수당(1일 통상임금)으로 받을 수 있어요. 다만 회사가 법에 맞게 "연차 사용 촉진"을 했다면 수당을 주지 않아도 돼요.')],
  steps=['입사일을 넣어요.', '기준일은 오늘로 들어가 있어요. 다른 날로 바꿔 미래를 볼 수도 있어요.', '지금 연차 일수와 날짜별 발생 표를 확인해요. 흐린 줄은 앞으로 생길 연차예요.'],
  tips=['회사가 입사일 대신 회계연도(매년 1월 1일) 기준으로 연차를 준다면 발생 날짜가 달라요. 다만 퇴사할 때는 입사일 기준보다 적게 받지 않도록 정산해야 해요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>신입·이직 후 언제부터 연차를 쓸 수 있는지 볼 때</li><li>퇴사 전 남은 연차와 연차수당을 확인할 때</li><li>몇 년 차에 연차가 며칠인지 계획할 때</li></ul>
<h2>연차가 생기는 규칙 (근로기준법 제60조)</h2>
<div class="tbl"><table><tr><th>근속</th><th>연차</th></tr><tr><td>1년 미만</td><td>한 달 개근마다 1일 (최대 11일)</td></tr><tr><td>1~2년</td><td>15일</td></tr><tr><td>3~4년</td><td>16일</td></tr><tr><td>5~6년</td><td>17일</td></tr><tr><td>21년 이상</td><td>25일 (최대)</td></tr></table></div>
<p>1년 이상은 그해 출근율이 80% 이상이어야 15일이 생겨요. 자세한 내용은 <a href="guide/annual-leave.html">연차 발생 기준과 연차수당</a>에 있어요.</p>''')

T(f='jeonse.html', ic='🔑', name='전월세 전환 계산기', group='money',
  card='전세를 월세로, 월세를 전세로. 법정 전환율 상한(기준금리+2%p)도 확인.',
  title='전월세 전환 계산기 · 전세 월세 전환율 · 보증금 월세 계산 — Ready2Send', h1='전월세 전환 계산기',
  lead='전세금을 월세로, 월세를 전세로 바꾸면 얼마인지 계산하고, 법정 전환율 상한을 넘는지 확인해요.',
  meta='전월세 전환 계산기: 전세 → 보증금+월세, 월세 → 전세 환산. 주택임대차보호법 전환율 상한 = 기준금리 + 2%p (최대 10%). 보증금 올리고 월세 낮추기 계산.',
  work='''<div class="work" style="margin-top:18px"><div class="panel">
<div class="row"><label class="f">한국은행 기준금리 (%)<input type="number" id="base" value="2.50" step="0.25" min="0"></label><label class="f">적용 전환율 (%)<input type="number" id="rate" value="4.5" step="0.1" min="0.1"></label></div>
<p class="small" id="legal" style="margin:0"></p><p class="small" id="chk" style="margin:4px 0 0"></p>
<h3 style="margin-top:16px">전세 → 월세</h3><div class="row"><label class="f">전세금 (만 원)<input type="text" id="j1" value="30000" inputmode="numeric"></label><label class="f">바꾼 뒤 보증금 (만 원)<input type="text" id="d1" value="5000" inputmode="numeric"></label></div><div id="o1"></div></div>
<div class="panel"><h3>월세 → 전세</h3><div class="row"><label class="f">보증금 (만 원)<input type="text" id="d2" value="2000" inputmode="numeric"></label><label class="f">월세 (원)<input type="text" id="m2" value="800000" inputmode="numeric"></label></div><div id="o2"></div>
<p class="small mut" style="margin-top:10px">기준금리는 한국은행 누리집에서 오늘 값을 확인해 고쳐 넣으세요. 시장 전환율은 지역·집마다 달라서 법정 상한보다 높게 부르는 경우도 많아요.</p></div></div>''',
  qs=[('전환율 상한은 언제 적용되나요?', '계약 기간 중이나 계약을 갱신하면서 보증금 일부를 월세로 바꿀 때 적용돼요. 완전히 새로 계약하는 경우에는 집주인과 세입자가 자유롭게 정할 수 있어요.'),
      ('상가도 같은 공식인가요?', '아니요. 상가건물 임대차보호법은 "연 12%와 기준금리의 4.5배 중 낮은 비율"을 상한으로 써요. 이 계산기는 주택 기준이에요.'),
      ('보증금을 올리면 월세는 얼마나 내려가요?', '"전세 → 월세" 칸에서 보증금을 바꿔 보세요. 전환율 4.5%라면 보증금 1,000만 원을 더 넣을 때마다 월세가 약 3만 7,500원 내려가요.')],
  steps=['오늘 기준금리를 확인해 넣으면 법정 상한 전환율이 나와요.', '실제로 쓸 전환율(부동산이 말한 비율 등)을 넣어요.', '전세 → 월세 또는 월세 → 전세 칸에 금액을 넣어요.', '입력한 전환율이 법정 상한을 넘는지 확인해요.'],
  tips=['월세가 부담되면 대출 이자와 비교해 보세요. 전세대출 금리가 전환율보다 낮다면 보증금을 늘리고 월세를 줄이는 편이 매달 나가는 돈이 적어요. 대출 이자는 <a href="loan.html">대출 이자 계산기</a>로 볼 수 있어요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>전세 재계약 때 집주인이 일부를 월세로 바꾸자고 할 때</li><li>보증금과 월세가 다른 두 집을 같은 기준으로 비교할 때</li><li>전세대출 이자와 월세 중 무엇이 나은지 따질 때</li></ul>
<h2>계산 공식</h2>
<p><b>월세 = (전세금 − 보증금) × 전환율 ÷ 12</b><br><b>전세 환산금 = 보증금 + 월세 × 12 ÷ 전환율</b></p>
<p>주택임대차보호법은 전환율을 "기준금리 + 2%p"와 "연 10%" 중 낮은 값을 넘지 못하게 해요. 자세한 내용은 <a href="guide/rent-conversion.html">전월세 전환율 알기</a>에 있어요.</p>''')

T(f='margin.html', ic='📈', name='원가·마진 계산기', group='money',
  card='판매가·원가·수수료로 한 개 팔 때 남는 돈과 마진율. 원하는 마진율로 판매가 거꾸로 계산.',
  title='마진 계산기 · 마진율 계산 · 판매가 계산 · 스마트스토어 수수료 — Ready2Send', h1='원가·마진 계산기',
  lead='원가, 판매가, 플랫폼 수수료, 부가세로 한 개 팔 때 실제로 남는 돈과 마진율을 계산해요.',
  meta='마진 계산기: 판매가 대비 마진율과 원가 대비 마크업, 플랫폼 수수료·배송비·부가세 반영. 원하는 마진율에 맞는 판매가와 손익분기 판매량 계산. 쇼핑몰·스마트스토어·카페 메뉴 가격 정하기.',
  work=GRID + f'''<div {CARD}><h3>📦 한 개 기준</h3>{inp('cost', '원가 (매입가·재료비)', '6000', 'text', 'inputmode="numeric"')}{inp('ship', '포장·배송비', '2500', 'text', 'inputmode="numeric"')}{inp('price', '판매가', '15900', 'text', 'inputmode="numeric"')}{inp('fee', '판매 수수료 (%)', '5.5', 'number', 'step="0.1"')}
<label class="small"><input type="checkbox" id="vat" checked> 판매가에 부가세 10% 포함 (일반과세자)</label><div id="o1" style="margin-top:10px"></div></div>
<div {CARD}><h3>🎯 판매가 정하기</h3>{inp('want', '원하는 마진율 (판매가 대비 %)', '30', 'number')}<div id="o2"></div><h3 style="margin-top:14px">📊 한 달 기준</h3>{inp('qty', '한 달 판매량 (개)', '300', 'number')}{inp('fix', '한 달 고정비 (임대료·광고비 등)', '1000000', 'text', 'inputmode="numeric"')}<div id="o3"></div></div></div>''',
  qs=[('마진율과 마크업은 뭐가 달라요?', '마진율은 판매가에서 남는 돈이 차지하는 비율이고, 마크업은 원가에 얼마를 더 얹었는지예요. 원가 1만 원짜리를 2만 원에 팔면 마크업은 100%, 마진율은 50%예요. 같은 장사를 말해도 기준이 달라 숫자가 크게 달라 보여요.'),
      ('부가세 칸은 언제 켜나요?', '일반과세자는 판매가의 1/11이 부가세라서 내 돈이 아니에요. 간이과세자나 면세 상품이면 끄세요. 매입할 때 낸 부가세는 돌려받으므로 원가는 부가세를 뺀 금액으로 넣는 게 정확해요.'),
      ('수수료는 얼마로 넣어요?', '오픈마켓·스마트스토어·배달앱마다 다르고, 결제 수수료와 판매 수수료가 따로 붙기도 해요. 정산 내역에서 "판매가 대비 빠진 돈"의 비율을 확인해 넣으세요.')],
  steps=['한 개의 원가와 포장·배송비를 넣어요.', '판매가와 판매 수수료(%)를 넣어요.', '일반과세자라면 "부가세 포함"을 켜 둬요.', '남는 돈과 마진율을 보고, 오른쪽에서 원하는 마진율에 맞는 판매가를 확인해요.'],
  tips=['할인 행사를 할 때는 할인 후 가격을 판매가에 넣어 보세요. 마진율 20% 상품을 10% 할인하면 마진이 절반 가까이 줄어요.', '손익분기 판매량은 "한 달에 이만큼 팔아야 본전"이라는 뜻이에요. 고정비를 빠짐없이 넣을수록 정확해요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>스마트스토어·쿠팡·배달앱에 올릴 상품 가격을 정할 때</li><li>카페·빵집 메뉴 가격을 정하거나 올릴지 고민할 때</li><li>할인·무료배송 행사를 해도 남는지 확인할 때</li></ul>
<h2>계산 방법</h2>
<p><b>남는 돈 = 판매가(부가세 뺀 금액) − 판매가 × 수수료율 − 원가 − 배송비</b><br><b>마진율 = 남는 돈 ÷ 판매가</b></p>
<p>원하는 마진율로 판매가를 거꾸로 구할 때는 "판매가 = 원가 ÷ (1 − 수수료율 − 마진율)"이에요(부가세를 켜면 1 대신 1/1.1). 자세한 내용은 <a href="guide/margin-rate.html">마진율과 판매가 정하는 법</a>에 있어요.</p>''')

# ───────────── 서류
def _biz(q):
    f = lambda i, l, v='', t='text', x='': f'<label class="f">{l}<input type="{t}" id="{i}" value="{v}" {x} autocomplete="off"></label>'
    return f'''<div class="work wbiz" style="margin-top:18px"><div class="panel">
<h3>📄 {'견적' if q else '영수증'} 정보</h3><div class="row">{f('date', '날짜', '', 'date')}{f('no', '번호 (선택)', '', 'text', 'maxlength="20"')}</div>
{f('to', '받는 분 (회사·이름)', '', 'text', 'maxlength="40" placeholder="(주)○○ / 홍길동"')}
{'<div class="row">' + f('valid', '유효기간', '견적일로부터 30일', 'text', 'maxlength="40"') + '<label class="f">부가세<select id="vat"><option value="sep">별도 (공급가 + 10%)</option><option value="inc">포함 (금액에 이미 포함)</option><option value="none">없음 (면세·간이)</option></select></label></div>' if q else '<div class="row"><label class="f">부가세<select id="vat"><option value="none">표시 안 함</option><option value="inc">포함으로 표시</option><option value="sep">별도 계산</option></select></label><label class="f">문구<select id="word"><option>영수</option><option>청구</option></select></label></div>'}
<h3 style="margin-top:14px">🧾 품목 <span class="small mut">(줄을 채우면 새 줄이 생겨요)</span></h3><div id="items"></div>
<label class="f">{'비고 (결제 조건·납기 등)' if q else '비고'}<textarea id="memo" rows="2" maxlength="300" {TA}></textarea></label>
<details{' open' if not q else ''}><summary><b>🏪 공급자 (내 정보)</b> <span class="small mut">한 번 넣으면 이 기기에 기억해요</span></summary>
<div class="row" style="margin-top:8px">{f('biz', '상호', '', 'text', 'maxlength="40"')}{f('ceo', '대표자', '', 'text', 'maxlength="20"')}</div>
<div class="row">{f('regno', '사업자등록번호', '', 'text', 'maxlength="14" placeholder="000-00-00000"')}{f('tel', '전화', '', 'tel', 'maxlength="20"')}</div>
{f('addr', '주소', '', 'text', 'maxlength="80"')}<div class="row">{f('type', '업태', '', 'text', 'maxlength="20"')}{f('item', '종목', '', 'text', 'maxlength="20"')}</div>
<div class="btns" style="margin-top:0"><button type="button" class="btn ghost" id="stb">🔴 도장 이미지 넣기</button><button type="button" class="btn ghost" id="stx" hidden>도장 빼기</button></div><input type="file" id="stf" accept="image/*" hidden>
<p class="small mut">도장이 없으면 <a href="stamp.html">이름 도장 만들기</a>로 투명 도장을 만들어 넣으세요.</p></details>
<div class="btns"><button type="button" class="btn wide" id="print">🖨 인쇄 · PDF 저장</button><button type="button" class="btn ghost" id="png">이미지(PNG) 저장</button><button type="button" class="btn ghost" id="clear">새로 쓰기</button></div>
<p class="small mut" style="margin:6px 0 0">PDF로 받으려면 인쇄 창에서 프린터를 "PDF로 저장"으로 고르세요.</p></div>
<div style="min-width:0;overflow:auto"><div id="doc"></div></div></div>'''

T(f='receipt.html', ic='🧾', name='영수증 만들기', group='doc',
  card='간이영수증을 바로 만들어 인쇄·PDF·이미지로. 금액 한글 표기, 도장 이미지 넣기.',
  title='영수증 만들기 · 간이영수증 양식 · 영수증 서식 무료 — Ready2Send', h1='영수증 만들기 (간이영수증)',
  lead='품목과 금액을 넣으면 "금 ○○원정" 한글 금액까지 들어간 영수증을 만들어 인쇄·PDF·이미지로 저장해요.',
  meta='무료 영수증 만들기: 간이영수증 양식에 공급자 정보, 품목, 합계, 한글 금액(금 ○○원정), 도장 이미지를 넣고 인쇄·PDF·PNG로 저장. 개인 거래·레슨비·중고거래·회비 영수증. 서버 저장 없음.',
  work=_biz(False), scripts=['receipt.js', 'quote.js'],
  qs=[('이 영수증으로 회사 경비 처리가 되나요?', '사업자가 아닌 사람끼리의 거래, 3만 원 이하 거래, 레슨비·회비 확인용 등에는 쓸 수 있어요. 사업자에게서 3만 원을 넘게 사면 경비로 인정받으려면 세금계산서·카드 전표·현금영수증 같은 "적격증빙"이 필요해요.'),
      ('세금계산서나 현금영수증을 대신할 수 있나요?', '아니요. 세금계산서는 홈택스에서 발행하는 전자세금계산서, 현금영수증은 국세청에 등록된 결제 단말기·홈택스로만 발행돼요. 이 도구는 거래 사실을 적어 주는 간이영수증이에요.'),
      ('입력한 내 사업자 정보가 저장되나요?', '다음에 다시 쓰기 편하도록 이 기기의 브라우저에만 저장돼요. 운영자 서버로는 보내지 않아요. 공용 컴퓨터라면 쓰고 나서 내용을 지우세요.')],
  steps=['날짜와 받는 분을 넣어요.', '품목·수량·단가를 넣으면 금액과 합계가 자동으로 계산돼요.', '"공급자" 칸에 내 상호·이름·연락처를 넣고, 도장 이미지가 있으면 넣어요.', '"인쇄 · PDF 저장"이나 "이미지 저장"으로 받아서 보내요.'],
  tips=['영수증은 실제로 돈을 주고받은 내용 그대로만 쓰세요. 거래하지 않은 내용이나 다른 금액으로 영수증을 만들면 사문서 위조·세금 탈루로 처벌받을 수 있어요.', '카톡으로 보낼 때는 이미지, 회사에 제출할 때는 PDF가 편해요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>과외·레슨·공방 수업료를 받고 영수증을 달라고 할 때</li><li>동호회·모임 회비, 행사 참가비를 걷고 확인증을 줄 때</li><li>중고 물건·개인 간 거래의 금액을 기록으로 남길 때</li><li>작은 가게에서 손님이 종이 영수증을 따로 원할 때</li></ul>
<h2>영수증에 꼭 들어가야 하는 것</h2>
<p>날짜, 받는 사람, 무엇을(품목) 얼마에(금액), 돈을 받은 사람(공급자)의 이름·연락처, 그리고 확인 표시(서명이나 도장)예요. 금액은 숫자만 쓰면 고치기 쉬워서 "금 일십만원정"처럼 한글로 함께 적는 게 안전해요. 이 도구는 한글 금액을 자동으로 넣어요.</p>
<p>영수증·세금계산서·현금영수증의 차이는 <a href="guide/receipt-types.html">영수증 종류와 쓰는 곳</a>에 정리했어요.</p>''')

T(f='quote.html', ic='📋', name='견적서 만들기', group='doc',
  card='견적서 양식을 채우면 공급가액·세액·합계 자동 계산. 인쇄·PDF·이미지 저장.',
  title='견적서 만들기 · 견적서 양식 무료 · 견적서 엑셀 대신 — Ready2Send', h1='견적서 만들기',
  lead='품목을 넣으면 공급가액·부가세·합계와 한글 금액이 자동으로 채워진 견적서를 만들어요.',
  meta='무료 견적서 만들기: 견적서 양식에 공급자(사업자등록번호·상호·대표자·업태·종목), 품목·규격·수량·단가, 부가세 별도/포함, 유효기간을 넣고 인쇄·PDF·PNG로 저장. 회원가입 없음.',
  work=_biz(True), scripts=['quote.js'],
  qs=[('부가세 "별도"와 "포함"은 뭐가 달라요?', '"별도"는 단가가 공급가액이라 10%를 더해 합계를 내요. "포함"은 단가에 부가세가 이미 들어 있어서 합계는 그대로이고 그 안에서 공급가액과 세액을 나눠 보여 줘요. 기업 간 거래는 보통 "별도"로 적어요.'),
      ('견적서는 계약서인가요?', '견적서는 "이 조건이면 이 가격에 하겠다"는 제안이에요. 상대가 받아들이면 계약의 근거가 될 수 있지만, 큰 금액은 따로 계약서를 쓰는 게 안전해요.'),
      ('엑셀 견적서와 뭐가 달라요?', '프로그램 설치 없이 휴대폰에서도 바로 만들 수 있고, 계산식이 깨질 걱정이 없어요. 내 정보는 기기에 기억돼서 다음 견적부터는 품목만 넣으면 돼요.')],
  steps=['견적 날짜와 받는 회사(분)를 넣어요.', '품목·규격·수량·단가를 넣고 부가세 방식을 골라요.', '유효기간과 결제 조건·납기를 비고에 적어요.', '공급자 정보를 한 번 넣어 두면 다음에도 자동으로 채워져요.', '인쇄·PDF·이미지로 저장해 보내요.'],
  tips=['견적 번호를 "2026-001"처럼 매기면 나중에 어떤 견적을 보냈는지 찾기 쉬워요.', '유효기간을 꼭 적으세요. 재료비가 오를 때 예전 견적 가격으로 해 달라는 요구를 막을 수 있어요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>인테리어·디자인·촬영·개발 같은 일을 맡기 전 가격을 제안할 때</li><li>회사에서 구매 품의를 올리려고 견적서를 받아야 할 때</li><li>여러 업체에 같은 양식으로 견적을 비교하고 싶을 때</li></ul>
<h2>좋은 견적서의 조건</h2>
<p>품목을 "작업 일체"처럼 뭉뚱그리지 말고 나눠 적으면 상대가 믿고 비교하기 쉬워요. 수량·단가·규격이 분명하면 나중에 "이것도 포함인 줄 알았다"는 다툼이 줄어요. 결제 조건(선금 50% 등), 납기, 포함되지 않는 것도 비고에 적으세요.</p>
<p>견적서 쓰는 법은 <a href="guide/quote-writing.html">견적서 잘 쓰는 법</a>에 예시와 함께 정리했어요.</p>''')

T(f='csv.html', ic='📊', name='CSV·엑셀 보기', group='doc',
  card='CSV·엑셀(xlsx) 파일을 프로그램 없이 열어 보고, 찾고, 정렬하고, 한글 안 깨지게 저장.',
  title='CSV 파일 열기 · 엑셀 뷰어 · CSV 한글 깨짐 해결 — Ready2Send', h1='CSV·엑셀 보기',
  lead='엑셀이 없어도 CSV·xlsx 파일을 표로 열어 보고, 찾기·정렬하고, 엑셀에서 한글이 깨지지 않는 CSV로 다시 저장해요.',
  meta='CSV·엑셀 뷰어: CSV, TSV, xlsx 파일을 설치 없이 브라우저에서 열기. EUC-KR/UTF-8 자동 인식, 찾기·정렬, 한글 깨짐 없는 CSV(UTF-8 BOM)·JSON 저장. 파일을 서버로 보내지 않아요.',
  work='''<div class="work" style="margin-top:18px"><div><div class="drop" id="drop" role="button" tabindex="0" aria-label="파일 고르기"><div><div class="ic">📊</div><b>CSV·엑셀 파일을 끌어다 놓거나 눌러서 고르기</b><p class="mut small" style="margin:4px 0 0">.csv .tsv .txt .xlsx</p></div></div>
<input type="file" id="file" accept=".csv,.tsv,.txt,.xlsx,text/csv" hidden></div>
<div class="panel"><label class="f">구분 기호<select id="sep"><option value="">자동</option><option value=",">쉼표 (,)</option><option value="\t">탭</option><option value=";">세미콜론 (;)</option></select></label>
<label class="f">또는 엑셀에서 복사한 표 붙여 넣기<textarea id="pt" rows="3" style="width:100%;font:inherit;font-size:14px;padding:8px;border:1px solid var(--line);border-radius:12px;background:var(--bg);color:var(--ink)"></textarea></label><button type="button" class="btn ghost" id="paste">붙여 넣은 표 보기</button></div></div>
<div id="view" hidden style="margin-top:16px"><div class="row" style="align-items:end"><label class="f" id="shw" hidden>시트<select id="sh"></select></label><label class="f">찾기<input type="search" id="q" placeholder="이 글자가 있는 줄만"></label><label class="small" style="align-self:center"><input type="checkbox" id="hd" checked> 첫 줄은 제목</label></div>
<p class="small"><span id="enc"></span> · <span id="stat"></span> · 제목을 누르면 정렬돼요.</p>
<div class="tbl" style="max-height:520px;overflow:auto"><table id="tb" style="font-size:13px;white-space:nowrap"></table></div>
<div class="btns"><button type="button" class="btn" id="s1">엑셀용 CSV 저장 (한글 안 깨짐)</button><button type="button" class="btn ghost" id="s2">CSV (UTF-8)</button><button type="button" class="btn ghost" id="s3">TSV</button><button type="button" class="btn ghost" id="s4">JSON</button></div></div>''',
  promise=True,
  qs=[('엑셀에서 CSV를 열면 한글이 깨져요.', '엑셀은 BOM(파일 맨 앞 표시)이 없는 UTF-8 CSV를 옛 한글 인코딩으로 잘못 읽어요. 여기서 파일을 열고 "엑셀용 CSV 저장"을 누르면 BOM이 붙어 엑셀에서도 한글이 바로 보여요.'),
      ('xls(예전 엑셀) 파일도 열리나요?', '아니요. 2007년 이전 형식(.xls)은 구조가 달라 열 수 없어요. 엑셀·한셀·구글 시트에서 xlsx나 CSV로 다시 저장해 주세요.'),
      ('날짜가 45678 같은 숫자로 보여요.', '엑셀은 날짜를 1900년 1월 1일부터 센 날수로 저장해요. 이 도구는 칸의 서식을 읽지 않아서 숫자 그대로 보여 줘요. 45678은 2025년 1월 22일이에요.')],
  steps=['CSV나 xlsx 파일을 넣어요. 엑셀 표를 복사해 붙여 넣어도 돼요.', '찾기 칸에 글자를 넣으면 그 글자가 있는 줄만 남아요.', '열 제목을 누르면 오름차순·내림차순으로 정렬돼요.', '보이는 그대로 엑셀용 CSV·TSV·JSON으로 저장해요.'],
  tips=['은행·카드사·쇼핑몰에서 받은 거래 내역 CSV를 열어 특정 가게만 찾아 합계를 보고 싶다면, 찾기로 거른 뒤 저장해서 <a href="count.html">글자 수 세기</a>나 엑셀로 옮기면 편해요.', '수십만 줄짜리 파일도 열 수 있지만 화면에는 2,000줄까지만 보여요. 저장하면 거른 줄 전부가 들어가요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>휴대폰이나 엑셀이 없는 컴퓨터에서 CSV·엑셀 파일을 잠깐 열어 볼 때</li><li>공공데이터·은행 거래 내역 CSV의 한글이 깨질 때</li><li>큰 파일에서 원하는 줄만 찾아 따로 저장할 때</li><li>개인정보가 든 파일을 온라인 변환 사이트에 올리기 싫을 때</li></ul>
<h2>CSV와 엑셀 파일의 차이</h2>
<p>CSV는 칸을 쉼표로 나눈 글자 파일이라 어떤 프로그램에서도 열리지만, 서식·수식·여러 시트를 담지 못해요. xlsx는 여러 XML 파일을 zip으로 묶은 형식이에요. 이 도구는 xlsx의 압축을 브라우저 안에서 풀어 글자와 숫자만 읽어요. 한글 깨짐의 원인은 <a href="guide/csv-korean.html">CSV 한글 깨짐 해결</a>에 정리했어요.</p>''')

# ───────────── 글
T(f='hanyeong.html', ic='⌨️', name='한영 타자 변환', group='text',
  card='한/영 키를 안 누르고 친 글을 바로잡아요. dkssud → 안녕, ㅗ디ㅣㅐ → hello.',
  title='한영 변환기 · 한영타 변환 · dkssud 안녕 · 영타 한글 변환 — Ready2Send', h1='한영 타자 변환',
  lead='한/영 전환을 깜빡하고 친 글을 두벌식 자판 그대로 한글↔영문으로 바꿔요.',
  meta='한영 타자 변환기: 영문으로 잘못 친 한글(dkssudgktpdy → 안녕하세요)과 한글로 잘못 친 영문(ㅗ디ㅣㅐ → hello)을 두벌식 자판 기준으로 자동 변환. 비밀번호 확인에도.',
  work=f'''<div class="work" style="margin-top:18px"><div class="panel"><label class="f">잘못 친 글<textarea id="in" rows="6" {TA}>dkssudgktpdy? qksrkdnjdy!</textarea></label>
<label class="f">바꾸는 방향<select id="mode"><option value="auto">자동 (많은 쪽을 반대로)</option><option value="e2k">영문 → 한글</option><option value="k2e">한글 → 영문</option></select></label></div>
<div class="panel"><p class="small" id="dir" style="margin:0 0 6px"></p><label class="f">바뀐 글<textarea id="out" rows="6" readonly {TA}></textarea></label>
<div class="btns"><button type="button" class="btn wide" id="copy">복사</button><button type="button" class="btn ghost" id="swap">결과를 다시 넣기</button></div></div></div>''',
  qs=[('비밀번호를 한글 자판으로 정했는지 헷갈려요.', '"한글 → 영문"으로 바꾸면 그 한글을 칠 때 실제로 누른 영문 키가 나와요. 예를 들어 "ㅊ맏"은 "cake"예요. 이 변환은 기기 안에서만 하니 안심하고 써도 돼요.'),
      ('세벌식이나 다른 자판도 되나요?', '아니요. 우리나라 키보드에서 가장 많이 쓰는 두벌식 표준 자판만 돼요.'),
      ('대문자는 어떻게 바뀌어요?', 'Shift로 치는 ㅃ·ㅉ·ㄸ·ㄲ·ㅆ·ㅒ·ㅖ는 Q·W·E·R·T·O·P로 바뀌고, 나머지 대문자는 소문자와 같은 글자로 봐요.')],
  steps=['잘못 친 글을 붙여 넣어요.', '방향은 "자동"이면 한글·영문 중 많은 쪽을 반대로 바꿔요.', '바뀐 글을 복사해요.'],
  tips=['카톡·메신저에서 "dkssud" 같은 글을 받으면 붙여 넣어 바로 읽을 수 있어요. 영어 단어와 섞인 글은 방향을 직접 골라 주세요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>한/영 키를 안 누르고 긴 문장을 쳤을 때</li><li>비밀번호를 한글 상태로 쳤는지 영문 상태로 쳤는지 확인할 때</li><li>"rjatordjqtdms"처럼 친구가 보낸 장난 글을 읽을 때</li></ul>
<h2>어떻게 바꾸나요</h2>
<p>두벌식 자판에서 r은 ㄱ, k는 ㅏ처럼 키마다 자모가 정해져 있어요. 영문을 한글로 바꿀 때는 키를 자모로 바꾼 뒤, 실제 한글 입력기처럼 "초성 + 중성 + 종성"으로 글자를 조립해요. 받침 뒤에 모음이 오면 받침을 다음 글자로 넘기고(ㅇㅏㄴ + ㅕ → 아녀), ㄳ·ㄺ 같은 겹받침과 ㅘ·ㅢ 같은 겹모음도 처리해요.</p>''')

T(f='special.html', ic='✳️', name='특수문자·기호 모음', group='text',
  card='※ ★ → ① ㉠ ℃ ₩ 같은 특수문자와 이모지를 누르면 바로 복사. 최근 쓴 기호 기억.',
  title='특수문자 모음 · 특수기호 복사 · 하트 별 화살표 이모지 — Ready2Send', h1='특수문자·기호 모음',
  lead='자주 쓰는 특수문자와 이모지를 누르면 바로 복사돼요. ㅁ+한자 키를 찾을 필요가 없어요.',
  meta='특수문자 모음: 별·하트·화살표·체크, 문장 부호 「」『』, 단위 ℃㎡㎏, 동그라미 숫자 ①②, ㉠㉡, 로마 숫자, 괘선, 그리스 문자, 이모지, 카톡 꾸밈 기호를 눌러서 복사.',
  work='''<div class="panel" style="margin-top:18px"><div class="row" style="align-items:end"><label class="f">찾기 (예: 화살표, 단위, ①)<input type="search" id="q" autocomplete="off"></label><label class="small" style="align-self:center"><input type="checkbox" id="collect"> 여러 개 모아서 복사</label></div>
<div class="row" style="align-items:end"><label class="f">모은 글자<input type="text" id="bag"></label><button type="button" class="btn ghost" id="bagc" style="flex:0 0 auto">모은 글자 복사</button></div>
<div id="rec"></div><div id="all"></div></div>''',
  qs=[('컴퓨터에서 특수문자를 직접 치는 방법은요?', '윈도우에서는 한글 자음(ㅁ, ㄴ, ㅇ 등)을 친 뒤 한자 키를 누르면 기호 목록이 나와요. ㅁ은 일반 기호, ㄴ은 괄호, ㄷ은 수학, ㅇ은 원 문자예요. 윈도우 키 + 마침표(.)를 누르면 이모지 창이 열려요.'),
      ('이모지가 상대방에게 네모로 보여요.', '상대 기기의 글꼴에 그 이모지가 없으면 □로 보여요. 오래된 기기나 문자 메시지(SMS)에서는 기본 기호(★ ♥ ※)를 쓰는 게 안전해요.'),
      ('최근 쓴 기호는 어디에 저장돼요?', '이 기기의 브라우저에만 저장되고, 다른 곳으로 보내지 않아요.')],
  steps=['쓰고 싶은 기호를 누르면 바로 복사돼요.', '여러 개를 쓰려면 "여러 개 모아서 복사"를 켜고 차례로 누른 뒤 한 번에 복사해요.', '자주 쓰는 기호는 맨 위 "최근 쓴 기호"에 모여요.'],
  tips=['공문서·보고서에는 「」, ·, ※, ① 같은 기호가 잘 어울려요. 카톡 프로필이나 인스타 소개에는 꾸밈 기호를 쓰면 눈에 띄어요. 다만 시각장애인용 화면 읽기 프로그램은 꾸밈 기호를 이상하게 읽을 수 있어요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>보고서·공문에 ※, 「」, ① 같은 기호가 필요할 때</li><li>휴대폰으로 ℃, ㎡, ₩ 같은 단위 기호를 써야 할 때</li><li>카톡 프로필·인스타 소개를 꾸밀 때</li></ul>
<h2>비슷해 보여도 다른 기호</h2>
<p>가운뎃점(·)과 마침표(.), 줄표(—)와 붙임표(-), 물결표(~)와 전각 물결(〜)은 모양이 비슷해도 다른 글자예요. 검색이나 엑셀 수식에서는 서로 다르게 인식되니, 정해진 양식이 있으면 그 기호를 그대로 쓰세요.</p>''')

T(f='textclean.html', ic='🧹', name='글 다듬기 (줄바꿈·공백 정리)', group='text',
  card='PDF에서 복사해 줄마다 끊긴 글을 이어 붙이고, 공백·빈 줄·글머리·이모지를 정리해요.',
  title='줄바꿈 제거 · PDF 복사 줄바꿈 없애기 · 공백 정리 — Ready2Send', h1='글 다듬기 (줄바꿈·공백 정리)',
  lead='PDF나 웹에서 복사해 줄이 뚝뚝 끊긴 글을 문단으로 이어 붙이고, 여러 칸 공백과 빈 줄을 정리해요.',
  meta='글 다듬기: PDF에서 복사한 글의 줄바꿈 제거, 연속 공백·탭 정리, 빈 줄 줄이기, 글머리 기호·번호 지우기, 굽은 따옴표 바꾸기, 이모지·보이지 않는 문자 제거.',
  work=f'''<div class="work" style="margin-top:18px"><div class="panel"><label class="f">정리할 글<textarea id="in" rows="9" {TA}>이 글은 PDF에서 복사해서
줄이 중간중간 끊겨
있어요.    공백도  여러 칸이고요.

• 글머리 기호도 지울 수 있어요.</textarea></label>
<div style="display:grid;grid-template-columns:1fr 1fr;gap:4px 10px" class="small">
<label><input type="checkbox" id="join" checked> 문단 안 줄바꿈 잇기</label><label><input type="checkbox" id="space" checked> 여러 칸 공백 → 한 칸</label>
<label><input type="checkbox" id="trim" checked> 줄 앞뒤 공백 지우기</label><label><input type="checkbox" id="blank" checked> 빈 줄 여러 개 → 하나</label>
<label><input type="checkbox" id="noblank"> 빈 줄 모두 지우기</label><label><input type="checkbox" id="tab" checked> 탭 → 공백</label>
<label><input type="checkbox" id="bullet"> 글머리 기호·번호 지우기</label><label><input type="checkbox" id="quote"> 굽은 따옴표 → 곧은 따옴표</label>
<label><input type="checkbox" id="emoji"> 이모지 지우기</label><label><input type="checkbox" id="zw" checked> 보이지 않는 문자 지우기</label></div>
<button type="button" class="btn ghost" id="clr" style="margin-top:8px">지우고 새로 붙여 넣기</button></div>
<div class="panel"><p class="small" id="st" style="margin:0 0 6px"></p><label class="f">정리된 글<textarea id="out" rows="12" readonly {TA}></textarea></label><div class="btns"><button type="button" class="btn wide" id="copy">복사</button></div></div></div>''',
  qs=[('문단 구분은 어떻게 알아요?', '빈 줄(엔터 두 번)로 나뉜 곳을 문단으로 보고, 문단 안의 줄바꿈만 공백으로 이어요. 원문에 빈 줄이 없다면 이어 붙인 뒤 문단을 직접 나눠 주세요.'),
      ('"보이지 않는 문자"가 뭐예요?', '웹에서 복사한 글에 숨어 있는 폭 없는 공백(ZWSP), 줄 바꿈 방지 문자 같은 것들이에요. 화면에는 안 보이지만 글자 수를 늘리고, 검색이나 엑셀 비교를 방해해요.'),
      ('영어 단어가 줄 끝에서 하이픈(-)으로 잘린 것도 붙나요?', '네. "infor-"와 "mation"처럼 줄 끝 하이픈 뒤에 소문자가 이어지면 하이픈을 빼고 붙여요.')],
  steps=['정리할 글을 붙여 넣어요.', '필요한 정리 항목을 켜고 꺼요. 결과는 바로 바뀌어요.', '정리된 글을 복사해요.'],
  tips=['자기소개서를 다른 곳에 옮겨 붙이기 전에 한 번 돌리면 숨은 공백 때문에 글자 수가 늘어나는 일을 막을 수 있어요. 정리한 뒤 <a href="count.html">글자 수 세기</a>로 확인하세요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>PDF 논문·보고서를 복사했더니 줄마다 끊겨 있을 때</li><li>카톡·메일에서 가져온 글의 공백과 빈 줄이 엉망일 때</li><li>블로그 글을 다른 곳에 옮기기 전 서식을 정리할 때</li></ul>
<h2>왜 PDF 글은 줄마다 끊길까</h2>
<p>PDF는 "글"이 아니라 "종이 위 글자의 위치"를 저장해요. 그래서 복사하면 화면의 줄 끝마다 줄바꿈이 들어가요. 이 도구는 빈 줄을 문단 경계로 보고, 그 안의 줄바꿈을 공백으로 바꿔 원래 문단을 되살려요.</p>''')

# ───────────── 사진·이미지
T(f='gif.html', ic='🎞️', name='움짤(GIF) 만들기', group='photo',
  card='사진 여러 장을 이어 움직이는 GIF로. 속도·크기·반복·되감기(부메랑) 설정.',
  title='GIF 만들기 · 움짤 만들기 · 사진으로 GIF 만들기 무료 — Ready2Send', h1='움짤(GIF) 만들기',
  lead='사진 여러 장을 순서대로 넣으면 움직이는 GIF(움짤)를 만들어요. 서버에 올리지 않아요.',
  meta='무료 GIF 만들기: 사진 2~60장을 순서대로 이어 움짤 GIF로. 장면 속도, 크기, 무한 반복, 부메랑(앞뒤 왕복), 디더링. 회원가입·워터마크 없음, 서버 업로드 없음.',
  work='''<div class="work" style="margin-top:18px"><div><div class="drop" id="drop" role="button" tabindex="0" aria-label="사진 고르기"><div><div class="ic">🎞️</div><b>사진 여러 장을 끌어다 놓거나 눌러서 고르기</b><p class="mut small" style="margin:4px 0 0">2~60장 · 넣은 순서대로 이어져요</p></div></div>
<input type="file" id="file" accept="image/*" multiple hidden><p class="small" id="sum" style="margin:10px 0 0"></p><div id="list" style="margin-top:8px"></div></div>
<div class="panel"><div class="row"><label class="f">가로 크기<select id="w"><option value="240">240px (가벼움)</option><option value="360" selected>360px</option><option value="480">480px</option><option value="640">640px (선명)</option></select></label><label class="f">한 장 보여 주는 시간<select id="delay"><option value="100">0.1초 (빠르게)</option><option value="200">0.2초</option><option value="500" selected>0.5초</option><option value="1000">1초</option><option value="2000">2초 (천천히)</option></select></label></div>
<div class="row"><label class="f">모양<select id="fit"><option value="first">첫 사진 비율</option><option value="square">정사각형</option></select></label><label class="f">남는 곳 색<input type="color" id="bg" value="#ffffff" style="height:44px;padding:2px"></label></div>
<label class="small"><input type="checkbox" id="loop" checked> 계속 반복</label> <label class="small"><input type="checkbox" id="boom"> 부메랑 (앞→뒤→앞)</label> <label class="small"><input type="checkbox" id="dither" checked> 부드러운 색 (디더링)</label>
<div class="btns"><button type="button" class="btn wide" id="go" disabled>GIF 만들기</button></div><p class="small" id="prog" aria-live="polite"></p>
<div id="res" hidden><img id="pv" alt="만든 GIF 미리 보기" style="max-width:100%;border-radius:10px;border:1px solid var(--line)"><div class="btns"><button type="button" class="btn wide" id="save">GIF 저장</button></div></div></div></div>''',
  promise=True,
  qs=[('동영상으로도 만들 수 있나요?', '지금은 사진만 넣을 수 있어요. 동영상은 휴대폰에서 원하는 장면을 여러 장 캡처한 뒤 넣으면 비슷하게 만들 수 있어요.'),
      ('GIF 용량이 너무 커요.', '가로 크기를 줄이고, 사진 장수를 줄이고, "부드러운 색"을 끄면 용량이 많이 줄어요. 카톡·커뮤니티 업로드 제한이 있으면 240~360px을 추천해요.'),
      ('왜 색이 조금 거칠어 보여요?', 'GIF는 한 장에 256가지 색만 쓸 수 있어요. 사진마다 가장 잘 맞는 256색을 골라 쓰고, 디더링으로 그 사이 색을 점으로 섞어 표현해요.')],
  steps=['사진을 여러 장 넣어요. ↑↓로 순서를 바꿀 수 있어요.', '크기와 한 장 보여 주는 시간을 골라요.', '반복·부메랑·디더링을 정하고 "GIF 만들기"를 눌러요.', '미리 보기를 확인하고 저장해요.'],
  tips=['연속 촬영(버스트)한 사진으로 만들면 자연스러운 움짤이 돼요. 같은 구도에서 찍은 사진일수록 흔들림이 적어요.', '설명서·사용법 캡처를 0.5~1초 간격으로 이으면 짧은 안내 애니메이션이 돼요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>아이·반려동물 연속 사진을 움짤로 만들 때</li><li>제품을 여러 각도에서 찍은 사진을 돌아가며 보여 줄 때</li><li>앱 사용 순서를 캡처해 짧은 안내 GIF를 만들 때</li></ul>
<h2>어떻게 만들어지나요</h2>
<p>사진마다 가장 많이 쓰인 색 256개를 고르고(median cut), 각 점을 그중 가장 가까운 색으로 바꾼 뒤, GIF 표준 압축(LZW)으로 줄여 한 파일에 이어 담아요. 모든 과정이 이 브라우저 안에서 이루어져서 사진이 어디에도 올라가지 않아요.</p>''')

T(f='bgremove.html', ic='🪄', name='배경 지우기 (단색 배경)', group='photo',
  card='흰 벽·단색 배경 앞에서 찍은 사진의 배경을 투명하게, 또는 다른 색으로 바꿔요.',
  title='배경 지우기 · 사진 배경 투명하게 · 흰 배경 제거 · 누끼 — Ready2Send', h1='배경 지우기 (단색 배경)',
  lead='흰 종이·단색 벽 앞에서 찍은 사진의 배경을 투명 PNG로 지우거나 다른 색으로 바꿔요.',
  meta='무료 배경 지우기: 흰색·단색 배경 사진의 배경을 투명 PNG로 제거하거나 흰색·파란색 등 다른 색으로 바꾸기. 상품 사진·로고·손글씨. 서버 업로드 없음.',
  work='''<div class="drop" id="drop" role="button" tabindex="0" aria-label="사진 고르기" style="margin-top:18px"><div><div class="ic">🪄</div><b>사진을 끌어다 놓거나 눌러서 고르기</b><p class="mut small" style="margin:4px 0 0">배경이 한 가지 색일수록 깨끗하게 지워져요</p></div></div><input type="file" id="file" accept="image/*" hidden>
<div id="wk" hidden class="work" style="margin-top:14px"><div><div class="chk" style="border-radius:12px;overflow:hidden;line-height:0"><canvas id="cv" style="max-width:100%;cursor:crosshair" aria-label="누르면 그 색 영역을 지워요"></canvas></div><p class="small" id="info"></p></div>
<div class="panel"><label class="f">비슷한 색 범위 <input type="range" id="tol" min="2" max="120" value="36"></label>
<label class="small"><input type="checkbox" id="edge" checked> 사진 가장자리에서부터 지우기</label><br><label class="small"><input type="checkbox" id="soft" checked> 가장자리 부드럽게</label>
<p class="small mut">지워지지 않은 배경이 있으면 그 부분을 누르세요. 그 색과 이어진 곳이 지워져요.</p>
<div class="row"><label class="f">지운 곳<select id="mode"><option value="clear">투명하게</option><option value="color">이 색으로 채우기</option></select></label><label class="f">색<input type="color" id="col" value="#ffffff" style="height:44px;padding:2px"></label></div>
<div class="btns"><button type="button" class="btn wide" id="save">PNG 저장</button><button type="button" class="btn ghost" id="undo">마지막 누른 곳 되돌리기</button></div></div></div>''',
  promise=True,
  qs=[('사람 사진 배경도 지워지나요?', '사람 뒤가 흰 벽처럼 한 가지 색이면 잘 지워져요. 풍경·방 안처럼 배경이 복잡하면 이 도구로는 깨끗하게 지우기 어려워요. 이 도구는 인공지능이 아니라 "비슷한 색이 이어진 곳"을 찾아 지우는 방식이에요.'),
      ('물건까지 같이 지워져요.', '"비슷한 색 범위"를 낮추세요. 흰 물건을 흰 배경에서 찍으면 경계가 이어져 함께 지워지니, 물건과 다른 색 배경에서 다시 찍는 게 가장 좋아요.'),
      ('증명사진 배경색도 바꿀 수 있나요?', '"이 색으로 채우기"로 바꿀 수는 있지만, 여권처럼 기준이 엄격한 사진은 머리카락 경계가 어색하면 반려될 수 있어요. 공식 서류용은 사진관에서 찍는 걸 권해요.')],
  steps=['단색 배경 앞에서 찍은 사진을 넣어요.', '가장자리에서부터 비슷한 색이 자동으로 지워져요.', '남은 배경은 눌러서 지우고, 물건이 지워지면 "비슷한 색 범위"를 낮춰요.', '투명 PNG로 저장하거나 다른 색으로 채워 저장해요.'],
  tips=['상품 사진은 큰 흰 종이를 벽에서 바닥까지 둥글게 깔고, 그림자가 적게 생기도록 밝은 창가에서 찍으면 배경이 깨끗하게 지워져요.', '종이에 쓴 서명·도장은 <a href="sign.html">전자서명 만들기</a>가 더 깔끔해요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>쇼핑몰·중고거래 상품 사진의 배경을 흰색이나 투명으로 바꿀 때</li><li>종이에 그린 그림·로고를 투명 PNG로 만들 때</li><li>PPT·포스터에 물건 사진만 오려 붙이고 싶을 때</li></ul>
<h2>어떻게 지우나요</h2>
<p>사진 테두리의 점에서 시작해, 색 차이가 "비슷한 색 범위"보다 작은 이웃 점을 계속 따라가며 배경으로 표시해요(플러드 필). 물건과 배경의 색이 뚜렷하게 다를수록 정확해요. 상품 사진 찍는 요령은 <a href="guide/product-photo-bg.html">상품 사진 배경 깔끔하게 만들기</a>에 있어요.</p>''')

T(f='mosaic.html', ic='🔲', name='사진 모자이크·흐리게', group='photo',
  card='사진 속 얼굴·차 번호판·택배 주소를 끌어서 모자이크·흐림·검정으로 가려요.',
  title='사진 모자이크 · 얼굴 모자이크 · 번호판 가리기 · 블러 — Ready2Send', h1='사진 모자이크·흐리게',
  lead='사진에서 가리고 싶은 곳을 손가락이나 마우스로 끌면 모자이크·흐림·검정 상자로 가려요.',
  meta='무료 사진 모자이크: 얼굴, 자동차 번호판, 택배 송장 주소, 아이 이름표를 끌어서 모자이크·블러·검정으로 가리기. 원본 크기 그대로 저장, 서버 업로드 없음.',
  work='''<div class="drop" id="drop" role="button" tabindex="0" aria-label="사진 고르기" style="margin-top:18px"><div><div class="ic">🔲</div><b>사진을 끌어다 놓거나 눌러서 고르기</b></div></div><input type="file" id="file" accept="image/*" hidden>
<div id="wk" hidden class="work" style="margin-top:14px"><div><canvas id="cv" style="max-width:100%;touch-action:none;cursor:crosshair;border-radius:12px" aria-label="끌어서 가릴 곳을 고르세요"></canvas><p class="small" id="n"></p></div>
<div class="panel"><label class="f">가리는 방법<select id="type"><option value="mosaic">모자이크</option><option value="blur">흐리게</option><option value="black">검정 상자</option></select></label>
<label class="f">세기 <input type="range" id="str" min="1" max="6" value="3"></label>
<div class="btns"><button type="button" class="btn wide" id="save">저장 (JPG)</button><button type="button" class="btn ghost" id="undo">하나 되돌리기</button><button type="button" class="btn ghost" id="reset">모두 지우기</button></div>
<p class="small mut">글자(주소·번호)는 "검정 상자"가 가장 안전해요. 약한 모자이크나 흐림은 프로그램으로 되살릴 수 있는 경우가 있어요.</p></div></div>''',
  promise=True,
  qs=[('모자이크하면 완전히 안 보이나요?', '모자이크 칸이 작거나 흐림이 약하면 특히 글자는 복원 프로그램으로 다시 읽힐 수 있어요. 주민번호·주소·번호판은 "검정 상자"나 세기를 높인 모자이크를 쓰세요.'),
      ('사진 위치 정보도 지워지나요?', '네. 저장할 때 새로 그린 이미지로 저장하므로 원본 사진의 위치·기기 정보(EXIF)는 들어가지 않아요.'),
      ('신분증 사진도 여기서 가리면 되나요?', '신분증·통장 사본은 <a href="hide.html">개인정보 가리기</a>가 주민번호 뒷자리 위치에 맞춰져 있고 "제출용" 워터마크도 넣을 수 있어 더 편해요.')],
  steps=['사진을 넣어요.', '가리는 방법과 세기를 골라요.', '가릴 곳을 손가락·마우스로 끌어 네모를 그려요. 여러 곳을 가릴 수 있어요.', '저장을 눌러요.'],
  tips=['블로그·SNS에 올리기 전에 사진 속 택배 송장, 아파트 동·호수, 아이 명찰, 창밖 간판을 한 번 더 살펴보세요. 사진 한 장으로 사는 곳을 알아내는 경우가 생각보다 많아요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>블랙박스·여행 사진의 다른 사람 얼굴과 차 번호판을 가릴 때</li><li>중고거래·택배 인증 사진의 송장 이름·주소·전화번호를 가릴 때</li><li>아이 사진의 이름표, 학교 이름, 집 주변이 보이는 부분을 가릴 때</li></ul>
<h2>모자이크·흐림·검정의 차이</h2>
<p>모자이크는 영역을 큰 칸으로 나눠 칸마다 평균 색으로 칠하고, 흐림은 주변 점과 섞어 번지게 해요. 둘 다 원래 정보가 조금 남아 있어서, 작은 글자는 추측해 되살릴 수 있어요. 검정 상자는 정보가 전혀 남지 않아요. 자세한 내용은 <a href="guide/mosaic-privacy.html">사진 올리기 전 가려야 할 것들</a>에 있어요.</p>''')

# ───────────── 생활 계산
T(f='pregnancy.html', ic='🤰', name='출산 예정일·임신 주수', group='calc',
  card='마지막 생리 시작일로 출산 예정일과 오늘 임신 몇 주인지, 주수별 검사 시기를 표로.',
  title='출산 예정일 계산기 · 임신 주수 계산 · 임신 몇 주 — Ready2Send', h1='출산 예정일·임신 주수 계산기',
  lead='마지막 생리 시작일(또는 병원에서 받은 예정일)을 넣으면 출산 예정일과 오늘 임신 주수를 알려 줘요.',
  meta='출산 예정일 계산기: 마지막 생리 시작일 + 280일(네겔레 법칙), 생리 주기 보정. 오늘 임신 몇 주 며칠, 남은 날, 초기·중기·후기, 주수별 기형아 검사·정밀 초음파 시기.',
  work=GRID + f'''<div {CARD}><h3>📅 날짜</h3><label class="f">기준<select id="mode"><option value="lmp">마지막 생리 시작일</option><option value="due">병원에서 받은 출산 예정일</option></select></label>{inp('d', '날짜', '', 'date')}{inp('cyc', '평소 생리 주기 (일)', '28', 'number', 'min="20" max="45"')}<p class="small mut" style="margin:0">이 계산은 참고용이에요. 정확한 주수와 예정일은 초음파로 병원에서 정해요.</p></div><div {CARD}><div id="out" aria-live="polite"></div></div></div>''',
  qs=[('임신 주수는 왜 생리 시작일부터 세요?', '수정된 날을 정확히 알기 어려워서, 의학적으로는 마지막 생리 시작일을 0주 0일로 세요. 그래서 수정된 날은 보통 2주 0일 무렵이고, 임신 테스트기로 확인할 때쯤이면 이미 4~5주예요.'),
      ('예정일에 낳는 경우가 많나요?', '예정일 당일에 태어나는 아기는 5% 정도뿐이에요. 37주부터 42주 전까지를 정상 분만 시기(만삭)로 봐요.'),
      ('생리 주기가 길면 어떻게 돼요?', '네겔레 법칙은 28일 주기를 기준으로 해요. 주기가 35일이면 배란이 7일 늦다고 보고 예정일을 7일 뒤로 미뤄 계산해요. 초음파로 아기 크기를 재면 더 정확해요.')],
  steps=['기준을 고르고(마지막 생리 시작일 또는 병원 예정일) 날짜를 넣어요.', '평소 생리 주기가 28일과 다르면 고쳐 넣어요.', '출산 예정일과 오늘 주수, 주수별 검사 시기를 확인해요.'],
  tips=['임신이 확인되면 병원에서 임신확인서를 받아 국민행복카드(임신·출산 진료비 지원)를 신청하세요. 지원 금액과 사용 기간은 국민건강보험공단에서 확인할 수 있어요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>임신을 확인하고 출산 예정일이 궁금할 때</li><li>지금 몇 주인지, 다음 검사가 언제쯤인지 볼 때</li><li>출산휴가·육아휴직 일정을 미리 계획할 때</li></ul>
<h2>계산 방법 (네겔레 법칙)</h2>
<p><b>출산 예정일 = 마지막 생리 시작일 + 280일 (40주)</b>. 생리 주기가 28일보다 길거나 짧으면 그 차이만큼 더하거나 빼요. 검사 시기 표는 일반적인 안내이고, 병원마다 다를 수 있어요. 자세한 내용은 <a href="guide/pregnancy-weeks.html">임신 주수 세는 법</a>에 있어요.</p>''')

T(f='zodiac.html', ic='🐯', name='띠·별자리 계산기', group='calc',
  card='생년월일로 띠, 60갑자(을축년 등), 별자리, 만 나이를 한 번에. 1~2월생 띠 주의.',
  title='띠 계산기 · 나이 띠 · 별자리 계산 · 올해 무슨 해 — Ready2Send', h1='띠·별자리 계산기',
  lead='생년월일을 넣으면 띠와 60갑자, 별자리, 만 나이를 알려 줘요. 올해가 무슨 해인지도 볼 수 있어요.',
  meta='띠 계산기: 생년월일로 12띠, 60갑자(갑자·을축…), 색깔 띠(푸른 용 등), 서양 별자리, 만 나이. 1~2월생은 설날 기준 띠 안내. 2026년 병오년 붉은 말의 해.',
  work=GRID + f'''<div {CARD}><h3>🎂 생년월일</h3>{inp('b', '생년월일', '', 'date')}<div id="out" aria-live="polite"></div></div><div {CARD}><h3>📆 그해는 무슨 해?</h3>{inp('yy', '연도', '', 'number', 'min="1900" max="2100"')}<p id="yo"></p></div></div>''',
  qs=[('1월에 태어났는데 띠가 다르다고 해요.', '띠는 음력 새해(설날)부터 바뀌어요. 그래서 1월이나 2월 초, 그해 설날 전에 태어났다면 앞 해의 띠예요. 사주에서는 설날 대신 입춘(2월 4일 무렵)을 기준으로 해요.'),
      ('2026년은 무슨 해예요?', '2026년은 병오(丙午)년, 붉은 말의 해예요. 천간 "병"이 불(붉은색)을, 지지 "오"가 말을 뜻해요.'),
      ('별자리 날짜는 정확한가요?', '별자리 경계 날짜는 해마다 하루 정도 달라질 수 있어요. 경계 날에 태어났다면 앞뒤 별자리를 함께 확인해 보세요.')],
  steps=['생년월일을 넣어요.', '띠, 60갑자, 별자리, 만 나이를 확인해요.', '오른쪽 칸에 연도를 넣으면 그해가 무슨 해인지 알 수 있어요.'],
  tips=['같은 띠는 12살 차이예요. "띠동갑"을 찾을 때 아래의 같은 띠 연도 목록을 보세요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>새해 인사·카드에 올해 띠를 넣을 때</li><li>부모님·아이의 띠와 별자리가 궁금할 때</li><li>연도만 보고 그해가 무슨 해였는지 알고 싶을 때</li></ul>
<h2>60갑자 읽는 법</h2>
<p>천간 10개(갑을병정무기경신임계)와 지지 12개(자축인묘진사오미신유술해)를 차례로 짝지으면 60년마다 같은 이름이 돌아와요. 그래서 만 60세 생일을 "환갑(갑자가 돌아옴)"이라고 해요. 천간마다 색이 있어서 "붉은 말", "푸른 용"처럼 부르기도 해요. 자세한 내용은 <a href="guide/zodiac-year.html">띠는 언제 바뀌나</a>에 있어요.</p>''')

T(f='timer.html', ic='⏱️', name='타이머·스톱워치', group='calc',
  card='설치 없이 쓰는 타이머와 스톱워치. 끝나면 소리·진동, 랩 기록, 자주 쓰는 시간 버튼.',
  title='온라인 타이머 · 스톱워치 · 3분 5분 10분 타이머 — Ready2Send', h1='타이머·스톱워치',
  lead='끝나면 소리로 알려 주는 타이머와 랩을 기록하는 스톱워치예요. 다른 탭에 있어도 시간이 정확해요.',
  meta='온라인 타이머와 스톱워치: 1분·3분·5분·10분·25분 빠른 타이머, 끝나면 알람 소리·진동, 탭 제목에 남은 시간 표시, 스톱워치 랩 기록. 설치·광고 팝업 없음.',
  work=GRID + '''<div class="panel" style="display:grid;gap:6px;align-content:start"><h3>⏳ 타이머</h3><div class="bigt" id="tv" aria-live="off">00:00</div>
<div class="row"><label class="f">시간<input type="number" id="th" value="0" min="0" max="23"></label><label class="f">분<input type="number" id="tm" value="5" min="0" max="59"></label><label class="f">초<input type="number" id="ts" value="0" min="0" max="59"></label></div>
<div class="row" style="flex-wrap:wrap;gap:6px"><button type="button" class="btn ghost" data-p="60">1분</button><button type="button" class="btn ghost" data-p="180">3분</button><button type="button" class="btn ghost" data-p="300">5분</button><button type="button" class="btn ghost" data-p="600">10분</button><button type="button" class="btn ghost" data-p="1500">25분</button><button type="button" class="btn ghost" data-p="3600">1시간</button></div>
<div class="btns"><button type="button" class="btn wide" id="tst">시작</button><button type="button" class="btn ghost" id="trs">초기화</button></div></div>
<div class="panel" style="display:grid;gap:6px;align-content:start"><h3>⏱️ 스톱워치</h3><div class="bigt" id="swv">00:00</div>
<div class="btns"><button type="button" class="btn wide" id="sws">시작</button><button type="button" class="btn ghost" id="swl">랩 / 초기화</button></div><div id="laps" style="max-height:260px;overflow:auto"></div></div></div>''',
  qs=[('화면을 끄거나 다른 앱으로 가도 되나요?', '시간은 시계 기준으로 재서 정확해요. 다만 휴대폰 화면이 꺼지거나 브라우저가 잠들면 끝나는 순간 소리가 늦게 날 수 있어요. 알람이 꼭 필요하면 화면을 켜 두세요.'),
      ('소리가 안 나요.', '휴대폰이 무음 모드이거나 브라우저 소리가 꺼져 있으면 안 나요. "시작"을 누를 때 소리 기능이 켜지므로, 페이지를 연 뒤 버튼을 한 번 눌러 주세요.'),
      ('25분 버튼은 뭐예요?', '25분 집중하고 5분 쉬는 "뽀모도로" 공부법에 쓰는 시간이에요.')],
  steps=['타이머: 시간을 넣거나 빠른 버튼(1분·3분·5분…)을 눌러요. 빠른 버튼은 바로 시작돼요.', '끝나면 소리와 진동으로 알려 주고, 탭 제목에도 남은 시간이 보여요.', '스톱워치: "시작"을 누르고, 달리는 중에 "랩"을 누르면 구간 기록이 쌓여요. 멈춘 뒤 누르면 초기화돼요.'],
  tips=['수업·발표 연습에서 화면에 크게 띄워 두면 남은 시간을 모두가 볼 수 있어요. 컵라면 3분, 계란 반숙 7분, 양치 2분처럼 생활에서도 써 보세요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>공부·운동 시간을 재거나 뽀모도로로 집중할 때</li><li>수업·회의·발표 시간을 관리할 때</li><li>요리·라면·빨래 시간을 맞출 때</li></ul>
<h2>정확한 이유</h2>
<p>브라우저는 다른 탭에 있으면 "1초마다 실행"을 늦추기 때문에, 1초씩 더하는 방식의 타이머는 점점 늦어져요. 이 타이머는 시작한 시각과 지금 시각의 차이로 계산해서 탭을 오가도 시간이 밀리지 않아요.</p>''')

T(f='sleep.html', ic='😴', name='수면 시간 계산기', group='calc',
  card='일어날 시간에 맞춰 개운하게 깨는 잠들 시간을 90분 수면 주기로 계산해요.',
  title='수면 시간 계산기 · 몇 시에 자야 할까 · 수면 주기 90분 — Ready2Send', h1='수면 시간 계산기',
  lead='일어날 시간을 넣으면 수면 주기(약 90분)가 끝나는 때에 맞춰 잠들 시간을 알려 줘요.',
  meta='수면 시간 계산기: 일어날 시간에 맞춰 잠들 시간 계산, 지금 자면 몇 시에 일어나야 할지. 90분 수면 주기와 잠드는 시간(15분) 반영. 개운하게 일어나는 시간.',
  work=GRID + f'''<div {CARD}><h3>⏰ 이 시간에 일어나려면</h3>{inp('wake', '일어날 시간', '07:00', 'time')}<p class="small mut" style="margin:0">이때 잠자리에 누우세요</p><div id="o1"></div></div>
<div {CARD}><h3>🛏 지금(<span id="nowt"></span>) 누우면</h3><p class="small mut" style="margin:0">이때 일어나면 개운해요</p><div id="o2"></div><div class="row" style="margin-top:12px">{inp('fall', '잠드는 데 걸리는 시간 (분)', '15', 'number', 'min="0" max="90"')}{inp('cyc', '수면 주기 (분)', '90', 'number', 'min="60" max="120"')}</div></div></div>''',
  qs=[('수면 주기는 꼭 90분인가요?', '사람마다 70~120분으로 다르고, 밤 동안에도 조금씩 바뀌어요. 90분은 평균값이에요. 며칠 써 보면서 자기에게 맞는 주기 길이로 고쳐 보세요.'),
      ('몇 시간 자는 게 좋아요?', '성인은 하루 7~9시간을 권해요. 5주기(7.5시간)를 기본으로 잡고, 부족하면 6주기(9시간)를 고르세요.'),
      ('주기에 맞춰도 피곤해요.', '수면 시간 자체가 부족하거나, 자기 전 휴대폰·카페인·술이 잠의 질을 떨어뜨릴 수 있어요. 피로가 오래가면 전문의와 상담하세요.')],
  steps=['일어날 시간을 넣으면 그에 맞는 잠들 시간이 3가지 나와요.', '지금 누우면 몇 시에 일어나면 좋을지도 볼 수 있어요.', '잠드는 데 걸리는 시간과 수면 주기를 내게 맞게 고쳐요.'],
  tips=['같은 시간에 일어나는 습관이 같은 시간에 자는 것보다 효과가 커요. 주말에도 기상 시간을 1시간 안으로 맞추면 월요일이 덜 힘들어요.'],
  deep='''<h2>이럴 때 쓰세요</h2>
<ul><li>내일 일찍 일어나야 하는데 몇 시에 자야 할지 모를 때</li><li>낮잠이나 늦은 취침 후 덜 피곤하게 깨고 싶을 때</li><li>교대 근무·시험 기간에 수면 계획을 세울 때</li></ul>
<h2>왜 주기 끝에 깨면 개운할까</h2>
<p>잠은 얕은 잠 → 깊은 잠 → 렘(꿈) 수면을 한 묶음으로 약 90분마다 되풀이해요. 깊은 잠 중에 알람이 울리면 머리가 무겁고, 한 주기가 끝나 얕아질 때 깨면 덜 힘들어요. 자세한 내용은 <a href="guide/sleep-cycle.html">수면 주기와 잘 자는 법</a>에 있어요.</p>''')
