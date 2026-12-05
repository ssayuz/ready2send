/* Ready2Send — 퇴직금 계산 (근로자퇴직급여 보장법: 평균임금 × 30일 × 재직일수/365) */
(function () {
  const { $ } = TT;
  const won = v => Math.round(v).toLocaleString('ko-KR') + '원';
  const num = s => +String($(s).value).replace(/[^\d.]/g, '') || 0;
  const D = s => { const d = new Date($(s).value + 'T00:00'); return isNaN(d) ? null : d; };
  const days = (a, b) => Math.round((b - a) / 864e5);
  function calc(start, end, pay3, bonus, leave) {
    const last = new Date(end); last.setDate(last.getDate() + 1); // 퇴직일 = 마지막 근무 다음 날
    const from = new Date(last); from.setMonth(from.getMonth() - 3);
    const d3 = days(from, last), work = days(start, last);
    const avg = (pay3 + bonus * 3 / 12 + leave * 3 / 12) / d3;
    return { d3, work, avg, sev: avg * 30 * work / 365, ok: work >= 365 };
  }
  function run() {
    const s = D('#s'), e = D('#e');
    if (!s || !e || e < s) { $('#out').innerHTML = '<p class="mut">입사일과 마지막 근무일을 넣으세요.</p>'; return; }
    const pay3 = $('#mode').value === 'm' ? num('#pay') * 3 : num('#pay');
    const r = calc(s, e, pay3, num('#bonus'), num('#leave'));
    $('#out').innerHTML = (r.ok ? '' : '<p class="warn">재직 기간이 1년이 안 되면 법정 퇴직금이 생기지 않아요. (아래 금액은 참고용)</p>') +
      `<div class="cnt"><div><span>예상 퇴직금 (세전)</span><b>${won(r.sev)}</b></div><div><span>재직 일수</span><b>${r.work.toLocaleString()}일</b></div><div><span>1일 평균임금</span><b>${won(r.avg)}</b></div><div><span>최근 3개월 일수</span><b>${r.d3}일</b></div></div>
<p class="small mut" style="margin-top:8px">평균임금 = (퇴직 전 3개월 임금 + 연간 상여금×3/12 + 연차수당×3/12) ÷ 3개월 일수. 퇴직금 = 평균임금 × 30일 × 재직일수 ÷ 365. 평균임금이 통상임금보다 적으면 통상임금으로 계산해요. 퇴직소득세는 빼지 않은 금액이에요.</p>`;
  }
  document.querySelectorAll('input,select').forEach(x => x.addEventListener('input', run));
  window.__sev = calc; run();
})();
