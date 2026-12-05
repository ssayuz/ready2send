/* Ready2Send — QR 코드 만들기 화면 */
(function () {
  const { $, toast, kb } = TT;
  const cv = $('#cv'), ctx = cv.getContext('2d');
  let kind = 'text', code = null;

  $('#kind').addEventListener('click', e => {
    const b = e.target.closest('.chip'); if (!b) return; kind = b.dataset.k;
    $('#kind').querySelectorAll('.chip').forEach(c => c.setAttribute('aria-pressed', c === b));
    $('#ktext').hidden = kind !== 'text'; $('#kwifi').hidden = kind !== 'wifi'; $('#ktel').hidden = kind !== 'tel'; update();
  });
  const wesc = s => s.replace(/([\\;,:"])/g, '\\$1');
  function payload() {
    if (kind === 'wifi') { const s = $('#ssid').value, p = $('#wpw').value, t = $('#wsec').value; if (!s) return ''; return `WIFI:T:${t};S:${wesc(s)};${t === 'nopass' ? '' : `P:${wesc(p)};`}${$('#whid').checked ? 'H:true;' : ''};`; }
    if (kind === 'tel') { const n = $('#tel').value.replace(/[^\d+]/g, ''); if (!n) return ''; const m = $('#sms').value.trim(); return m ? `SMSTO:${n}:${m}` : `tel:${n}`; }
    return $('#txt').value;
  }
  function paint(c, px, quiet) {
    const n = code.size, fg = $('#fg').value, bg = $('#bgc').value, full = (n + quiet * 2);
    const cell = Math.max(1, Math.floor(px / full)), W = cell * full;
    c.canvas.width = c.canvas.height = W;
    c.fillStyle = bg; c.fillRect(0, 0, W, W); c.fillStyle = fg;
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (code.modules[y][x]) c.fillRect((x + quiet) * cell, (y + quiet) * cell, cell, cell);
    return W;
  }
  function update() {
    const t = payload();
    if (!t) { code = null; ctx.clearRect(0, 0, cv.width, cv.height); $('#info').textContent = '내용을 넣으면 바로 만들어져요.'; ['#png', '#svg'].forEach(s => $(s).disabled = true); return; }
    try { code = QR.encode(t, $('#ecl').value); }
    catch (e) { code = null; $('#info').innerHTML = `<span class="warn">${e.message}</span>`; return; }
    paint(ctx, 480, 4);
    $('#info').textContent = `버전 ${code.version} · ${code.size}×${code.size}칸 · 오류 복원 ${{ L: '7%', M: '15%', Q: '25%', H: '30%' }[code.ecl]} · ${new TextEncoder().encode(t).length}바이트`;
    ['#png', '#svg'].forEach(s => $(s).disabled = false);
    const lowC = contrast($('#fg').value, $('#bgc').value) < 3;
    $('#cwarn').hidden = !lowC;
  }
  function contrast(a, b) {
    const L = h => { const v = [1, 3, 5].map(i => parseInt(h.substr(i, 2), 16) / 255).map(c => c <= .03928 ? c / 12.92 : ((c + .055) / 1.055) ** 2.4); return .2126 * v[0] + .7152 * v[1] + .0722 * v[2]; };
    const x = L(a), y = L(b); return (Math.max(x, y) + .05) / (Math.min(x, y) + .05);
  }
  ['#txt', '#ssid', '#wpw', '#wsec', '#whid', '#tel', '#sms', '#ecl', '#fg', '#bgc'].forEach(s => $(s).addEventListener('input', update));
  $('#png').onclick = async () => {
    if (!code) return; const c = document.createElement('canvas'), W = paint(c.getContext('2d'), +$('#px').value, 4);
    const blob = await TT.toBlob(c, 'image/png'); TT.download(blob, 'QR코드.png');
    $('#out').hidden = false; $('#out').innerHTML = `<b>저장했어요.</b> ${W}×${W} PNG · ${kb(blob.size)}. 뽑기 전에 휴대폰 카메라로 한 번 찍어서 열리는지 확인하세요.`;
  };
  $('#svg').onclick = () => {
    if (!code) return; const n = code.size, q = 4, W = n + q * 2; let d = '';
    for (let y = 0; y < n; y++) for (let x = 0; x < n; x++) if (code.modules[y][x]) d += `M${x + q} ${y + q}h1v1h-1z`;
    const svg = `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${W} ${W}" shape-rendering="crispEdges"><rect width="${W}" height="${W}" fill="${$('#bgc').value}"/><path d="${d}" fill="${$('#fg').value}"/></svg>`;
    TT.download(new Blob([svg], { type: 'image/svg+xml' }), 'QR코드.svg');
    $('#out').hidden = false; $('#out').innerHTML = '<b>SVG로 저장했어요.</b> 아무리 키워도 깨지지 않아 인쇄물·현수막에 좋아요.';
  };
  update();
})();
