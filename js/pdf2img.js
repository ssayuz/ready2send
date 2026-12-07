/* Ready2Send — PDF → 사진. pdf.js로 쪽을 그려 JPG·PNG로 저장해요. 파일은 기기 밖으로 나가지 않아요. */
(function () {
  const { $, toast, kb, esc } = TT;
  const PJ = window.pdfjsLib; PJ.GlobalWorkerOptions.workerSrc = 'js/vendor/pdfjs/pdf.worker.min.js';
  let doc = null, name = '', outs = [], busy = false;

  function pick(str, n) {
    const s = new Set();
    String(str).split(',').map(x => x.trim()).filter(Boolean).forEach(p => {
      const m = p.match(/^(\d+)\s*(?:[-~]\s*(\d+))?$/); if (!m) return;
      let a = +m[1], b = m[2] ? +m[2] : a; if (a > b) [a, b] = [b, a];
      for (let i = Math.max(1, a); i <= Math.min(n, b); i++) s.add(i);
    });
    return s.size ? [...s].sort((a, b) => a - b) : [...Array(n)].map((_, i) => i + 1);
  }
  async function render(no, scale) {
    const pg = await doc.getPage(no), vp = pg.getViewport({ scale });
    const c = document.createElement('canvas'); c.width = Math.ceil(vp.width); c.height = Math.ceil(vp.height);
    const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height);
    await pg.render({ canvasContext: x, viewport: vp }).promise; pg.cleanup();
    return c;
  }
  function grid() {
    $('#grid').innerHTML = [...Array(doc.numPages)].map((_, i) => {
      const o = outs[i + 1];
      return `<button type="button" class="pgc${o ? ' done' : ''}" data-p="${i + 1}" ${o ? `title="${i + 1}쪽 저장"` : 'disabled'}><span class="ph" id="t${i + 1}"></span><span>${i + 1}쪽${o ? ` · ${kb(o.blob.size)}` : ''}</span></button>`;
    }).join('');
    thumbs();
  }
  const tcache = {};
  async function thumbs() {
    for (let i = 1; i <= doc.numPages; i++) {
      const d = doc;
      if (!tcache[i]) { try { const v = (await d.getPage(i)).getViewport({ scale: 1 }); tcache[i] = (await render(i, 160 / v.width)).toDataURL('image/jpeg', .7); } catch (e) { continue; } }
      if (d !== doc) return;
      const el = $('#t' + i); if (el) el.outerHTML = `<img src="${tcache[i]}" alt="${i}쪽 미리보기">`;
    }
  }
  async function open(f) {
    try {
      const d = await PJ.getDocument({ data: new Uint8Array(await f.arrayBuffer()) }).promise;
      if (doc) doc.destroy();
      doc = d; name = f.name.replace(/\.pdf$/i, ''); outs = []; for (const k in tcache) delete tcache[k];
      $('#sum').textContent = `${esc(f.name)} · ${doc.numPages}쪽 · ${kb(f.size)}`;
      $('#go').disabled = false; $('#zip').disabled = true; grid();
    } catch (e) {
      toast(/password/i.test(e.name + e.message) ? '비밀번호가 걸린 PDF는 열 수 없어요.' : 'PDF를 열 수 없어요. 손상된 파일인지 확인해 주세요.');
    }
  }
  $('#go').addEventListener('click', async () => {
    if (!doc || busy) return; busy = true; $('#go').disabled = true;
    const fmt = $('#fmt').value, scale = +$('#dpi').value / 72, pages = pick($('#rng').value, doc.numPages);
    outs = []; grid();
    try {
      for (const [k, no] of pages.entries()) {
        $('#msg').textContent = `${no}쪽 바꾸는 중… (${k + 1}/${pages.length})`;
        const c = await render(no, scale);
        const blob = await TT.toBlob(c, fmt === 'png' ? 'image/png' : 'image/jpeg', .9);
        outs[no] = { blob, name: `${name}_${String(no).padStart(String(doc.numPages).length, '0')}.${fmt}` };
        c.width = c.height = 0; grid();
      }
      $('#msg').textContent = `${pages.length}쪽을 바꿨어요. 사진을 누르면 그 쪽만 저장돼요.`;
      $('#zip').disabled = false;
    } catch (e) { toast('바꾸다가 멈췄어요. 해상도를 낮춰 다시 해 보세요.'); $('#msg').textContent = ''; }
    busy = false; $('#go').disabled = false;
  });
  $('#grid').addEventListener('click', e => { const b = e.target.closest('[data-p]'); const o = b && outs[+b.dataset.p]; if (o) TT.download(o.blob, o.name); });
  $('#zip').addEventListener('click', async () => {
    const fs = outs.filter(Boolean); if (!fs.length) return;
    if (fs.length === 1) return TT.download(fs[0].blob, fs[0].name);
    TT.download(await TT.zip(fs), `${name}_사진.zip`);
  });
  ['#fmt', '#dpi'].forEach(s => $(s).addEventListener('change', () => { if (outs.length) $('#msg').textContent = '설정을 바꿨어요. 「사진으로 바꾸기」를 다시 눌러 주세요.'; }));

  const zone = $('#drop'), input = $('#file');
  const take = list => { const f = [...list].find(x => /pdf$/i.test(x.type) || /\.pdf$/i.test(x.name)); if (f) open(f); else toast('PDF 파일을 넣어 주세요.'); };
  zone.addEventListener('click', () => input.click());
  zone.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); input.click(); } });
  input.addEventListener('change', () => { if (input.files.length) take(input.files); input.value = ''; });
  ['dragenter', 'dragover'].forEach(t => zone.addEventListener(t, e => { e.preventDefault(); zone.classList.add('over'); }));
  ['dragleave', 'drop'].forEach(t => zone.addEventListener(t, e => { e.preventDefault(); zone.classList.remove('over'); }));
  zone.addEventListener('drop', e => take(e.dataTransfer.files));
})();
