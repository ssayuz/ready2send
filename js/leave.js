/* Ready2Send — 연차 계산 (근로기준법 제60조, 입사일 기준) */
(function () {
  const { $ } = TT;
  const fmt = d => `${d.getFullYear()}. ${d.getMonth() + 1}. ${d.getDate()}.`;
  const addM = (d, m) => { const x = new Date(d); x.setMonth(x.getMonth() + m); return x; };
  function plan(start, until) {
    const rows = [];
    for (let m = 1; m <= 11; m++) rows.push([addM(start, m), 1, `입사 ${m}개월 개근`]);
    for (let y = 1; y <= 40; y++) { const d = addM(start, 12 * y); if (d > until) { rows.push([d, Math.min(25, 15 + Math.floor((y - 1) / 2)), `${y}년 근속 (다음 발생)`]); break; } rows.push([d, Math.min(25, 15 + Math.floor((y - 1) / 2)), `${y}년 근속`]); }
    return rows;
  }
  function run() {
    const s = new Date($('#s').value + 'T00:00'), t = new Date($('#t').value + 'T00:00');
    if (isNaN(s) || isNaN(t) || t < s) { $('#out').innerHTML = '<p class="mut">입사일과 기준일을 넣으세요.</p>'; return; }
    const rows = plan(s, t), past = rows.filter(r => r[0] <= t);
    const y = Math.floor((t - s) / 864e5 / 365.25), now = y < 1 ? past.length : Math.min(25, 15 + Math.floor((y - 1) / 2));
    $('#out').innerHTML = `<div class="cnt"><div><span>${y < 1 ? '지금까지 생긴 연차 (1년 미만)' : `올해 연차 (${y}년 근속)`}</span><b>${now}일</b></div><div><span>근속</span><b>${y}년 ${Math.floor(((t - s) / 864e5 % 365.25) / 30.44)}개월</b></div><div><span>입사 후 총 발생 (예정 포함)</span><b>${rows.reduce((a, r) => a + r[1], 0)}일</b></div></div>
<div class="tbl" style="margin-top:12px;max-height:340px;overflow:auto"><table><tr><th>날짜</th><th>생기는 연차</th><th>이유</th></tr>${rows.map(r => `<tr${r[0] > t ? ' style="opacity:.55"' : ''}><td>${fmt(r[0])}</td><td>${r[1]}일</td><td>${r[2]}</td></tr>`).join('')}</table></div>
<p class="small mut" style="margin-top:8px">1년 미만은 한 달 개근할 때마다 1일(최대 11일), 1년 이상 80% 이상 출근하면 15일, 3년차부터 2년마다 1일씩 늘어 최대 25일이에요. 회사가 회계연도(1월 1일) 기준으로 주면 날짜가 다를 수 있어요. 5인 미만 사업장은 연차 규정이 적용되지 않아요.</p>`;
  }
  const today = new Date(); $('#t').value = today.toISOString().slice(0, 10);
  ['#s', '#t'].forEach(x => $(x).addEventListener('input', run));
  window.__leave = plan; run();
})();
