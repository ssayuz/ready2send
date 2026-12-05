/* Ready2Send — 사진 밝기·대비·채도·색온도 보정 */
(function () {
  const { $, toast, kb } = TT;
  const cv = $('#cv'), ctx = cv.getContext('2d', { willReadFrequently: true });
  const S = ['br', 'ct', 'sat', 'wm'];
  let img = null, name = 'photo', base = null, lv = null, type = 'image/jpeg';

  function luts(p) {
    const C = p.ct * 1.28, F = (259 * (C + 255)) / (255 * (259 - C)), out = [];
    for (let ch = 0; ch < 3; ch++) {
      const L = new Uint8ClampedArray(256), sh = ch === 0 ? p.wm * .35 : ch === 2 ? -p.wm * .35 : p.wm * .05;
      for (let i = 0; i < 256; i++) {
        let v = lv ? (i - lv[0]) * 255 / Math.max(1, lv[1] - lv[0]) : i;
        v = v + p.br * .9; v = F * (v - 128) + 128; L[i] = v + sh;
      }
      out.push(L);
    }
    return out;
  }
  function apply(data, p) {
    const [R, G, B] = luts(p), s = 1 + p.sat / 100, d = data.data;
    for (let i = 0; i < d.length; i += 4) {
      let r = R[d[i]], g = G[d[i + 1]], b = B[d[i + 2]];
      if (s !== 1) { const y = .299 * r + .587 * g + .114 * b; r = y + (r - y) * s; g = y + (g - y) * s; b = y + (b - y) * s; }
      d[i] = r; d[i + 1] = g; d[i + 2] = b;
    }
    return data;
  }
  const params = () => { const p = {}; S.forEach(k => { p[k] = +$('#' + k).value; $('#' + k + 'v').textContent = p[k] > 0 ? '+' + p[k] : p[k]; }); if ($('#bw').checked) p.sat = -100; return p; };
  function draw(orig) {
    if (!base) return;
    if (orig) { ctx.putImageData(base, 0, 0); return; }
    ctx.putImageData(apply(new ImageData(new Uint8ClampedArray(base.data), base.width, base.height), params()), 0, 0);
  }
  function levels() {
    // 어두운 쪽·밝은 쪽 0.5%를 끝으로 펴기
    const h = new Uint32Array(256), d = base.data; for (let i = 0; i < d.length; i += 4) h[(.299 * d[i] + .587 * d[i + 1] + .114 * d[i + 2]) | 0]++;
    const n = d.length / 4, cut = n * .005; let a = 0, lo = 0, hi = 255;
    for (a = 0; lo < 255 && (a += h[lo]) < cut; lo++); for (a = 0; hi > 0 && (a += h[hi]) < cut; hi--);
    return hi - lo > 20 ? [lo, hi] : null;
  }
  TT.dropzone($('#drop'), $('#file'), async files => {
    try {
      img = await TT.loadImg(files[0]); name = TT.base(files[0].name); type = /png|webp/.test(files[0].type) ? files[0].type : 'image/jpeg';
      const k = Math.min(1, 1400 / Math.max(img.naturalWidth, img.naturalHeight));
      cv.width = Math.round(img.naturalWidth * k); cv.height = Math.round(img.naturalHeight * k);
      ctx.drawImage(img, 0, 0, cv.width, cv.height); base = ctx.getImageData(0, 0, cv.width, cv.height);
      lv = null; $('#auto').setAttribute('aria-pressed', 'false');
      $('#stage').hidden = false; $('#info').textContent = `${img.naturalWidth}×${img.naturalHeight}픽셀 · ${kb(files[0].size)}`; draw();
    } catch (e) { toast(e.message); }
  });
  S.forEach(k => $('#' + k).addEventListener('input', () => draw()));
  $('#bw').addEventListener('change', () => draw());
  $('#auto').onclick = () => { if (!base) return; const on = $('#auto').getAttribute('aria-pressed') !== 'true'; lv = on ? levels() : null; $('#auto').setAttribute('aria-pressed', String(on)); if (on && !lv) toast('이미 밝기 범위가 넓은 사진이에요.'); draw(); };
  $('#reset').onclick = () => { S.forEach(k => { $('#' + k).value = 0; }); $('#bw').checked = false; lv = null; $('#auto').setAttribute('aria-pressed', 'false'); draw(); };
  const ob = $('#orig');
  ['pointerdown', 'keydown'].forEach(t => ob.addEventListener(t, () => draw(true)));
  ['pointerup', 'pointerleave', 'keyup', 'blur'].forEach(t => ob.addEventListener(t, () => draw()));
  $('#save').onclick = async () => {
    if (!img) { toast('먼저 사진을 넣어 주세요.'); return; }
    const k = Math.min(1, 6000 / Math.max(img.naturalWidth, img.naturalHeight)), c = document.createElement('canvas');
    c.width = Math.round(img.naturalWidth * k); c.height = Math.round(img.naturalHeight * k);
    const x = c.getContext('2d'); if (type === 'image/jpeg') { x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); }
    x.drawImage(img, 0, 0, c.width, c.height);
    x.putImageData(apply(x.getImageData(0, 0, c.width, c.height), params()), 0, 0);
    const b = await TT.toBlob(c, type, .92), ext = type === 'image/png' ? 'png' : type === 'image/webp' ? 'webp' : 'jpg';
    TT.download(b, `${name}_보정.${ext}`); toast(`저장했어요 · ${kb(b.size)}`);
  };
})();
