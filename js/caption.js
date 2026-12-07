/* Ready2Send — 사진에 글자·말풍선·화살표·네모 넣기. 모두 이 기기 안에서 그려요. */
(function () {
  const { $, toast } = TT;
  const cv = $('#cv'), x = cv.getContext('2d');
  let img = null, name = '사진', items = [], sel = null, kind = 'text', drag = null, U = 10;
  const FONT = '"Pretendard","Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR",sans-serif';
  const fs = it => it.size * U * .9;
  const lines = it => String(it.txt || ' ').split('\n');

  function textBox(it) {
    x.font = `800 ${fs(it)}px ${FONT}`;
    const ls = lines(it), lh = fs(it) * 1.25, w = Math.max(...ls.map(l => x.measureText(l).width)), h = ls.length * lh;
    return { ls, lh, w, h };
  }
  function bbox(it) {
    if (it.k === 'text' || it.k === 'bubble') {
      const t = textBox(it), p = it.k === 'bubble' ? fs(it) * .7 : it.sty === 'band' ? fs(it) * .4 : 0;
      return { x: it.x - t.w / 2 - p, y: it.y - t.h / 2 - p, w: t.w + p * 2, h: t.h + p * 2, t, p };
    }
    if (it.k === 'box') return { x: Math.min(it.x, it.tx), y: Math.min(it.y, it.ty), w: Math.abs(it.tx - it.x), h: Math.abs(it.ty - it.y) };
    return { x: Math.min(it.x, it.tx), y: Math.min(it.y, it.ty), w: Math.abs(it.tx - it.x), h: Math.abs(it.ty - it.y) };
  }
  function handles(it) {
    if (it.k === 'text') return [];
    if (it.k === 'arrow') return [['s', it.x, it.y], ['t', it.tx, it.ty]];
    return [['t', it.tx, it.ty]];
  }
  function rr(a, b, w, h, r) { x.beginPath(); x.moveTo(a + r, b); x.arcTo(a + w, b, a + w, b + h, r); x.arcTo(a + w, b + h, a, b + h, r); x.arcTo(a, b + h, a, b, r); x.arcTo(a, b, a + w, b, r); x.closePath(); }
  function drawText(it, B, ink) {
    const { ls, lh } = B.t; x.font = `800 ${fs(it)}px ${FONT}`; x.textAlign = 'center'; x.textBaseline = 'middle'; x.lineJoin = 'round';
    ls.forEach((l, i) => {
      const yy = it.y - B.t.h / 2 + lh * (i + .5);
      if (ink === 'outline') { x.lineWidth = fs(it) * .22; x.strokeStyle = '#fff'; x.strokeText(l, it.x, yy); x.fillStyle = it.col; }
      else x.fillStyle = ink === 'plain' ? it.col : ink;
      x.fillText(l, it.x, yy);
    });
  }
  function drawItem(it) {
    const B = bbox(it), lw = Math.max(2, it.size * U * .14);
    x.save();
    if (it.k === 'text') {
      if (it.sty === 'band') { x.fillStyle = it.col; rr(B.x, B.y, B.w, B.h, fs(it) * .25); x.fill(); drawText(it, B, '#fff'); }
      else drawText(it, B, it.sty);
    } else if (it.k === 'bubble') {
      const r = fs(it) * .6, cx = it.x, cy = it.y, base = Math.min(B.w, B.h) * .22;
      // 꼬리: 풍선 가운데에서 꼬리 끝 쪽으로
      const ang = Math.atan2(it.ty - cy, it.tx - cx), px = -Math.sin(ang) * base, py = Math.cos(ang) * base;
      x.lineWidth = lw; x.strokeStyle = it.col; x.fillStyle = '#fff'; x.lineJoin = 'round';
      rr(B.x, B.y, B.w, B.h, r); x.stroke();
      x.beginPath(); x.moveTo(cx + px, cy + py); x.lineTo(it.tx, it.ty); x.lineTo(cx - px, cy - py); x.closePath(); x.stroke();
      rr(B.x, B.y, B.w, B.h, r); x.fill();
      x.beginPath(); x.moveTo(cx + px, cy + py); x.lineTo(it.tx, it.ty); x.lineTo(cx - px, cy - py); x.closePath(); x.fill();
      drawText(it, B, '#111');
    } else if (it.k === 'arrow') {
      const a = Math.atan2(it.ty - it.y, it.tx - it.x), hl = lw * 3.6;
      x.strokeStyle = x.fillStyle = it.col; x.lineWidth = lw; x.lineCap = 'round';
      x.shadowColor = 'rgba(255,255,255,.9)'; x.shadowBlur = lw;
      x.beginPath(); x.moveTo(it.x, it.y); x.lineTo(it.tx - Math.cos(a) * hl * .8, it.ty - Math.sin(a) * hl * .8); x.stroke();
      x.beginPath(); x.moveTo(it.tx, it.ty); x.lineTo(it.tx - hl * Math.cos(a - .45), it.ty - hl * Math.sin(a - .45)); x.lineTo(it.tx - hl * Math.cos(a + .45), it.ty - hl * Math.sin(a + .45)); x.closePath(); x.fill();
    } else if (it.k === 'box') {
      x.strokeStyle = it.col; x.lineWidth = lw; x.shadowColor = 'rgba(255,255,255,.9)'; x.shadowBlur = lw;
      rr(B.x, B.y, B.w, B.h, lw); x.stroke();
    }
    x.restore();
  }
  function draw(final) {
    if (!img) return;
    x.drawImage(img, 0, 0, cv.width, cv.height);
    items.forEach(drawItem);
    if (final || !sel) return;
    const B = bbox(sel), m = U * .6;
    x.save(); x.setLineDash([U, U * .6]); x.lineWidth = Math.max(1, U * .2); x.strokeStyle = '#1e7bff'; x.strokeRect(B.x - m, B.y - m, B.w + m * 2, B.h + m * 2); x.setLineDash([]);
    handles(sel).forEach(([, a, b]) => { x.beginPath(); x.arc(a, b, U * 1.3, 0, 7); x.fillStyle = '#fff'; x.fill(); x.lineWidth = U * .35; x.stroke(); });
    x.restore();
  }
  function pt(e) { const r = cv.getBoundingClientRect(); return { x: (e.clientX - r.left) * cv.width / r.width, y: (e.clientY - r.top) * cv.height / r.height }; }
  function hit(p) {
    if (sel) for (const [h, a, b] of handles(sel)) if (Math.hypot(p.x - a, p.y - b) < U * 2.6) return { it: sel, h };
    for (let i = items.length - 1; i >= 0; i--) {
      const it = items[i], B = bbox(it), m = U * 1.5;
      if (it.k === 'arrow') { // 선분까지 거리
        const dx = it.tx - it.x, dy = it.ty - it.y, L = dx * dx + dy * dy || 1, t = Math.max(0, Math.min(1, ((p.x - it.x) * dx + (p.y - it.y) * dy) / L));
        if (Math.hypot(p.x - it.x - t * dx, p.y - it.y - t * dy) < m * 1.5) return { it };
      } else if (it.k === 'box') {
        const inX = p.x > B.x - m && p.x < B.x + B.w + m, inY = p.y > B.y - m && p.y < B.y + B.h + m;
        if (inX && inY && !(p.x > B.x + m && p.x < B.x + B.w - m && p.y > B.y + m && p.y < B.y + B.h - m)) return { it };
      } else if (p.x > B.x - m && p.x < B.x + B.w + m && p.y > B.y - m && p.y < B.y + B.h + m) return { it };
    }
    return null;
  }
  function make(p) {
    const it = { k: kind, x: p.x, y: p.y, txt: $('#txt').value, size: +$('#size').value, col: $('#col').value, sty: $('#sty').value };
    const d = U * it.size * 2.2;
    if (kind === 'bubble') { it.tx = p.x - d * .6; it.ty = p.y + d * 1.1; }
    if (kind === 'arrow') { it.x = p.x - d * 1.4; it.y = p.y - d * 1.1; it.tx = p.x; it.ty = p.y; }
    if (kind === 'box') { it.x = p.x - d * 1.2; it.y = p.y - d * .7; it.tx = p.x + d * 1.2; it.ty = p.y + d * .7; }
    items.push(it); return it;
  }
  function choose(it) {
    sel = it; $('#del').disabled = !it;
    if (it) { if (it.txt != null && it.k !== 'arrow' && it.k !== 'box') $('#txt').value = it.txt; $('#size').value = it.size; $('#col').value = it.col; if (it.k === 'text') $('#sty').value = it.sty; }
    draw();
  }

  cv.addEventListener('pointerdown', e => {
    if (!img) return; e.preventDefault(); cv.setPointerCapture(e.pointerId);
    const p = pt(e), h = hit(p);
    if (h) { choose(h.it); drag = { it: h.it, h: h.h, p, o: { ...h.it } }; }
    else { const it = make(p); choose(it); drag = null; }
  });
  cv.addEventListener('pointermove', e => {
    if (!drag) { if (img) { const h = hit(pt(e)); cv.style.cursor = h ? (h.h ? 'grab' : 'move') : 'crosshair'; } return; }
    const p = pt(e), dx = p.x - drag.p.x, dy = p.y - drag.p.y, it = drag.it, o = drag.o;
    if (drag.h === 't') { it.tx = o.tx + dx; it.ty = o.ty + dy; }
    else if (drag.h === 's') { it.x = o.x + dx; it.y = o.y + dy; }
    else { it.x = o.x + dx; it.y = o.y + dy; if (o.tx != null) { it.tx = o.tx + dx; it.ty = o.ty + dy; } }
    draw();
  });
  ['pointerup', 'pointercancel'].forEach(t => cv.addEventListener(t, () => { drag = null; }));

  $('#kinds').addEventListener('click', e => {
    const b = e.target.closest('[data-k]'); if (!b) return; kind = b.dataset.k;
    $('#kinds').querySelectorAll('[data-k]').forEach(n => n.classList.toggle('ghost', n !== b));
    $('#n').textContent = { text: '사진을 누르면 그 자리에 글자를 넣어요.', bubble: '사진을 누르면 말풍선을 넣어요. 꼬리 끝 동그라미를 끌어 방향을 바꿔요.', arrow: '가리킬 곳을 누르면 화살표 끝이 그곳에 와요. 양 끝 동그라미를 끌어요.', box: '사진을 누르면 네모를 넣어요. 오른쪽 아래 동그라미로 크기를 바꿔요.' }[kind];
  });
  $('#txt').addEventListener('input', () => { if (sel && (sel.k === 'text' || sel.k === 'bubble')) { sel.txt = $('#txt').value; draw(); } });
  $('#size').addEventListener('input', () => { if (sel) { sel.size = +$('#size').value; draw(); } });
  $('#col').addEventListener('input', () => { if (sel) { sel.col = $('#col').value; draw(); } });
  $('#sty').addEventListener('change', () => { if (sel && sel.k === 'text') { sel.sty = $('#sty').value; draw(); } });
  $('#del').addEventListener('click', () => { if (!sel) return; items = items.filter(i => i !== sel); choose(null); });
  $('#undo').addEventListener('click', () => { const it = items.pop(); if (it === sel) choose(null); else draw(); });
  document.addEventListener('keydown', e => { if ((e.key === 'Delete' || e.key === 'Backspace') && sel && document.activeElement === document.body) { e.preventDefault(); $('#del').click(); } });
  async function save(type) {
    if (!img) return; draw(true);
    const b = await TT.toBlob(cv, type, .92); draw();
    TT.download(b, `${name}_글자.${type === 'image/png' ? 'png' : 'jpg'}`);
  }
  $('#save').addEventListener('click', () => save('image/jpeg'));
  $('#png').addEventListener('click', () => save('image/png'));

  TT.dropzone($('#drop'), $('#file'), async files => {
    try {
      img = await TT.loadImg(files[0]); name = TT.base(files[0].name || '사진');
      cv.width = img.naturalWidth; cv.height = img.naturalHeight; U = Math.max(cv.width, cv.height) / 100;
      items = []; choose(null); $('#wk').hidden = false; cv.style.cursor = 'crosshair';
    } catch (e) { toast(e.message); }
  });
})();
