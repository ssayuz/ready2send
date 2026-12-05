/* Ready2Send — 제비뽑기 · 조 나누기 · 순서 정하기 (crypto 난수) */
(function () {
  const { $, toast, esc } = TT;
  function rnd(n) { const lim = Math.floor(0x100000000 / n) * n, b = new Uint32Array(1); do crypto.getRandomValues(b); while (b[0] >= lim); return b[0] % n; }
  const shuffle = a => { a = [...a]; for (let i = a.length - 1; i > 0; i--) { const j = rnd(i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; };
  const names = () => $('#ta').value.split(/[\n,]/).map(s => s.trim()).filter(Boolean);
  const show = h => { $('#out').innerHTML = h; $('#out').hidden = false; };
  const stamp = () => `<p class="small mut" style="margin:10px 0 0">${new Date().toLocaleString('ko-KR')} 뽑음 · 화면을 캡처해 두면 기록이 돼요.</p>`;
  $('#bPick').onclick = () => {
    const L = names(), k = Math.max(1, +$('#k').value || 1); if (!L.length) { toast('이름을 넣어 주세요.'); return; }
    if (k > L.length) { toast(`${L.length}명보다 많이 뽑을 수 없어요.`); return; }
    show(`<h3>🎉 당첨 ${k}명</h3><ol>${shuffle(L).slice(0, k).map(n => `<li><b style="font-size:20px">${esc(n)}</b></li>`).join('')}</ol>${stamp()}`);
  };
  $('#bGroup').onclick = () => {
    const L = names(), g = Math.max(2, +$('#g').value || 2); if (L.length < g) { toast(`조 수보다 사람이 많아야 해요.`); return; }
    const s = shuffle(L), G = Array.from({ length: g }, () => []); s.forEach((n, i) => G[i % g].push(n));
    show(`<div class="tools" style="grid-template-columns:repeat(auto-fit,minmax(160px,1fr))">${G.map((x, i) => `<div class="panel"><h3>${i + 1}조 (${x.length}명)</h3><p style="margin:0">${x.map(esc).join(', ')}</p></div>`).join('')}</div>${stamp()}`);
  };
  $('#bOrder').onclick = () => { const L = names(); if (!L.length) { toast('이름을 넣어 주세요.'); return; } show(`<h3>순서</h3><ol>${shuffle(L).map(n => `<li>${esc(n)}</li>`).join('')}</ol>${stamp()}`); };
  $('#bNum').onclick = () => {
    const a = +$('#na').value, b = +$('#nb').value, k = Math.max(1, +$('#nk').value || 1), lo = Math.min(a, b), hi = Math.max(a, b);
    if (!isFinite(lo) || !isFinite(hi) || hi - lo > 1e6) { toast('범위를 확인해 주세요.'); return; }
    if ($('#nu').checked && k > hi - lo + 1) { toast('범위보다 많이 뽑을 수 없어요.'); return; }
    const out = []; const seen = new Set(); while (out.length < k) { const v = lo + rnd(hi - lo + 1); if ($('#nu').checked && seen.has(v)) continue; seen.add(v); out.push(v); }
    show(`<h3>뽑힌 숫자</h3><p style="font:700 28px 'IBM Plex Sans KR',sans-serif;margin:6px 0">${out.join(', ')}</p>${stamp()}`);
  };
  $('#ex').onclick = () => { $('#ta').value = '김하늘\n이바다\n박구름\n최별\n정달\n강해\n조산\n윤숲'; };
  window.__pick = { rnd, shuffle };
})();
