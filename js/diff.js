/* Ready2Send — 글 비교하기 (Myers 차이 알고리즘) */
(function () {
  const { $, esc, toast } = TT;
  function tok(s, mode) {
    if (mode === 'line') return s.split('\n').map((l, i, a) => i < a.length - 1 ? l + '\n' : l).filter((l, i, a) => l !== '' || i < a.length - 1);
    if (mode === 'word') return s.match(/\s+|[^\s]+/g) || [];
    return Array.from(s);
  }
  // 바뀐 곳 찾기: 앞뒤 같은 부분은 빼고 가운데만 Myers로
  function diff(a, b) {
    let p = 0; while (p < a.length && p < b.length && a[p] === b[p]) p++;
    let s = 0; while (s < a.length - p && s < b.length - p && a[a.length - 1 - s] === b[b.length - 1 - s]) s++;
    const A = a.slice(p, a.length - s), B = b.slice(p, b.length - s), n = A.length, m = B.length, max = n + m;
    const ops = [];
    if (max) {
      const off = max + 1, v = new Int32Array(2 * max + 3), trace = []; let done = false;
      for (let d = 0; d <= max && !done; d++) {
        if (d > 6000) return null;
        trace.push(v.slice(off - d - 1, off + d + 2));
        for (let k = -d; k <= d; k += 2) {
          let x = (k === -d || (k !== d && v[off + k - 1] < v[off + k + 1])) ? v[off + k + 1] : v[off + k - 1] + 1, y = x - k;
          while (x < n && y < m && A[x] === B[y]) { x++; y++; }
          v[off + k] = x; if (x >= n && y >= m) { done = true; break; }
        }
      }
      let x = n, y = m;
      for (let d = trace.length - 1; d >= 0; d--) {
        const t = trace[d], g = k => t[k + d + 1], k = x - y;
        const pk = (k === -d || (k !== d && g(k - 1) < g(k + 1))) ? k + 1 : k - 1, px = d ? g(pk) : 0, py = px - pk;
        while (x > px && y > py) { ops.push([0, A[--x]]); y--; }
        if (d > 0) { if (x === px) ops.push([1, B[--y]]); else ops.push([-1, A[--x]]); }
      }
      ops.reverse();
    }
    const all = a.slice(0, p).map(t => [0, t]).concat(ops, a.slice(a.length - s).map(t => [0, t]));
    const seg = []; all.forEach(([o, t]) => { const l = seg[seg.length - 1]; if (l && l[0] === o) l[1] += t; else seg.push([o, t]); });
    return seg;
  }
  function run() {
    const a = $('#ta').value, b = $('#tb').value, mode = $('#mode').value;
    if (!a && !b) { $('#out').innerHTML = '<span class="mut">두 글을 넣으면 바뀐 곳이 여기에 보여요.</span>'; $('#sum').textContent = ''; return; }
    const seg = diff(tok(a, mode), tok(b, mode));
    if (!seg) { $('#out').innerHTML = '<p class="warn">두 글이 너무 많이 달라서 비교할 수 없어요. "줄 단위"로 바꿔 보세요.</p>'; return; }
    let add = 0, del = 0; const nl = s => esc(s).replace(/\n/g, '↵<br>');
    $('#out').innerHTML = seg.map(([o, t]) => { const c = [...t.replace(/\s/g, '')].length; if (o > 0) { add += c; return `<ins>${nl(t)}</ins>`; } if (o < 0) { del += c; return `<del>${nl(t)}</del>`; } return esc(t).replace(/\n/g, '<br>'); }).join('');
    $('#sum').innerHTML = add || del ? `<b style="color:#2b8a3e">+${add.toLocaleString()}자 추가</b> · <b style="color:#c92a2a">−${del.toLocaleString()}자 삭제</b> <span class="mut">(공백 제외)</span>` : '<b>두 글이 똑같아요.</b>';
  }
  let t = 0; const later = () => { clearTimeout(t); t = setTimeout(run, 150); };
  ['#ta', '#tb'].forEach(s => $(s).addEventListener('input', later)); $('#mode').addEventListener('change', run);
  $('#swap').onclick = () => { const x = $('#ta').value; $('#ta').value = $('#tb').value; $('#tb').value = x; run(); };
  $('#ex').onclick = () => { $('#ta').value = '저는 고객의 목소리에 귀 기울이는 사람입니다.\n아르바이트를 하며 3년 동안 매장을 관리했습니다.'; $('#tb').value = '저는 고객의 목소리에 끝까지 귀 기울이는 사람입니다.\n카페 아르바이트를 하며 2년 동안 매장 운영을 맡았습니다.'; run(); };
  run();
})();
