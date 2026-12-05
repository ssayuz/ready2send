/* Ready2Send — 퍼센트 · 할인 · 부가세 계산 */
(function () {
  const { $ } = TT;
  const num = s => { const v = parseFloat(String($(s).value).replace(/,/g, '')); return isFinite(v) ? v : null; };
  const f = (v, d = 2) => (Math.round(v * 10 ** d) / 10 ** d).toLocaleString('ko-KR', { maximumFractionDigits: d });
  const won = v => Math.round(v).toLocaleString('ko-KR') + '원';
  const say = (id, h) => { $(id).innerHTML = h; };
  const CALC = [
    ['#o1', ['#a1', '#b1'], (a, b) => `${f(a)}의 ${f(b)}%는 <b>${f(a * b / 100)}</b>`],
    ['#o2', ['#a2', '#b2'], (a, b) => b ? `${f(a)}은(는) ${f(b)}의 <b>${f(a / b * 100)}%</b>` : '두 번째 값은 0이 아니어야 해요.'],
    ['#o3', ['#a3', '#b3'], (a, b) => a ? `${f(a)} → ${f(b)}: <b>${b >= a ? '+' : ''}${f((b - a) / Math.abs(a) * 100)}%</b> ${b > a ? '올랐어요' : b < a ? '내렸어요' : '같아요'} (차이 ${f(b - a)})` : '처음 값은 0이 아니어야 해요.'],
    ['#o4', ['#a4', '#b4'], (a, b) => `${f(a)}에서 ${f(b)}% 올리면 <b>${f(a * (1 + b / 100))}</b>, 내리면 <b>${f(a * (1 - b / 100))}</b>`],
    ['#o5', ['#a5', '#b5'], (a, b) => `할인가 <b>${won(a * (1 - b / 100))}</b> · ${won(a * b / 100)} 아껴요`],
    ['#o6', ['#a6', '#b6'], (a, b) => a ? `정가 ${won(a)} → ${won(b)}: <b>${f((1 - b / a) * 100, 1)}% 할인</b>` : '정가를 넣으세요.'],
  ];
  CALC.forEach(([o, ins, fn]) => {
    const go = () => { const v = ins.map(num); say(o, v.some(x => x === null) ? '<span class="mut">숫자를 넣으세요.</span>' : fn(...v)); };
    ins.forEach(s => $(s).addEventListener('input', go)); go();
  });
  // 부가세 10%
  const vat = () => {
    const a = num('#va'); if (a === null) { say('#vo', '<span class="mut">금액을 넣으세요.</span>'); return; }
    if ($('#vm').value === 'in') { const sup = Math.round(a / 1.1); say('#vo', `공급가액 <b>${won(sup)}</b> + 부가세 <b>${won(a - sup)}</b> = 합계 ${won(a)}`); }
    else { const t = Math.round(a * 0.1); say('#vo', `공급가액 ${won(a)} + 부가세 <b>${won(t)}</b> = 합계 <b>${won(a + t)}</b>`); }
  };
  ['#va', '#vm'].forEach(s => $(s).addEventListener('input', vat)); vat();
})();
