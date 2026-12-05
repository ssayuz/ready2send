/* Ready2Send — 군 전역일 계산기 */
(function () {
  const { $ } = TT;
  const parse = v => { if (!v) return null; const [y, m, d] = v.split('-').map(Number); return new Date(y, m - 1, d); };
  const W = '일월화수목금토', fmt = d => `${d.getFullYear()}년 ${d.getMonth() + 1}월 ${d.getDate()}일 (${W[d.getDay()]})`;
  const diff = (a, b) => Math.round((Date.UTC(b.getFullYear(), b.getMonth(), b.getDate()) - Date.UTC(a.getFullYear(), a.getMonth(), a.getDate())) / 864e5);
  // 민법 기간 계산: 마지막 달의 입대일에 해당하는 날의 전날, 그런 날이 없으면 그달 말일
  function end(start, months) { const d = new Date(start); const day = d.getDate(); d.setDate(1); d.setMonth(d.getMonth() + months); const last = new Date(d.getFullYear(), d.getMonth() + 1, 0).getDate(); if (day > last) { d.setDate(last); return d; } d.setDate(day - 1); return d; }
  function run() {
    const s = parse($('#s').value), m = +$('#kind').value || +$('#mon').value;
    $('#monw').hidden = !!+$('#kind').value;
    if (!s || !m) { $('#out').innerHTML = '<p class="mut">입대일을 넣으세요.</p>'; return; }
    const e = end(s, m), t = new Date(); t.setHours(0, 0, 0, 0);
    const all = diff(s, e) + 1, done = Math.min(all, Math.max(0, diff(s, t) + 1)), left = diff(t, e), pct = done / all * 100;
    $('#out').innerHTML = `<p style="margin:0">전역 예정일 <b style="font-size:24px">${fmt(e)}</b></p>
      <div style="height:14px;border-radius:99px;background:var(--line);overflow:hidden;margin:14px 0 6px"><div style="height:100%;width:${pct}%;background:#2f9e44"></div></div>
      <div class="cnt" style="margin-top:10px"><div><span>복무한 날</span><b>${done.toLocaleString()}일</b></div><div><span>${left >= 0 ? '전역까지' : '전역한 지'}</span><b>${left >= 0 ? `D-${left}` : `${-left}일`}</b></div>
      <div><span>전체 복무일</span><b>${all.toLocaleString()}일</b></div><div><span>진행률</span><b>${pct.toFixed(1)}%</b></div></div>`;
  }
  ['#s', '#kind', '#mon'].forEach(x => $(x).addEventListener('input', run));
  window.__dis = end; run();
})();
