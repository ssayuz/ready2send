/* Ready2Send — 움짤(GIF) 만들기: 사진 여러 장 → 애니메이션 GIF. 색 줄이기(median cut)와 LZW 압축을 직접 합니다. */
(function () {
  const { $, toast, download, esc } = TT;
  let frames = [], out = null;
  // ── 색 256개로 줄이기
  function palette(px, n = 256) {
    const pts = []; for (let i = 0; i < px.length; i += 4 * 3) pts.push([px[i], px[i + 1], px[i + 2]]);
    let boxes = [pts];
    while (boxes.length < n) {
      let bi = -1, br = -1, ch = 0;
      boxes.forEach((b, i) => { if (b.length < 2) return; for (let c = 0; c < 3; c++) { let lo = 255, hi = 0; for (const p of b) { if (p[c] < lo) lo = p[c]; if (p[c] > hi) hi = p[c]; } if (hi - lo > br) { br = hi - lo; bi = i; ch = c; } } });
      if (bi < 0 || br <= 0) break;
      const b = boxes[bi].sort((x, y) => x[ch] - y[ch]), m = b.length >> 1;
      boxes.splice(bi, 1, b.slice(0, m), b.slice(m));
    }
    const pal = boxes.map(b => { const s = [0, 0, 0]; for (const p of b) { s[0] += p[0]; s[1] += p[1]; s[2] += p[2]; } return s.map(v => Math.round(v / b.length)); });
    while (pal.length < n) pal.push([0, 0, 0]);
    return pal;
  }
  function index(px, pal, dither, w) {
    const n = px.length / 4, idx = new Uint8Array(n), cache = new Map(), err = dither ? new Float32Array(n * 3) : null;
    const near = (r, g, b) => { const k = (r >> 2) << 12 | (g >> 2) << 6 | (b >> 2); let v = cache.get(k); if (v !== undefined) return v; let bd = 1e9; for (let i = 0; i < pal.length; i++) { const p = pal[i], d = (p[0] - r) ** 2 + (p[1] - g) ** 2 + (p[2] - b) ** 2; if (d < bd) { bd = d; v = i; } } cache.set(k, v); return v; };
    for (let i = 0; i < n; i++) {
      let r = px[i * 4], g = px[i * 4 + 1], b = px[i * 4 + 2];
      if (err) { r = Math.max(0, Math.min(255, r + err[i * 3])); g = Math.max(0, Math.min(255, g + err[i * 3 + 1])); b = Math.max(0, Math.min(255, b + err[i * 3 + 2])); }
      const k = near(r | 0, g | 0, b | 0); idx[i] = k;
      if (err) { const p = pal[k], e = [r - p[0], g - p[1], b - p[2]], x = i % w;
        const add = (j, f) => { err[j * 3] += e[0] * f; err[j * 3 + 1] += e[1] * f; err[j * 3 + 2] += e[2] * f; };
        if (x + 1 < w) add(i + 1, 7 / 16); if (i + w < n) { if (x) add(i + w - 1, 3 / 16); add(i + w, 5 / 16); if (x + 1 < w) add(i + w + 1, 1 / 16); } }
    }
    return idx;
  }
  // ── LZW (GIF 변형)
  function lzw(idx, min = 8) {
    const out = [], clear = 1 << min, eoi = clear + 1; let size = min + 1, next = eoi + 1, dict = new Map(), cur = 0, bits = 0;
    const put = c => { cur |= c << bits; bits += size; while (bits >= 8) { out.push(cur & 255); cur >>= 8; bits -= 8; } };
    put(clear); let w = idx[0];
    for (let i = 1; i < idx.length; i++) {
      const k = idx[i], key = w << 8 | k, v = dict.get(key);
      if (v !== undefined) { w = v; continue; }
      put(w);
      if (next < 4096) { dict.set(key, next++); if (next > (1 << size) && size < 12) size++; }
      else { put(clear); dict = new Map(); size = min + 1; next = eoi + 1; }
      w = k;
    }
    put(w); put(eoi); if (bits) out.push(cur & 255);
    return out;
  }
  function encode(list, w, h, delay, loop, dither, onp) {
    const b = []; const s = t => { for (const c of t) b.push(c.charCodeAt(0)); }, u16 = v => b.push(v & 255, v >> 8 & 255);
    s('GIF89a'); u16(w); u16(h); b.push(0x70, 0, 0); // 전역 팔레트 없음
    if (loop !== null) { b.push(0x21, 0xFF, 11); s('NETSCAPE2.0'); b.push(3, 1); u16(loop); b.push(0); }
    list.forEach((px, fi) => {
      const pal = palette(px), idx = index(px, pal, dither, w), data = lzw(idx);
      b.push(0x21, 0xF9, 4, 0x04); u16(Math.round(delay / 10)); b.push(0, 0);
      b.push(0x2C); u16(0); u16(0); u16(w); u16(h); b.push(0x87);
      for (const p of pal) b.push(p[0], p[1], p[2]);
      b.push(8); for (let i = 0; i < data.length; i += 255) { const c = data.slice(i, i + 255); b.push(c.length, ...c); } b.push(0);
      onp && onp(fi + 1);
    });
    b.push(0x3B);
    return new Uint8Array(b);
  }
  function list() {
    $('#list').innerHTML = frames.map((f, i) => `<div class="item"><img src="${f.url}" alt="" style="width:56px;height:56px;object-fit:cover;border-radius:8px"><span style="flex:1">${i + 1}. ${esc(f.name)}</span><button class="ib" data-a="up" data-i="${i}" aria-label="앞으로">↑</button><button class="ib" data-a="dn" data-i="${i}" aria-label="뒤로">↓</button><button class="ib" data-a="x" data-i="${i}" aria-label="빼기">✕</button></div>`).join('');
    $('#go').disabled = frames.length < 2;
    $('#sum').textContent = frames.length ? `${frames.length}장 · 2장 이상이면 만들 수 있어요` : '';
  }
  $('#list').addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return; const i = +b.dataset.i;
    if (b.dataset.a === 'x') frames.splice(i, 1);
    if (b.dataset.a === 'up' && i) [frames[i - 1], frames[i]] = [frames[i], frames[i - 1]];
    if (b.dataset.a === 'dn' && i < frames.length - 1) [frames[i + 1], frames[i]] = [frames[i], frames[i + 1]];
    list();
  });
  TT.dropzone($('#drop'), $('#file'), async files => {
    for (const f of files.slice(0, 60 - frames.length)) { try { const img = await TT.loadImg(f); frames.push({ img, name: f.name, url: img.src }); } catch (e) { toast(e.message); } }
    list();
  });
  $('#go').onclick = async () => {
    const W = +$('#w').value, f0 = frames[0].img, ratio = $('#fit').value === 'first' ? f0.naturalHeight / f0.naturalWidth : 1;
    const w = W, h = Math.round(W * ratio), c = document.createElement('canvas'); c.width = w; c.height = h; const x = c.getContext('2d', { willReadFrequently: true });
    const seq = $('#boom').checked ? frames.concat(frames.slice(1, -1).reverse()) : frames;
    const px = seq.map(f => { x.fillStyle = $('#bg').value; x.fillRect(0, 0, w, h); const k = Math.min(w / f.img.naturalWidth, h / f.img.naturalHeight), dw = f.img.naturalWidth * k, dh = f.img.naturalHeight * k; x.drawImage(f.img, (w - dw) / 2, (h - dh) / 2, dw, dh); return x.getImageData(0, 0, w, h).data; });
    $('#go').disabled = true; $('#prog').textContent = '만드는 중…';
    await new Promise(r => setTimeout(r, 30));
    const bytes = encode(px, w, h, +$('#delay').value, $('#loop').checked ? 0 : null, $('#dither').checked, n => { $('#prog').textContent = `만드는 중… ${n}/${px.length}`; });
    out = new Blob([bytes], { type: 'image/gif' });
    $('#pv').src = URL.createObjectURL(out); $('#res').hidden = false;
    $('#prog').textContent = `완성 · ${w}×${h} · ${px.length}장 · ${TT.kb(out.size)}`; $('#go').disabled = false;
  };
  $('#save').onclick = () => out && download(out, 'ready2send.gif');
  window.__gif = { encode, lzw, palette };
  list();
})();
