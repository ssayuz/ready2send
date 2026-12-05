/* Ready2Send — 학점(평점) 계산기 · 4.5/4.3 만점 · 환산 */
(function () {
  const { $, esc } = TT;
  const SC = {
    '4.5': [['A+', 4.5], ['A0', 4.0], ['B+', 3.5], ['B0', 3.0], ['C+', 2.5], ['C0', 2.0], ['D+', 1.5], ['D0', 1.0], ['F', 0], ['P', null]],
    '4.3': [['A+', 4.3], ['A0', 4.0], ['A-', 3.7], ['B+', 3.3], ['B0', 3.0], ['B-', 2.7], ['C+', 2.3], ['C0', 2.0], ['C-', 1.7], ['D+', 1.3], ['D0', 1.0], ['D-', 0.7], ['F', 0], ['P', null]],
  };
  const body = $('#rows');
  const opts = s => SC[s].map(([g, v]) => `<option value="${v === null ? 'P' : v}">${g}</option>`).join('');
  function add(name = '', cr = 3, g = '') {
    const tr = document.createElement('tr');
    tr.innerHTML = `<td><input type="text" placeholder="과목" value="${esc(name)}" aria-label="과목"></td><td><input type="number" min="0" step="0.5" value="${cr}" aria-label="학점" style="width:5em"></td><td><select aria-label="성적">${opts($('#scale').value)}</select></td><td><button type="button" class="ib" aria-label="지우기">✕</button></td>`;
    if (g) tr.querySelector('select').value = g;
    body.append(tr); run();
  }
  function run() {
    const s = +$('#scale').value; let cr = 0, pts = 0, all = 0;
    [...body.rows].forEach(r => { const c = +r.cells[1].querySelector('input').value || 0, v = r.cells[2].querySelector('select').value; all += c; if (v === 'P') return; cr += c; pts += c * +v; });
    if (!cr) { $('#out').innerHTML = '<p class="mut">과목을 넣으세요.</p>'; return; }
    const g = pts / cr, other = s === 4.5 ? 4.3 : 4.5;
    $('#out').innerHTML = `<div class="cnt"><div><span>평점 (${s} 만점)</span><b>${(Math.floor(g * 100) / 100).toFixed(2)}</b></div><div><span>이수 학점 (P 포함)</span><b>${all}</b></div>
      <div><span>${other} 만점으로 비례 환산</span><b>${(g / s * other).toFixed(2)}</b></div><div><span>100점 만점 비례 환산</span><b>${(g / s * 100).toFixed(1)}</b></div></div>
      <p class="small mut" style="margin-top:10px">평점은 둘째 자리에서 버렸어요. P(통과) 과목은 평점 계산에서 빠져요. 환산은 단순 비례값이라, 학교·기업이 정한 환산표가 있으면 그것을 따르세요.</p>`;
  }
  body.addEventListener('input', run);
  body.addEventListener('click', e => { if (e.target.closest('.ib')) { e.target.closest('tr').remove(); run(); } });
  $('#add').onclick = () => add();
  $('#scale').addEventListener('change', () => { [...body.rows].forEach(r => { const sel = r.cells[2].querySelector('select'), i = sel.selectedIndex; sel.innerHTML = opts($('#scale').value); sel.selectedIndex = Math.min(i, sel.options.length - 1); }); run(); });
  [['글쓰기', 3, '4'], ['미적분학', 3, '4.5'], ['영어회화', 2, '3.5'], ['체육', 1, 'P']].forEach(r => add(...r));
})();
