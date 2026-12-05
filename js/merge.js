/* Ready2Send — 사진 이어붙이기 (세로 · 가로 · 바둑판) */
(function () {
  const { $, toast, kb, esc } = TT;
  const items = [], list = $('#list'), pv = $('#pv');
  let out = null;

  function show() {
    list.innerHTML = items.map((it, i) => `<div class="item"><img src="${it.thumb}" alt="">
      <div><div class="nm">${i + 1}. ${esc(it.file.name)}</div><div class="sz">${it.img.naturalWidth}×${it.img.naturalHeight}</div></div>
      <div class="act"><button type="button" class="ib" data-a="up" data-i="${i}" aria-label="위로" title="앞으로"${i ? '' : ' disabled'}>↑</button>
      <button type="button" class="ib" data-a="del" data-i="${i}" aria-label="빼기" title="빼기">✕</button></div></div>`).join('');
    render();
  }
  list.addEventListener('click', e => {
    const b = e.target.closest('[data-a]'); if (!b) return; const i = +b.dataset.i;
    if (b.dataset.a === 'up' && i) [items[i - 1], items[i]] = [items[i], items[i - 1]];
    if (b.dataset.a === 'del') items.splice(i, 1); show();
  });
  TT.dropzone($('#drop'), $('#file'), async files => {
    for (const f of files) {
      try { const img = await TT.loadImg(f), t = TT.resize(img, 112, Math.max(1, Math.round(112 * img.naturalHeight / img.naturalWidth))); items.push({ file: f, img, thumb: t.toDataURL('image/jpeg', .7) }); }
      catch (e) { toast(`${f.name}: ${e.message}`); }
    }
    show();
  });
  $('#dir').addEventListener('click', e => {
    const b = e.target.closest('.chip'); if (!b) return;
    $('#dir').querySelectorAll('.chip').forEach(c => c.setAttribute('aria-pressed', c === b)); $('#colsw').hidden = b.dataset.v !== 'grid'; render();
  });
  ['#size', '#gap', '#bg', '#cols'].forEach(s => $(s).addEventListener('input', render));
  const dir = () => $('#dir').querySelector('[aria-pressed=true]').dataset.v;

  function render() {
    const n = items.length; ['#save', '#saveP'].forEach(s => $(s).disabled = !n);
    if (!n) { $('#pvw').hidden = true; out = null; return; }
    const D = dir(), S = +$('#size').value, gap = +$('#gap').value, bg = $('#bg').value;
    const dims = items.map(it => ({ w: it.img.naturalWidth, h: it.img.naturalHeight }));
    let W, H, place = [];
    if (D === 'v') {
      W = S; let y = 0; dims.forEach(d => { const h = Math.round(d.h * S / d.w); place.push([0, y, S, h]); y += h + gap; }); H = y - gap;
    } else if (D === 'h') {
      const hh = Math.round(S * .75); let x = 0; dims.forEach(d => { const w = Math.round(d.w * hh / d.h); place.push([x, 0, w, hh]); x += w + gap; }); W = x - gap; H = hh;
    } else {
      const cols = Math.min(n, +$('#cols').value), cw = Math.floor((S - gap * (cols - 1)) / cols), ch = cw; // 정사각 칸에 꽉 채우기
      dims.forEach((d, i) => place.push([(i % cols) * (cw + gap), Math.floor(i / cols) * (ch + gap), cw, ch, true]));
      W = S; H = Math.ceil(n / cols) * (ch + gap) - gap;
    }
    const lim = 12000; if (W > lim || H > lim) { const k = lim / Math.max(W, H); W = Math.round(W * k); H = Math.round(H * k); place = place.map(([x, y, w, h, c]) => [x * k, y * k, w * k, h * k, c]); }
    const c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d');
    x.fillStyle = bg; x.fillRect(0, 0, W, H); x.imageSmoothingQuality = 'high';
    place.forEach(([px, py, pw, ph, crop], i) => {
      const im = items[i].img, iw = im.naturalWidth, ih = im.naturalHeight;
      if (crop) { const k = Math.max(pw / iw, ph / ih), sw = pw / k, sh = ph / k; x.drawImage(im, (iw - sw) / 2, (ih - sh) / 2, sw, sh, px, py, pw, ph); }
      else x.drawImage(TT.resize(im, Math.max(1, Math.round(pw)), Math.max(1, Math.round(ph))), px, py);
    });
    out = c;
    const k = Math.min(1, 900 / Math.max(W, H)); pv.width = Math.max(1, Math.round(W * k)); pv.height = Math.max(1, Math.round(H * k));
    const pctx = pv.getContext('2d'); pctx.imageSmoothingQuality = 'high'; pctx.drawImage(c, 0, 0, pv.width, pv.height);
    $('#pvw').hidden = false; $('#pinfo').textContent = `${W}×${H}픽셀 · ${n}장`;
  }
  async function save(type) {
    if (!out) return; const blob = await TT.toBlob(out, type, .9), ext = type === 'image/png' ? 'png' : 'jpg';
    TT.download(blob, `이어붙이기_${items.length}장.${ext}`);
    $('#out').hidden = false; $('#out').innerHTML = `<b>저장했어요.</b> ${out.width}×${out.height} · ${kb(blob.size)}`;
  }
  $('#save').onclick = () => save('image/jpeg'); $('#saveP').onclick = () => save('image/png');
  show();
})();
