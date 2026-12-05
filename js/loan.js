/* Ready2Send — 대출 이자 계산기: 원리금균등 · 원금균등 · 만기일시 */
(function () {
  const { $ } = TT;
  const won = v => Math.round(v).toLocaleString('ko-KR') + '원';
  const num = s => +String($(s).value).replace(/,/g, '') || 0;
  function sched(P, rate, n, type, grace) {
    const r = rate / 100 / 12, rows = []; let bal = P;
    for (let m = 1; m <= n + grace; m++) {
      const it = bal * r; let pr = 0;
      if (m > grace) {
        const k = n - (m - grace - 1); // 남은 상환 횟수
        if (type === 'equal') pr = r ? (bal * r / (1 - Math.pow(1 + r, -k))) - it : bal / k;
        else if (type === 'principal') pr = bal / k;
        else pr = m === n + grace ? bal : 0;
      }
      bal -= pr; rows.push([m, pr + it, pr, it, Math.max(0, bal)]);
    }
    return rows;
  }
  function run() {
    const P = num('#P') * 10000, rate = num('#rate'), n = Math.round(num('#n')), type = $('#type').value, grace = Math.round(num('#grace'));
    if (!P || !n) { $('#out').innerHTML = '<p class="mut">금액과 기간을 넣으세요.</p>'; $('#tb').innerHTML = ''; return; }
    const rows = sched(P, rate, n, type, grace), tot = rows.reduce((a, r) => a + r[3], 0), first = rows[grace] || rows[0];
    $('#out').innerHTML = `<div class="cnt"><div><span>${type === 'equal' ? '매달 내는 돈' : type === 'principal' ? '첫 달 내는 돈' : '매달 이자'}</span><b>${won(type === 'bullet' ? rows[0][3] : first[1])}</b></div>
      <div><span>총 이자</span><b>${won(tot)}</b></div><div><span>총 갚는 돈</span><b>${won(P + tot)}</b></div><div><span>${type === 'principal' ? '마지막 달' : '기간'}</span><b>${type === 'principal' ? won(rows[rows.length - 1][1]) : `${n + grace}개월`}</b></div></div>`;
    const show = rows.length > 60 ? rows.filter((r, i) => i < 24 || i >= rows.length - 12 || (r[0] % 12 === 0)) : rows;
    $('#tb').innerHTML = '<table><tr><th>회차</th><th>낼 돈</th><th>원금</th><th>이자</th><th>남은 원금</th></tr>' + show.map(r => `<tr><td>${r[0]}</td><td>${won(r[1])}</td><td>${won(r[2])}</td><td>${won(r[3])}</td><td>${won(r[4])}</td></tr>`).join('') + '</table>' + (show.length < rows.length ? '<p class="small mut">회차가 많아 앞 2년, 해마다 12회차, 마지막 1년만 보여 줘요.</p>' : '');
  }
  ['#P', '#rate', '#n', '#type', '#grace'].forEach(s => $(s).addEventListener('input', run));
  window.__loan = sched; run();
})();
