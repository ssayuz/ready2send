/* Ready2Send — 예금·적금 이자 계산기 (단리·월복리, 이자 세금) */
(function () {
  const { $ } = TT;
  const won = v => Math.round(v).toLocaleString('ko-KR') + '원';
  const num = s => +String($(s).value).replace(/,/g, '') || 0;
  function calc(kind, amt, rate, n, comp) {
    const r = rate / 100 / 12; let prin, it;
    if (kind === 'dep') { prin = amt; it = comp ? amt * (Math.pow(1 + r, n) - 1) : amt * r * n; }
    else { prin = amt * n; it = comp ? amt * ((Math.pow(1 + r, n + 1) - (1 + r)) / r) - prin : amt * r * n * (n + 1) / 2; if (!r) it = 0; }
    return { prin, it };
  }
  function run() {
    const kind = $('#kind').value, amt = num('#amt') * 10000, rate = num('#rate'), n = Math.round(num('#n')), comp = $('#comp').value === 'c', tax = +$('#tax').value;
    $('#amtL').firstChild.textContent = kind === 'dep' ? '맡기는 돈 (만원)' : '매달 넣는 돈 (만원)';
    if (!amt || !n) { $('#out').innerHTML = '<p class="mut">금액과 기간을 넣으세요.</p>'; return; }
    const { prin, it } = calc(kind, amt, rate, n, comp), tx = Math.floor(it * tax / 100 / 10) * 10, net = it - tx;
    $('#out').innerHTML = `<div class="cnt"><div><span>원금 합계</span><b>${won(prin)}</b></div><div><span>세전 이자</span><b>${won(it)}</b></div>
      <div><span>이자 세금 (${tax}%)</span><b>−${won(tx)}</b></div><div><span>세후 받는 돈</span><b>${won(prin + net)}</b></div></div>
      <p class="small mut" style="margin-top:10px">세후 이자 ${won(net)} · 실제 수익률(세후, 원금 대비) ${(net / prin * 100).toFixed(2)}%${kind === 'ins' ? ' · 적금은 넣은 돈마다 이자가 붙는 기간이 달라서, 연 이율보다 실제 받는 이자가 적어 보여요.' : ''}</p>`;
  }
  ['#kind', '#amt', '#rate', '#n', '#comp', '#tax'].forEach(s => $(s).addEventListener('input', run));
  window.__saving = calc; run();
})();
