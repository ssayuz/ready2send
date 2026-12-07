/* Ready2Send — 공통 도구. 모든 처리는 이 기기 안에서만 합니다. */
(function () {
  const T = window.TT = {};
  T.$ = s => document.querySelector(s);

  let tt;
  T.toast = msg => {
    let el = document.getElementById('toast');
    if (!el) { el = document.createElement('div'); el.id = 'toast'; el.setAttribute('role', 'status'); document.body.append(el); }
    el.textContent = msg; el.classList.add('on'); clearTimeout(tt); tt = setTimeout(() => el.classList.remove('on'), 2600);
  };

  T.kb = n => n < 1024 * 1024 ? `${Math.max(1, Math.round(n / 1024))}KB` : `${(n / 1024 / 1024).toFixed(1)}MB`;
  T.esc = s => String(s).replace(/[&<>"']/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  T.base = name => name.replace(/\.[^.]+$/, '');

  /* 사진 읽기. 휴대폰 사진의 회전 정보(EXIF)는 브라우저가 알아서 반영합니다. */
  T.loadImg = file => new Promise((ok, no) => {
    const url = URL.createObjectURL(file), img = new Image();
    img.onload = () => ok(img);
    img.onerror = () => {
      URL.revokeObjectURL(url);
      no(new Error(/hei[cf]/i.test(file.type + file.name)
        ? '아이폰 HEIC 사진은 이 브라우저에서 바로 열 수 없어요. 「HEIC → JPG 변환」(heic.html)으로 먼저 바꿔 주세요.'
        : '이 파일은 사진으로 열 수 없어요. JPG·PNG·WEBP 사진을 넣어 주세요.'));
    };
    img.src = url;
  });

  T.toBlob = (c, type = 'image/jpeg', q = .92) => new Promise(r => c.toBlob(r, type, q));

  /* JPEG에 DPI 기록 (인화·접수 사이트가 해상도를 읽을 때) */
  T.setDpi = async (blob, dpi) => {
    const b = new Uint8Array(await blob.arrayBuffer());
    if (b[0] === 0xFF && b[1] === 0xD8 && b[2] === 0xFF && b[3] === 0xE0 && b[6] === 0x4A && b[7] === 0x46 && b[8] === 0x49 && b[9] === 0x46) {
      b[13] = 1; b[14] = dpi >> 8; b[15] = dpi & 255; b[16] = dpi >> 8; b[17] = dpi & 255;
    }
    return new Blob([b], { type: 'image/jpeg' });
  };

  /* 용량 제한 안으로: 화질을 먼저 낮추고, 그래도 크면 크기를 줄임 */
  T.fitKB = async (canvas, maxKB, opt = {}) => {
    const type = opt.type || 'image/jpeg', limit = maxKB ? maxKB * 1024 : Infinity;
    let c = canvas, best = await T.toBlob(c, type, .92);
    if (best.size <= limit) return { blob: best, w: c.width, h: c.height, q: .92 };
    for (let round = 0; round < 8; round++) {
      let lo = .4, hi = .92, found = null;
      for (let i = 0; i < 7; i++) {
        const q = (lo + hi) / 2, b = await T.toBlob(c, type, q);
        if (b.size <= limit) { found = { blob: b, q }; lo = q; } else hi = q;
      }
      if (found) return { blob: found.blob, w: c.width, h: c.height, q: found.q };
      if (opt.keepSize) { const b = await T.toBlob(c, type, .3); return { blob: b, w: c.width, h: c.height, q: .3, over: b.size > limit }; }
      const n = document.createElement('canvas'); n.width = Math.round(c.width * .85); n.height = Math.round(c.height * .85);
      const x = n.getContext('2d'); x.imageSmoothingQuality = 'high'; x.drawImage(c, 0, 0, n.width, n.height); c = n;
    }
    const b = await T.toBlob(c, type, .4); return { blob: b, w: c.width, h: c.height, q: .4, over: b.size > limit };
  };

  /* 큰 사진을 단계적으로 줄여 깔끔하게 */
  T.resize = (src, w, h) => {
    let cur = src, cw = src.naturalWidth || src.width, ch = src.naturalHeight || src.height;
    while (cw / 2 > w && ch / 2 > h) {
      const t = document.createElement('canvas'); t.width = Math.round(cw / 2); t.height = Math.round(ch / 2);
      const x = t.getContext('2d'); x.imageSmoothingQuality = 'high'; x.drawImage(cur, 0, 0, t.width, t.height);
      cur = t; cw = t.width; ch = t.height;
    }
    const c = document.createElement('canvas'); c.width = w; c.height = h;
    const x = c.getContext('2d'); x.imageSmoothingQuality = 'high'; x.drawImage(cur, 0, 0, w, h);
    return c;
  };

  T.download = (blob, name) => {
    const a = document.createElement('a'); a.href = URL.createObjectURL(blob); a.download = name;
    document.body.append(a); a.click(); a.remove(); setTimeout(() => URL.revokeObjectURL(a.href), 4000);
  };

  /* 끌어다 놓기 · 붙여넣기 · 파일 고르기 */
  T.dropzone = (zone, input, onFiles) => {
    const take = list => { const f = [...list].filter(x => /^image\//.test(x.type) || /\.(hei[cf]|jpe?g|png|webp|gif|bmp)$/i.test(x.name)); if (f.length) onFiles(f); else T.toast('사진 파일을 넣어 주세요.'); };
    zone.addEventListener('click', () => input.click());
    zone.addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); input.click(); } });
    input.addEventListener('change', () => { if (input.files.length) take(input.files); input.value = ''; });
    ['dragenter', 'dragover'].forEach(t => zone.addEventListener(t, e => { e.preventDefault(); zone.classList.add('over'); }));
    ['dragleave', 'drop'].forEach(t => zone.addEventListener(t, e => { e.preventDefault(); zone.classList.remove('over'); }));
    zone.addEventListener('drop', e => take(e.dataTransfer.files));
    document.addEventListener('paste', e => { const f = [...(e.clipboardData?.files || [])]; if (f.length) take(f); });
  };

  /* 여러 파일을 zip 하나로 (압축 없이 묶기) */
  const CRC = (() => { const t = new Uint32Array(256); for (let n = 0; n < 256; n++) { let c = n; for (let k = 0; k < 8; k++) c = c & 1 ? 0xEDB88320 ^ (c >>> 1) : c >>> 1; t[n] = c >>> 0; } return t; })();
  const crc32 = b => { let c = 0xFFFFFFFF; for (let i = 0; i < b.length; i++) c = CRC[(c ^ b[i]) & 255] ^ (c >>> 8); return (c ^ 0xFFFFFFFF) >>> 0; };
  T.zip = async files => {
    const enc = new TextEncoder(), parts = [], central = []; let off = 0;
    const d = new Date(), dt = ((d.getFullYear() - 1980) << 9 | (d.getMonth() + 1) << 5 | d.getDate()), tm = (d.getHours() << 11 | d.getMinutes() << 5 | (d.getSeconds() >> 1));
    const used = new Set();
    for (const f of files) {
      let name = f.name, k = 1; while (used.has(name)) name = f.name.replace(/(\.[^.]+)?$/, m => `(${k++})${m}`); used.add(name);
      const data = new Uint8Array(await f.blob.arrayBuffer()), nm = enc.encode(name), crc = crc32(data);
      const h = new DataView(new ArrayBuffer(30));
      h.setUint32(0, 0x04034b50, true); h.setUint16(4, 20, true); h.setUint16(6, 0x0800, true); h.setUint16(8, 0, true);
      h.setUint16(10, tm, true); h.setUint16(12, dt, true); h.setUint32(14, crc, true); h.setUint32(18, data.length, true); h.setUint32(22, data.length, true);
      h.setUint16(26, nm.length, true); h.setUint16(28, 0, true);
      parts.push(h, nm, data);
      const c = new DataView(new ArrayBuffer(46));
      c.setUint32(0, 0x02014b50, true); c.setUint16(4, 20, true); c.setUint16(6, 20, true); c.setUint16(8, 0x0800, true); c.setUint16(10, 0, true);
      c.setUint16(12, tm, true); c.setUint16(14, dt, true); c.setUint32(16, crc, true); c.setUint32(20, data.length, true); c.setUint32(24, data.length, true);
      c.setUint16(28, nm.length, true); c.setUint32(42, off, true);
      central.push(c, nm);
      off += 30 + nm.length + data.length;
    }
    const cs = central.reduce((s, p) => s + p.byteLength, 0), e = new DataView(new ArrayBuffer(22));
    e.setUint32(0, 0x06054b50, true); e.setUint16(8, files.length, true); e.setUint16(10, files.length, true); e.setUint32(12, cs, true); e.setUint32(16, off, true);
    return new Blob([...parts, ...central, e], { type: 'application/zip' });
  };

  /* 광고 (site.json에 애드센스 번호를 넣으면 켜짐) */
  const C = window.TT_CONFIG || {};
  if (C.adsenseClient) {
    const s = document.createElement('script'); s.async = true; s.crossOrigin = 'anonymous';
    s.src = `https://pagead2.googlesyndication.com/pagead/js/adsbygoogle.js?client=${C.adsenseClient}`; document.head.append(s);
    document.querySelectorAll('.ad[data-slot]').forEach(el => {
      const slot = (C.adsenseSlots || {})[el.dataset.slot]; if (!slot) return;
      el.innerHTML = `<ins class="adsbygoogle" style="display:block" data-ad-client="${C.adsenseClient}" data-ad-slot="${slot}" data-ad-format="auto" data-full-width-responsive="true"></ins>`;
      (window.adsbygoogle = window.adsbygoogle || []).push({});
    });
  }
  const me = document.currentScript && document.currentScript.src;
  if (me && 'serviceWorker' in navigator && location.protocol === 'https:') navigator.serviceWorker.register(new URL('../sw.js', me)).catch(() => {});
})();
