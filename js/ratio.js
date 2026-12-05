/* Ready2Send — 비율 계산기 (a:b = c:x, 화면비, 늘리고 줄이기) */
(function () {
  const { $ } = TT;
  const num = s => { const v = parseFloat($(s).value); return isFinite(v) ? v : null; };
  const f = v => (Math.round(v * 1000) / 1000).toLocaleString('ko-KR', { maximumFractionDigits: 3 });
  const gcd = (a, b) => b ? gcd(b, a % b) : a;
  function prop() { const a = num('#a'), b = num('#b'), c = num('#c'); $('#o1').innerHTML = a && b !== null && c !== null ? `${f(a)} : ${f(b)} = ${f(c)} : <b style="font-size:22px">${f(b * c / a)}</b>` : '<span class="mut">세 칸을 채우세요.</span>'; }
  function aspect() {
    const w = Math.round(num('#w') || 0), h = Math.round(num('#h') || 0);
    if (!w || !h) { $('#o2').innerHTML = '<span class="mut">가로·세로를 넣으세요.</span>'; return; }
    const g = gcd(w, h), r = w / h, near = [[16, 9], [4, 3], [3, 2], [1, 1], [21, 9], [9, 16], [3, 4], [4, 5], [2, 3]].map(([x, y]) => [x, y, Math.abs(x / y - r)]).sort((p, q) => p[2] - q[2])[0];
    $('#o2').innerHTML = `<b style="font-size:22px">${w / g} : ${h / g}</b> <span class="mut">(${f(r)} : 1)</span>${near[2] < 0.01 && w / g !== near[0] ? ` · 거의 ${near[0]}:${near[1]}` : ''}
      <p class="small" style="margin:8px 0 0">같은 비율로 가로 1080이면 세로 <b>${Math.round(1080 / r)}</b>, 세로 1080이면 가로 <b>${Math.round(1080 * r)}</b></p>`;
  }
  function scale() { const a = num('#s1'), b = num('#s2'); $('#o3').innerHTML = a !== null && b ? `${f(a)} × (${f(b)} ÷ ${f(num('#s0') || 1)}) = <b style="font-size:22px">${f(a * b / (num('#s0') || 1))}</b>` : '<span class="mut">값을 넣으세요.</span>'; }
  ['#a', '#b', '#c'].forEach(s => $(s).addEventListener('input', prop));
  ['#w', '#h'].forEach(s => $(s).addEventListener('input', aspect));
  ['#s0', '#s1', '#s2'].forEach(s => $(s).addEventListener('input', scale));
  prop(); aspect(); scale();
})();
