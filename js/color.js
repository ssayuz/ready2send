/* Ready2Send — 색상 코드 변환 (HEX·RGB·HSL·CMYK) · 글자 대비 검사 · 사진에서 색 뽑기 */
(function () {
  const { $, toast } = TT;
  const clamp = (v, a, b) => Math.min(b, Math.max(a, v));
  const hex = (r, g, b) => '#' + [r, g, b].map(v => Math.round(v).toString(16).padStart(2, '0')).join('');
  function parse(s) {
    s = s.trim().toLowerCase(); let m;
    if ((m = s.match(/^#?([0-9a-f]{3})$/))) return [...m[1]].map(c => parseInt(c + c, 16));
    if ((m = s.match(/^#?([0-9a-f]{6})$/))) return [0, 2, 4].map(i => parseInt(m[1].slice(i, i + 2), 16));
    if ((m = s.match(/^rgba?\(?\s*(\d+)[\s,]+(\d+)[\s,]+(\d+)/))) return [m[1], m[2], m[3]].map(v => clamp(+v, 0, 255));
    if ((m = s.match(/^hsla?\(?\s*([\d.]+)[\s,]+([\d.]+)%?[\s,]+([\d.]+)%?/))) return hsl2rgb(+m[1], +m[2], +m[3]);
    return null;
  }
  function rgb2hsl(r, g, b) { r /= 255; g /= 255; b /= 255; const M = Math.max(r, g, b), n = Math.min(r, g, b), l = (M + n) / 2; let h = 0, s = 0; if (M !== n) { const d = M - n; s = l > .5 ? d / (2 - M - n) : d / (M + n); h = M === r ? (g - b) / d + (g < b ? 6 : 0) : M === g ? (b - r) / d + 2 : (r - g) / d + 4; h *= 60; } return [Math.round(h), Math.round(s * 100), Math.round(l * 100)]; }
  function hsl2rgb(h, s, l) { s /= 100; l /= 100; const k = n => (n + h / 30) % 12, a = s * Math.min(l, 1 - l), f = n => l - a * Math.max(-1, Math.min(k(n) - 3, 9 - k(n), 1)); return [f(0) * 255, f(8) * 255, f(4) * 255].map(Math.round); }
  const lum = c => { const [r, g, b] = c.map(v => { v /= 255; return v <= .03928 ? v / 12.92 : Math.pow((v + .055) / 1.055, 2.4); }); return .2126 * r + .7152 * g + .0722 * b; };
  const ratio = (a, b) => { const x = lum(a), y = lum(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05); };
  function show(c) {
    const [r, g, b] = c, H = hex(r, g, b), [h, s, l] = rgb2hsl(r, g, b), k = 1 - Math.max(r, g, b) / 255, cm = v => k === 1 ? 0 : Math.round((1 - v / 255 - k) / (1 - k) * 100);
    $('#pick').value = H; $('#sw').style.background = H;
    const rows = [['HEX', H.toUpperCase()], ['RGB', `rgb(${r}, ${g}, ${b})`], ['HSL', `hsl(${h}, ${s}%, ${l}%)`], ['CMYK (대략)', `${cm(r)}, ${cm(g)}, ${cm(b)}, ${Math.round(k * 100)}`]];
    $('#codes').innerHTML = '<div class="tbl"><table>' + rows.map(([a, v]) => `<tr><th style="width:8em">${a}</th><td><code>${v}</code> <button type="button" class="ib" data-c="${v}">복사</button></td></tr>`).join('') + '</table></div>';
    const w = ratio(c, [255, 255, 255]), bk = ratio(c, [0, 0, 0]), grade = v => v >= 7 ? 'AAA 통과' : v >= 4.5 ? 'AA 통과' : v >= 3 ? '큰 글자만 AA' : '부족';
    $('#con').innerHTML = `<div class="row"><div style="background:${H};color:#fff;padding:14px;border-radius:12px;font-weight:700">흰 글자 ${w.toFixed(2)}:1 · ${grade(w)}</div><div style="background:${H};color:#000;padding:14px;border-radius:12px;font-weight:700">검정 글자 ${bk.toFixed(2)}:1 · ${grade(bk)}</div></div>`;
    $('#tints').innerHTML = [90, 75, 60, 45, 30, 15].map(L => { const x = hex(...hsl2rgb(h, s, L)); return `<button type="button" class="ib" data-set="${x}" title="${x}" style="background:${x};width:44px;height:44px;border-radius:10px"></button>`; }).join('');
  }
  function fromText() { const c = parse($('#in').value); if (c) show(c); }
  $('#in').addEventListener('input', fromText); $('#pick').addEventListener('input', () => { $('#in').value = $('#pick').value; fromText(); });
  document.addEventListener('click', async e => { const b = e.target.closest('[data-c]'); if (b) { try { await navigator.clipboard.writeText(b.dataset.c); toast('복사했어요.'); } catch { toast('복사가 막혔어요.'); } } const t = e.target.closest('[data-set]'); if (t) { $('#in').value = t.dataset.set; fromText(); } });
  // 사진에서 색 뽑기
  const cv = $('#cv'), cx = cv.getContext('2d', { willReadFrequently: true });
  TT.dropzone($('#drop'), $('#file'), async files => { try { const img = await TT.loadImg(files[0]), k = Math.min(1, 900 / Math.max(img.naturalWidth, img.naturalHeight)); cv.width = Math.round(img.naturalWidth * k); cv.height = Math.round(img.naturalHeight * k); cx.drawImage(img, 0, 0, cv.width, cv.height); $('#cvw').hidden = false; } catch (e) { toast(e.message); } });
  cv.addEventListener('click', e => { const r = cv.getBoundingClientRect(), x = Math.floor((e.clientX - r.left) * cv.width / r.width), y = Math.floor((e.clientY - r.top) * cv.height / r.height), d = cx.getImageData(x, y, 1, 1).data; $('#in').value = hex(d[0], d[1], d[2]); fromText(); });
  window.__color = { parse, ratio, rgb2hsl, hsl2rgb };
  $('#in').value = '#d63d1a'; fromText();
})();
