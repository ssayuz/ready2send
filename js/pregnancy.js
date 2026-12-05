/* Ready2Send — 출산 예정일·임신 주수 (네겔레 법칙: 마지막 생리 시작일 + 280일, 주기 보정) */
(function () {
  const { $ } = TT;
  const fmt = d => `${d.getFullYear()}년 ${d.getMonth() + 1}월 ${d.getDate()}일`;
  const add = (d, n) => { const x = new Date(d); x.setDate(x.getDate() + n); return x; };
  const day0 = () => { const t = new Date(); t.setHours(0, 0, 0, 0); return t; };
  const M = [[4, 6, '아기집(태낭) 확인 무렵, 산부인과 첫 방문'], [6, 8, '심장 소리 확인 무렵 · 임신확인서로 국민행복카드 신청'], [11, 14, '1차 기형아 검사 · 목덜미 투명대'], [15, 20, '2차 기형아 검사 (쿼드)'], [20, 24, '정밀 초음파'], [24, 28, '임신성 당뇨 검사'], [28, 28, '임신 후기 시작 · 진료가 2주마다'], [36, 36, '진료가 매주 · 출산 가방 준비'], [37, 41, '만삭 (언제든 출산 가능)']];
  function run() {
    const v = $('#d').value; if (!v) { $('#out').innerHTML = '<p class="mut">날짜를 넣으세요.</p>'; return; }
    const d = new Date(v + 'T00:00'), cyc = +$('#cyc').value || 28;
    const adj = $('#mode').value === 'lmp' ? add(d, cyc - 28) : add(d, -280), due = add(adj, 280);
    const gd = Math.round((day0() - adj) / 864e5), w = Math.floor(gd / 7), dd = gd % 7, left = Math.round((due - day0()) / 864e5);
    const tri = w < 14 ? '초기 (1~13주)' : w < 28 ? '중기 (14~27주)' : '후기 (28주~)';
    $('#out').innerHTML = `<div class="cnt"><div><span>출산 예정일</span><b>${fmt(due)}</b></div><div><span>오늘 임신 주수</span><b>${gd >= 0 && gd < 300 ? `${w}주 ${dd}일` : '-'}</b></div><div><span>예정일까지</span><b>${left >= 0 ? `${left}일` : `${-left}일 지남`}</b></div><div><span>시기</span><b>${gd >= 0 ? tri : '-'}</b></div></div>
<div class="tbl" style="margin-top:12px"><table><tr><th>주수</th><th>날짜</th><th>이 무렵</th></tr>${M.map(([a, b, t]) => `<tr${w >= a && w <= b ? ' style="background:var(--soft,#fff3ee)"' : ''}><td>${a === b ? a : a + '~' + b}주</td><td>${fmt(add(adj, a * 7))}${a === b ? '' : ' ~ ' + fmt(add(adj, b * 7 + 6))}</td><td>${t}</td></tr>`).join('')}</table></div>`;
  }
  $('#d').value = add(day0(), -60).toISOString().slice(0, 10);
  ['#d', '#cyc', '#mode'].forEach(s => $(s).addEventListener('input', run));
  window.__preg = run; run();
})();
