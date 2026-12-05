/* Ready2Send — 만 나이 · D-day · 날짜 계산 */
(function () {
  const { $ } = TT;
  const DAY = 864e5, W = '일월화수목금토';
  const today = () => { const d = new Date(); return new Date(d.getFullYear(), d.getMonth(), d.getDate()); };
  const parse = v => { if (!v) return null; const [y, m, d] = v.split('-').map(Number); return new Date(y, m - 1, d); };
  const fmt = d => `${d.getFullYear()}년 ${d.getMonth() + 1}월 ${d.getDate()}일 (${W[d.getDay()]})`;
  const iso = d => `${d.getFullYear()}-${String(d.getMonth() + 1).padStart(2, '0')}-${String(d.getDate()).padStart(2, '0')}`;
  const diff = (a, b) => Math.round((Date.UTC(b.getFullYear(), b.getMonth(), b.getDate()) - Date.UTC(a.getFullYear(), a.getMonth(), a.getDate())) / DAY);
  const ANI = '원숭이 닭 개 돼지 쥐 소 호랑이 토끼 용 뱀 말 양'.split(' ');
  const n = v => v.toLocaleString('ko-KR');

  $('#base').value = iso(today());
  ['#birth', '#base'].forEach(s => $(s).addEventListener('input', age));
  function age() {
    const b = parse($('#birth').value), t = parse($('#base').value) || today();
    if (!b) { $('#ageOut').innerHTML = '<p class="mut">생년월일을 넣으세요.</p>'; return; }
    if (b > t) { $('#ageOut').innerHTML = '<p class="warn">기준일보다 뒤의 생일이에요.</p>'; return; }
    let a = t.getFullYear() - b.getFullYear(); if (t.getMonth() < b.getMonth() || (t.getMonth() === b.getMonth() && t.getDate() < b.getDate())) a--;
    const yearAge = t.getFullYear() - b.getFullYear(), count = yearAge + 1;
    let next = new Date(t.getFullYear(), b.getMonth(), b.getDate()); if (next < t) next = new Date(t.getFullYear() + 1, b.getMonth(), b.getDate());
    const lived = diff(b, t), dn = diff(t, next);
    $('#ageOut').innerHTML = `<div class="cnt">
      <div><span>만 나이</span><b>${a}세</b></div><div><span>연 나이 (현재 연도 − 출생 연도)</span><b>${yearAge}세</b></div>
      <div><span>세는 나이 (예전 방식)</span><b>${count}세</b></div><div><span>띠 (출생 연도 기준)</span><b>${ANI[b.getFullYear() % 12]}띠</b></div>
      <div><span>살아온 날</span><b>${n(lived + 1)}일째</b></div><div><span>다음 생일까지</span><b>${dn ? `${n(dn)}일` : '오늘!'}</b></div></div>
      <p class="small mut" style="margin-top:10px">2023년 6월 28일부터 법령·계약 등의 나이는 원칙적으로 <b>만 나이</b>로 셉니다. 병역·청소년 보호처럼 법에서 연 나이를 쓰도록 정한 경우는 예외예요. 띠는 흔히 쓰는 출생 연도 기준이며, 설날·입춘을 기준으로 보는 경우와 다를 수 있어요.</p>`;
  }
  ['#dday', '#incl'].forEach(s => $(s).addEventListener('input', dday));
  function dday() {
    const d = parse($('#dday').value); if (!d) { $('#ddOut').innerHTML = '<p class="mut">날짜를 고르세요.</p>'; return; }
    const k = diff(today(), d), inc = $('#incl').checked;
    const label = k > 0 ? `D-${n(k)}` : k < 0 ? `D+${n(-k + (inc ? 1 : 0))}` : 'D-DAY';
    $('#ddOut').innerHTML = `<p style="font:700 44px 'IBM Plex Sans KR',sans-serif;margin:6px 0">${label}</p><p>${fmt(d)}${k > 0 ? `까지 <b>${n(k)}일</b> 남았어요 (약 ${(k / 7).toFixed(1)}주).` : k < 0 ? `부터 <b>${n(-k + (inc ? 1 : 0))}일${inc ? '째' : ' 지났어요'}</b>${inc ? '예요' : ''}.` : '이 바로 오늘이에요.'}</p>`;
  }
  ['#a', '#b', '#incl2'].forEach(s => $(s).addEventListener('input', between));
  function between() {
    const a = parse($('#a').value), b = parse($('#b').value); if (!a || !b) { $('#bwOut').innerHTML = '<p class="mut">두 날짜를 고르세요.</p>'; return; }
    let k = Math.abs(diff(a, b)); if ($('#incl2').checked) k += 1;
    const [s, e] = a <= b ? [a, b] : [b, a]; let wk = 0; for (let d = new Date(s); d <= e; d.setDate(d.getDate() + 1)) if (d.getDay() % 6) wk++;
    if (!$('#incl2').checked && s.getDay() % 6) wk--;
    $('#bwOut').innerHTML = `<div class="cnt"><div><span>기간</span><b>${n(k)}일</b></div><div><span>주</span><b>${Math.floor(k / 7)}주 ${k % 7}일</b></div><div><span>평일(월~금)</span><b>${n(Math.max(0, wk))}일</b></div><div><span>개월(대략)</span><b>${(k / 30.44).toFixed(1)}개월</b></div></div><p class="small mut" style="margin-top:10px">평일 수에 공휴일은 빠지지 않아요.</p>`;
  }
  ['#from', '#plus', '#unit'].forEach(s => $(s).addEventListener('input', add));
  function add() {
    const f = parse($('#from').value), p = +$('#plus').value; if (!f || isNaN(p)) { $('#addOut').innerHTML = '<p class="mut">날짜와 숫자를 넣으세요.</p>'; return; }
    const u = $('#unit').value, d = new Date(f);
    if (u === 'd') d.setDate(d.getDate() + p); else if (u === 'w') d.setDate(d.getDate() + p * 7); else { const day = d.getDate(); d.setDate(1); d.setMonth(d.getMonth() + (u === 'm' ? p : p * 12)); d.setDate(Math.min(day, new Date(d.getFullYear(), d.getMonth() + 1, 0).getDate())); }
    $('#addOut').innerHTML = `<p style="font:700 26px 'IBM Plex Sans KR',sans-serif;margin:6px 0">${fmt(d)}</p><p class="small mut">${fmt(f)}에서 ${p}${{ d: '일', w: '주', m: '개월', y: '년' }[u]} ${p >= 0 ? '뒤' : '앞'}</p>`;
  }
  $('#from').value = iso(today()); $('#a').value = iso(today());
  age(); dday(); between(); add();
})();
