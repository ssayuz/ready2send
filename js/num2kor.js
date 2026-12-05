/* Ready2Send — 숫자를 한글·한자 금액으로 (계약서·영수증용) */
(function () {
  const { $, toast, esc } = TT;
  const D = ['', '일', '이', '삼', '사', '오', '육', '칠', '팔', '구'], DH = ['', '壹', '貳', '參', '肆', '伍', '陸', '柒', '捌', '玖'];
  const S4 = ['', '십', '백', '천'], S4H = ['', '拾', '佰', '仟'], BIG = ['', '만', '억', '조', '경'], BIGH = ['', '萬', '億', '兆', '京'];
  function conv(n, digits, small, big, one) {
    if (n === 0n) return digits === D ? '영' : '零';
    const s = n.toString(), groups = []; for (let i = s.length; i > 0; i -= 4) groups.unshift(s.slice(Math.max(0, i - 4), i));
    return groups.map((g, gi) => {
      const pos = groups.length - 1 - gi; let t = '';
      [...g.padStart(4, '0')].forEach((c, k) => { const d = +c; if (!d) return; t += (d === 1 && !one && k < 3 ? '' : digits[d]) + small[3 - k]; });
      return t ? t + big[pos] : '';
    }).join('');
  }
  function plainKo(n) { // 123만 4,567
    const s = n.toString(), groups = []; for (let i = s.length; i > 0; i -= 4) groups.unshift(s.slice(Math.max(0, i - 4), i));
    return groups.map((g, gi) => { const v = +g; return v ? v.toLocaleString('ko-KR') + BIG[groups.length - 1 - gi] : ''; }).filter(Boolean).join(' ') || '0';
  }
  function run() {
    const raw = $('#n').value.replace(/[^\d]/g, '');
    if (!raw) { $('#out').innerHTML = '<p class="mut">숫자를 넣으세요.</p>'; return; }
    if (raw.length > 20) { $('#out').innerHTML = '<p class="warn">20자리(경 단위)까지만 바꿀 수 있어요.</p>'; return; }
    const n = BigInt(raw), unit = $('#unit').value;
    const ko = conv(n, D, S4, BIG, true), koShort = conv(n, D, S4, BIG, false), hj = conv(n, DH, S4H, BIGH, true);
    const rows = [
      ['계약서용 (금 ○○원정)', `금 ${ko}${unit}정`],
      ['일금 표기', `일금 ${ko}${unit}정 (₩${Number(n).toLocaleString('ko-KR')})`],
      ['한글 (읽는 대로)', koShort + unit],
      ['한자 갖은자', `金 ${hj}${unit === '원' ? '圓' : unit}整`],
      ['숫자 + 한글 단위', plainKo(n) + unit],
      ['숫자', Number(n) <= Number.MAX_SAFE_INTEGER ? Number(n).toLocaleString('ko-KR') + unit : raw.replace(/\B(?=(\d{3})+(?!\d))/g, ',') + unit],
    ];
    $('#out').innerHTML = '<div class="tbl"><table>' + rows.map(([a, b]) => `<tr><th style="width:11em">${a}</th><td><b style="font-size:17px;word-break:keep-all">${esc(b)}</b> <button type="button" class="ib" data-c="${esc(b)}">복사</button></td></tr>`).join('') + '</table></div>';
  }
  document.addEventListener('click', async e => { const b = e.target.closest('[data-c]'); if (!b) return; try { await navigator.clipboard.writeText(b.dataset.c); toast('복사했어요.'); } catch { toast('복사가 막혔어요.'); } });
  $('#n').addEventListener('input', () => { const p = $('#n').selectionStart, before = $('#n').value.length, v = $('#n').value.replace(/[^\d]/g, ''); $('#n').value = v ? (v.length <= 15 ? Number(v).toLocaleString('ko-KR') : v) : ''; const d = $('#n').value.length - before; try { $('#n').setSelectionRange(p + d, p + d); } catch {} run(); });
  $('#unit').addEventListener('change', run);
  window.__n2k = v => { $('#n').value = v; run(); return [...document.querySelectorAll('#out b')].map(b => b.textContent); };
  run();
})();
