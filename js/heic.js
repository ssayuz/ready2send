/* Ready2Send — HEIC → JPG. heic2any(libheif)로 브라우저 안에서 바꿔요. 사진은 기기 밖으로 나가지 않아요. */
(function () {
  const { $, toast, kb, esc } = TT;
  const items = [], list = $('#list');
  let running = false;
  const ext = () => $('#fmt').value === 'image/png' ? 'png' : 'jpg';

  function show() {
    list.innerHTML = items.map((it, i) => `<div class="item">${it.thumb ? `<img src="${it.thumb}" alt="">` : '<img alt="">'}
      <div><div class="nm">${esc(it.file.name)}</div><div class="sz">${it.err ? `<span class="warn">${esc(it.err)}</span>` : it.outs ? `${kb(it.file.size)} → <b style="color:var(--ok)">${kb(it.outs.reduce((s, o) => s + o.blob.size, 0))}</b>${it.outs.length > 1 ? ` · ${it.outs.length}장` : ''}` : '바꾸는 중…'}</div></div>
      <div class="act">${it.outs ? it.outs.map((o, k) => `<a class="ib" href="${o.url}" download="${esc(o.name)}" title="저장" aria-label="저장">↓</a>`).join('') : ''}<button type="button" class="ib" data-del="${i}" title="빼기" aria-label="빼기">✕</button></div></div>`).join('');
    const done = items.filter(x => x.outs);
    $('#zip').disabled = !done.length; $('#clear').disabled = !items.length;
    $('#sum').textContent = items.length ? `${done.length}/${items.length}장 바꿈` : '';
  }
  async function run() {
    if (running) return; running = true;
    for (const it of items) {
      if (it.outs || it.err) continue;
      try {
        const type = $('#fmt').value, r = await heic2any({ blob: it.file, toType: type, quality: +$('#q').value, multiple: true });
        const bs = Array.isArray(r) ? r : [r], b = TT.base(it.file.name), e = type === 'image/png' ? 'png' : 'jpg';
        it.outs = bs.map((blob, k) => ({ blob, url: URL.createObjectURL(blob), name: bs.length > 1 ? `${b}_${k + 1}.${e}` : `${b}.${e}` }));
        try { const img = await TT.loadImg(bs[0]); it.thumb = TT.resize(img, 112, Math.max(1, Math.round(112 * img.naturalHeight / img.naturalWidth))).toDataURL('image/jpeg', .7); } catch (x) { }
      } catch (e) {
        it.err = /format not supported|ERR_USER/i.test(String(e && (e.message || e.code))) ? 'HEIC 사진이 아니거나 이미 JPG예요' : '이 파일은 바꿀 수 없어요';
      }
      show();
    }
    running = false;
    if (items.some(x => !x.outs && !x.err)) run();
  }
  list.addEventListener('click', e => { const d = e.target.closest('[data-del]'); if (!d) return; const it = items.splice(+d.dataset.del, 1)[0]; (it.outs || []).forEach(o => URL.revokeObjectURL(o.url)); show(); });
  $('#zip').addEventListener('click', async () => {
    const fs = items.flatMap(x => x.outs || []); if (!fs.length) return;
    if (fs.length === 1) return TT.download(fs[0].blob, fs[0].name);
    TT.download(await TT.zip(fs), `HEIC_변환_${fs.length}장.zip`);
  });
  $('#clear').addEventListener('click', () => { items.forEach(x => (x.outs || []).forEach(o => URL.revokeObjectURL(o.url))); items.length = 0; show(); });

  const zone = $('#drop'), input = $('#file');
  const take = fl => {
    const f = [...fl].filter(x => /hei[cf]/i.test(x.type) || /\.hei[cf]$/i.test(x.name));
    if (!f.length) return toast('HEIC·HEIF 사진을 넣어 주세요. JPG는 바꿀 필요가 없어요.');
    f.forEach(file => items.push({ file })); show(); run();
  };
  zone.addEventListener('click', () => input.click());
  zone.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); input.click(); } });
  input.addEventListener('change', () => { if (input.files.length) take(input.files); input.value = ''; });
  ['dragenter', 'dragover'].forEach(t => zone.addEventListener(t, e => { e.preventDefault(); zone.classList.add('over'); }));
  ['dragleave', 'drop'].forEach(t => zone.addEventListener(t, e => { e.preventDefault(); zone.classList.remove('over'); }));
  zone.addEventListener('drop', e => take(e.dataTransfer.files));
})();
