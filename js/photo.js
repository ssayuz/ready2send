/* Ready2Send — 증명사진 규격 맞추기 */
(function () {
  const { $, toast, kb } = TT;
  const PRESETS = [
    { id: 'p35', name: '3.5×4.5cm', sub: '여권·주민등록증·자격시험·이력서', w: 3.5, h: 4.5, top: .07, head: [.71, .80] },
    { id: 'p34', name: '3×4cm', sub: '반명함판', w: 3, h: 4, top: .09, head: [.62, .75] },
    { id: 'p25', name: '2.5×3cm', sub: '명함판(작은 증명)', w: 2.5, h: 3, top: .09, head: [.62, .75] },
    { id: 'p57', name: '5×7cm', sub: '큰 증명사진', w: 5, h: 7, top: .1, head: [.5, .62] },
    { id: 'us', name: '5×5cm', sub: '미국 비자(2×2인치)', w: 5.08, h: 5.08, top: .1, head: [.5, .69], dpi: 300 },
    { id: 'px', name: '직접 입력', sub: 'cm나 픽셀로', custom: true }
  ];
  let P = PRESETS[0], img = null, src = null;
  const V = { W: 600, H: 700, m: 60, fw: 480, fh: 600, cx: 0, cy: 0, s: 1, a: 0, cover: 1 };
  const cv = $('#view'), ctx = cv.getContext('2d');

  // 규격 단추
  $('#presets').innerHTML = PRESETS.map(p => `<button type="button" class="chip" data-id="${p.id}" aria-pressed="${p === P}" title="${p.sub}">${p.name}<span class="mut small"> · ${p.sub}</span></button>`).join('');
  $('#presets').addEventListener('click', e => {
    const b = e.target.closest('.chip'); if (!b) return;
    P = PRESETS.find(p => p.id === b.dataset.id);
    $('#presets').querySelectorAll('.chip').forEach(c => c.setAttribute('aria-pressed', c === b));
    $('#custom').hidden = !P.custom; if (P.dpi) $('#dpi').value = P.dpi;
    layout(true);
  });
  ['#cw', '#ch', '#cu', '#dpi'].forEach(s => $(s).addEventListener('input', () => layout(true)));
  $('#cu').addEventListener('change', () => {
    const px = $('#cu').value === 'px';
    $('#cw').value = px ? 413 : 3.5; $('#ch').value = px ? 531 : 4.5; $('#cw').step = $('#ch').step = px ? 1 : .1; layout(true);
  });

  function size() { // 결과 픽셀과 종이 크기(cm)
    const dpi = +$('#dpi').value;
    if (P.custom) {
      const w = Math.max(.1, +$('#cw').value || 1), h = Math.max(.1, +$('#ch').value || 1);
      if ($('#cu').value === 'px') return { pw: Math.round(w), ph: Math.round(h), cmw: w / dpi * 2.54, cmh: h / dpi * 2.54, dpi };
      return { pw: Math.round(w / 2.54 * dpi), ph: Math.round(h / 2.54 * dpi), cmw: w, cmh: h, dpi };
    }
    return { pw: Math.round(P.w / 2.54 * dpi), ph: Math.round(P.h / 2.54 * dpi), cmw: P.w, cmh: P.h, dpi };
  }

  function layout(refit) {
    const z = size(), asp = z.pw / z.ph;
    let fw = 460, fh = fw / asp; if (fh > 560) { fh = 560; fw = fh * asp; }
    const old = { fw: V.fw, fh: V.fh, cx: V.cx - V.m - V.fw / 2, cy: V.cy - V.m - V.fh / 2, rel: V.s / V.cover };
    V.fw = fw; V.fh = fh; V.W = fw + 2 * V.m; V.H = fh + 2 * V.m;
    const dpr = Math.min(2, window.devicePixelRatio || 1);
    cv.width = Math.round(V.W * dpr); cv.height = Math.round(V.H * dpr); ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
    if (img) {
      V.cover = Math.max(fw / src.width, fh / src.height);
      if (refit && old.fw) { const k = fw / old.fw; V.s = old.rel * V.cover; V.cx = V.m + fw / 2 + old.cx * k; V.cy = V.m + fh / 2 + old.cy * k; }
      else { V.s = V.cover; V.cx = V.m + fw / 2; V.cy = V.m + fh / 2; }
      syncZoom();
    }
    $('#spec').textContent = `${z.pw}×${z.ph}픽셀 · ${z.cmw.toFixed(1)}×${z.cmh.toFixed(1)}cm · ${z.dpi}DPI`;
    draw();
  }

  function paint(c, bg) {
    c.fillStyle = bg; c.fillRect(-1e4, -1e4, 2e4, 2e4);
    c.save(); c.translate(V.cx, V.cy); c.rotate(V.a); c.scale(V.s, V.s);
    c.imageSmoothingQuality = 'high'; c.drawImage(src, -src.width / 2, -src.height / 2); c.restore();
  }

  function draw() {
    const { W, H, m, fw, fh } = V;
    ctx.clearRect(0, 0, W, H);
    if (!img) return;
    paint(ctx, $('#bg').value);
    // 바깥은 어둡게
    ctx.fillStyle = 'rgba(10,12,14,.55)';
    ctx.fillRect(0, 0, W, m); ctx.fillRect(0, m + fh, W, m); ctx.fillRect(0, m, m, fh); ctx.fillRect(m + fw, m, m, fh);
    ctx.strokeStyle = '#fff'; ctx.lineWidth = 1.5; ctx.strokeRect(m, m, fw, fh);
    if ($('#guide').checked && !P.custom) {
      const top = m + fh * P.top, c1 = top + fh * P.head[0], c2 = top + fh * P.head[1];
      ctx.save(); ctx.setLineDash([6, 5]); ctx.strokeStyle = 'rgba(255,255,255,.95)'; ctx.lineWidth = 1.2;
      ctx.beginPath(); ctx.moveTo(m + fw / 2, m); ctx.lineTo(m + fw / 2, m + fh); ctx.stroke();
      ctx.strokeStyle = '#ffd34d'; ctx.beginPath(); ctx.moveTo(m, top); ctx.lineTo(m + fw, top); ctx.stroke();
      ctx.restore();
      ctx.fillStyle = 'rgba(255,211,77,.22)'; ctx.fillRect(m, c1, fw, c2 - c1);
      ctx.font = '600 13px "Noto Sans KR",sans-serif'; ctx.fillStyle = '#ffd34d'; ctx.textBaseline = 'bottom';
      ctx.fillText('정수리', m + 6, top - 3); ctx.textBaseline = 'top'; ctx.fillText('턱은 이 띠 안에', m + 6, c1 + 3);
    }
  }

  // 사진 넣기
  TT.dropzone($('#drop'), $('#file'), async files => {
    try {
      img = await TT.loadImg(files[0]);
      const long = Math.max(img.naturalWidth, img.naturalHeight), k = Math.min(1, 2400 / long);
      src = TT.resize(img, Math.round(img.naturalWidth * k), Math.round(img.naturalHeight * k));
      $('#drop').hidden = true; $('#stage').hidden = false; $('#tools').hidden = false; $('#out').hidden = true;
      V.a = 0; $('#rot').value = 0; layout(false);
      enable(true);
    } catch (e) { toast(e.message); }
  });
  function enable(on) { ['#save', '#sheet', '#again'].forEach(s => $(s).disabled = !on); }
  enable(false);
  $('#again').onclick = () => { img = src = null; $('#drop').hidden = false; $('#stage').hidden = true; $('#tools').hidden = true; $('#out').hidden = true; enable(false); };

  // 확대 · 회전
  function syncZoom() { $('#zoom').value = Math.log2(V.s / V.cover).toFixed(3); }
  function zoomAt(f, x, y) {
    const ns = Math.min(V.cover * 8, Math.max(V.cover * .35, V.s * f)); f = ns / V.s;
    V.cx = x + (V.cx - x) * f; V.cy = y + (V.cy - y) * f; V.s = ns; syncZoom(); draw();
  }
  $('#zoom').addEventListener('input', () => zoomAt(V.cover * 2 ** +$('#zoom').value / V.s, V.m + V.fw / 2, V.m + V.fh / 2));
  $('#rot').addEventListener('input', () => { V.a = +$('#rot').value * Math.PI / 180; $('#rotv').textContent = `${$('#rot').value}°`; draw(); });
  $('#guide').addEventListener('change', draw); $('#bg').addEventListener('change', draw);
  $('#fit').onclick = () => { V.s = V.cover; V.cx = V.m + V.fw / 2; V.cy = V.m + V.fh / 2; syncZoom(); draw(); };

  // 끌기 · 두 손가락 확대
  const pts = new Map(); let last = null;
  const pos = e => { const r = cv.getBoundingClientRect(); return { x: (e.clientX - r.left) * V.W / r.width, y: (e.clientY - r.top) * V.H / r.height }; };
  const mid = () => { const a = [...pts.values()]; return { x: (a[0].x + a[1].x) / 2, y: (a[0].y + a[1].y) / 2, d: Math.hypot(a[0].x - a[1].x, a[0].y - a[1].y) }; };
  cv.addEventListener('pointerdown', e => { if (!img) return; cv.setPointerCapture(e.pointerId); pts.set(e.pointerId, pos(e)); last = pts.size === 2 ? mid() : pos(e); });
  cv.addEventListener('pointermove', e => {
    if (!pts.has(e.pointerId)) return; pts.set(e.pointerId, pos(e));
    if (pts.size >= 2) { const n = mid(); V.cx += n.x - last.x; V.cy += n.y - last.y; if (last.d) zoomAt(n.d / last.d, n.x, n.y); last = n; draw(); }
    else { const p = pos(e); V.cx += p.x - last.x; V.cy += p.y - last.y; last = p; draw(); }
  });
  const up = e => { pts.delete(e.pointerId); last = pts.size === 1 ? [...pts.values()][0] : pts.size === 2 ? mid() : null; };
  cv.addEventListener('pointerup', up); cv.addEventListener('pointercancel', up);
  cv.addEventListener('wheel', e => { if (!img) return; e.preventDefault(); const p = pos(e); zoomAt(Math.exp(-e.deltaY * .0015), p.x, p.y); }, { passive: false });
  window.addEventListener('keydown', e => {
    if (!img || /INPUT|SELECT|TEXTAREA/.test(document.activeElement.tagName)) return;
    const d = { ArrowLeft: [-4, 0], ArrowRight: [4, 0], ArrowUp: [0, -4], ArrowDown: [0, 4] }[e.key];
    if (d) { e.preventDefault(); V.cx += d[0]; V.cy += d[1]; draw(); }
    if (e.key === '+' || e.key === '=') zoomAt(1.05, V.m + V.fw / 2, V.m + V.fh / 2);
    if (e.key === '-') zoomAt(1 / 1.05, V.m + V.fw / 2, V.m + V.fh / 2);
  });

  // 결과 만들기
  function render() {
    const z = size(), c = document.createElement('canvas'); c.width = z.pw; c.height = z.ph;
    const x = c.getContext('2d'), k = z.pw / V.fw;
    x.scale(k, k); x.translate(-V.m, -V.m); paint(x, $('#bg').value);
    return { c, z };
  }
  $('#save').onclick = async () => {
    const { c, z } = render(), max = +$('#maxkb').value || 0;
    const r = await TT.fitKB(c, max, { keepSize: true });
    const blob = await TT.setDpi(r.blob, z.dpi);
    TT.download(blob, `증명사진_${z.pw}x${z.ph}.jpg`);
    $('#out').hidden = false;
    $('#out').innerHTML = `<b>저장했어요.</b> ${z.pw}×${z.ph}픽셀 · ${kb(blob.size)} · JPG · ${z.dpi}DPI` +
      (r.over ? `<br><span class="warn">화질을 최대로 낮춰도 ${max}KB를 넘어요. DPI를 낮추거나 크기를 줄여 보세요.</span>` : '');
  };

  // 4×6 인화지 한 장에 여러 장
  $('#sheet').onclick = async () => {
    const { c, z } = render(), dpi = z.dpi, PW = Math.round(6 * dpi), PH = Math.round(4 * dpi);
    const gap = Math.round(.25 / 2.54 * dpi), w = z.pw, h = z.ph;
    const mg = Math.round(.2 / 2.54 * dpi); // 가장자리 2mm는 비워 둠 (인화기가 살짝 잘라도 괜찮게)
    const fit = (A, B) => ({ cols: Math.floor((A - 2 * mg + gap) / (w + gap)), rows: Math.floor((B - 2 * mg + gap) / (h + gap)) });
    const L = fit(PW, PH), Pt = fit(PH, PW), land = L.cols * L.rows >= Pt.cols * Pt.rows;
    const SW = land ? PW : PH, SH = land ? PH : PW, { cols, rows } = land ? L : Pt;
    if (!cols || !rows) { toast('사진이 4×6 인화지보다 커요.'); return; }
    const s = document.createElement('canvas'); s.width = SW; s.height = SH;
    const x = s.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, SW, SH);
    const ox = Math.round((SW - cols * w - (cols - 1) * gap) / 2), oy = Math.round((SH - rows * h - (rows - 1) * gap) / 2);
    x.strokeStyle = '#c9c9c9'; x.lineWidth = 1;
    for (let r = 0; r < rows; r++) for (let q = 0; q < cols; q++) {
      const px = ox + q * (w + gap), py = oy + r * (h + gap);
      x.drawImage(c, px, py); x.strokeRect(px - .5, py - .5, w + 1, h + 1);
    }
    const blob = await TT.setDpi(await TT.toBlob(s, 'image/jpeg', .95), dpi);
    TT.download(blob, `인화용_4x6_${cols * rows}장.jpg`);
    $('#out').hidden = false;
    $('#out').innerHTML = `<b>인화용 한 장을 저장했어요.</b> 4×6인치(10×15cm) 한 장에 ${cols * rows}장. 편의점·사진관 인화기에서 <b>4×6(4R) 크기, "여백 없이 맞춤" 끄고</b> 뽑은 뒤 회색 선을 따라 자르세요.`;
  };

  layout(false);
})();
