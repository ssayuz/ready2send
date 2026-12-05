/* Ready2Send — BMI(체질량지수) 계산기 · 대한비만학회 기준 */
(function () {
  const { $ } = TT;
  const num = s => +$(s).value || 0;
  const LV = [[18.5, '저체중', '#1c7ed6'], [23, '정상', '#2f9e44'], [25, '비만 전 단계', '#f59f00'], [30, '1단계 비만', '#f76707'], [35, '2단계 비만', '#e03131'], [Infinity, '3단계 비만', '#c92a2a']];
  function run() {
    const h = num('#h') / 100, w = num('#w');
    if (!h || !w) { $('#out').innerHTML = '<p class="mut">키와 몸무게를 넣으세요.</p>'; return; }
    const b = w / h / h, [, name, c] = LV.find(l => b < l[0]), lo = 18.5 * h * h, hi = 22.9 * h * h;
    const pos = Math.min(100, Math.max(0, (b - 15) / 25 * 100));
    $('#out').innerHTML = `<p style="margin:0">BMI <b style="font:700 40px 'IBM Plex Sans KR',sans-serif;color:${c}">${b.toFixed(1)}</b> <b style="color:${c};font-size:20px">${name}</b></p>
      <div style="position:relative;height:12px;border-radius:99px;margin:14px 0 6px;background:linear-gradient(90deg,#1c7ed6 0 14%,#2f9e44 14% 32%,#f59f00 32% 40%,#f76707 40% 60%,#e03131 60% 80%,#c92a2a 80%)"><i style="position:absolute;left:${pos}%;top:-5px;width:4px;height:22px;background:var(--ink);border-radius:2px"></i></div>
      <p class="small mut" style="margin:0">15 · 18.5 · 23 · 25 · 30 · 35 · 40</p>
      <p style="margin-top:12px">이 키에서 "정상"(18.5~22.9) 몸무게는 약 <b>${lo.toFixed(1)}~${hi.toFixed(1)}kg</b>이에요.</p>`;
  }
  ['#h', '#w'].forEach(s => $(s).addEventListener('input', run)); run();
})();
