/* Ready2Send — 띠·별자리·나이: 생년월일로 띠(12지), 60갑자, 별자리, 만 나이 */
(function () {
  const { $ } = TT;
  const Z = ['쥐', '소', '호랑이', '토끼', '용', '뱀', '말', '양', '원숭이', '닭', '개', '돼지'], ZI = ['🐭', '🐮', '🐯', '🐰', '🐲', '🐍', '🐴', '🐑', '🐵', '🐔', '🐶', '🐷'];
  const GAN = '갑을병정무기경신임계', JI = '자축인묘진사오미신유술해', GC = ['푸른', '푸른', '붉은', '붉은', '노란', '노란', '흰', '흰', '검은', '검은'];
  const STAR = [[1, 20, '물병자리', '♒'], [2, 19, '물고기자리', '♓'], [3, 21, '양자리', '♈'], [4, 20, '황소자리', '♉'], [5, 21, '쌍둥이자리', '♊'], [6, 22, '게자리', '♋'], [7, 23, '사자자리', '♌'], [8, 23, '처녀자리', '♍'], [9, 23, '천칭자리', '♎'], [10, 23, '전갈자리', '♏'], [11, 23, '사수자리', '♐'], [12, 22, '염소자리', '♑']];
  const zi = y => ((y - 4) % 12 + 12) % 12, gan = y => ((y - 4) % 10 + 10) % 10;
  function star(m, d) { for (let i = STAR.length - 1; i >= 0; i--) { const [sm, sd] = STAR[i]; if (m > sm || (m === sm && d >= sd)) return STAR[i].slice(2); } return STAR[11].slice(2); }
  function run() {
    const v = $('#b').value; if (!v) return;
    const b = new Date(v + 'T00:00'), y = b.getFullYear(), m = b.getMonth() + 1, d = b.getDate(), t = new Date();
    let age = t.getFullYear() - y; if (t.getMonth() + 1 < m || (t.getMonth() + 1 === m && t.getDate() < d)) age--;
    const z = zi(y), g = gan(y), [sn, si] = star(m, d), early = m === 1 || (m === 2 && d < 20);
    const thisY = t.getFullYear(), same = [-2, -1, 0, 1, 2].map(k => y + 12 * k).filter(x => x <= thisY && x > thisY - 100);
    $('#out').innerHTML = `<div class="cnt"><div><span>띠</span><b>${ZI[z]} ${Z[z]}띠</b></div><div><span>60갑자</span><b>${GAN[g]}${JI[z]}년 (${GC[g]} ${Z[z]})</b></div><div><span>별자리</span><b>${si} ${sn}</b></div><div><span>만 나이</span><b>${age}세</b></div></div>
${early ? `<p class="small warn" style="margin-top:10px">1~2월생이라면 주의: 띠는 음력 설날을, 사주는 입춘(2월 4일 무렵)을 기준으로 바뀌어요. 그해 설날 전에 태어났다면 앞 해의 <b>${Z[(z + 11) % 12]}띠 (${GAN[(g + 9) % 10]}${JI[(z + 11) % 12]}년)</b>예요.</p>` : ''}
<p class="small" style="margin-top:10px">같은 띠인 해: ${same.map(x => `${x}년생 (올해 만 ${thisY - x - 1}~${thisY - x}세)`).join(', ')}</p>`;
    const ty = +$('#yy').value || thisY;
    $('#yo').innerHTML = `${ty}년은 <b>${GAN[gan(ty)]}${JI[zi(ty)]}년, ${GC[gan(ty)]} ${Z[zi(ty)]}의 해</b>예요.`;
  }
  $('#b').value = '1995-08-15'; $('#yy').value = new Date().getFullYear();
  ['#b', '#yy'].forEach(s => $(s).addEventListener('input', run));
  window.__zz = { zi, gan, star }; run();
})();
