/* Ready2Send — 한영 타자 변환 (두벌식): dkssud → 안녕, 안녕 → dkssud */
(function () {
  const { $, toast } = TT;
  const KEY = { q: 'ㅂ', w: 'ㅈ', e: 'ㄷ', r: 'ㄱ', t: 'ㅅ', y: 'ㅛ', u: 'ㅕ', i: 'ㅑ', o: 'ㅐ', p: 'ㅔ', a: 'ㅁ', s: 'ㄴ', d: 'ㅇ', f: 'ㄹ', g: 'ㅎ', h: 'ㅗ', j: 'ㅓ', k: 'ㅏ', l: 'ㅣ', z: 'ㅋ', x: 'ㅌ', c: 'ㅊ', v: 'ㅍ', b: 'ㅠ', n: 'ㅜ', m: 'ㅡ', Q: 'ㅃ', W: 'ㅉ', E: 'ㄸ', R: 'ㄲ', T: 'ㅆ', O: 'ㅒ', P: 'ㅖ' };
  const CHO = 'ㄱㄲㄴㄷㄸㄹㅁㅂㅃㅅㅆㅇㅈㅉㅊㅋㅌㅍㅎ', JUNG = 'ㅏㅐㅑㅒㅓㅔㅕㅖㅗㅘㅙㅚㅛㅜㅝㅞㅟㅠㅡㅢㅣ', JONG = ' ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ';
  const VV = { 'ㅗㅏ': 'ㅘ', 'ㅗㅐ': 'ㅙ', 'ㅗㅣ': 'ㅚ', 'ㅜㅓ': 'ㅝ', 'ㅜㅔ': 'ㅞ', 'ㅜㅣ': 'ㅟ', 'ㅡㅣ': 'ㅢ' };
  const CC = { 'ㄱㅅ': 'ㄳ', 'ㄴㅈ': 'ㄵ', 'ㄴㅎ': 'ㄶ', 'ㄹㄱ': 'ㄺ', 'ㄹㅁ': 'ㄻ', 'ㄹㅂ': 'ㄼ', 'ㄹㅅ': 'ㄽ', 'ㄹㅌ': 'ㄾ', 'ㄹㅍ': 'ㄿ', 'ㄹㅎ': 'ㅀ', 'ㅂㅅ': 'ㅄ' };
  const SPLIT = Object.fromEntries(Object.entries(CC).map(([k, v]) => [v, [...k]]));
  const isV = j => JUNG.includes(j);
  const syl = (c, v, t = '') => String.fromCharCode(0xAC00 + (CHO.indexOf(c) * 21 + JUNG.indexOf(v)) * 28 + JONG.indexOf(t || ' '));
  function en2ko(s) {
    let out = '', c = '', v = '', t = '';
    const flush = () => { if (c && v) out += syl(c, v, t); else out += c + v + t; c = v = t = ''; };
    for (const ch of s) {
      const j = KEY[ch] || KEY[ch.toLowerCase()];
      if (!j) { flush(); out += ch; continue; }
      if (isV(j)) {
        if (t) { // 받침이 다음 글자 초성으로
          let keep = '', mv = t; if (SPLIT[t]) [keep, mv] = SPLIT[t];
          if (CHO.includes(mv)) { const pc = c, pv = v; t = keep; out += syl(pc, pv, t); c = mv; v = j; t = ''; continue; }
          flush(); v = j; continue;
        }
        if (c && v) { if (VV[v + j]) { v = VV[v + j]; continue; } flush(); v = j; continue; }
        if (!c && v) { if (VV[v + j]) { v = VV[v + j]; continue; } flush(); v = j; continue; }
        v = j; continue;
      }
      // 자음
      if (c && v) {
        if (!t) { if (JONG.includes(j) && j !== ' ') { t = j; continue; } flush(); c = j; continue; }
        if (CC[t + j]) { t = CC[t + j]; continue; }
        flush(); c = j; continue;
      }
      flush(); c = j;
    }
    flush();
    return out;
  }
  const REV = Object.fromEntries(Object.entries(KEY).filter(([k]) => k === k.toLowerCase() || 'QWERTOP'.includes(k)).map(([k, v]) => [v, k]));
  const DEV = { 'ㅘ': 'ㅗㅏ', 'ㅙ': 'ㅗㅐ', 'ㅚ': 'ㅗㅣ', 'ㅝ': 'ㅜㅓ', 'ㅞ': 'ㅜㅔ', 'ㅟ': 'ㅜㅣ', 'ㅢ': 'ㅡㅣ' };
  const jk = j => [...(DEV[j] || (SPLIT[j] ? SPLIT[j].join('') : j))].map(x => REV[x] || x).join('');
  function ko2en(s) {
    let o = '';
    for (const ch of s) {
      const k = ch.charCodeAt(0) - 0xAC00;
      if (k >= 0 && k < 11172) o += jk(CHO[Math.floor(k / 588)]) + jk(JUNG[Math.floor(k % 588 / 28)]) + (k % 28 ? jk(JONG[k % 28]) : '');
      else if (/[ㄱ-ㅣ]/.test(ch)) o += jk(ch);
      else o += ch;
    }
    return o;
  }
  function auto(s) { const h = (s.match(/[가-힣ㄱ-ㅣ]/g) || []).length, e = (s.match(/[a-zA-Z]/g) || []).length; return h > e ? 'k2e' : 'e2k'; }
  function run() {
    const s = $('#in').value, m = $('#mode').value === 'auto' ? auto(s) : $('#mode').value;
    $('#out').value = m === 'e2k' ? en2ko(s) : ko2en(s);
    $('#dir').textContent = m === 'e2k' ? '영문 → 한글로 바꿨어요' : '한글 → 영문으로 바꿨어요';
  }
  $('#in').addEventListener('input', run); $('#mode').addEventListener('change', run);
  $('#copy').onclick = async () => { try { await navigator.clipboard.writeText($('#out').value); toast('복사했어요'); } catch (e) { $('#out').select(); } };
  $('#swap').onclick = () => { $('#in').value = $('#out').value; run(); };
  window.__hy = { en2ko, ko2en }; run();
})();
