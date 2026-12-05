/* Ready2Send — 시급·주휴수당·월급 계산 */
(function () {
  const { $ } = TT;
  const won = v => Math.round(v).toLocaleString('ko-KR') + '원';
  const num = s => +String($(s).value).replace(/,/g, '') || 0;
  function calc(h, days, wk) {
    const hol = wk >= 15 ? Math.min(wk, 40) / 40 * 8 : 0; // 주휴시간
    const weekPay = h * wk, holPay = h * hol, month = (wk + hol) * 365 / 7 / 12;
    return { hol, weekPay, holPay, monthH: month, monthPay: h * month };
  }
  function run() {
    const h = num('#h'), days = num('#days'), per = num('#per'), wk = days * per, min = num('#min');
    $('#wk').textContent = `주 ${+wk.toFixed(2)}시간`;
    if (!h || !wk) { $('#out').innerHTML = '<p class="mut">시급과 근무 시간을 넣으세요.</p>'; return; }
    const r = calc(h, days, wk);
    $('#out').innerHTML = `<div class="cnt"><div><span>한 주 일한 돈</span><b>${won(r.weekPay)}</b></div><div><span>주휴수당 (한 주)</span><b>${r.hol ? won(r.holPay) : '없음'}</b></div>
      <div><span>한 주 합계</span><b>${won(r.weekPay + r.holPay)}</b></div><div><span>한 달 예상 (세전)</span><b>${won(r.monthPay)}</b></div></div>
      <p class="small" style="margin-top:10px">${r.hol ? `주 ${+wk.toFixed(2)}시간 일하면 주휴시간은 <b>${+r.hol.toFixed(2)}시간</b>이에요. 한 달 유급 시간은 약 ${r.monthH.toFixed(1)}시간이에요.` : '한 주 근무가 15시간 미만이라 주휴수당이 생기지 않아요.'}
      ${h < min ? `<br><b class="warn">입력한 시급이 최저임금(${won(min)})보다 낮아요.</b>` : ''}</p>`;
  }
  ['#h', '#days', '#per', '#min'].forEach(s => $(s).addEventListener('input', run));
  $('#useMin').onclick = () => { $('#h').value = $('#min').value; run(); };
  window.__wage = calc; run();
})();
