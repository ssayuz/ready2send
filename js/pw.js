/* Ready2Send — 비밀번호 만들기 (crypto.getRandomValues, 기기 안에서만) */
(function () {
  const { $, toast, esc } = TT;
  const SETS = { lo: 'abcdefghijklmnopqrstuvwxyz', up: 'ABCDEFGHIJKLMNOPQRSTUVWXYZ', dg: '0123456789', sy: '!@#$%^&*-_=+?' };
  const LOOK = /[Il1O0o|]/g;
  // 치우침 없는 0..n-1 난수 (거부 샘플링)
  function rnd(n) { const lim = Math.floor(0x100000000 / n) * n, b = new Uint32Array(1); do crypto.getRandomValues(b); while (b[0] >= lim); return b[0] % n; }
  function pools() {
    const sim = $('#sim').checked;
    return Object.keys(SETS).filter(k => $('#' + k).checked).map(k => sim ? SETS[k].replace(LOOK, '') : SETS[k]);
  }
  function make(len, ps) {
    // 고른 종류마다 한 글자 이상 넣고 섞기
    const all = ps.join(''), out = ps.map(p => p[rnd(p.length)]);
    while (out.length < len) out.push(all[rnd(all.length)]);
    for (let i = out.length - 1; i > 0; i--) { const j = rnd(i + 1); [out[i], out[j]] = [out[j], out[i]]; }
    return out.join('');
  }
  function strength(bits) {
    return bits < 40 ? ['약함', '#e03131'] : bits < 60 ? ['보통', '#f08c00'] : bits < 80 ? ['강함', '#2f9e44'] : ['매우 강함', '#1971c2'];
  }
  function run() {
    const len = +$('#len').value, ps = pools(); $('#lv').textContent = len;
    if (!ps.length) { $('#list').innerHTML = '<p class="warn">글자 종류를 하나 이상 고르세요.</p>'; return; }
    const n = ps.join('').length, bits = len * Math.log2(n), [s, c] = strength(bits);
    $('#str').innerHTML = `<b style="color:${c}">${s}</b> · 약 ${Math.round(bits)}비트 <span class="mut">(경우의 수 ${n}<sup>${len}</sup>)</span>`;
    $('#bar').style.cssText = `height:100%;width:${Math.min(100, bits / 1.28)}%;background:${c}`;
    $('#list').innerHTML = Array.from({ length: 5 }, () => make(len, ps)).map(p => `<div class="item"><code style="flex:1;font:600 17px/1.4 ui-monospace,Consolas,monospace;word-break:break-all">${esc(p)}</code><button type="button" class="ib" data-p="${esc(p)}" aria-label="복사">복사</button></div>`).join('');
  }
  $('#list').addEventListener('click', async e => {
    const b = e.target.closest('[data-p]'); if (!b) return;
    try { await navigator.clipboard.writeText(b.dataset.p); toast('복사했어요. 안전한 곳에 보관하세요.'); } catch { toast('복사가 막혔어요. 글자를 길게 눌러 복사하세요.'); }
  });
  ['#len', '#lo', '#up', '#dg', '#sy', '#sim'].forEach(s => $(s).addEventListener('input', run));
  $('#again').onclick = run;
  run();
})();
