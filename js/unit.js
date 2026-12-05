/* Ready2Send — 단위 변환기 (전통 단위 근·돈·자 포함) */
(function () {
  const { $ } = TT;
  const U = {
    길이: { m: 1, cm: .01, mm: .001, km: 1000, '인치(in)': .0254, '피트(ft)': .3048, '야드(yd)': .9144, '마일(mi)': 1609.344, '자(尺)': 10 / 33, '치(寸)': 1 / 33, '리(里)': 400 },
    무게: { kg: 1, g: .001, mg: 1e-6, t: 1000, '근 (고기 600g)': .6, '근 (채소·과일 375g)': .375, '돈': .00375, '냥': .0375, '관': 3.75, '파운드(lb)': .45359237, '온스(oz)': .028349523125 },
    넓이: { '㎡': 1, '평': 400 / 121, '㎢': 1e6, '헥타르(ha)': 1e4, '아르(a)': 100, '에이커': 4046.8564224, '제곱피트(ft²)': .09290304, '마지기 (논 200평 기준)': 200 * 400 / 121 },
    부피: { L: 1, mL: .001, '㎥': 1000, '컵 (200mL)': .2, '되': 1.8039, '말': 18.039, '갤런(US)': 3.785411784, '쿼트(US)': .946352946, '액량 온스(US fl oz)': .0295735295625 },
    속도: { 'km/h': 1, 'm/s': 3.6, 'mph': 1.609344, '노트(kn)': 1.852 },
    데이터: { 'B': 1, 'KB': 1024, 'MB': 1024 ** 2, 'GB': 1024 ** 3, 'TB': 1024 ** 4, 'kB (1000)': 1000, 'MB (1000²)': 1e6, 'GB (1000³)': 1e9 },
    온도: null,
  };
  const T = { '섭씨(℃)': [v => v, v => v], '화씨(℉)': [v => (v - 32) * 5 / 9, v => v * 9 / 5 + 32], '켈빈(K)': [v => v - 273.15, v => v + 273.15] };
  const f = v => Math.abs(v) >= 1e15 || (Math.abs(v) < 1e-6 && v) ? v.toExponential(4) : (Math.round(v * 1e6) / 1e6).toLocaleString('ko-KR', { maximumFractionDigits: 6 });
  $('#cat').innerHTML = Object.keys(U).map(k => `<option>${k}</option>`).join('');
  function fill() { const c = $('#cat').value, keys = U[c] ? Object.keys(U[c]) : Object.keys(T); $('#from').innerHTML = keys.map(k => `<option>${k}</option>`).join(''); run(); }
  function run() {
    const c = $('#cat').value, from = $('#from').value, v = parseFloat($('#v').value);
    if (!isFinite(v)) { $('#out').innerHTML = '<p class="mut">숫자를 넣으세요.</p>'; return; }
    let rows;
    if (!U[c]) { const base = T[from][0](v); rows = Object.keys(T).map(k => [k, T[k][1](base)]); }
    else { const base = v * U[c][from]; rows = Object.keys(U[c]).map(k => [k, base / U[c][k]]); }
    $('#out').innerHTML = '<div class="tbl"><table>' + rows.map(([k, x]) => `<tr${k === from ? ' style="font-weight:700"' : ''}><th style="width:12em">${k}</th><td>${f(x)}</td></tr>`).join('') + '</table></div>';
  }
  $('#cat').addEventListener('change', fill); ['#from', '#v'].forEach(s => $(s).addEventListener('input', run));
  window.__unit = U; fill();
})();
