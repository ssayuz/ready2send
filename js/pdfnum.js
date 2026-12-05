/* Ready2Send — PDF 쪽 번호 넣기 (pdf-lib, 기기 안에서) */
(function () {
  const { $, toast, kb } = TT;
  let file = null, bytes = null, count = 0;
  const zone = $('#drop'), inp = $('#file');
  const take = async list => {
    const f = [...list].find(x => /pdf$/i.test(x.type) || /\.pdf$/i.test(x.name)); if (!f) { toast('PDF 파일을 넣어 주세요.'); return; }
    try { bytes = new Uint8Array(await f.arrayBuffer()); const doc = await PDFLib.PDFDocument.load(bytes); count = doc.getPageCount(); file = f; $('#sum').textContent = `${f.name} · ${count}쪽 · ${kb(f.size)}`; $('#go').disabled = false; }
    catch (e) { toast(/encrypt/i.test(e.message) ? '비밀번호가 걸린 PDF는 열 수 없어요.' : 'PDF를 열 수 없어요.'); }
  };
  zone.addEventListener('click', () => inp.click()); zone.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); inp.click(); } });
  inp.addEventListener('change', () => { if (inp.files.length) take(inp.files); inp.value = ''; });
  ['dragenter', 'dragover'].forEach(t => zone.addEventListener(t, e => { e.preventDefault(); zone.classList.add('over'); }));
  ['dragleave', 'drop'].forEach(t => zone.addEventListener(t, e => { e.preventDefault(); zone.classList.remove('over'); }));
  zone.addEventListener('drop', e => take(e.dataTransfer.files));
  const label = (i, n, fmt) => fmt === 'dash' ? `- ${i} -` : fmt === 'of' ? `${i} / ${n}` : fmt === 'p' ? `p. ${i}` : String(i);
  async function make() {
    const doc = await PDFLib.PDFDocument.load(bytes), font = await doc.embedFont(PDFLib.StandardFonts.Helvetica);
    const pos = $('#pos').value, fmt = $('#fmt').value, size = +$('#size').value, start = +$('#start').value || 1, skip = $('#skip').checked, mg = 28;
    const pages = doc.getPages(), n = pages.length - (skip ? 1 : 0) + start - 1;
    pages.forEach((p, k) => {
      if (skip && k === 0) return;
      const i = k + start - (skip ? 1 : 0), t = label(i, n, fmt), w = font.widthOfTextAtSize(t, size), { width: W, height: H } = p.getSize();
      const x = pos.endsWith('c') ? (W - w) / 2 : pos.endsWith('r') ? W - mg - w : mg, y = pos.startsWith('t') ? H - mg - size : mg;
      p.drawText(t, { x, y, size, font, color: PDFLib.rgb(.2, .2, .2) });
    });
    return doc.save();
  }
  $('#go').onclick = async () => { if (!bytes) return; $('#go').disabled = true; try { const out = await make(); TT.download(new Blob([out], { type: 'application/pdf' }), file.name.replace(/\.pdf$/i, '') + '_쪽번호.pdf'); toast(`${count}쪽에 번호를 넣었어요.`); } catch (e) { toast('만들지 못했어요: ' + e.message); } $('#go').disabled = false; };
  window.__pdfnum = { take, make };
})();
