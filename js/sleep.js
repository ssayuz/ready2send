/* Ready2Send — 수면 시간 계산기 (수면 주기 약 90분 + 잠드는 데 걸리는 시간) */
(function () {
  const { $ } = TT;
  const hm = d => `${d.getHours() < 12 ? '오전' : '오후'} ${(d.getHours() + 11) % 12 + 1}:${String(d.getMinutes()).padStart(2, '0')}`;
  function run() {
    const fall = +$('#fall').value || 0, cyc = +$('#cyc').value || 90;
    const [h, m] = ($('#wake').value || '07:00').split(':').map(Number), w = new Date(); w.setHours(h, m, 0, 0);
    $('#o1').innerHTML = [6, 5, 4].map(n => { const d = new Date(w - (n * cyc + fall) * 6e4); return `<div class="item"><b style="font-size:20px;min-width:7em">${hm(d)}</b><span>${n}주기 · ${(n * cyc / 60).toFixed(1)}시간 수면${n === 5 ? ' (추천)' : ''}</span></div>`; }).join('');
    const now = new Date();
    $('#o2').innerHTML = [4, 5, 6].map(n => { const d = new Date(+now + (n * cyc + fall) * 6e4); return `<div class="item"><b style="font-size:20px;min-width:7em">${hm(d)}</b><span>${n}주기 · ${(n * cyc / 60).toFixed(1)}시간 수면</span></div>`; }).join('');
    $('#nowt').textContent = hm(now);
  }
  ['#wake', '#fall', '#cyc'].forEach(s => $(s).addEventListener('input', run));
  run(); setInterval(run, 30000);
})();
