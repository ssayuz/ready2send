/* Ready2Send — 평수 계산기 (1평 = 400/121 ㎡) */
(function () {
  const { $ } = TT;
  const P = 400 / 121; // 3.3057851… ㎡
  const f = (v, d = 2) => (Math.round(v * 10 ** d) / 10 ** d).toLocaleString('ko-KR', { maximumFractionDigits: d });
  const num = s => { const v = parseFloat($(s).value); return isFinite(v) && v >= 0 ? v : null; };
  let lock = false;
  $('#m2').addEventListener('input', () => { if (lock) return; const v = num('#m2'); lock = true; $('#py').value = v === null ? '' : +(v / P).toFixed(2); lock = false; show(); });
  $('#py').addEventListener('input', () => { if (lock) return; const v = num('#py'); lock = true; $('#m2').value = v === null ? '' : +(v * P).toFixed(2); lock = false; show(); });
  function show() {
    const m = num('#m2'); if (m === null) { $('#o1').innerHTML = ''; return; }
    $('#o1').innerHTML = `<div class="cnt"><div><span>제곱미터</span><b>${f(m)}㎡</b></div><div><span>평</span><b>${f(m / P)}평</b></div></div>`;
  }
  const room = () => {
    const w = num('#rw'), h = num('#rh'); if (w === null || h === null) { $('#o2').innerHTML = '<span class="mut">가로·세로를 넣으세요.</span>'; return; }
    const m = w * h; $('#o2').innerHTML = `${f(w)}m × ${f(h)}m = <b>${f(m)}㎡</b> = <b>${f(m / P)}평</b>`;
  };
  ['#rw', '#rh'].forEach(s => $(s).addEventListener('input', room)); room();
  // 흔한 아파트 전용면적 (공급면적은 단지마다 달라 대략값)
  const T = [[39, 17], [49, 21], [59, 25], [74, 30], [84, 34], [101, 39], [114, 43], [135, 50]];
  $('#tbl').innerHTML = '<table><tr><th>전용면적</th><th>전용 평</th><th>흔히 부르는 평형(공급)</th></tr>' + T.map(([m, s]) => `<tr><td>${m}㎡</td><td>${f(m / P, 1)}평</td><td>약 ${s}평형</td></tr>`).join('') + '</table>';
  $('#py').value = 25; $('#py').dispatchEvent(new Event('input'));
})();
