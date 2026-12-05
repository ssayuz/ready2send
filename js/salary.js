/* Ready2Send — 연봉 실수령액 (2026년 요율, 연말정산 방식 추정) */
(function () {
  const { $ } = TT;
  const won = v => Math.round(v).toLocaleString('ko-KR') + '원';
  const num = s => +String($(s).value).replace(/[^\d.]/g, '') || 0;
  const R = { np: .0475, npMin: 410000, npMax: 6590000, hi: .03595, ltc: .1314, ei: .009 };
  const fl10 = v => Math.floor(v / 10) * 10;
  function earnDed(g) { // 근로소득공제
    const d = g <= 5e6 ? g * .7 : g <= 15e6 ? 3.5e6 + (g - 5e6) * .4 : g <= 45e6 ? 7.5e6 + (g - 15e6) * .15 : g <= 1e8 ? 12e6 + (g - 45e6) * .05 : 14.75e6 + (g - 1e8) * .02;
    return Math.min(d, 2e7);
  }
  function rate(t) { // 종합소득세 기본세율
    const B = [[14e6, .06, 0], [5e7, .15, 1.26e6], [8.8e7, .24, 5.76e6], [1.5e8, .35, 1.544e7], [3e8, .38, 1.994e7], [5e8, .4, 2.594e7], [1e9, .42, 3.594e7], [Infinity, .45, 6.594e7]];
    for (const [lim, r, q] of B) if (t <= lim) return t * r - q;
  }
  function credit(tax, g) { // 근로소득세액공제
    const c = tax <= 1.3e6 ? tax * .55 : 715000 + (tax - 1.3e6) * .3;
    const cap = g <= 3.3e7 ? 740000 : g <= 7e7 ? Math.max(660000, 740000 - (g - 3.3e7) * .008) : g <= 1.2e8 ? Math.max(500000, 660000 - (g - 7e7) / 2) : Math.max(200000, 500000 - (g - 1.2e8) / 2);
    return Math.min(c, cap);
  }
  function calc(annual, nontax, fam, kids) {
    const mon = annual / 12, base = Math.max(0, mon - nontax);
    const np = fl10(Math.min(Math.max(base, R.npMin), R.npMax) * R.np);
    const hi = fl10(base * R.hi), ltc = fl10(hi * R.ltc), ei = fl10(base * R.ei);
    const g = base * 12, inc = g - earnDed(g);
    const ded = 1.5e6 * fam + np * 12 + (hi + ltc + ei) * 12;
    const tb = Math.max(0, inc - ded), calcTax = rate(tb);
    const kc = kids <= 0 ? 0 : kids === 1 ? 250000 : kids === 2 ? 550000 : 550000 + (kids - 2) * 400000;
    const tax = Math.max(0, calcTax - credit(calcTax, g) - kc - 130000);
    const it = fl10(tax / 12), lt = fl10(it * .1);
    const sum = np + hi + ltc + ei + it + lt;
    return { mon, np, hi, ltc, ei, it, lt, sum, net: mon - sum };
  }
  function run() {
    const a = num('#a') * ($('#unit').value === 'man' ? 10000 : 1), r = calc(a, num('#nt'), Math.max(1, num('#fam')), num('#kids'));
    if (!a) { $('#out').innerHTML = '<p class="mut">연봉을 넣으세요.</p>'; return; }
    const rows = [['국민연금 (4.75%)', r.np], ['건강보험 (3.595%)', r.hi], ['장기요양 (건보료의 13.14%)', r.ltc], ['고용보험 (0.9%)', r.ei], ['소득세 (추정)', r.it], ['지방소득세 (소득세의 10%)', r.lt]];
    $('#out').innerHTML = `<div class="cnt"><div><span>월 실수령액</span><b>${won(r.net)}</b></div><div><span>월 세전</span><b>${won(r.mon)}</b></div><div><span>월 공제 합계</span><b>${won(r.sum)}</b></div><div><span>연 실수령 (추정)</span><b>${won(r.net * 12)}</b></div></div>
<div class="tbl" style="margin-top:12px"><table>${rows.map(([k, v]) => `<tr><th>${k}</th><td style="text-align:right">${won(v)}</td></tr>`).join('')}<tr><th>공제 합계</th><td style="text-align:right"><b>${won(r.sum)}</b></td></tr></table></div>
<p class="small mut" style="margin-top:8px">세전 월급에서 비과세 ${won(num('#nt'))}을 뺀 금액에 보험료율을 곱했어요. 소득세는 회사가 쓰는 간이세액표가 아니라 연말정산 방식으로 추정한 값이라 실제 월급명세서와 몇천~몇만 원 다를 수 있어요.</p>`;
    const t = $('#tbl');
    if (t) {
      const L = [2400, 2800, 3000, 3200, 3500, 4000, 4500, 5000, 5500, 6000, 7000, 8000, 9000, 10000];
      t.innerHTML = '<tr><th>연봉</th><th>월 세전</th><th>월 실수령 (추정)</th></tr>' + L.map(m => { const x = calc(m * 1e4, 200000, 1, 0); return `<tr><td>${m.toLocaleString()}만 원</td><td>${won(x.mon)}</td><td><b>${won(x.net)}</b></td></tr>`; }).join('');
    }
  }
  ['#a', '#nt', '#fam', '#kids'].forEach(s => $(s).addEventListener('input', run)); $('#unit').addEventListener('change', run);
  window.__salary = calc; run();
})();
