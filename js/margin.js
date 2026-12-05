/* Ready2Send — 원가·마진 계산 (판매가 기준 마진율, 원가 기준 마크업, 수수료·배송비) */
(function () {
  const { $ } = TT;
  const won = v => Math.round(v).toLocaleString('ko-KR') + '원';
  const n = s => +String($(s).value).replace(/[^\d.\-]/g, '') || 0;
  function run() {
    const cost = n('#cost') + n('#ship'), price = n('#price'), fee = n('#fee') / 100, vat = $('#vat').checked;
    const net = vat ? price / 1.1 : price, vatAmt = price - net;
    const profit = net - price * fee - cost;
    $('#o1').innerHTML = price ? `<div class="cnt"><div><span>한 개 남는 돈</span><b${profit < 0 ? ' class="warn"' : ''}>${won(profit)}</b></div><div><span>마진율 (판매가 대비)</span><b>${(profit / price * 100).toFixed(1)}%</b></div><div><span>마크업 (원가 대비)</span><b>${cost ? (profit / cost * 100).toFixed(1) + '%' : '-'}</b></div><div><span>수수료${vat ? '·부가세' : ''}</span><b>${won(price * fee + vatAmt)}</b></div></div>` : '<p class="mut">판매가를 넣으세요.</p>';
    const want = n('#want') / 100, den = (vat ? 1 / 1.1 : 1) - fee - want;
    $('#o2').innerHTML = den > 0 && cost ? `<div class="cnt"><div><span>필요한 판매가</span><b>${won(Math.ceil(cost / den / 10) * 10)}</b></div><div><span>그때 남는 돈</span><b>${won(cost / den * want)}</b></div></div>` : '<p class="warn">수수료와 원하는 마진율의 합이 너무 커요.</p>';
    const q = n('#qty');
    $('#o3').innerHTML = q && price ? `<p>한 달 ${q.toLocaleString()}개 팔면 남는 돈은 <b>${won(profit * q)}</b>이에요. 고정비 ${won(n('#fix'))}을 빼면 <b>${won(profit * q - n('#fix'))}</b>, 손익분기 판매량은 <b>${profit > 0 ? Math.ceil(n('#fix') / profit).toLocaleString() + '개' : '없음 (한 개 팔 때마다 손해)'}</b>예요.</p>` : '';
  }
  document.querySelectorAll('input').forEach(x => x.addEventListener('input', run));
  run();
})();
