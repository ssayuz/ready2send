/* Ready2Send — 사진 여러 장을 PDF 하나로 */
(function () {
  const { $, toast, kb, esc } = TT;
  const items = []; // {file, img, rot, thumb}
  const list = $('#list');

  function show() {
    list.innerHTML = items.map((it, i) => `<div class="item"><img src="${it.thumb}" alt="" style="transform:rotate(${it.rot}deg)">
      <div><div class="nm">${i + 1}. ${esc(it.file.name)}</div><div class="sz">${it.img.naturalWidth}×${it.img.naturalHeight}</div></div>
      <div class="act"><button type="button" class="ib" data-a="up" data-i="${i}" aria-label="위로" title="위로"${i ? '' : ' disabled'}>↑</button>
      <button type="button" class="ib" data-a="rot" data-i="${i}" aria-label="돌리기" title="오른쪽으로 돌리기">↻</button>
      <button type="button" class="ib" data-a="del" data-i="${i}" aria-label="빼기" title="빼기">✕</button></div></div>`).join('');
    $('#make').disabled = !items.length;
    $('#sum').textContent = items.length ? `사진 ${items.length}장 → ${pageCount()}쪽` : '';
  }
  const pageCount = () => $('#per').value === '2' && $('#page').value === 'a4' ? Math.ceil(items.length / 2) : items.length;
  ['#per', '#page'].forEach(s => $(s).addEventListener('change', show));
  list.addEventListener('click', e => {
    const b = e.target.closest('[data-a]'); if (!b) return; const i = +b.dataset.i;
    if (b.dataset.a === 'up' && i) [items[i - 1], items[i]] = [items[i], items[i - 1]];
    if (b.dataset.a === 'rot') items[i].rot = (items[i].rot + 90) % 360;
    if (b.dataset.a === 'del') items.splice(i, 1);
    show();
  });
  TT.dropzone($('#drop'), $('#file'), async files => {
    for (const f of files) {
      try { const img = await TT.loadImg(f), t = TT.resize(img, 112, Math.max(1, Math.round(112 * img.naturalHeight / img.naturalWidth))); items.push({ file: f, img, rot: 0, thumb: t.toDataURL('image/jpeg', .7) }); }
      catch (e) { toast(`${f.name}: ${e.message}`); }
    }
    show();
  });

  // 사진 → JPEG 바이트 (회전 반영)
  async function jpeg(it, long, q) {
    const iw = it.img.naturalWidth, ih = it.img.naturalHeight, k = Math.min(1, long / Math.max(iw, ih));
    const base = TT.resize(it.img, Math.max(1, Math.round(iw * k)), Math.max(1, Math.round(ih * k)));
    const side = it.rot % 180 !== 0, c = document.createElement('canvas');
    c.width = side ? base.height : base.width; c.height = side ? base.width : base.height;
    const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height);
    x.translate(c.width / 2, c.height / 2); x.rotate(it.rot * Math.PI / 180); x.drawImage(base, -base.width / 2, -base.height / 2);
    const b = await TT.toBlob(c, 'image/jpeg', q);
    return { bytes: new Uint8Array(await b.arrayBuffer()), w: c.width, h: c.height };
  }

  // 아주 작은 PDF 작성기
  function buildPdf(pages) { // pages: [{W,H,draws:[{img, x,y,w,h}]}], img: {bytes,w,h,id}
    const enc = new TextEncoder(), chunks = [], offs = []; let pos = 0;
    const put = d => { const b = typeof d === 'string' ? enc.encode(d) : d; chunks.push(b); pos += b.length; };
    const imgs = [...new Set(pages.flatMap(p => p.draws.map(d => d.img)))];
    let n = 3; imgs.forEach(im => im.no = n++);
    pages.forEach(p => { p.no = n++; p.cno = n++; });
    put('%PDF-1.4\n'); put(new Uint8Array([37, 226, 227, 207, 211, 10]));
    const obj = (no, body, stream) => {
      offs[no] = pos; put(`${no} 0 obj\n${body}\n`);
      if (stream) { put('stream\n'); put(stream); put('\nendstream\n'); }
      put('endobj\n');
    };
    obj(1, '<< /Type /Catalog /Pages 2 0 R >>');
    obj(2, `<< /Type /Pages /Kids [${pages.map(p => `${p.no} 0 R`).join(' ')}] /Count ${pages.length} >>`);
    imgs.forEach(im => obj(im.no, `<< /Type /XObject /Subtype /Image /Width ${im.w} /Height ${im.h} /ColorSpace /DeviceRGB /BitsPerComponent 8 /Filter /DCTDecode /Length ${im.bytes.length} >>`, im.bytes));
    const f = v => (+v.toFixed(2)).toString();
    pages.forEach(p => {
      const cs = enc.encode(p.draws.map(d => `q ${f(d.w)} 0 0 ${f(d.h)} ${f(d.x)} ${f(d.y)} cm /I${d.img.no} Do Q`).join('\n'));
      const res = p.draws.map(d => `/I${d.img.no} ${d.img.no} 0 R`);
      obj(p.no, `<< /Type /Page /Parent 2 0 R /MediaBox [0 0 ${f(p.W)} ${f(p.H)}] /Resources << /XObject << ${[...new Set(res)].join(' ')} >> >> /Contents ${p.cno} 0 R >>`);
      obj(p.cno, `<< /Length ${cs.length} >>`, cs);
    });
    const xref = pos, total = n;
    put(`xref\n0 ${total}\n0000000000 65535 f \n`);
    for (let i = 1; i < total; i++) put(`${String(offs[i]).padStart(10, '0')} 00000 n \n`);
    put(`trailer\n<< /Size ${total} /Root 1 0 R >>\nstartxref\n${xref}\n%%EOF\n`);
    return new Blob(chunks, { type: 'application/pdf' });
  }

  const A4 = [595.28, 841.89];
  function contain(im, x, y, w, h) { const k = Math.min(w / im.w, h / im.h), dw = im.w * k, dh = im.h * k; return { img: im, x: x + (w - dw) / 2, y: y + (h - dh) / 2, w: dw, h: dh }; }

  $('#make').onclick = async () => {
    const btn = $('#make'); btn.disabled = true; btn.textContent = '만드는 중…';
    try {
      const hi = $('#q').value === 'hi', long = hi ? 2480 : 1600, q = hi ? .9 : .82, m = +$('#margin').value;
      const ims = []; for (const it of items) ims.push(await jpeg(it, long, q));
      const pages = [];
      if ($('#page').value === 'fit') ims.forEach(im => { const k = A4[1] / Math.max(im.w, im.h); pages.push({ W: im.w * k, H: im.h * k, draws: [{ img: im, x: 0, y: 0, w: im.w * k, h: im.h * k }] }); });
      else if ($('#per').value === '2') for (let i = 0; i < ims.length; i += 2) {
        const [W, H] = A4, slotH = (H - 3 * m) / 2, d = [contain(ims[i], m, m + slotH + m, W - 2 * m, slotH)];
        if (ims[i + 1]) d.push(contain(ims[i + 1], m, m, W - 2 * m, slotH));
        pages.push({ W, H, draws: d });
      }
      else ims.forEach(im => { const [W, H] = im.w > im.h ? [A4[1], A4[0]] : A4; pages.push({ W, H, draws: [contain(im, m, m, W - 2 * m, H - 2 * m)] }); });
      const pdf = buildPdf(pages), name = ($('#pname').value.trim() || '사진모음').replace(/[\\/:*?"<>|]/g, '');
      TT.download(pdf, `${name}.pdf`);
      $('#out').hidden = false; $('#out').innerHTML = `<b>PDF를 저장했어요.</b> ${pages.length}쪽 · ${kb(pdf.size)}`;
    } catch (e) { toast('PDF를 만들지 못했어요. 사진 수를 줄여 보세요.'); console.error(e); }
    btn.disabled = false; btn.textContent = 'PDF 만들기';
  };
  show();
})();
