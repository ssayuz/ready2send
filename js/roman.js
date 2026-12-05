/* Ready2Send — 한글 이름·주소 로마자 표기 (국어의 로마자 표기법 기준) */
(function () {
  const { $, toast, esc } = TT;
  const CHO = ['g', 'kk', 'n', 'd', 'tt', 'r', 'm', 'b', 'pp', 's', 'ss', '', 'j', 'jj', 'ch', 'k', 't', 'p', 'h'];
  const JUNG = ['a', 'ae', 'ya', 'yae', 'eo', 'e', 'yeo', 'ye', 'o', 'wa', 'wae', 'oe', 'yo', 'u', 'wo', 'we', 'wi', 'yu', 'eu', 'ui', 'i'];
  // 받침 대표음: 0없음 ㄱㄲㄳㄴㄵㄶㄷㄹㄺㄻㄼㄽㄾㄿㅀㅁㅂㅄㅅㅆㅇㅈㅊㅋㅌㅍㅎ
  const JONG = ['', 'k', 'k', 'k', 'n', 'n', 'n', 't', 'l', 'k', 'm', 'l', 'l', 'l', 'p', 'l', 'm', 'p', 'p', 't', 't', 'ng', 't', 't', 'k', 't', 'p', 't'];
  // 받침이 다음 ㅇ으로 넘어갈 때의 소리 (연음)
  const LINK = ['', 'g', 'kk', 'gs', 'n', 'nj', 'n', 'd', 'r', 'lg', 'lm', 'lb', 'ls', 'lt', 'lp', 'r', 'm', 'b', 'bs', 's', 'ss', '', 'j', 'ch', 'k', 't', 'p', ''];
  const SUR = { '김': ['Gim', 'Kim'], '이': ['I', 'Lee, Yi, Rhee'], '박': ['Bak', 'Park'], '최': ['Choe', 'Choi'], '정': ['Jeong', 'Jung, Chung'], '강': ['Gang', 'Kang'], '조': ['Jo', 'Cho'], '윤': ['Yun', 'Yoon'], '장': ['Jang', 'Chang'], '임': ['Im', 'Lim'], '한': ['Han', 'Han'], '오': ['O', 'Oh'], '서': ['Seo', 'Suh'], '신': ['Sin', 'Shin'], '권': ['Gwon', 'Kwon'], '황': ['Hwang', 'Hwang'], '안': ['An', 'Ahn'], '송': ['Song', 'Song'], '류': ['Ryu', 'Ryu, Yoo'], '유': ['Yu', 'Yoo'], '전': ['Jeon', 'Jun, Chun'], '홍': ['Hong', 'Hong'], '고': ['Go', 'Ko'], '문': ['Mun', 'Moon'], '양': ['Yang', 'Yang'], '손': ['Son', 'Son'], '배': ['Bae', 'Bae'], '백': ['Baek', 'Baek, Paik'], '허': ['Heo', 'Huh'], '남': ['Nam', 'Nam'], '심': ['Sim', 'Shim'], '노': ['No', 'Noh, Roh'], '하': ['Ha', 'Ha'], '곽': ['Gwak', 'Kwak'], '성': ['Seong', 'Sung'], '차': ['Cha', 'Cha'], '주': ['Ju', 'Joo'], '우': ['U', 'Woo'], '구': ['Gu', 'Koo, Ku'], '민': ['Min', 'Min'], '진': ['Jin', 'Jin'], '나': ['Na', 'Na'], '지': ['Ji', 'Ji'], '엄': ['Eom', 'Um'], '채': ['Chae', 'Chae'], '원': ['Won', 'Won'], '천': ['Cheon', 'Chun'], '방': ['Bang', 'Bang'], '공': ['Gong', 'Kong'], '현': ['Hyeon', 'Hyun'], '함': ['Ham', 'Ham'], '변': ['Byeon', 'Byun'], '염': ['Yeom', 'Yeom'], '여': ['Yeo', 'Yeo'], '추': ['Chu', 'Choo'], '도': ['Do', 'Do'], '소': ['So', 'So'], '석': ['Seok', 'Seok, Suk'], '선': ['Seon', 'Sun'], '설': ['Seol', 'Seol, Sul'], '마': ['Ma', 'Ma'], '길': ['Gil', 'Kil'], '연': ['Yeon', 'Yeon, Youn'], '표': ['Pyo', 'Pyo'], '명': ['Myeong', 'Myung'], '기': ['Gi', 'Ki'], '반': ['Ban', 'Ban'], '왕': ['Wang', 'Wang'], '금': ['Geum', 'Keum'], '옥': ['Ok', 'Ok'], '육': ['Yuk', 'Yook'], '인': ['In', 'In'], '맹': ['Maeng', 'Maeng'], '제': ['Je', 'Je'], '모': ['Mo', 'Mo'], '탁': ['Tak', 'Tak'], '국': ['Guk', 'Kook'], '은': ['Eun', 'Eun'], '편': ['Pyeon', 'Pyun'], '용': ['Yong', 'Yong'], '예': ['Ye', 'Yeh'], '경': ['Gyeong', 'Kyung'], '봉': ['Bong', 'Bong'], '부': ['Bu', 'Boo'], '황보': ['Hwangbo', 'Hwangbo'], '남궁': ['Namgung', 'Namkung'], '제갈': ['Jegal', 'Chegal'], '선우': ['Seonu', 'Sunwoo'], '독고': ['Dokgo', 'Dokko'] };
  const parts = ch => { const c = ch.charCodeAt(0) - 0xAC00; return c < 0 || c > 11171 ? null : [Math.floor(c / 588), Math.floor(c % 588 / 28), c % 28]; };
  // 이름: 음운 변화 반영 안 함 (음절마다)
  function syl(ch) { const p = parts(ch); if (!p) return ch; return CHO[p[0]] + JUNG[p[1]] + JONG[p[2]]; }
  function nameRom(s) { return [...s].map(syl).join(''); }
  // 일반 낱말: 연음·ㄹㄹ·기본 비음화 반영
  function wordRom(s) {
    const C = [...s], a = C.map(parts), out = [];
    a.forEach((p, i) => {
      if (!p) { out.push(C[i]); return; }
      const n = a[i + 1], prev = a[i - 1];
      let cho = CHO[p[0]];
      if (prev && p[0] === 11 && prev[2] && LINK[prev[2]] !== '') cho = ''; // 앞에서 넘어옴
      if (prev && p[0] === 5 && (prev[2] === 8 || prev[2] === 4)) cho = 'l'; // ㄹㄹ, ㄴㄹ → ll
      if (prev && p[0] === 2 && prev[2] === 8) cho = 'l'; // ㄹㄴ → ll
      if (prev && p[0] === 5 && prev[2] !== 8 && prev[2] !== 4 && prev[2]) cho = 'n'; // ㅁㅇㄱㅂ + ㄹ → n (종로 Jongno, 독립 Dongnip)
      let jong = JONG[p[2]];
      if (n && p[2]) {
        if (n[0] === 11 && p[2] === 27) jong = '';
        else if (n[0] === 11 && LINK[p[2]] !== '') jong = LINK[p[2]];
        else if (n[0] === 2 || n[0] === 6) { if (jong === 'k') jong = 'ng'; else if (jong === 'p') jong = 'm'; else if (jong === 't') jong = 'n'; }
        else if (n[0] === 5 && p[2] === 4) jong = 'l';
        else if (n[0] === 5) { if (jong === 'k') jong = 'ng'; else if (jong === 'p') jong = 'm'; }
      }
      out.push(cho + JUNG[p[1]] + jong);
    });
    return out.join('');
  }
  const cap = w => w ? w[0].toUpperCase() + w.slice(1) : w;
  function run() {
    const v = $('#name').value.replace(/\s+/g, ''), w = $('#word').value.trim();
    if (v) {
      const sur = v.length >= 3 && SUR[v.slice(0, 2)] ? v.slice(0, 2) : v[0], given = v.slice(sur.length), S = SUR[sur] || [cap(nameRom(sur)), cap(nameRom(sur))];
      const g = nameRom(given), gs = [...given].map(syl);
      const rows = [
        ['표준 (붙여 쓰기)', `${S[0].toUpperCase()} ${cap(g)}`],
        ['표준 (붙임표 허용)', `${S[0].toUpperCase()} ${cap(gs.join('-'))}`],
        ['여권식 (성 대문자, 이름 붙여)', `${S[0].toUpperCase()} ${g.toUpperCase()}`],
        ['성 표기로 흔히 쓰는 것', S[1]],
      ];
      $('#out').innerHTML = '<div class="tbl"><table>' + rows.map(([a, b]) => `<tr><th style="width:13em">${a}</th><td><b style="font-size:18px">${esc(b)}</b> <button type="button" class="ib" data-c="${esc(b)}">복사</button></td></tr>`).join('') + '</table></div>';
    } else $('#out').innerHTML = '<p class="mut">한글 이름을 넣으세요.</p>';
    $('#wout').innerHTML = w ? `<b style="font-size:18px">${esc(w.split(/(\s+)/).map(x => /\s/.test(x) ? x : cap(wordRom(x))).join(''))}</b>` : '<span class="mut">낱말·주소를 넣으세요.</span>';
  }
  document.addEventListener('click', async e => { const b = e.target.closest('[data-c]'); if (!b) return; try { await navigator.clipboard.writeText(b.dataset.c); toast('복사했어요.'); } catch { toast('복사가 막혔어요.'); } });
  ['#name', '#word'].forEach(s => $(s).addEventListener('input', run));
  window.__rom = { nameRom, wordRom };
  run();
})();
