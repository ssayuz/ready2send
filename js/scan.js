/* Ready2Send — 서류 사진을 스캔한 것처럼 (네 모서리 바로 펴기 + 하얗게) */
(function () {
  const { $, toast, kb } = TT;
  const cv = $('#cv'), ctx = cv.getContext('2d'), res = $('#res'), rctx = res.getContext('2d');
  let src = null, name = 'scan', Q = [], drag = -1, result = null, mode = 'clean';

  $('#modes').addEventListener('click', e => {
    const b = e.target.closest('.chip'); if (!b) return; mode = b.dataset.m;
    $('#modes').querySelectorAll('.chip').forEach(c => c.setAttribute('aria-pressed', c === b)); if (result) run();
  });
  $('#paper').addEventListener('change', () => { if (result) run(); });

  function draw() {
    if (!src) return;
    ctx.drawImage(src, 0, 0);
    const lw = Math.max(2, src.width / 350), r = Math.max(14, src.width / 45);
    ctx.save(); ctx.fillStyle = 'rgba(0,0,0,.45)'; ctx.beginPath(); ctx.rect(0, 0, src.width, src.height);
    ctx.moveTo(Q[0].x, Q[0].y); for (let i = 3; i >= 0; i--) ctx.lineTo(Q[i].x, Q[i].y); ctx.closePath(); ctx.fill('evenodd');
    ctx.strokeStyle = '#ffd34d'; ctx.lineWidth = lw; ctx.beginPath(); Q.forEach((p, i) => i ? ctx.lineTo(p.x, p.y) : ctx.moveTo(p.x, p.y)); ctx.closePath(); ctx.stroke();
    Q.forEach((p, i) => { ctx.beginPath(); ctx.arc(p.x, p.y, r, 0, 7); ctx.fillStyle = i === drag ? '#d63d1a' : 'rgba(255,211,77,.9)'; ctx.fill(); ctx.lineWidth = lw; ctx.strokeStyle = '#111'; ctx.stroke(); });
    ctx.restore();
  }
  const pos = e => { const r = cv.getBoundingClientRect(); return { x: (e.clientX - r.left) * cv.width / r.width, y: (e.clientY - r.top) * cv.height / r.height, k: cv.width / r.width }; };
  cv.addEventListener('pointerdown', e => {
    if (!src) return; const p = pos(e); let best = -1, bd = 44 * p.k;
    Q.forEach((q, i) => { const d = Math.hypot(q.x - p.x, q.y - p.y); if (d < bd) { bd = d; best = i; } });
    if (best < 0) return; drag = best; cv.setPointerCapture(e.pointerId); draw();
  });
  cv.addEventListener('pointermove', e => { if (drag < 0) return; const p = pos(e); Q[drag] = { x: Math.max(0, Math.min(src.width, p.x)), y: Math.max(0, Math.min(src.height, p.y)) }; draw(); });
  const up = () => { if (drag >= 0) { drag = -1; draw(); } };
  cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);

  TT.dropzone($('#drop'), $('#file'), async files => {
    try {
      const img = await TT.loadImg(files[0]), k = Math.min(1, 2400 / Math.max(img.naturalWidth, img.naturalHeight));
      src = TT.resize(img, Math.round(img.naturalWidth * k), Math.round(img.naturalHeight * k)); name = TT.base(files[0].name);
      cv.width = src.width; cv.height = src.height;
      Q = guess() || [[.06, .06], [.94, .06], [.94, .94], [.06, .94]].map(([a, b]) => ({ x: a * src.width, y: b * src.height }));
      $('#drop').hidden = true; $('#stage').hidden = false; $('#resw').hidden = true; result = null;
      ['#go', '#again'].forEach(s => $(s).disabled = false); $('#save').disabled = true; draw();
    } catch (e) { toast(e.message); }
  });
  $('#again').onclick = () => { src = null; $('#drop').hidden = false; $('#stage').hidden = true; $('#resw').hidden = true; ['#go', '#again', '#save'].forEach(s => $(s).disabled = true); };
  $('#reset').onclick = () => { Q = [[0, 0], [1, 0], [1, 1], [0, 1]].map(([a, b]) => ({ x: a * src.width, y: b * src.height })); draw(); };

  // 종이 자동 찾기: 밝은 영역의 네 귀퉁이 (밝은 종이 + 어두운 바탕일 때)
  function guess() {
    const w = 160, h = Math.round(160 * src.height / src.width), t = TT.resize(src, w, h), d = t.getContext('2d').getImageData(0, 0, w, h).data;
    const L = new Float32Array(w * h); let sum = 0;
    for (let i = 0; i < w * h; i++) { L[i] = .299 * d[i * 4] + .587 * d[i * 4 + 1] + .114 * d[i * 4 + 2]; sum += L[i]; }
    const sorted = Float32Array.from(L).sort(), th = (sorted[Math.floor(w * h * .2)] + sorted[Math.floor(w * h * .9)]) / 2;
    let cnt = 0; const best = [null, null, null, null], sc = [-1e9, -1e9, -1e9, -1e9];
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
      if (L[y * w + x] < th) continue; cnt++;
      const s = [-x - y, x - y, x + y, -x + y];
      for (let k = 0; k < 4; k++) if (s[k] > sc[k]) { sc[k] = s[k]; best[k] = { x, y }; }
    }
    if (cnt < w * h * .15 || cnt > w * h * .97) return null;
    const k = src.width / w; return best.map(p => ({ x: (p.x + .5) * k, y: (p.y + .5) * k }));
  }

  // 원근 바로잡기 (호모그래피)
  function homography(from, to) { // to = H(from)
    const A = [], b = [];
    for (let i = 0; i < 4; i++) {
      const { x, y } = from[i], { x: u, y: v } = to[i];
      A.push([x, y, 1, 0, 0, 0, -u * x, -u * y]); b.push(u);
      A.push([0, 0, 0, x, y, 1, -v * x, -v * y]); b.push(v);
    }
    for (let c = 0; c < 8; c++) { // 가우스 소거
      let p = c; for (let r = c + 1; r < 8; r++) if (Math.abs(A[r][c]) > Math.abs(A[p][c])) p = r;
      [A[c], A[p]] = [A[p], A[c]]; [b[c], b[p]] = [b[p], b[c]];
      for (let r = 0; r < 8; r++) if (r !== c) { const f = A[r][c] / A[c][c]; for (let k = c; k < 8; k++) A[r][k] -= f * A[c][k]; b[r] -= f * b[c]; }
    }
    return b.map((v, i) => v / A[i][i]);
  }
  const dist = (a, b) => Math.hypot(a.x - b.x, a.y - b.y);
  function run() {
    let w = Math.max(dist(Q[0], Q[1]), dist(Q[3], Q[2])), h = Math.max(dist(Q[0], Q[3]), dist(Q[1], Q[2]));
    const paper = $('#paper').value;
    if (paper === 'a4') { if (h >= w) w = h / 1.4142; else h = w / 1.4142; }
    const k = Math.min(1, 2200 / Math.max(w, h)); w = Math.round(w * k); h = Math.round(h * k);
    const H = homography([{ x: 0, y: 0 }, { x: w, y: 0 }, { x: w, y: h }, { x: 0, y: h }], Q);
    const sd = src.getContext('2d').getImageData(0, 0, src.width, src.height), sp = sd.data, SW = src.width, SH = src.height;
    res.width = w; res.height = h; const od = rctx.createImageData(w, h), op = od.data;
    for (let y = 0; y < h; y++) for (let x = 0; x < w; x++) {
      const z = H[6] * x + H[7] * y + 1, u = (H[0] * x + H[1] * y + H[2]) / z, v = (H[3] * x + H[4] * y + H[5]) / z;
      const x0 = Math.max(0, Math.min(SW - 2, u | 0)), y0 = Math.max(0, Math.min(SH - 2, v | 0)), fx = Math.min(1, Math.max(0, u - x0)), fy = Math.min(1, Math.max(0, v - y0));
      const i00 = (y0 * SW + x0) * 4, i10 = i00 + 4, i01 = i00 + SW * 4, i11 = i01 + 4, o = (y * w + x) * 4;
      for (let c = 0; c < 3; c++) op[o + c] = (sp[i00 + c] * (1 - fx) + sp[i10 + c] * fx) * (1 - fy) + (sp[i01 + c] * (1 - fx) + sp[i11 + c] * fx) * fy;
      op[o + 3] = 255;
    }
    rctx.putImageData(od, 0, 0);
    if (mode !== 'color') enhance(w, h);
    result = res; $('#resw').hidden = false; $('#save').disabled = false;
    $('#rinfo').textContent = `${w}×${h}`;
  }
  // 그림자·누런 기 빼기: 배경 밝기로 나눠서 종이를 하얗게
  function enhance(w, h) {
    const bgc = TT.resize(res, Math.max(1, Math.round(w / 24)), Math.max(1, Math.round(h / 24)));
    const bg = document.createElement('canvas'); bg.width = w; bg.height = h; const g = bg.getContext('2d'); g.imageSmoothingQuality = 'high'; g.drawImage(bgc, 0, 0, w, h);
    const B = g.getImageData(0, 0, w, h).data, d = rctx.getImageData(0, 0, w, h), p = d.data;
    for (let i = 0; i < p.length; i += 4) {
      if (mode === 'bw') {
        const l = .299 * p[i] + .587 * p[i + 1] + .114 * p[i + 2], lb = Math.max(1, .299 * B[i] + .587 * B[i + 1] + .114 * B[i + 2]);
        let v = Math.min(1, l / lb * 1.08); v = v > .82 ? 1 : Math.pow(v / .82, 1.8); p[i] = p[i + 1] = p[i + 2] = v * 255;
      } else for (let c = 0; c < 3; c++) { let v = Math.min(1, p[i + c] / Math.max(1, B[i + c]) * 1.06); v = v > .9 ? 1 : Math.pow(v / .9, 1.4); p[i + c] = v * 255; }
    }
    rctx.putImageData(d, 0, 0);
  }
  $('#go').onclick = () => { $('#go').textContent = '펴는 중…'; setTimeout(() => { run(); $('#go').textContent = '반듯하게 펴기'; $('#resw').scrollIntoView({ behavior: 'smooth', block: 'nearest' }); }, 20); };
  $('#save').onclick = async () => {
    const blob = await TT.setDpi(await TT.toBlob(result, 'image/jpeg', .9), 200);
    TT.download(blob, `${name}_스캔.jpg`);
    $('#out').hidden = false; $('#out').innerHTML = `<b>저장했어요.</b> ${result.width}×${result.height} · ${kb(blob.size)}. 여러 장을 묶으려면 <a href="pdf.html">사진 → PDF</a>로 가져가세요.`;
  };
  ['#go', '#again', '#save'].forEach(s => $(s).disabled = true);
})();
