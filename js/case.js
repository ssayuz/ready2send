/* Ready2Send — 글자 바꾸기: 영문 대소문자, 전각·반각, 초성, 자모 */
(function () {
  const { $, toast } = TT;
  const CHO = 'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ', JUNG = 'ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ', JONG = ' ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ';
  const hp = (s, f) => s.replace(/[가-힣]/g, c => { const n = c.charCodeAt(0) - 0xAC00; return f(Math.floor(n / 588), Math.floor(n % 588 / 28), n % 28); });
  const OPS = {
    up: s => s.toUpperCase(), lo: s => s.toLowerCase(),
    title: s => s.toLowerCase().replace(/(^|[\s\-_(\["'])([a-z])/g, (m, a, b) => a + b.toUpperCase()),
    sent: s => s.toLowerCase().replace(/(^\s*|[.!?]\s+)([a-z])/g, (m, a, b) => a + b.toUpperCase()),
    swap: s => [...s].map(c => c === c.toUpperCase() ? c.toLowerCase() : c.toUpperCase()).join(''),
    half: s => s.replace(/[！-～]/g, c => String.fromCharCode(c.charCodeAt(0) - 0xFEE0)).replace(/　/g, ' '),
    full: s => s.replace(/[!-~]/g, c => String.fromCharCode(c.charCodeAt(0) + 0xFEE0)).replace(/ /g, '　'),
    cho: s => hp(s, (a) => CHO[a]),
    jamo: s => hp(s, (a, b, c) => CHO[a] + JUNG[b] + (c ? JONG[c] : '')),
    nosp: s => s.replace(/[ \t　]+/g, ''),
    camel: s => s.trim().toLowerCase().replace(/[\s_\-]+(.)/g, (m, c) => c.toUpperCase()),
    snake: s => s.trim().replace(/([a-z])([A-Z])/g, '$1_$2').replace(/[\s\-]+/g, '_').toLowerCase(),
  };
  let last = 'up';
  function run(op) { if (op) last = op; $('#dst').value = OPS[last]($('#src').value); [...document.querySelectorAll('#ops [data-op]')].forEach(b => b.setAttribute('aria-pressed', String(b.dataset.op === last))); }
  $('#ops').addEventListener('click', e => { const b = e.target.closest('[data-op]'); if (b) run(b.dataset.op); });
  $('#src').addEventListener('input', () => run());
  $('#copy').onclick = async () => { try { await navigator.clipboard.writeText($('#dst').value); toast('복사했어요.'); } catch { $('#dst').select(); document.execCommand('copy'); toast('복사했어요.'); } };
  $('#back').onclick = () => { $('#src').value = $('#dst').value; run(); };
  window.__case = OPS;
  run();
})();
