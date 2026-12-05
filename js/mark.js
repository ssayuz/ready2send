/* Ready2Send — 워터마크 한 번에 넣기 (글자 · 로고) */
(function () {
  const { $, toast, kb, esc } = TT;
  const items = [], list = $('#list'), pv = $('#pv'), pctx = pv.getContext('2d');
  let logo = null, pos = 'br';

  const pick = b => { pos = b.dataset.p || 'tile'; [...$('#posg').querySelectorAll('button'), $('#tileBtn')].forEach(c => c.setAttribute('aria-pressed', c === b)); preview(); };
  $('#posg').addEventListener('click', e => { const b = e.target.closest('button'); if (b) pick(b); });
  $('#tileBtn').addEventListener('click', () => pick($('#tileBtn')));
  ['#txt', '#size', '#op', '#col', '#shadow', '#fmt'].forEach(s => $(s).addEventListener('input', preview));
  $('#logoBtn').onclick = () => $('#logoFile').click();
  $('#logoFile').addEventListener('change', async () => {
    const f = $('#logoFile').files[0]; $('#logoFile').value = ''; if (!f) return;
    try { logo = await TT.loadImg(f); $('#logoName').textContent = f.name; $('#logoClear').hidden = false; preview(); } catch (e) { toast(e.message); }
  });
  $('#logoClear').onclick = () => { logo = null; $('#logoName').textContent = '없음'; $('#logoClear').hidden = true; preview(); };

  function stamp(x, W, H) {
    const text = $('#txt').value.trim(), size = +$('#size').value / 100, op = +$('#op').value, col = $('#col').value, m = Math.round(Math.min(W, H) * .03);
    if (!text && !logo) return;
    x.save(); x.globalAlpha = op;
    // 표시할 덩어리(로고 + 글자) 크기
    const fs = Math.max(10, Math.round(Math.min(W, H) * size * .45));
    x.font = `700 ${fs}px "Noto Sans KR",sans-serif`; x.textBaseline = 'middle';
    const tw = text ? x.measureText(text).width : 0;
    const lh = logo ? fs * 1.6 : 0, lw = logo ? logo.naturalWidth * lh / logo.naturalHeight : 0, gap = logo && text ? fs * .4 : 0;
    const bw = lw + gap + tw, bh = Math.max(lh, fs * 1.2);
    const one = (cx, cy) => {
      if (logo) x.drawImage(logo, cx, cy + (bh - lh) / 2, lw, lh);
      if (text) {
        if ($('#shadow').checked) { x.shadowColor = col === '#ffffff' ? 'rgba(0,0,0,.55)' : 'rgba(255,255,255,.6)'; x.shadowBlur = fs * .25; }
        x.fillStyle = col; x.fillText(text, cx + lw + gap, cy + bh / 2); x.shadowBlur = 0;
      }
    };
    if (pos === 'tile') {
      x.translate(W / 2, H / 2); x.rotate(-Math.PI / 8); const R = Math.hypot(W, H), sx = bw + fs * 3, sy = bh + fs * 2.5;
      for (let yy = -R, row = 0; yy < R; yy += sy, row++) for (let xx = -R + (row % 2 ? sx / 2 : 0); xx < R; xx += sx) one(xx, yy);
    } else {
      const col3 = { l: m, c: (W - bw) / 2, r: W - bw - m }[pos[1]], row3 = { t: m, m: (H - bh) / 2, b: H - bh - m }[pos[0]];
      one(col3, row3);
    }
    x.restore();
  }
  function preview() {
    const it = items[0]; $('#pvw').hidden = !it; ['#all'].forEach(s => $(s).disabled = !items.length); if (!it) return;
    const k = Math.min(1, 900 / Math.max(it.img.naturalWidth, it.img.naturalHeight)), W = Math.round(it.img.naturalWidth * k), H = Math.round(it.img.naturalHeight * k);
    pv.width = W; pv.height = H; pctx.drawImage(it.img, 0, 0, W, H); stamp(pctx, W, H);
  }
  function show() {
    list.innerHTML = items.map((it, i) => `<div class="item"><img src="${it.thumb}" alt=""><div><div class="nm">${esc(it.file.name)}</div><div class="sz">${it.img.naturalWidth}×${it.img.naturalHeight}</div></div>
      <div class="act"><button type="button" class="ib" data-del="${i}" aria-label="빼기" title="빼기">✕</button></div></div>`).join('');
    preview();
  }
  list.addEventListener('click', e => { const d = e.target.closest('[data-del]'); if (d) { items.splice(+d.dataset.del, 1); show(); } });
  TT.dropzone($('#drop'), $('#file'), async files => {
    for (const f of files) {
      try { const img = await TT.loadImg(f), t = TT.resize(img, 112, Math.max(1, Math.round(112 * img.naturalHeight / img.naturalWidth))); items.push({ file: f, img, thumb: t.toDataURL('image/jpeg', .7) }); }
      catch (e) { toast(`${f.name}: ${e.message}`); }
    }
    show();
  });
  const EXT = { 'image/jpeg': 'jpg', 'image/png': 'png', 'image/webp': 'webp' };
  $('#all').onclick = async () => {
    const btn = $('#all'); btn.disabled = true; btn.textContent = '넣는 중…';
    const type = $('#fmt').value, out = [];
    for (const it of items) {
      const W = it.img.naturalWidth, H = it.img.naturalHeight, c = document.createElement('canvas'); c.width = W; c.height = H;
      const x = c.getContext('2d'); if (type === 'image/jpeg') { x.fillStyle = '#fff'; x.fillRect(0, 0, W, H); }
      x.drawImage(it.img, 0, 0); stamp(x, W, H);
      out.push({ name: `${TT.base(it.file.name)}_워터마크.${EXT[type]}`, blob: await TT.toBlob(c, type, .92) });
    }
    if (out.length === 1) TT.download(out[0].blob, out[0].name); else TT.download(await TT.zip(out), `워터마크_${out.length}장.zip`);
    $('#out').hidden = false; $('#out').innerHTML = `<b>${out.length}장에 넣었어요.</b> 모두 ${kb(out.reduce((s, o) => s + o.blob.size, 0))}`;
    btn.disabled = false; btn.textContent = '모두 넣고 저장';
  };
  show();
})();
