/* Ready2Send — 단색 배경 지우기: 가장자리에서 비슷한 색을 따라가며 투명하게(플러드 필). 누르는 곳도 지울 수 있어요. */
(function () {
  const { $, toast, download } = TT;
  let img, W, H, src, mask, seeds = [], name = 'photo';
  const cv = $('#cv'), ctx = cv.getContext('2d', { willReadFrequently: true });
  function fill(tol) {
    mask = new Uint8Array(W * H); const d = src.data, T = tol * tol * 3, q = new Int32Array(W * H); let qs = 0;
    const starts = [];
    if ($('#edge').checked) { for (let x = 0; x < W; x++) starts.push(x, (H - 1) * W + x); for (let y = 0; y < H; y++) starts.push(y * W, y * W + W - 1); }
    seeds.forEach(s => starts.push(s));
    for (const s of starts) {
      if (mask[s]) continue;
      const r0 = d[s * 4], g0 = d[s * 4 + 1], b0 = d[s * 4 + 2]; let qe = 0; q[qe++] = s; mask[s] = 1; qs = 0;
      while (qs < qe) {
        const p = q[qs++], x = p % W;
        const nb = [x > 0 ? p - 1 : -1, x < W - 1 ? p + 1 : -1, p - W, p + W];
        for (const n of nb) { if (n < 0 || n >= W * H || mask[n]) continue; const dr = d[n * 4] - r0, dg = d[n * 4 + 1] - g0, db = d[n * 4 + 2] - b0; if (dr * dr + dg * dg + db * db <= T) { mask[n] = 1; q[qe++] = n; } }
      }
    }
  }
  function render() {
    if (!img) return;
    fill(+$('#tol').value);
    const out = new ImageData(new Uint8ClampedArray(src.data), W, H), o = out.data, soft = $('#soft').checked, bgc = $('#mode').value;
    const rgb = bgc === 'color' ? [1, 3, 5].map(i => parseInt($('#col').value.slice(i, i + 2), 16)) : null;
    for (let p = 0; p < W * H; p++) {
      let a = mask[p] ? 0 : 255;
      if (soft && !mask[p]) { const x = p % W; let n = 0; if (x > 0 && mask[p - 1]) n++; if (x < W - 1 && mask[p + 1]) n++; if (p >= W && mask[p - W]) n++; if (p + W < W * H && mask[p + W]) n++; a = 255 - n * 48; }
      if (rgb) { const k = a / 255; o[p * 4] = o[p * 4] * k + rgb[0] * (1 - k); o[p * 4 + 1] = o[p * 4 + 1] * k + rgb[1] * (1 - k); o[p * 4 + 2] = o[p * 4 + 2] * k + rgb[2] * (1 - k); o[p * 4 + 3] = 255; }
      else o[p * 4 + 3] = a;
    }
    ctx.putImageData(out, 0, 0);
    const cnt = mask.reduce((a, v) => a + v, 0);
    $('#info').textContent = `지운 부분 ${(cnt / W / H * 100).toFixed(0)}% · 남길 곳까지 지워지면 "비슷한 색 범위"를 낮추세요.`;
  }
  TT.dropzone($('#drop'), $('#file'), async files => {
    try {
      img = await TT.loadImg(files[0]); name = TT.base(files[0].name);
      const k = Math.min(1, 1600 / Math.max(img.naturalWidth, img.naturalHeight)); W = cv.width = Math.round(img.naturalWidth * k); H = cv.height = Math.round(img.naturalHeight * k);
      ctx.clearRect(0, 0, W, H); ctx.drawImage(img, 0, 0, W, H); src = ctx.getImageData(0, 0, W, H); seeds = [];
      $('#wk').hidden = false; render();
    } catch (e) { toast(e.message); }
  });
  cv.addEventListener('click', e => {
    if (!img) return; const r = cv.getBoundingClientRect(), x = Math.floor((e.clientX - r.left) / r.width * W), y = Math.floor((e.clientY - r.top) / r.height * H);
    seeds.push(y * W + x); render();
  });
  ['#tol', '#soft', '#edge', '#mode', '#col'].forEach(s => $(s).addEventListener('input', render));
  $('#undo').onclick = () => { seeds.pop(); render(); };
  $('#save').onclick = () => cv.toBlob(b => download(b, `${name}-배경${$('#mode').value === 'color' ? '바꿈.png' : '지움.png'}`), 'image/png');
  window.__bg = () => ({ W, H, seeds });
})();
