/* Ready2Send — 글 속 개인정보 가리기 (주민번호·전화·계좌·카드·이메일) */
(function () {
  const { $, toast, esc } = TT;
  const RULES = [
    { id: 'rrn', name: '주민·외국인등록번호', re: /(?<!\d)(\d{2})(0[1-9]|1[0-2])(0[1-9]|[12]\d|3[01])\s?[-–]?\s?([1-8])\d{6}(?!\d)/g, fix: m => m.replace(/(\d{6}\s?[-–]?\s?\d)\d{6}$/, '$1******') },
    { id: 'card', name: '카드번호', re: /(?<!\d)\d{4}([ -]?)\d{4}\1\d{4}\1\d{4}(?!\d)/g, fix: m => m.replace(/^(\d{4})(.*)(\d{4})$/, (_, a, mid, b) => a + mid.replace(/\d/g, '*') + b) },
    { id: 'phone', name: '전화번호', re: /(?<!\d)(01[016789]|0[2-6]\d?|070|050\d?)([ .-]?)(\d{3,4})\2(\d{4})(?!\d)/g, fix: (m, a, s, mid, last) => `${a}${s}${'*'.repeat(mid.length)}${s}${last}` },
    { id: 'acct', name: '계좌번호', re: /(?<!\d)\d{2,6}-\d{2,6}-\d{2,8}(?:-\d{1,6})?(?!\d)/g, ok: m => m.replace(/\D/g, '').length >= 10, fix: m => { const p = m.split('-'); return p.map((x, i) => i === 0 || i === p.length - 1 && x.length <= 2 ? x : i === p.length - 1 ? '*'.repeat(x.length - 3) + x.slice(-3) : '*'.repeat(x.length)).join('-'); } },
    { id: 'email', name: '이메일', re: /([A-Za-z0-9._%+-]{1,64})@([A-Za-z0-9.-]+\.[A-Za-z]{2,})/g, fix: (m, u, d) => `${u.slice(0, Math.min(2, u.length))}${'*'.repeat(Math.max(1, u.length - 2))}@${d}` },
  ];
  const ta = $('#src'), out = $('#dst');
  $('#rules').innerHTML = RULES.map(r => `<label class="small" style="display:inline-flex;gap:6px;align-items:center;margin:0 12px 6px 0"><input type="checkbox" data-r="${r.id}" checked> ${r.name}</label>`).join('');
  function run() {
    const on = new Set([...$('#rules').querySelectorAll('input:checked')].map(i => i.dataset.r)), counts = {};
    // 겹치지 않게: 앞에서 찾은 곳은 표시해 두고 건너뜀
    let s = ta.value; const marks = [];
    RULES.filter(r => on.has(r.id)).forEach(r => {
      s = s.replace(r.re, (...a) => { const m = a[0]; if (m.includes('\u0000') || (r.ok && !r.ok(m))) return m; counts[r.id] = (counts[r.id] || 0) + 1; marks.push(r.fix(...a)); return `\u0000${marks.length - 1}\u0000`; });
    });
    const plain = s.replace(/\u0000(\d+)\u0000/g, (_, i) => marks[i]);
    out.value = plain;
    $('#hl').innerHTML = esc(s).replace(/\u0000(\d+)\u0000/g, (_, i) => `<mark>${esc(marks[i])}</mark>`).replace(/\n/g, '<br>') || '<span class="mut">가린 결과가 여기에 보여요.</span>';
    const total = Object.values(counts).reduce((a, b) => a + b, 0);
    $('#cnt').innerHTML = ta.value.trim() ? (total ? `<b>${total}곳</b>을 가렸어요 · ` + RULES.filter(r => counts[r.id]).map(r => `${r.name} ${counts[r.id]}`).join(', ') : '찾은 개인정보가 없어요.') : '';
    $('#copy').disabled = !total;
  }
  ta.addEventListener('input', run); $('#rules').addEventListener('change', run);
  $('#copy').onclick = async () => { try { await navigator.clipboard.writeText(out.value); } catch { out.hidden = false; out.select(); document.execCommand('copy'); out.hidden = true; } toast('가린 글을 복사했어요.'); };
  $('#ex').onclick = () => { ta.value = '이름: 홍길동\n주민번호: 900101-1234567\n연락처: 010-1234-5678 / 02-345-6789\n이메일: gildong.hong@example.com\n환불 계좌: 국민 123456-01-234567\n카드: 1234-5678-9012-3456'; run(); };
  run();
})();
