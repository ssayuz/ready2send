/* Ready2Send — 사진 숨은 정보(EXIF) 보기 · 지우기 */
(function () {
  const { $, toast, kb, esc } = TT;
  const items = [], list = $('#list');

  // JPEG 안의 EXIF 읽기
  function readExif(buf) {
    const d = new DataView(buf); if (d.getUint16(0) !== 0xFFD8) return null;
    let o = 2;
    while (o + 4 < d.byteLength) {
      const mk = d.getUint16(o), len = d.getUint16(o + 2);
      if (mk === 0xFFE1 && d.getUint32(o + 4) === 0x45786966) return tiff(d, o + 10);
      if ((mk & 0xFF00) !== 0xFF00 || mk === 0xFFDA) break; o += 2 + len;
    }
    return {};
  }
  function tiff(d, t) {
    const le = d.getUint16(t) === 0x4949, u16 = p => d.getUint16(p, le), u32 = p => d.getUint32(p, le), out = {};
    const val = (type, cnt, p) => {
      const sz = { 1: 1, 2: 1, 3: 2, 4: 4, 5: 8, 7: 1, 9: 4, 10: 8 }[type] || 1, at = sz * cnt > 4 ? t + u32(p) : p;
      if (type === 2) { let s = ''; for (let i = 0; i < cnt - 1; i++) s += String.fromCharCode(d.getUint8(at + i)); return s.trim(); }
      const one = i => type === 3 ? u16(at + i * 2) : type === 4 ? u32(at + i * 4) : type === 5 ? u32(at + i * 8) / (u32(at + i * 8 + 4) || 1) : type === 10 ? d.getInt32(at + i * 8, le) / (d.getInt32(at + i * 8 + 4, le) || 1) : d.getUint8(at + i);
      return cnt === 1 ? one(0) : Array.from({ length: Math.min(cnt, 8) }, (_, i) => one(i));
    };
    const ifd = (p, tags) => { const n = u16(t + p), r = {}; for (let i = 0; i < n; i++) { const e = t + p + 2 + i * 12, tag = u16(e); if (tags[tag]) try { r[tags[tag]] = val(u16(e + 2), u32(e + 4), e + 8); } catch { } } return r; };
    const I0 = ifd(u32(t + 4), { 0x010F: 'make', 0x0110: 'model', 0x0112: 'orient', 0x0131: 'software', 0x0132: 'date', 0x013B: 'artist', 0x8769: 'exif', 0x8825: 'gps' });
    Object.assign(out, I0);
    if (I0.exif) Object.assign(out, ifd(I0.exif, { 0x9003: 'taken', 0xA434: 'lens', 0x829D: 'fnum', 0x829A: 'exp', 0x8827: 'iso', 0x920A: 'focal', 0xA430: 'owner', 0xA431: 'serial' }));
    if (I0.gps) { const g = ifd(I0.gps, { 1: 'latR', 2: 'lat', 3: 'lonR', 4: 'lon', 6: 'alt' }); if (Array.isArray(g.lat) && Array.isArray(g.lon)) { const dm = a => a[0] + a[1] / 60 + a[2] / 3600; out.lat = dm(g.lat) * (g.latR === 'S' ? -1 : 1); out.lon = dm(g.lon) * (g.lonR === 'W' ? -1 : 1); if (out.lat === 0 && out.lon === 0) { delete out.lat; delete out.lon; } } if (typeof g.alt === 'number') out.alt = g.alt; }
    return out;
  }
  // EXIF·XMP·IPTC 조각만 빼고 사진은 그대로 (화질 손실 없음)
  function strip(buf) {
    const b = new Uint8Array(buf), parts = [b.slice(0, 2)]; let o = 2;
    while (o + 4 <= b.length) {
      const mk = b[o] << 8 | b[o + 1];
      if (mk === 0xFFDA) { parts.push(b.slice(o)); break; }
      const len = b[o + 2] << 8 | b[o + 3];
      if (!(mk === 0xFFE1 || mk === 0xFFED || mk === 0xFFEC)) parts.push(b.slice(o, o + 2 + len));
      o += 2 + len;
    }
    return new Blob(parts, { type: 'image/jpeg' });
  }
  const ORI = { 1: '', 3: '180° 돌려짐', 6: '오른쪽으로 90° 돌려짐', 8: '왼쪽으로 90° 돌려짐' };
  function rows(x) {
    const r = [];
    if (x.lat != null) r.push(['📍 촬영 위치', `<b class="warn">있음</b> · 위도 ${x.lat.toFixed(5)}, 경도 ${x.lon.toFixed(5)}${x.alt != null ? ` · 높이 ${Math.round(x.alt)}m` : ''}`]);
    if (x.taken || x.date) r.push(['🕒 찍은 때', esc(x.taken || x.date)]);
    if (x.make || x.model) r.push(['📱 기기', esc([x.make, x.model].filter(Boolean).join(' '))]);
    if (x.lens) r.push(['🔭 렌즈', esc(x.lens)]);
    if (x.serial || x.owner || x.artist) r.push(['🪪 기기 번호·소유자', '<b class="warn">있음</b> ' + esc([x.owner, x.artist, x.serial].filter(Boolean).join(' · '))]);
    if (x.software) r.push(['🛠 프로그램', esc(x.software)]);
    const s = []; if (x.fnum) s.push(`f/${(+x.fnum).toFixed(1)}`); if (x.exp) s.push(x.exp < 1 ? `1/${Math.round(1 / x.exp)}초` : `${x.exp}초`); if (x.iso) s.push(`ISO ${x.iso}`); if (x.focal) s.push(`${Math.round(x.focal)}mm`);
    if (s.length) r.push(['📷 촬영 설정', s.join(' · ')]);
    return r;
  }
  function show() {
    list.innerHTML = items.map((it, i) => {
      const r = it.x ? rows(it.x) : [], gps = it.x && it.x.lat != null;
      return `<div class="panel" style="padding:14px"><div class="item" style="border:0;padding:0;background:none"><img src="${it.thumb}" alt="">
        <div><div class="nm">${esc(it.file.name)}</div><div class="sz">${kb(it.file.size)} · ${it.kind}${gps ? ' · <b class="warn">위치 정보 있음</b>' : r.length ? ' · 숨은 정보 있음' : ' · <b style="color:var(--ok)">숨은 정보 없음</b>'}</div></div>
        <div class="act"><button type="button" class="ib" data-del="${i}" aria-label="빼기" title="빼기">✕</button></div></div>
        ${r.length ? `<div class="tbl"><table style="margin:10px 0 0">${r.map(([k, v]) => `<tr><th style="width:9em">${k}</th><td>${v}</td></tr>`).join('')}</table></div>` : ''}</div>`;
    }).join('');
    const n = items.filter(it => it.x && rows(it.x).length).length;
    $('#sum').innerHTML = items.length ? `${items.length}장 중 <b>${n}장</b>에 숨은 정보가 있어요. ${items.filter(it => it.x && it.x.lat != null).length ? '<b class="warn">위치가 남은 사진이 있어요.</b>' : ''}` : '';
    $('#clean').disabled = !items.length;
  }
  list.addEventListener('click', e => { const d = e.target.closest('[data-del]'); if (d) { items.splice(+d.dataset.del, 1); show(); } });
  TT.dropzone($('#drop'), $('#file'), async files => {
    for (const f of files) {
      try {
        const buf = await f.arrayBuffer(), jpg = new Uint8Array(buf, 0, 2)[0] === 0xFF && new Uint8Array(buf, 0, 2)[1] === 0xD8;
        let x = null; try { x = jpg ? readExif(buf) : null; } catch { x = {}; }
        const img = await TT.loadImg(f), t = TT.resize(img, 112, Math.max(1, Math.round(112 * img.naturalHeight / img.naturalWidth)));
        items.push({ file: f, buf, jpg, x, img, kind: jpg ? 'JPG' : (f.type.split('/')[1] || '사진').toUpperCase(), thumb: t.toDataURL('image/jpeg', .7) });
      } catch (e) { toast(`${f.name}: ${e.message}`); }
    }
    show();
  });
  $('#clean').onclick = async () => {
    const out = [];
    for (const it of items) {
      let blob, name = `${TT.base(it.file.name)}_정보지움`;
      if (it.jpg && !(it.x && it.x.orient && it.x.orient !== 1)) { blob = strip(it.buf); name += '.jpg'; }
      else { // 회전 정보가 있거나 JPG가 아니면 다시 그려서 저장 (돌아간 사진 방지)
        const c = document.createElement('canvas'); c.width = it.img.naturalWidth; c.height = it.img.naturalHeight; c.getContext('2d').drawImage(it.img, 0, 0);
        const png = /png/i.test(it.file.type); blob = await TT.toBlob(c, png ? 'image/png' : 'image/jpeg', .95); name += png ? '.png' : '.jpg';
      }
      out.push({ name, blob });
    }
    if (out.length === 1) TT.download(out[0].blob, out[0].name); else TT.download(await TT.zip(out), `정보지운사진_${out.length}장.zip`);
    $('#out').hidden = false; $('#out').innerHTML = `<b>${out.length}장의 숨은 정보를 지웠어요.</b> 위치·기기·날짜 정보가 빠진 사진이에요. JPG는 화질 손실 없이 정보만 뺐어요.`;
  };
  show();
})();
