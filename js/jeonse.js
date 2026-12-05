/* Ready2Send — 전월세 전환 (주택임대차보호법: 전환율 = min(10%, 기준금리 + 2%p)) */
(function () {
  const { $ } = TT;
  const won = v => Math.round(v).toLocaleString('ko-KR') + '원';
  const man = s => (+String($(s).value).replace(/[^\d.]/g, '') || 0) * 10000;
  function run() {
    const legal = Math.min(10, (+$('#base').value || 0) + 2), r = (+$('#rate').value || legal) / 100;
    $('#legal').textContent = `법정 상한 전환율 ${legal.toFixed(2)}% (기준금리 ${$('#base').value}% + 2%p)`;
    // 전세 → 월세
    const js = man('#j1'), dep = man('#d1'), m1 = (js - dep) * r / 12;
    $('#o1').innerHTML = js > dep ? `<div class="cnt"><div><span>월세 (상한)</span><b>${won(m1)}</b></div><div><span>보증금</span><b>${won(dep)}</b></div></div>` : '<p class="mut">보증금이 전세금보다 작아야 해요.</p>';
    // 월세 → 전세
    const dep2 = man('#d2'), mon = +String($('#m2').value).replace(/[^\d]/g, '') || 0, j2 = dep2 + mon * 12 / r;
    $('#o2').innerHTML = `<div class="cnt"><div><span>같은 값의 전세금</span><b>${won(j2)}</b></div><div><span>1년 월세 합계</span><b>${won(mon * 12)}</b></div></div>`;
    const ok = r * 100 <= legal + 1e-9;
    $('#chk').innerHTML = ok ? `<span>입력한 전환율 ${(r * 100).toFixed(2)}%는 법정 상한 이하예요.</span>` : `<span class="warn">입력한 전환율 ${(r * 100).toFixed(2)}%는 법정 상한(${legal.toFixed(2)}%)보다 높아요. 계약 기간 중 전환이라면 상한을 넘을 수 없어요.</span>`;
  }
  document.querySelectorAll('input').forEach(x => x.addEventListener('input', run));
  run();
})();
