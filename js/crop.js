/* Ready2Send — 사진 자르기 · 돌리기 · 뒤집기 */
(function () {
  const { $, toast, kb } = TT;
  const cv = $('#cv'), ctx = cv.getContext('2d');
  let src = null, name = 'photo', rot = 0, fx = false, fy = false, R = null, ratio = 0, drag = null;

  // 돌리고 뒤집은 결과 사진 (자르기 전)
  let work = null;
  function rebuild() {
    const side = rot % 180 !== 0, w = side ? src.height : src.width, h = side ? src.width : src.height;
    work = document.createElement('canvas'); work.width = w; work.height = h; const x = work.getContext('2d');
    x.translate(w / 2, h / 2); x.rotate(rot * Math.PI / 180); x.scale(fx ? -1 : 1, fy ? -1 : 1); x.drawImage(src, -src.width / 2, -src.height / 2);
    cv.width = w; cv.height = h; R = { x: 0, y: 0, w, h }; applyRatio(); draw();
  }
  function applyRatio() {
    if (!ratio) return; const W = work.width, H = work.height;
    let w = W, h = w / ratio; if (h > H) { h = H; w = h * ratio; }
    R = { x: (W - w) / 2, y: (H - h) / 2, w, h };
  }
  function draw() {
    if (!work) return; const W = work.width, H = work.height, lw = Math.max(2, W / 400), hs = Math.max(12, W / 40);
    ctx.drawImage(work, 0, 0);
    ctx.fillStyle = 'rgba(0,0,0,.55)'; ctx.beginPath(); ctx.rect(0, 0, W, H); ctx.rect(R.x, R.y + R.h, R.w, -R.h); ctx.fill('evenodd');
    ctx.strokeStyle = '#fff'; ctx.lineWidth = lw; ctx.strokeRect(R.x, R.y, R.w, R.h);
    ctx.globalAlpha = .5; ctx.beginPath(); for (let i = 1; i < 3; i++) { ctx.moveTo(R.x + R.w * i / 3, R.y); ctx.lineTo(R.x + R.w * i / 3, R.y + R.h); ctx.moveTo(R.x, R.y + R.h * i / 3); ctx.lineTo(R.x + R.w, R.y + R.h * i / 3); } ctx.stroke(); ctx.globalAlpha = 1;
    ctx.fillStyle = '#ffd34d'; corners().forEach(([x, y]) => ctx.fillRect(x - hs / 2, y - hs / 2, hs, hs));
    $('#info').textContent = `${Math.round(R.w)}×${Math.round(R.h)}픽셀`;
  }
  const corners = () => [[R.x, R.y], [R.x + R.w, R.y], [R.x + R.w, R.y + R.h], [R.x, R.y + R.h]];
  const pos = e => { const r = cv.getBoundingClientRect(); return { x: (e.clientX - r.left) * cv.width / r.width, y: (e.clientY - r.top) * cv.height / r.height, k: cv.width / r.width }; };
  cv.addEventListener('pointerdown', e => {
    if (!work) return; const p = pos(e), tol = 30 * p.k;
    const ci = corners().findIndex(([x, y]) => Math.hypot(x - p.x, y - p.y) < tol);
    if (ci >= 0) drag = { type: 'c', i: ci };
    else if (p.x > R.x && p.x < R.x + R.w && p.y > R.y && p.y < R.y + R.h) drag = { type: 'm', ox: p.x - R.x, oy: p.y - R.y };
    else drag = { type: 'n', x0: p.x, y0: p.y };
    cv.setPointerCapture(e.pointerId);
  });
  cv.addEventListener('pointermove', e => {
    if (!drag) return; const p = pos(e), W = work.width, H = work.height, cl = (v, a, b) => Math.max(a, Math.min(b, v));
    if (drag.type === 'm') { R.x = cl(p.x - drag.ox, 0, W - R.w); R.y = cl(p.y - drag.oy, 0, H - R.h); }
    else {
      let ax, ay;
      if (drag.type === 'c') { const opp = corners()[(drag.i + 2) % 4]; ax = opp[0]; ay = opp[1]; drag = { type: 'n', x0: ax, y0: ay }; }
      else { ax = drag.x0; ay = drag.y0; }
      let bx = cl(p.x, 0, W), by = cl(p.y, 0, H), w = Math.abs(bx - ax), h = Math.abs(by - ay);
      if (ratio) { if (w / h > ratio) w = h * ratio; else h = w / ratio; const mw = bx < ax ? ax : W - ax, mh = by < ay ? ay : H - ay; if (w > mw) { w = mw; h = w / ratio; } if (h > mh) { h = mh; w = h * ratio; } }
      if (w < 8 || h < 8) return;
      R = { x: bx < ax ? ax - w : ax, y: by < ay ? ay - h : ay, w, h };
    }
    draw();
  });
  const up = () => { drag = null; };
  cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);

  $('#ratios').addEventListener('click', e => {
    const b = e.target.closest('.chip'); if (!b) return;
    $('#ratios').querySelectorAll('.chip').forEach(c => c.setAttribute('aria-pressed', c === b));
    const [a, c] = b.dataset.r.split(':').map(Number); ratio = a && c ? a / c : 0;
    if (!work) return; if (ratio) applyRatio(); else R = { x: 0, y: 0, w: work.width, h: work.height }; draw();
  });
  $('#rl').onclick = () => { rot = (rot + 270) % 360; rebuild(); };
  $('#rr').onclick = () => { rot = (rot + 90) % 360; rebuild(); };
  $('#fh').onclick = () => { fx = !fx; rebuild(); };
  $('#fv').onclick = () => { fy = !fy; rebuild(); };

  TT.dropzone($('#drop'), $('#file'), async files => {
    try {
      const img = await TT.loadImg(files[0]), k = Math.min(1, 6000 / Math.max(img.naturalWidth, img.naturalHeight));
      src = TT.resize(img, Math.round(img.naturalWidth * k), Math.round(img.naturalHeight * k)); name = TT.base(files[0].name); rot = 0; fx = fy = false;
      $('#drop').hidden = true; $('#stage').hidden = false; $('#out').hidden = true; ['#save', '#again', '#rl', '#rr', '#fh', '#fv'].forEach(s => $(s).disabled = false); rebuild();
    } catch (e) { toast(e.message); }
  });
  $('#again').onclick = () => { src = work = null; $('#drop').hidden = false; $('#stage').hidden = true; ['#save', '#again', '#rl', '#rr', '#fh', '#fv'].forEach(s => $(s).disabled = true); };
  ['#save', '#again', '#rl', '#rr', '#fh', '#fv'].forEach(s => $(s).disabled = true);
  $('#save').onclick = async () => {
    const w = Math.round(R.w), h = Math.round(R.h), c = document.createElement('canvas'); c.width = w; c.height = h;
    const x = c.getContext('2d'), type = $('#fmt').value; if (type === 'image/jpeg') { x.fillStyle = '#fff'; x.fillRect(0, 0, w, h); }
    x.drawImage(work, Math.round(R.x), Math.round(R.y), w, h, 0, 0, w, h);
    const blob = await TT.toBlob(c, type, .92), ext = { 'image/jpeg': 'jpg', 'image/png': 'png', 'image/webp': 'webp' }[type];
    TT.download(blob, `${name}_자름.${ext}`);
    $('#out').hidden = false; $('#out').innerHTML = `<b>저장했어요.</b> ${w}×${h} · ${kb(blob.size)}`;
  };
})();
