/* Ready2Send — 바코드 만들기: Code 128, EAN-13 */
(function () {
  const { $, toast, esc } = TT;
  const P = '212222 222122 222221 121223 121322 131222 122213 122312 132212 221213 221312 231212 112232 122132 122231 113222 123122 123221 223211 221132 221231 213212 223112 312131 311222 321122 321221 312212 322112 322211 212123 212321 232121 111323 131123 131321 112313 132113 132311 211313 231113 231311 112133 112331 132131 113123 113321 133121 313121 211331 231131 213113 213311 213131 311123 311321 331121 312113 312311 332111 314111 221411 431111 111224 111422 121124 121421 141122 141221 112214 112412 122114 122411 142112 142211 241211 221114 413111 241112 134111 111242 121142 121241 114212 124112 124211 411212 421112 421211 212141 214121 412121 111143 111341 131141 114113 114311 411113 411311 113141 114131 311141 411131 211412 211214 211232 2331112'.split(' ');
  // Code 128: 숫자만 짝수 자리면 C, 아니면 B
  function c128(s) {
    if (!/^[\x20-\x7e]+$/.test(s)) throw new Error('Code 128은 영문·숫자·기호만 넣을 수 있어요.');
    let codes;
    if (/^\d+$/.test(s) && s.length % 2 === 0 && s.length >= 4) { codes = [105]; for (let i = 0; i < s.length; i += 2) codes.push(+s.slice(i, i + 2)); }
    else codes = [104, ...[...s].map(c => c.charCodeAt(0) - 32)];
    const chk = codes.reduce((a, c, i) => a + c * (i || 1), 0) % 103; codes.push(chk, 106);
    const bars = []; codes.forEach(c => [...P[c]].forEach((w, i) => bars.push([i % 2 === 0, +w]))); return { bars, text: s };
  }
  const L = ['0001101', '0011001', '0010011', '0111101', '0100011', '0110001', '0101111', '0111011', '0110111', '0001011'];
  const G = L.map(x => [...x].map(b => b === '0' ? '1' : '0').reverse().join('')), R = L.map(x => [...x].map(b => b === '0' ? '1' : '0').join(''));
  const PAR = ['LLLLLL', 'LLGLGG', 'LLGGLG', 'LLGGGL', 'LGLLGG', 'LGGLLG', 'LGGGLL', 'LGLGLG', 'LGLGGL', 'LGGLGL'];
  const eanChk = d => (10 - [...d].reduce((a, c, i) => a + +c * (i % 2 ? 3 : 1), 0) % 10) % 10;
  function ean13(s) {
    s = s.replace(/\D/g, ''); if (s.length === 12) s += eanChk(s); if (s.length !== 13) throw new Error('EAN-13은 숫자 12자리(검증 숫자 자동) 또는 13자리예요.');
    if (eanChk(s.slice(0, 12)) !== +s[12]) throw new Error(`마지막 검증 숫자가 맞지 않아요. ${s.slice(0, 12)}${eanChk(s.slice(0, 12))}이 맞아요.`);
    let bits = '101'; const par = PAR[+s[0]];
    for (let i = 1; i <= 6; i++) bits += (par[i - 1] === 'L' ? L : G)[+s[i]]; bits += '01010';
    for (let i = 7; i <= 12; i++) bits += R[+s[i]]; bits += '101';
    const bars = []; let cur = bits[0], n = 0; for (const b of bits) { if (b === cur) n++; else { bars.push([cur === '1', n]); cur = b; n = 1; } } bars.push([cur === '1', n]);
    return { bars, text: s };
  }
  let last = null;
  function svg(code, mod, h, show) {
    const q = 10 * mod, W = code.bars.reduce((a, b) => a + b[1], 0) * mod + q * 2, th = show ? mod * 12 + 6 : 0; let x = q, r = '';
    code.bars.forEach(([on, w]) => { if (on) r += `<rect x="${x}" y="0" width="${w * mod}" height="${h}"/>`; x += w * mod; });
    return `<svg xmlns="http://www.w3.org/2000/svg" width="${W}" height="${h + th}" viewBox="0 0 ${W} ${h + th}"><rect width="100%" height="100%" fill="#fff"/><g fill="#000">${r}</g>${show ? `<text x="${W / 2}" y="${h + mod * 11}" font-family="monospace" font-size="${mod * 11}" text-anchor="middle">${esc(code.text)}</text>` : ''}</svg>`;
  }
  function run() {
    const v = $('#v').value.trim(); if (!v) { $('#pv').innerHTML = '<p class="mut">내용을 넣으세요.</p>'; last = null; return; }
    try { const code = $('#type').value === 'ean' ? ean13(v) : c128(v); last = svg(code, +$('#mod').value, +$('#h').value, $('#txt').checked); $('#pv').innerHTML = last; $('#err').textContent = ''; }
    catch (e) { $('#err').textContent = e.message; $('#pv').innerHTML = ''; last = null; }
  }
  ['#v', '#type', '#mod', '#h', '#txt'].forEach(s => $(s).addEventListener('input', run));
  $('#svg').onclick = () => { if (last) TT.download(new Blob([last], { type: 'image/svg+xml' }), 'barcode.svg'); };
  $('#png').onclick = () => { if (!last) return; const img = new Image(); img.onload = () => { const c = document.createElement('canvas'); c.width = img.width * 2; c.height = img.height * 2; const x = c.getContext('2d'); x.scale(2, 2); x.drawImage(img, 0, 0); c.toBlob(b => TT.download(b, 'barcode.png')); }; img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(last); };
  window.__bc = { c128, ean13, svg };
  run();
})();
