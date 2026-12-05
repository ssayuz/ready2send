/* Ready2Send — 전자서명 만들기 (그리기 · 종이 서명 사진에서 가져오기) */
(function () {
  const { $, toast, kb } = TT;
  const cv = $('#pad'), ctx = cv.getContext('2d'), W = 900, H = 360;
  cv.width = W; cv.height = H;
  let strokes = [], cur = null, color = '#111111', base = null, baseImg = null;

  $('#pc').addEventListener('click', e => {
    const b = e.target.closest('.chip'); if (!b) return; color = b.dataset.c;
    $('#pc').querySelectorAll('.chip').forEach(c => c.setAttribute('aria-pressed', c === b));
    if (baseImg) makeBase(); draw();
  });
  $('#pw').addEventListener('input', draw);

  function line(c, s) {
    const p = s.pts; c.strokeStyle = s.color; c.fillStyle = s.color; c.lineWidth = s.w; c.lineCap = c.lineJoin = 'round';
    if (p.length === 1) { c.beginPath(); c.arc(p[0].x, p[0].y, s.w / 2, 0, 7); c.fill(); return; }
    c.beginPath(); c.moveTo(p[0].x, p[0].y);
    for (let i = 1; i < p.length - 1; i++) { const mx = (p[i].x + p[i + 1].x) / 2, my = (p[i].y + p[i + 1].y) / 2; c.quadraticCurveTo(p[i].x, p[i].y, mx, my); }
    c.lineTo(p[p.length - 1].x, p[p.length - 1].y); c.stroke();
  }
  function paint(c) {
    if (base) c.drawImage(base, 0, 0);
    strokes.forEach(s => line(c, s)); if (cur) line(c, cur);
  }
  function draw() {
    ctx.clearRect(0, 0, W, H);
    ctx.save(); ctx.strokeStyle = 'rgba(128,128,128,.35)'; ctx.setLineDash([8, 8]); ctx.beginPath(); ctx.moveTo(40, H * .72); ctx.lineTo(W - 40, H * .72); ctx.stroke(); ctx.restore();
    paint(ctx);
    const empty = !strokes.length && !base;
    $('#ph').hidden = !empty; ['#undo', '#clear', '#savePng', '#saveJpg'].forEach(s => $(s).disabled = empty);
  }
  const pos = e => { const r = cv.getBoundingClientRect(); return { x: (e.clientX - r.left) * W / r.width, y: (e.clientY - r.top) * H / r.height }; };
  cv.addEventListener('pointerdown', e => { cv.setPointerCapture(e.pointerId); cur = { color, w: +$('#pw').value, pts: [pos(e)] }; draw(); });
  cv.addEventListener('pointermove', e => { if (!cur) return; const co = e.getCoalescedEvents ? e.getCoalescedEvents() : [], evs = co.length ? co : [e]; evs.forEach(v => cur.pts.push(pos(v))); draw(); });
  const end = () => { if (cur) { strokes.push(cur); cur = null; draw(); } };
  cv.addEventListener('pointerup', end); cv.addEventListener('pointercancel', end);
  $('#undo').onclick = () => { if (strokes.length) strokes.pop(); else { base = baseImg = null; $('#thw').hidden = true; } draw(); };
  $('#clear').onclick = () => { strokes = []; base = baseImg = null; $('#thw').hidden = true; draw(); };

  // 종이에 쓴 서명 사진 → 배경 지우기
  function makeBase() {
    const th = +$('#th').value, k = Math.min(W * .92 / baseImg.width, H * .85 / baseImg.height);
    const w = Math.round(baseImg.width * k), h = Math.round(baseImg.height * k);
    const t = TT.resize(baseImg, w, h), x = t.getContext('2d'), d = x.getImageData(0, 0, w, h), p = d.data;
    const [r, g, b] = [1, 3, 5].map(i => parseInt(color.substr(i, 2), 16));
    for (let i = 0; i < p.length; i += 4) {
      const v = .299 * p[i] + .587 * p[i + 1] + .114 * p[i + 2];
      const a = v >= th ? 0 : Math.min(255, (th - v) / Math.max(1, th - 40) * 255 * 1.4);
      p[i] = r; p[i + 1] = g; p[i + 2] = b; p[i + 3] = a;
    }
    x.putImageData(d, 0, 0);
    base = document.createElement('canvas'); base.width = W; base.height = H;
    base.getContext('2d').drawImage(t, (W - w) / 2, (H - h) / 2);
  }
  $('#imp').onclick = () => $('#file').click();
  $('#file').addEventListener('change', async () => {
    const f = $('#file').files[0]; $('#file').value = ''; if (!f) return;
    try { const img = await TT.loadImg(f); baseImg = TT.resize(img, Math.min(1600, img.naturalWidth), Math.round(img.naturalHeight * Math.min(1600, img.naturalWidth) / img.naturalWidth)); strokes = []; $('#thw').hidden = false; makeBase(); draw(); }
    catch (e) { toast(e.message); }
  });
  $('#th').addEventListener('input', () => { if (baseImg) { makeBase(); draw(); } });

  // 저장: 잉크 있는 곳만 잘라서
  function trimmed(bg) {
    const t = document.createElement('canvas'); t.width = W; t.height = H; const x = t.getContext('2d'); paint(x);
    const p = x.getImageData(0, 0, W, H).data; let x0 = W, y0 = H, x1 = -1, y1 = -1;
    for (let y = 0; y < H; y++) for (let i = 0; i < W; i++) if (p[(y * W + i) * 4 + 3] > 8) { if (i < x0) x0 = i; if (i > x1) x1 = i; if (y < y0) y0 = y; if (y > y1) y1 = y; }
    if (x1 < 0) return null;
    const pad = 16, sx = Math.max(0, x0 - pad), sy = Math.max(0, y0 - pad), sw = Math.min(W, x1 + pad) - sx, sh = Math.min(H, y1 + pad) - sy;
    const sc = 2, o = document.createElement('canvas'); o.width = sw * sc; o.height = sh * sc; const ox = o.getContext('2d');
    if (bg) { ox.fillStyle = bg; ox.fillRect(0, 0, o.width, o.height); }
    ox.scale(sc, sc); ox.translate(-sx, -sy);
    if (base) ox.drawImage(base, 0, 0); strokes.forEach(s => line(ox, s));
    return o;
  }
  async function save(type) {
    const o = trimmed(type === 'image/png' ? null : '#ffffff'); if (!o) return;
    const blob = await TT.toBlob(o, type, .95), ext = type === 'image/png' ? 'png' : 'jpg';
    TT.download(blob, `서명.${ext}`);
    $('#out').hidden = false; $('#out').innerHTML = `<b>저장했어요.</b> ${o.width}×${o.height} · ${kb(blob.size)} · ${ext === 'png' ? '배경 투명 PNG — 문서 위에 올리면 서명만 보여요' : '흰 배경 JPG'}`;
  }
  $('#savePng').onclick = () => save('image/png');
  $('#saveJpg').onclick = () => save('image/jpeg');
  draw();
})();
