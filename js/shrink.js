/* Ready2Send — 사진 용량 줄이기 (여러 장 한 번에) */
(function () {
  const { $, toast, kb, esc } = TT;
  const items = []; // {file, img, blob, w, h, url, thumb}
  const list = $('#list');

  function opts() { return { maxKB: +$('#kbv').value || 0, long: +$('#pxv').value || 0, type: $('#fmt').value }; }

  async function run(it) {
    const o = opts(), iw = it.img.naturalWidth, ih = it.img.naturalHeight;
    const k = o.long ? Math.min(1, o.long / Math.max(iw, ih)) : 1;
    const c = TT.resize(it.img, Math.max(1, Math.round(iw * k)), Math.max(1, Math.round(ih * k)));
    if (o.type === 'image/jpeg') { const x = c.getContext('2d'); x.globalCompositeOperation = 'destination-over'; x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); }
    const r = await TT.fitKB(c, o.maxKB, { type: o.type });
    it.blob = r.blob; it.w = r.w; it.h = r.h; it.over = r.over;
    if (it.url) URL.revokeObjectURL(it.url); it.url = URL.createObjectURL(r.blob);
  }
  const ext = t => t === 'image/webp' ? 'webp' : 'jpg';
  const outName = it => `${TT.base(it.file.name)}_작게.${ext(opts().type)}`;

  function show() {
    list.innerHTML = items.map((it, i) => {
      const save = it.blob ? Math.round((1 - it.blob.size / it.file.size) * 100) : 0;
      return `<div class="item"><img src="${it.thumb}" alt="">
        <div><div class="nm">${esc(it.file.name)}</div>
        <div class="sz">${it.blob ? `${kb(it.file.size)} → <b style="color:var(--ok)">${kb(it.blob.size)}</b> · ${it.w}×${it.h}${save > 0 ? ` · ${save}% 줄임` : ''}${it.over ? ' · <span class="warn">목표보다 커요</span>' : ''}` : '줄이는 중…'}</div></div>
        <div class="act">${it.blob ? `<a class="ib" href="${it.url}" download="${esc(outName(it))}" title="저장" aria-label="저장">↓</a>` : ''}<button type="button" class="ib" data-del="${i}" title="빼기" aria-label="빼기">✕</button></div></div>`;
    }).join('');
    const done = items.filter(x => x.blob);
    $('#all').disabled = done.length < 1; $('#redo').disabled = !items.length;
    const a = items.reduce((s, x) => s + x.file.size, 0), b = done.reduce((s, x) => s + x.blob.size, 0);
    $('#sum').textContent = items.length ? `${items.length}장 · ${kb(a)} → ${kb(b)}` : '';
  }
  list.addEventListener('click', e => { const d = e.target.closest('[data-del]'); if (!d) return; const it = items.splice(+d.dataset.del, 1)[0]; if (it.url) URL.revokeObjectURL(it.url); show(); });

  TT.dropzone($('#drop'), $('#file'), async files => {
    for (const f of files) {
      try {
        const img = await TT.loadImg(f), t = TT.resize(img, 112, Math.max(1, Math.round(112 * img.naturalHeight / img.naturalWidth)));
        const it = { file: f, img, thumb: t.toDataURL('image/jpeg', .7) }; items.push(it); show();
        await run(it); show();
      } catch (e) { toast(`${f.name}: ${e.message}`); }
    }
  });
  $('#redo').onclick = async () => { $('#redo').disabled = true; for (const it of items) { it.blob = null; } show(); for (const it of items) { await run(it); show(); } };
  $('#all').onclick = async () => {
    const done = items.filter(x => x.blob);
    if (done.length === 1) return TT.download(done[0].blob, outName(done[0]));
    TT.download(await TT.zip(done.map(it => ({ name: outName(it), blob: it.blob }))), `작게_${done.length}장.zip`);
  };
  $('#presetKB').addEventListener('click', e => {
    const b = e.target.closest('.chip'); if (!b) return;
    $('#kbv').value = b.dataset.kb; $('#pxv').value = b.dataset.px;
    $('#presetKB').querySelectorAll('.chip').forEach(c => c.setAttribute('aria-pressed', c === b));
  });
  show();
})();
