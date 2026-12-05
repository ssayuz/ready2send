/* Ready2Send — 사진 모자이크·흐리게: 얼굴·차 번호판·주소를 끌어서 가려요 */
(function () {
  const { $, toast, download } = TT;
  let img, W, H, rects = [], drag = null, name = 'photo';
  const cv = $('#cv'), ctx = cv.getContext('2d');
  function apply(c, r) {
    const { x, y, w, h, t } = r; if (w < 2 || h < 2) return;
    if (t === 'black') { c.fillStyle = '#000'; c.fillRect(x, y, w, h); return; }
    const s = Math.max(4, Math.round(Math.max(W, H) / 100 * +$('#str').value));
    if (t === 'mosaic') {
      const tw = Math.max(1, Math.round(w / s)), th = Math.max(1, Math.round(h / s)), tmp = document.createElement('canvas'); tmp.width = tw; tmp.height = th;
      tmp.getContext('2d').drawImage(c.canvas, x, y, w, h, 0, 0, tw, th);
      c.save(); c.imageSmoothingEnabled = false; c.drawImage(tmp, 0, 0, tw, th, x, y, w, h); c.restore();
    } else {
      const tmp = document.createElement('canvas'); tmp.width = w; tmp.height = h; const tx = tmp.getContext('2d');
      tx.filter = `blur(${s}px)`; tx.drawImage(c.canvas, x - s * 2, y - s * 2, w + s * 4, h + s * 4, -s * 2, -s * 2, w + s * 4, h + s * 4);
      c.drawImage(tmp, x, y);
    }
  }
  function draw() {
    if (!img) return; ctx.drawImage(img, 0, 0, W, H);
    rects.forEach(r => apply(ctx, r));
    if (drag) { ctx.save(); ctx.strokeStyle = '#d63d1a'; ctx.lineWidth = Math.max(2, W / 400); ctx.setLineDash([8, 6]); ctx.strokeRect(drag.x, drag.y, drag.w, drag.h); ctx.restore(); }
    $('#n').textContent = rects.length ? `${rects.length}곳 가림` : '사진 위를 끌어서 가릴 곳을 고르세요.';
  }
  const pos = e => { const r = cv.getBoundingClientRect(); return [(e.clientX - r.left) / r.width * W, (e.clientY - r.top) / r.height * H]; };
  cv.addEventListener('pointerdown', e => { if (!img) return; cv.setPointerCapture(e.pointerId); const [x, y] = pos(e); drag = { x0: x, y0: y, x, y, w: 0, h: 0 }; e.preventDefault(); });
  cv.addEventListener('pointermove', e => { if (!drag) return; const [x, y] = pos(e); Object.assign(drag, { x: Math.min(x, drag.x0), y: Math.min(y, drag.y0), w: Math.abs(x - drag.x0), h: Math.abs(y - drag.y0) }); draw(); });
  const end = () => { if (!drag) return; const r = { x: Math.round(drag.x), y: Math.round(drag.y), w: Math.round(drag.w), h: Math.round(drag.h), t: $('#type').value }; drag = null; if (r.w > 4 && r.h > 4) rects.push(r); draw(); };
  cv.addEventListener('pointerup', end); cv.addEventListener('pointercancel', end);
  TT.dropzone($('#drop'), $('#file'), async files => {
    try {
      img = await TT.loadImg(files[0]); name = TT.base(files[0].name);
      const k = Math.min(1, 3000 / Math.max(img.naturalWidth, img.naturalHeight)); W = cv.width = Math.round(img.naturalWidth * k); H = cv.height = Math.round(img.naturalHeight * k);
      rects = []; $('#wk').hidden = false; draw();
    } catch (e) { toast(e.message); }
  });
  $('#str').addEventListener('input', draw);
  $('#undo').onclick = () => { rects.pop(); draw(); };
  $('#reset').onclick = () => { rects = []; draw(); };
  $('#save').onclick = () => { drag = null; draw(); cv.toBlob(b => download(b, `${name}-가림.jpg`), 'image/jpeg', .92); };
  window.__mos = { add: r => { rects.push(r); draw(); }, get: () => rects };
})();
