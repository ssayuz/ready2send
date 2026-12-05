/* Ready2Send — 개인정보 가리기 + 제출용 워터마크 */
(function () {
  const { $, toast, kb } = TT;
  let src = null, name = 'photo', mode = 'black', drag = null;
  const boxes = [], cv = $('#cv'), ctx = cv.getContext('2d');

  $('#modes').addEventListener('click', e => {
    const b = e.target.closest('.chip'); if (!b) return; mode = b.dataset.mode;
    $('#modes').querySelectorAll('.chip').forEach(c => c.setAttribute('aria-pressed', c === b));
  });
  const today = () => { const d = new Date(); return `${d.getFullYear()}.${d.getMonth() + 1}.${d.getDate()}`; };
  ['#wm', '#wmo', '#wmdate'].forEach(s => $(s).addEventListener('input', () => draw()));
  $('#wmq').addEventListener('click', e => { const b = e.target.closest('.chip'); if (!b) return; $('#wm').value = b.dataset.t; draw(); });

  function mosaic(x, r) {
    const n = Math.max(6, Math.round(Math.max(src.width, src.height) / 90));
    const sw = Math.max(1, Math.round(r.w / n)), sh = Math.max(1, Math.round(r.h / n));
    const t = document.createElement('canvas'); t.width = sw; t.height = sh;
    t.getContext('2d').drawImage(src, r.x, r.y, r.w, r.h, 0, 0, sw, sh);
    x.save(); x.imageSmoothingEnabled = false; x.drawImage(t, 0, 0, sw, sh, r.x, r.y, r.w, r.h); x.restore();
  }
  function compose(x, live) {
    x.drawImage(src, 0, 0);
    for (const r of boxes) { if (r.mode === 'black') { x.fillStyle = '#111'; x.fillRect(r.x, r.y, r.w, r.h); } else mosaic(x, r); }
    const text = $('#wm').value.trim() + ($('#wmdate').checked && $('#wm').value.trim() ? ` · ${today()}` : '');
    if (text) {
      const W = src.width, H = src.height, fs = Math.max(14, Math.round(Math.min(W, H) / 16));
      x.save(); x.globalAlpha = +$('#wmo').value; x.fillStyle = '#d63d1a'; x.font = `700 ${fs}px "Noto Sans KR",sans-serif`;
      x.textAlign = 'center'; x.textBaseline = 'middle';
      x.translate(W / 2, H / 2); x.rotate(-Math.PI / 7);
      const tw = x.measureText(text).width + fs * 2.2, th = fs * 3.2, R = Math.hypot(W, H);
      for (let yy = -R, row = 0; yy < R; yy += th, row++) for (let xx = -R + (row % 2 ? tw / 2 : 0); xx < R; xx += tw) x.fillText(text, xx, yy);
      x.restore();
    }
    if (live && drag) { x.save(); x.strokeStyle = '#d63d1a'; x.lineWidth = Math.max(2, src.width / 300); x.setLineDash([10, 6]); const r = norm(drag); x.strokeRect(r.x, r.y, r.w, r.h); x.restore(); }
  }
  function draw() { if (!src) return; compose(ctx, true); $('#undo').disabled = !boxes.length; $('#clear').disabled = !boxes.length; }
  const norm = d => ({ x: Math.min(d.x0, d.x1), y: Math.min(d.y0, d.y1), w: Math.abs(d.x1 - d.x0), h: Math.abs(d.y1 - d.y0) });
  const pos = e => { const r = cv.getBoundingClientRect(); return { x: (e.clientX - r.left) * cv.width / r.width, y: (e.clientY - r.top) * cv.height / r.height }; };
  cv.addEventListener('pointerdown', e => { if (!src) return; cv.setPointerCapture(e.pointerId); const p = pos(e); drag = { x0: p.x, y0: p.y, x1: p.x, y1: p.y }; });
  cv.addEventListener('pointermove', e => { if (!drag) return; const p = pos(e); drag.x1 = p.x; drag.y1 = p.y; draw(); });
  const end = () => {
    if (!drag) return; const r = norm(drag); drag = null;
    if (r.w > src.width / 100 && r.h > src.height / 100) boxes.push({ ...r, mode }); draw();
  };
  cv.addEventListener('pointerup', end); cv.addEventListener('pointercancel', () => { drag = null; draw(); });
  $('#undo').onclick = () => { boxes.pop(); draw(); };
  $('#clear').onclick = () => { boxes.length = 0; draw(); };

  TT.dropzone($('#drop'), $('#file'), async files => {
    try {
      const img = await TT.loadImg(files[0]), k = Math.min(1, 3000 / Math.max(img.naturalWidth, img.naturalHeight));
      src = TT.resize(img, Math.round(img.naturalWidth * k), Math.round(img.naturalHeight * k));
      name = TT.base(files[0].name); cv.width = src.width; cv.height = src.height; boxes.length = 0;
      $('#drop').hidden = true; $('#stage').hidden = false; $('#out').hidden = true; $('#save').disabled = $('#again').disabled = false; draw();
    } catch (e) { toast(e.message); }
  });
  $('#again').onclick = () => { src = null; boxes.length = 0; $('#drop').hidden = false; $('#stage').hidden = true; $('#out').hidden = true; $('#save').disabled = $('#again').disabled = true; };
  $('#save').disabled = $('#again').disabled = $('#undo').disabled = $('#clear').disabled = true;

  $('#save').onclick = async () => {
    const c = document.createElement('canvas'); c.width = src.width; c.height = src.height; compose(c.getContext('2d'), false);
    const blob = await TT.toBlob(c, 'image/jpeg', .9);
    TT.download(blob, `${name}_가림.jpg`);
    $('#out').hidden = false;
    $('#out').innerHTML = `<b>저장했어요.</b> ${c.width}×${c.height} · ${kb(blob.size)}. 촬영 위치·기기 같은 숨은 정보(EXIF)도 함께 지워졌어요.`;
  };
})();
