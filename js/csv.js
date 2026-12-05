/* Ready2Send — CSV·엑셀 보기: CSV/TSV(UTF-8·EUC-KR 자동), xlsx(압축 해제 후 XML 읽기). 파일은 서버로 보내지 않아요. */
(function () {
  const { $, toast, esc, download } = TT;
  let rows = [], name = 'data', sortC = -1, asc = true, sheets = [];
  function parseCSV(t, sep) {
    if (!sep) { const l = t.slice(0, 5000).split('\n')[0]; sep = [',', '\t', ';', '|'].map(s => [s, l.split(s).length]).sort((a, b) => b[1] - a[1])[0][0]; }
    const out = []; let row = [], f = '', q = false;
    for (let i = 0; i < t.length; i++) {
      const c = t[i];
      if (q) { if (c === '"') { if (t[i + 1] === '"') { f += '"'; i++; } else q = false; } else f += c; }
      else if (c === '"' && f === '') q = true;
      else if (c === sep) { row.push(f); f = ''; }
      else if (c === '\n' || c === '\r') { if (c === '\r' && t[i + 1] === '\n') i++; row.push(f); out.push(row); row = []; f = ''; }
      else f += c;
    }
    if (f !== '' || row.length) { row.push(f); out.push(row); }
    return out;
  }
  function decode(buf) {
    let b = new Uint8Array(buf);
    if (b[0] === 0xEF && b[1] === 0xBB && b[2] === 0xBF) b = b.subarray(3);
    try { return [new TextDecoder('utf-8', { fatal: true }).decode(b), 'UTF-8']; } catch (e) { return [new TextDecoder('euc-kr').decode(b), 'EUC-KR (엑셀 한글)']; }
  }
  // ── xlsx: zip 중앙 디렉터리 읽기 → deflate-raw 풀기
  async function unzip(buf) {
    const v = new DataView(buf), files = {};
    let e = buf.byteLength - 22; while (e >= 0 && v.getUint32(e, true) !== 0x06054b50) e--;
    if (e < 0) throw new Error('zip');
    let p = v.getUint32(e + 16, true); const n = v.getUint16(e + 10, true), dec = new TextDecoder();
    for (let i = 0; i < n; i++) {
      const m = v.getUint16(p + 10, true), cs = v.getUint32(p + 20, true), nl = v.getUint16(p + 28, true), xl = v.getUint16(p + 30, true), cl = v.getUint16(p + 32, true), off = v.getUint32(p + 42, true);
      const fn = dec.decode(new Uint8Array(buf, p + 46, nl));
      files[fn] = { m, cs, off }; p += 46 + nl + xl + cl;
    }
    return async fn => {
      const f = files[fn]; if (!f) return null;
      const st = f.off + 30 + v.getUint16(f.off + 26, true) + v.getUint16(f.off + 28, true), raw = new Uint8Array(buf, st, f.cs);
      const out = f.m === 0 ? raw : new Uint8Array(await new Response(new Blob([raw]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer());
      return dec.decode(out);
    };
  }
  const X = s => new DOMParser().parseFromString(s, 'application/xml');
  const colN = r => { let n = 0; for (const c of r.replace(/\d+/g, '')) n = n * 26 + c.charCodeAt(0) - 64; return n - 1; };
  async function readXlsx(buf) {
    const get = await unzip(buf);
    const ssx = await get('xl/sharedStrings.xml'), ss = ssx ? [...X(ssx).getElementsByTagName('si')].map(si => [...si.getElementsByTagName('t')].map(t => t.textContent).join('')) : [];
    const wb = X(await get('xl/workbook.xml')), rel = X(await get('xl/_rels/workbook.xml.rels'));
    const tg = new Map([...rel.getElementsByTagName('Relationship')].map(r => [r.getAttribute('Id'), r.getAttribute('Target')]));
    const list = [...wb.getElementsByTagName('sheet')].map(s => { const t = tg.get(s.getAttribute('r:id')) || ''; return [s.getAttribute('name'), t.startsWith('/') ? t.slice(1) : 'xl/' + t.replace(/^\.\//, '')]; });
    const out = [];
    for (const [nm, path] of list) {
      const x = await get(path); if (!x) continue;
      const data = [];
      for (const r of X(x).getElementsByTagName('row')) {
        const ri = (+r.getAttribute('r') || data.length + 1) - 1, row = data[ri] = data[ri] || [];
        for (const c of r.getElementsByTagName('c')) {
          const t = c.getAttribute('t'), vv = c.getElementsByTagName('v')[0], ci = c.getAttribute('r') ? colN(c.getAttribute('r')) : row.length;
          let val = vv ? vv.textContent : '';
          if (t === 's') val = ss[+val] ?? ''; else if (t === 'inlineStr') val = [...c.getElementsByTagName('t')].map(z => z.textContent).join(''); else if (t === 'b') val = val === '1' ? 'TRUE' : 'FALSE';
          row[ci] = val;
        }
      }
      out.push([nm, Array.from(data, r => Array.from(r || [], z => z ?? ''))]);
    }
    return out;
  }
  function show() {
    const f = $('#q').value.trim().toLowerCase(), head = $('#hd').checked;
    const H = head ? rows[0] || [] : [], body = (head ? rows.slice(1) : rows).filter(r => !f || r.some(c => String(c).toLowerCase().includes(f)));
    const w = Math.max(0, ...rows.map(r => r.length));
    if (sortC >= 0) { const col = new Intl.Collator('ko', { numeric: true }); body.sort((a, b) => { const x = a[sortC] ?? '', y = b[sortC] ?? '', nx = +String(x).replace(/,/g, ''), ny = +String(y).replace(/,/g, ''); const r = x !== '' && y !== '' && !isNaN(nx) && !isNaN(ny) ? nx - ny : col.compare(String(x), String(y)); return asc ? r : -r; }); }
    const lim = body.slice(0, 2000);
    $('#tb').innerHTML = `<thead><tr><th>#</th>${Array.from({ length: w }, (_, i) => `<th data-c="${i}" style="cursor:pointer">${esc(head ? H[i] ?? '' : String.fromCharCode(65 + (i % 26)))}${sortC === i ? (asc ? ' ▲' : ' ▼') : ''}</th>`).join('')}</tr></thead><tbody>` +
      lim.map((r, k) => `<tr><td class="mut">${k + 1}</td>${Array.from({ length: w }, (_, i) => `<td>${esc(r[i] ?? '')}</td>`).join('')}</tr>`).join('') + '</tbody>';
    $('#stat').textContent = `${rows.length.toLocaleString()}줄 × ${w}칸${f ? ` · 찾은 줄 ${body.length.toLocaleString()}` : ''}${body.length > 2000 ? ' · 화면에는 2,000줄까지 보여요 (저장하면 전부)' : ''}`;
    window.__vis = () => body;
  }
  async function open(file) {
    name = file.name.replace(/\.[^.]+$/, ''); sortC = -1;
    const buf = await file.arrayBuffer();
    try {
      if (/\.xlsx$/i.test(file.name) || (new Uint8Array(buf)[0] === 0x50 && new Uint8Array(buf)[1] === 0x4b)) {
        sheets = await readXlsx(buf); if (!sheets.length) throw new Error('empty');
        $('#sh').innerHTML = sheets.map(([n], i) => `<option value="${i}">${esc(n)}</option>`).join(''); $('#shw').hidden = sheets.length < 2;
        rows = sheets[0][1]; $('#enc').textContent = '엑셀 파일 (xlsx)';
      } else if (/\.xls$/i.test(file.name)) { toast('예전 엑셀(.xls)은 읽을 수 없어요. 엑셀에서 xlsx나 CSV로 저장해 주세요'); return; }
      else { const [t, enc] = decode(buf); rows = parseCSV(t, $('#sep').value); sheets = []; $('#shw').hidden = true; $('#enc').textContent = '글자 인코딩: ' + enc; }
    } catch (e) { toast('파일을 읽을 수 없어요. 손상되었거나 암호가 걸린 파일일 수 있어요'); return; }
    $('#view').hidden = false; show();
  }
  function csvOut(list, sep = ',') { return list.map(r => r.map(c => { c = String(c ?? ''); return /[",\n\r\t;]/.test(c) ? '"' + c.replace(/"/g, '""') + '"' : c; }).join(sep)).join('\r\n'); }
  $('#drop').addEventListener('click', () => $('#file').click());
  $('#drop').addEventListener('keydown', e => { if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); $('#file').click(); } });
  ['dragenter', 'dragover'].forEach(t => $('#drop').addEventListener(t, e => { e.preventDefault(); $('#drop').classList.add('over'); }));
  ['dragleave', 'drop'].forEach(t => $('#drop').addEventListener(t, e => { e.preventDefault(); $('#drop').classList.remove('over'); }));
  $('#drop').addEventListener('drop', e => e.dataTransfer.files[0] && open(e.dataTransfer.files[0]));
  $('#file').addEventListener('change', e => { if (e.target.files[0]) open(e.target.files[0]); e.target.value = ''; });
  $('#paste').addEventListener('click', () => { const t = $('#pt').value; if (!t.trim()) return toast('표를 붙여 넣으세요'); rows = parseCSV(t, t.includes('\t') ? '\t' : ''); name = 'paste'; sortC = -1; $('#enc').textContent = '붙여 넣은 표'; $('#view').hidden = false; show(); });
  $('#sh').addEventListener('change', e => { rows = sheets[+e.target.value][1]; sortC = -1; show(); });
  $('#q').addEventListener('input', show); $('#hd').addEventListener('change', show);
  $('#tb').addEventListener('click', e => { const th = e.target.closest('th[data-c]'); if (!th) return; const c = +th.dataset.c; asc = sortC === c ? !asc : true; sortC = c; show(); });
  const save = (list, ext, sep, bom) => download(new Blob([bom ? '\uFEFF' : '', csvOut(list, sep)], { type: 'text/csv' }), `${name}.${ext}`);
  const cur = () => ($('#hd').checked ? [rows[0]] : []).concat(window.__vis());
  $('#s1').onclick = () => save(cur(), 'csv', ',', true);
  $('#s2').onclick = () => save(cur(), 'csv', ',', false);
  $('#s3').onclick = () => save(cur(), 'tsv', '\t', true);
  $('#s4').onclick = () => download(new Blob([JSON.stringify($('#hd').checked ? window.__vis().map(r => Object.fromEntries((rows[0] || []).map((h, i) => [h || 'col' + (i + 1), r[i] ?? '']))) : window.__vis(), null, 1)], { type: 'application/json' }), name + '.json');
  window.__csv = { parseCSV, readXlsx, open };
})();
