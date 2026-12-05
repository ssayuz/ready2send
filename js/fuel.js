/* Ready2Send — 기름값(유류비) 계산기 */
(function () {
  const { $ } = TT;
  const won = v => Math.round(v).toLocaleString('ko-KR') + '원';
  const num = s => +String($(s).value).replace(/,/g, '') || 0;
  function run() {
    let d = num('#d'); if ($('#rt').checked) d *= 2;
    const e = num('#e'), p = num('#p'), k = Math.max(1, Math.round(num('#k'))), toll = num('#toll') * ($('#rt').checked ? 2 : 1);
    if (!d || !e || !p) { $('#out').innerHTML = '<p class="mut">거리, 연비, 기름값을 넣으세요.</p>'; return; }
    const L = d / e, c = L * p, all = c + toll;
    $('#out').innerHTML = `<div class="cnt"><div><span>필요한 기름</span><b>${L.toFixed(1)}L</b></div><div><span>기름값</span><b>${won(c)}</b></div>
      <div><span>통행료 포함</span><b>${won(all)}</b></div><div><span>${k}명이 나누면</span><b>${won(all / k)}</b></div></div>
      <p class="small mut" style="margin-top:10px">총 ${d.toLocaleString()}km · 1km에 약 ${won(p / e)}</p>`;
  }
  ['#d', '#e', '#p', '#k', '#toll', '#rt'].forEach(s => $(s).addEventListener('input', run)); run();
})();
