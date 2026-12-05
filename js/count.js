/* Ready2Send — 글자 수 세기 (자기소개서·원서) */
(function () {
  const { $, toast } = TT;
  const ta = $('#ta'), KEY = 'r2s_count_text';
  ta.value = localStorage.getItem(KEY) || '';

  const utf8 = s => new TextEncoder().encode(s).length;
  const kr2 = s => { let n = 0; for (const ch of s) n += ch.charCodeAt(0) > 127 ? 2 : (ch === '\n' ? 2 : 1); return n; }; // 한글 2바이트, 줄바꿈 2바이트(\r\n) 기준
  const fmt = n => n.toLocaleString('ko-KR');

  function update() {
    const s = ta.value, chars = [...s.replace(/\r/g, '')];
    const all = chars.filter(c => c !== '\n').length, noSp = chars.filter(c => !/\s/.test(c)).length;
    const words = (s.trim().match(/\S+/g) || []).length, paras = s.split(/\n\s*\n|\n/).filter(p => p.trim()).length;
    const lim = +$('#lim').value || 0, basis = $('#basis').value;
    const val = { all, nosp: noSp, b2: kr2(s), b3: utf8(s) }[basis];
    const set = (id, v) => $(id).textContent = fmt(v);
    set('#cAll', all); set('#cNo', noSp); set('#cB2', kr2(s)); set('#cB3', utf8(s)); set('#cW', words); set('#cP', paras);
    $('#cPg').textContent = (Math.ceil(all / 200 * 10) / 10).toFixed(1);
    $('#cT').textContent = all ? `${Math.max(1, Math.round(noSp / 500))}분` : '0분';
    const bar = $('#bar'), left = $('#left');
    if (lim) {
      const r = val / lim; bar.style.width = `${Math.min(100, r * 100)}%`; bar.style.background = r > 1 ? 'var(--acc)' : r > .9 ? '#e0a100' : 'var(--ok)';
      left.innerHTML = r > 1 ? `<span class="warn"><b>${fmt(val - lim)}</b> 넘었어요</span>` : `<b>${fmt(lim - val)}</b> 남았어요 (${Math.round(r * 100)}%)`;
      $('#limw').hidden = false;
    } else $('#limw').hidden = true;
    localStorage.setItem(KEY, s);
  }
  ['#lim', '#basis'].forEach(s => $(s).addEventListener('input', update));
  ta.addEventListener('input', update);
  $('#chips').addEventListener('click', e => { const b = e.target.closest('.chip'); if (!b) return; $('#lim').value = b.dataset.l; $('#basis').value = b.dataset.b; update(); });

  const tidy = {
    sp: s => s.replace(/[ \t]{2,}/g, ' ').replace(/[ \t]+\n/g, '\n'),
    nl: s => s.replace(/\n{3,}/g, '\n\n').trim(),
    join: s => s.replace(/([^\n])\n(?!\n)/g, '$1 ').replace(/ {2,}/g, ' '),
    quote: s => s.replace(/[“”]/g, '"').replace(/[‘’]/g, "'").replace(/…/g, '...')
  };
  $('#tidy').addEventListener('click', e => {
    const b = e.target.closest('[data-t]'); if (!b) return; ta.value = tidy[b.dataset.t](ta.value); update(); toast('정리했어요.');
  });
  $('#copy').onclick = async () => { try { await navigator.clipboard.writeText(ta.value); toast('복사했어요.'); } catch { ta.select(); document.execCommand('copy'); toast('복사했어요.'); } };
  $('#wipe').onclick = () => { if (!ta.value || confirm('입력한 글을 모두 지울까요?')) { ta.value = ''; update(); ta.focus(); } };
  update();
})();
