/* Ready2Send — PDF 합치기 · 나누기 · 쪽 정리 (pdf-lib, MIT) */
(function () {
  const { $, toast, kb, esc } = TT;
  const docs = [], pages = []; // pages: {d: docIndex, i: pageIndex, rot}
  const thumbs = {}; // 'd:i' → 쪽 미리보기 (pdf.js로 그려요)
  const PJ = window.pdfjsLib;
  if (PJ) PJ.GlobalWorkerOptions.workerSrc = 'js/vendor/pdfjs/pdf.worker.min.js';
  let redraw = 0;
  const later = () => { clearTimeout(redraw); redraw = setTimeout(show, 120); };
  async function drawThumbs(d) {
    const pj = docs[d].pj; if (!pj) return;
    for (let i = 0; i < pj.numPages; i++) {
      try {
        const pg = await pj.getPage(i + 1), v1 = pg.getViewport({ scale: 1 }), vp = pg.getViewport({ scale: 120 / v1.width });
        const c = document.createElement('canvas'); c.width = Math.ceil(vp.width); c.height = Math.ceil(vp.height);
        await pg.render({ canvasContext: c.getContext('2d'), viewport: vp }).promise;
        thumbs[`${d}:${i}`] = c.toDataURL('image/jpeg', .7); later();
      } catch (e) { }
    }
  }
  const list = $('#list');

  function show() {
    list.innerHTML = pages.map((p, k) => `<div class="item" style="grid-template-columns:48px minmax(0,1fr) auto">
      <div style="width:48px;height:60px;border:1px solid var(--line);border-radius:6px;display:grid;place-items:center;font-size:12px;background:var(--card);overflow:hidden;transform:rotate(${p.rot}deg)">${thumbs[`${p.d}:${p.i}`] ? `<img src="${thumbs[`${p.d}:${p.i}`]}" alt="${p.i + 1}쪽" style="width:100%;height:100%;object-fit:contain;background:#fff">` : `${p.i + 1}쪽`}</div>
      <div><div class="nm">${k + 1}. ${esc(docs[p.d].name)}</div><div class="sz">원래 ${p.i + 1}쪽${p.rot ? ` · ${p.rot}° 돌림` : ''}</div></div>
      <div class="act"><button type="button" class="ib" data-a="up" data-k="${k}" aria-label="위로" title="앞으로"${k ? '' : ' disabled'}>↑</button>
      <button type="button" class="ib" data-a="down" data-k="${k}" aria-label="아래로" title="뒤로"${k < pages.length - 1 ? '' : ' disabled'}>↓</button>
      <button type="button" class="ib" data-a="rot" data-k="${k}" aria-label="돌리기" title="오른쪽으로 돌리기">↻</button>
      <button type="button" class="ib" data-a="del" data-k="${k}" aria-label="빼기" title="이 쪽 빼기">✕</button></div></div>`).join('');
    $('#sum').textContent = docs.length ? `PDF ${docs.length}개 · 모두 ${pages.length}쪽` : '';
    ['#merge', '#split', '#range'].forEach(s => $(s).disabled = !pages.length);
    if ($('#rotall')) $('#rotall').disabled = !pages.length;
  }
  list.addEventListener('click', e => {
    const b = e.target.closest('[data-a]'); if (!b) return; const k = +b.dataset.k;
    if (b.dataset.a === 'up' && k) [pages[k - 1], pages[k]] = [pages[k], pages[k - 1]];
    if (b.dataset.a === 'down' && k < pages.length - 1) [pages[k + 1], pages[k]] = [pages[k], pages[k + 1]];
    if (b.dataset.a === 'rot') pages[k].rot = (pages[k].rot + 90) % 360;
    if (b.dataset.a === 'del') pages.splice(k, 1);
    show();
  });

  const zone = $('#drop'), input = $('#file');
  const take = async files => {
    for (const f of files) {
      if (!/pdf$/i.test(f.type) && !/\.pdf$/i.test(f.name)) { toast(`${f.name}: PDF 파일이 아니에요.`); continue; }
      try {
        const bytes = new Uint8Array(await f.arrayBuffer()), doc = await PDFLib.PDFDocument.load(bytes, { ignoreEncryption: false });
        const d = docs.push({ name: f.name, doc, size: f.size }) - 1;
        doc.getPages().forEach((_, i) => pages.push({ d, i, rot: 0 }));
        if (PJ) PJ.getDocument({ data: bytes.slice() }).promise.then(pj => { docs[d].pj = pj; drawThumbs(d); }).catch(() => { }); // 미리보기는 기다리지 않아요
      } catch (e) { toast(/encrypt/i.test(e.message) ? `${f.name}: 비밀번호가 걸린 PDF는 열 수 없어요.` : `${f.name}: 이 PDF를 읽지 못했어요.`); }
    }
    show();
  };
  zone.addEventListener('click', () => input.click());
  zone.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); input.click(); } });
  input.addEventListener('change', () => { take([...input.files]); input.value = ''; });
  ['dragenter', 'dragover'].forEach(t => zone.addEventListener(t, e => { e.preventDefault(); zone.classList.add('over'); }));
  ['dragleave', 'drop'].forEach(t => zone.addEventListener(t, e => { e.preventDefault(); zone.classList.remove('over'); }));
  zone.addEventListener('drop', e => take([...e.dataTransfer.files]));

  async function build(sel) {
    const out = await PDFLib.PDFDocument.create(), byDoc = new Map();
    for (const p of sel) { if (!byDoc.has(p.d)) byDoc.set(p.d, []); byDoc.get(p.d).push(p.i); }
    const copied = new Map();
    for (const [d, idx] of byDoc) { const uniq = [...new Set(idx)], cps = await out.copyPages(docs[d].doc, uniq); uniq.forEach((i, k) => copied.set(`${d}:${i}`, cps[k])); }
    const used = new Set();
    for (const p of sel) {
      let pg = copied.get(`${p.d}:${p.i}`);
      if (used.has(pg)) pg = (await out.copyPages(docs[p.d].doc, [p.i]))[0]; // 같은 쪽을 두 번 넣을 때
      used.add(pg); out.addPage(pg);
      if (p.rot) pg.setRotation(PDFLib.degrees((pg.getRotation().angle + p.rot) % 360));
    }
    return new Blob([await out.save()], { type: 'application/pdf' });
  }
  const base = () => ($('#pname').value.trim() || (docs.length === 1 ? docs[0].name.replace(/\.pdf$/i, '') : '합친문서')).replace(/[\\/:*?"<>|]/g, '');
  async function busy(btn, fn) { const t = btn.textContent; btn.disabled = true; btn.textContent = '만드는 중…'; try { await fn(); } catch (e) { console.error(e); toast('PDF를 만들지 못했어요.'); } btn.disabled = false; btn.textContent = t; }

  $('#merge').onclick = () => busy($('#merge'), async () => {
    const b = await build(pages); TT.download(b, `${base()}.pdf`);
    $('#out').hidden = false; $('#out').innerHTML = `<b>PDF 하나로 만들었어요.</b> ${pages.length}쪽 · ${kb(b.size)}`;
  });
  $('#split').onclick = () => busy($('#split'), async () => {
    const files = []; for (let k = 0; k < pages.length; k++) files.push({ name: `${base()}_${String(k + 1).padStart(3, '0')}.pdf`, blob: await build([pages[k]]) });
    TT.download(await TT.zip(files), `${base()}_쪽별_${files.length}개.zip`);
    $('#out').hidden = false; $('#out').innerHTML = `<b>${files.length}개로 나눴어요.</b> zip 하나에 들어 있어요.`;
  });
  $('#range').onclick = () => busy($('#range'), async () => {
    const txt = $('#rng').value.replace(/\s/g, ''), sel = [];
    if (!/^(\d+(-\d+)?)(,\d+(-\d+)?)*$/.test(txt)) { toast('예: 1-3,5,8 처럼 넣어 주세요.'); return; }
    for (const part of txt.split(',')) { const [a, b] = part.split('-').map(Number), e = part.endsWith('-') ? pages.length : b || a; for (let k = Math.min(a, e); k <= Math.max(a, e); k++) if (pages[k - 1]) sel.push(pages[k - 1]); }
    if (!sel.length) { toast('그 범위에 쪽이 없어요.'); return; }
    const b = await build(sel); TT.download(b, `${base()}_${txt}.pdf`);
    $('#out').hidden = false; $('#out').innerHTML = `<b>${sel.length}쪽만 뽑았어요.</b> ${kb(b.size)}`;
  });
  if ($('#rotall')) $('#rotall').onclick = () => { pages.forEach(p => p.rot = (p.rot + 90) % 360); show(); };
  show();
})();
