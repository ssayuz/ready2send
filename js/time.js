/* Ready2Send — 시간 계산기: 근무시간 합계, 시각 더하기, 시:분 ↔ 소수 */
(function () {
  const { $, esc } = TT;
  const hm = m => { const s = m < 0 ? '-' : ''; m = Math.abs(Math.round(m)); return `${s}${Math.floor(m / 60)}시간 ${m % 60}분`; };
  const toMin = v => { if (!v) return null; const [h, m] = v.split(':').map(Number); return h * 60 + m; };
  const body = $('#rows');
  function add(a = '09:00', b = '18:00', r = 60) { const tr = document.createElement('tr'); tr.innerHTML = `<td><input type="time" value="${a}" aria-label="시작"></td><td><input type="time" value="${b}" aria-label="끝"></td><td><input type="number" min="0" step="10" value="${r}" style="width:5em" aria-label="쉰 시간(분)"></td><td class="dur"></td><td><button type="button" class="ib" aria-label="지우기">✕</button></td>`; body.append(tr); run(); }
  function run() {
    let tot = 0, night = 0;
    [...body.rows].forEach(tr => {
      const [a, b, r] = tr.querySelectorAll('input'); let s = toMin(a.value), e = toMin(b.value); if (s === null || e === null) { tr.querySelector('.dur').textContent = ''; return; }
      if (e <= s) e += 1440; // 밤을 넘김
      const d = Math.max(0, e - s - (+r.value || 0)); tot += d; tr.querySelector('.dur').textContent = hm(d);
      for (let t = s; t < e; t++) { const x = t % 1440; if (x >= 1320 || x < 360) night++; }
    });
    const pay = +$('#hw').value || 0;
    $('#out').innerHTML = `<div class="cnt"><div><span>합계</span><b>${hm(tot)}</b></div><div><span>소수 시간</span><b>${(tot / 60).toFixed(2)}시간</b></div>
      <div><span>밤 10시~아침 6시</span><b>${hm(night)}</b></div><div><span>시급 곱하기</span><b>${pay ? Math.round(tot / 60 * pay).toLocaleString('ko-KR') + '원' : '—'}</b></div></div>
      <p class="small mut" style="margin-top:8px">밤 시간은 쉬는 시간을 빼지 않은 값이에요. 끝 시각이 시작보다 이르면 다음 날로 봐요.</p>`;
  }
  body.addEventListener('input', run); body.addEventListener('click', e => { if (e.target.closest('.ib')) { e.target.closest('tr').remove(); run(); } });
  $('#add').onclick = () => add(); $('#hw').addEventListener('input', run);
  function plus() { const t = toMin($('#t0').value), d = (+$('#dh').value || 0) * 60 + (+$('#dm').value || 0), sg = $('#sg').value === '-' ? -1 : 1; if (t === null) return; let r = t + sg * d, day = Math.floor(r / 1440); r = ((r % 1440) + 1440) % 1440; $('#o2').innerHTML = `<b style="font-size:22px">${String(Math.floor(r / 60)).padStart(2, '0')}:${String(r % 60).padStart(2, '0')}</b>${day ? ` <span class="mut">(${day > 0 ? day + '일 뒤' : -day + '일 전'})</span>` : ''}`; }
  ['#t0', '#dh', '#dm', '#sg'].forEach(s => $(s).addEventListener('input', plus));
  function conv() { const d = parseFloat($('#dec').value); $('#o3').innerHTML = isFinite(d) ? `${d}시간 = <b>${hm(d * 60)}</b> · ${Math.round(d * 60)}분` : ''; }
  $('#dec').addEventListener('input', conv);
  add(); plus(); conv();
})();
