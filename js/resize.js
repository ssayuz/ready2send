/* Ready2Send — 사진 크기·형식 바꾸기 (여러 장) */
(function () {
  const { $, toast, kb, esc } = TT;
  const items = [], list = $('#list');
  const EXT = { 'image/jpeg': 'jpg', 'image/png': 'png', 'image/webp': 'webp' };

  const mode = () => $('#mode').value;
  $('#mode').addEventListener('change', () => {
    const m = mode(); $('#pw').hidden = m === 'pct'; $('#ph').hidden = m === 'w' || m === 'pct'; $('#pp').hidden = m !== 'pct'; $('#fitw').hidden = m !== 'wh';
  });
  $('#fmt').addEventListener('change', () => { $('#qw').hidden = $('#fmt').value === 'image/png'; });

  function target(iw, ih) {
    const m = mode(), W = Math.max(1, +$('#w').value || 1), H = Math.max(1, +$('#h').value || 1);
    if (m === 'pct') { const k = Math.max(1, +$('#pct').value || 100) / 100; return { w: Math.round(iw * k), h: Math.round(ih * k) }; }
    if (m === 'w') return { w: W, h: Math.round(ih * W / iw) };
    if (m === 'long') { const k = W / Math.max(iw, ih); return { w: Math.round(iw * k), h: Math.round(ih * k) }; }
    return { w: W, h: H, fit: $('#fit').value };
  }
  async function run(it) {
    const iw = it.img.naturalWidth, ih = it.img.naturalHeight, t = target(iw, ih), type = $('#fmt').value;
    if (t.w * t.h > 60e6) { it.err = '너무 커요'; return; }
    let c;
    if (t.fit) {
      c = document.createElement('canvas'); c.width = t.w; c.height = t.h; const x = c.getContext('2d'); x.imageSmoothingQuality = 'high';
      if (t.fit === 'cover') { const k = Math.max(t.w / iw, t.h / ih), sw = t.w / k, sh = t.h / k; x.drawImage(TT.resize(it.img, Math.round(iw * k) || 1, Math.round(ih * k) || 1), (iw - sw) / 2 * k, (ih - sh) / 2 * k, t.w, t.h, 0, 0, t.w, t.h); }
      else if (t.fit === 'contain') { const k = Math.min(t.w / iw, t.h / ih), dw = Math.round(iw * k), dh = Math.round(ih * k); if (type === 'image/jpeg' || $('#padw').checked) { x.fillStyle = '#fff'; x.fillRect(0, 0, t.w, t.h); } x.drawImage(TT.resize(it.img, dw || 1, dh || 1), (t.w - dw) / 2, (t.h - dh) / 2); }
      else x.drawImage(TT.resize(it.img, t.w, t.h), 0, 0);
    } else c = TT.resize(it.img, t.w, t.h);
    if (type === 'image/jpeg') { const x = c.getContext('2d'); x.globalCompositeOperation = 'destination-over'; x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); }
    it.blob = await TT.toBlob(c, type, +$('#q').value / 100); it.w = c.width; it.h = c.height; it.err = null;
    if (it.url) URL.revokeObjectURL(it.url); it.url = URL.createObjectURL(it.blob);
  }
  const outName = it => `${TT.base(it.file.name)}_${it.w}x${it.h}.${EXT[$('#fmt').value]}`;
  function show() {
    list.innerHTML = items.map((it, i) => `<div class="item"><img src="${it.thumb}" alt="">
      <div><div class="nm">${esc(it.file.name)}</div><div class="sz">${it.img.naturalWidth}×${it.img.naturalHeight} · ${kb(it.file.size)} → ${it.err ? `<span class="warn">${it.err}</span>` : it.blob ? `<b style="color:var(--ok)">${it.w}×${it.h} · ${kb(it.blob.size)}</b>` : '바꾸는 중…'}</div></div>
      <div class="act">${it.blob ? `<a class="ib" href="${it.url}" download="${esc(outName(it))}" title="저장" aria-label="저장">↓</a>` : ''}<button type="button" class="ib" data-del="${i}" aria-label="빼기" title="빼기">✕</button></div></div>`).join('');
    $('#all').disabled = !items.some(x => x.blob); $('#redo').disabled = !items.length;
  }
  list.addEventListener('click', e => { const d = e.target.closest('[data-del]'); if (d) { items.splice(+d.dataset.del, 1); show(); } });
  TT.dropzone($('#drop'), $('#file'), async files => {
    for (const f of files) {
      try { const img = await TT.loadImg(f), t = TT.resize(img, 112, Math.max(1, Math.round(112 * img.naturalHeight / img.naturalWidth))); const it = { file: f, img, thumb: t.toDataURL('image/jpeg', .7) }; items.push(it); show(); await run(it); show(); }
      catch (e) { toast(`${f.name}: ${e.message}`); }
    }
  });
  $('#redo').onclick = async () => { items.forEach(it => it.blob = null); show(); for (const it of items) { await run(it); show(); } };
  $('#all').onclick = async () => {
    const done = items.filter(x => x.blob); if (done.length === 1) return TT.download(done[0].blob, outName(done[0]));
    TT.download(await TT.zip(done.map(it => ({ name: outName(it), blob: it.blob }))), `크기변경_${done.length}장.zip`);
  };
  $('#q').addEventListener('input', () => $('#qv').textContent = $('#q').value);
  show();
})();
