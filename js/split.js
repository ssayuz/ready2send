/* Ready2Send — 더치페이 · 모임 정산 (누가 누구에게 얼마) */
(function () {
  const { $, esc, toast } = TT;
  const won = v => Math.round(v).toLocaleString('ko-KR') + '원';
  const num = v => +String(v).replace(/[^\d.-]/g, '') || 0;
  function nbbang() {
    const t = num($('#tot').value), p = Math.max(1, Math.round(num($('#ppl').value))), u = +$('#round').value;
    if (!t) { $('#o1').innerHTML = '<span class="mut">총액을 넣으세요.</span>'; return; }
    const each = Math.ceil(t / p / u) * u, extra = each * p - t, fl = Math.floor(t / p / u) * u, rest = t - fl * (p - 1);
    $('#o1').innerHTML = `<p style="margin:0">한 사람 <b style="font-size:22px">${won(each)}</b> <span class="mut">(모두 같게, 남는 ${won(extra)}은 총무 몫)</span></p>
      <p class="small mut" style="margin:6px 0 0">또는 ${p - 1}명은 ${won(fl)}, 계산한 사람은 ${won(rest)} · 정확히 나누면 ${won(t / p)}</p>`;
  }
  ['#tot', '#ppl', '#round'].forEach(s => $(s).addEventListener('input', nbbang));
  // 정산: "이름 금액" 줄마다
  function settle(list) {
    const tot = list.reduce((a, x) => a + x.paid, 0), avg = tot / list.length;
    const cr = list.map(x => ({ n: x.n, v: x.paid - avg })).filter(x => x.v > 0.5).sort((a, b) => b.v - a.v);
    const db = list.map(x => ({ n: x.n, v: avg - x.paid })).filter(x => x.v > 0.5).sort((a, b) => b.v - a.v);
    const tr = []; let i = 0, j = 0;
    while (i < db.length && j < cr.length) { const m = Math.min(db[i].v, cr[j].v); tr.push([db[i].n, cr[j].n, m]); db[i].v -= m; cr[j].v -= m; if (db[i].v < 0.5) i++; if (cr[j].v < 0.5) j++; }
    return { tot, avg, tr };
  }
  function run2() {
    const list = $('#paid').value.split('\n').map(l => l.trim()).filter(Boolean).map(l => { const m = l.match(/^(.*?)[\s:=]+([\d,.]+)\s*원?$/) || [null, l, '0']; return { n: m[1].trim() || '?', paid: num(m[2]) }; });
    if (list.length < 2) { $('#o2').innerHTML = '<span class="mut">두 명 이상 "이름 금액"을 한 줄씩 넣으세요.</span>'; return; }
    const { tot, avg, tr } = settle(list);
    $('#o2').innerHTML = `<p style="margin:0 0 8px">총 ${won(tot)} · 한 사람 몫 <b>${won(avg)}</b></p>` + (tr.length ? '<ul>' + tr.map(([a, b, m]) => `<li><b>${esc(a)}</b> → <b>${esc(b)}</b> : <b>${won(Math.round(m / 10) * 10)}</b></li>`).join('') + '</ul><p class="small mut">10원 단위로 반올림했어요. 보내는 횟수가 가장 적게 짝지었어요.</p>' : '<p>모두 똑같이 냈어요. 정산할 게 없어요.</p>');
  }
  $('#paid').addEventListener('input', run2);
  $('#copy').onclick = async () => { try { await navigator.clipboard.writeText($('#o2').innerText); toast('정산 결과를 복사했어요.'); } catch { toast('복사가 막혔어요.'); } };
  window.__settle = settle; nbbang(); run2();
})();
