/* Ready2Send — 줄 정리: 중복 제거, 정렬, 빈 줄, 번호, 쉼표 바꾸기, 섞기 */
(function () {
  const { $, toast } = TT;
  const ko = new Intl.Collator('ko', { numeric: true });
  function rnd(n) { const lim = Math.floor(0x100000000 / n) * n, b = new Uint32Array(1); do crypto.getRandomValues(b); while (b[0] >= lim); return b[0] % n; }
  const OPS = {
    dedup: L => { const s = new Set(); return L.filter(l => { const k = $('#ci').checked ? l.trim().toLowerCase() : l.trim(); if (s.has(k)) return false; s.add(k); return true; }); },
    sort: L => [...L].sort(ko.compare), rsort: L => [...L].sort(ko.compare).reverse(),
    len: L => [...L].sort((a, b) => a.length - b.length || ko.compare(a, b)),
    rev: L => [...L].reverse(),
    shuffle: L => { const a = [...L]; for (let i = a.length - 1; i > 0; i--) { const j = rnd(i + 1); [a[i], a[j]] = [a[j], a[i]]; } return a; },
    blank: L => L.filter(l => l.trim()), trim: L => L.map(l => l.trim()),
    num: L => L.map((l, i) => `${i + 1}. ${l}`), unnum: L => L.map(l => l.replace(/^\s*(\d+[.)]|[-*•·])\s*/, '')),
    comma: L => [L.map(l => l.trim()).filter(Boolean).join(', ')], split: L => L.join('\n').split(/\s*[,，、;]\s*/).filter(Boolean),
  };
  function stat() { const L = $('#ta').value.split('\n'), n = L.filter(l => l.trim()).length, u = new Set(L.map(l => l.trim()).filter(Boolean)).size; $('#st').textContent = `${n}줄 · 서로 다른 줄 ${u}개${n - u ? ` · 겹치는 줄 ${n - u}개` : ''}`; }
  $('#ops').addEventListener('click', e => {
    const b = e.target.closest('[data-op]'); if (!b) return;
    const before = $('#ta').value; $('#undo').dataset.v = before;
    $('#ta').value = OPS[b.dataset.op](before.split('\n')).join('\n'); stat(); $('#undo').disabled = false;
  });
  $('#undo').onclick = () => { $('#ta').value = $('#undo').dataset.v || ''; $('#undo').disabled = true; stat(); };
  $('#copy').onclick = async () => { try { await navigator.clipboard.writeText($('#ta').value); toast('복사했어요.'); } catch { toast('복사가 막혔어요.'); } };
  $('#ta').addEventListener('input', stat); stat();
  window.__lines = OPS;
})();
