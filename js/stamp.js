/* Ready2Send — 이름 도장 만들기 (배경 투명 PNG) */
(function () {
  const { $, kb } = TT;
  const cv = $('#cv'), ctx = cv.getContext('2d'), S = 600;
  cv.width = S; cv.height = S;
  const FONTS = { serif: '900 100px "Noto Serif KR"', gothic: '400 100px "Black Han Sans"', brush: '400 100px "Nanum Brush Script"' };
  const st = { shape: 'circle', font: 'serif' };
  const chipGroup = (id, key) => $(id).addEventListener('click', e => {
    const b = e.target.closest('.chip'); if (!b) return; st[key] = b.dataset.v;
    $(id).querySelectorAll('.chip').forEach(c => c.setAttribute('aria-pressed', c === b)); draw();
  });
  chipGroup('#shape', 'shape'); chipGroup('#font', 'font');
  ['#nm', '#in', '#col', '#rough', '#bw'].forEach(s => $(s).addEventListener('input', draw));

  // 도장 글자 배치: 오른쪽 줄부터 위→아래 (전통 방식)
  function cells(n, x, y, w, h) {
    const g = .04 * w;
    if (n === 1) return [[x, y, w, h]];
    if (n === 2) return [[x, y, w, h / 2 - g / 2], [x, y + h / 2 + g / 2, w, h / 2 - g / 2]];
    const cw = w / 2 - g / 2, R = x + w / 2 + g / 2, L = x;
    if (n === 3) return [[R, y, cw, h], [L, y, cw, h / 2 - g / 2], [L, y + h / 2 + g / 2, cw, h / 2 - g / 2]];
    const ch = h / 2 - g / 2;
    return [[R, y, cw, ch], [R, y + ch + g, cw, ch], [L, y, cw, ch], [L, y + ch + g, cw, ch]];
  }
  function glyph(c, ch, [x, y, w, h], font) {
    c.save(); c.font = font; c.textAlign = 'center'; c.textBaseline = 'alphabetic';
    const m = c.measureText(ch), gw = (m.actualBoundingBoxLeft + m.actualBoundingBoxRight) || 100, gh = (m.actualBoundingBoxAscent + m.actualBoundingBoxDescent) || 100;
    c.translate(x + w / 2, y + h / 2); c.scale(w / gw * .96, h / gh * .96);
    c.fillText(ch, (m.actualBoundingBoxLeft - m.actualBoundingBoxRight) / 2, (m.actualBoundingBoxAscent - m.actualBoundingBoxDescent) / 2);
    c.restore();
  }
  function render(c) {
    c.clearRect(0, 0, S, S);
    let name = [...$('#nm').value.replace(/\s/g, '')].slice(0, 4).join('') || '홍길동';
    if ($('#in').checked && name.length < 4) name += '인';
    const chars = [...name], col = $('#col').value, bw = +$('#bw').value * S / 100, m = 24;
    c.fillStyle = c.strokeStyle = col; c.lineWidth = bw;
    let inner;
    if (st.shape === 'circle') { c.beginPath(); c.arc(S / 2, S / 2, S / 2 - m - bw / 2, 0, 7); c.stroke(); const r = S / 2 - m - bw - S * .03, a = r * Math.SQRT1_2 * 1.02; inner = [S / 2 - a, S / 2 - a, 2 * a, 2 * a]; }
    else if (st.shape === 'oval') { c.beginPath(); c.ellipse(S / 2, S / 2, S * .33 - bw / 2, S / 2 - m - bw / 2, 0, 0, 7); c.stroke(); const rx = (S * .33 - bw) * .74, ry = (S / 2 - m - bw) * .8; inner = [S / 2 - rx, S / 2 - ry, 2 * rx, 2 * ry]; }
    else { const r = S * .04; c.beginPath(); c.roundRect(m + bw / 2, m + bw / 2, S - 2 * m - bw, S - 2 * m - bw, r); c.stroke(); const p = m + bw + S * .035; inner = [p, p, S - 2 * p, S - 2 * p]; }
    const font = FONTS[st.font];
    cells(chars.length, ...inner).forEach((cell, i) => glyph(c, chars[i], cell, font));
    // 찍은 느낌: 군데군데 잉크가 덜 묻은 자국
    const rough = +$('#rough').value;
    if (rough > 0) {
      c.save(); c.globalCompositeOperation = 'destination-out';
      let seed = [...name].reduce((s, ch) => s * 31 + ch.charCodeAt(0), 7) >>> 0;
      const rnd = () => (seed = (seed * 1664525 + 1013904223) >>> 0) / 4294967296;
      for (let i = 0; i < rough * 260; i++) { c.globalAlpha = .25 + rnd() * .6; c.beginPath(); c.arc(rnd() * S, rnd() * S, .6 + rnd() * 2.6 * rough, 0, 7); c.fill(); }
      c.restore();
    }
  }
  let ready = false;
  function draw() { render(ctx); }
  Promise.all(Object.values(FONTS).map(f => document.fonts.load(f, '가나다라마바사아자차카타파하인홍길동'))).catch(() => {}).then(() => { ready = true; draw(); });
  draw();

  async function save(scale) {
    if (!ready) await document.fonts.ready;
    const o = document.createElement('canvas'); o.width = o.height = S; render(o.getContext('2d'));
    const out = scale === 1 ? o : TT.resize(o, S * scale, S * scale);
    const blob = await TT.toBlob(out, 'image/png');
    TT.download(blob, `도장_${$('#nm').value.trim() || '홍길동'}.png`);
    $('#out').hidden = false; $('#out').innerHTML = `<b>저장했어요.</b> ${out.width}×${out.height} · ${kb(blob.size)} · 배경 투명 PNG`;
  }
  $('#save').onclick = () => save(1);
  $('#saveS').onclick = () => save(.5);
})();
