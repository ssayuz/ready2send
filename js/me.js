/* Ready2Send — 링크 페이지 보기 (me.html). 내용은 주소 # 뒤에서 읽고, 서버에 묻지 않아요. 차단 목록만 확인해요. */
(function () {
  const root = document.getElementById('lp'), mail = document.body.dataset.mail || '';
  function fail(msg, sub) {
    root.className = 'lp-err';
    root.innerHTML = `<div><p style="font-size:44px;margin:0">🔗</p><h1>${msg}</h1><p>${sub}</p><p><a href="mylink.html">나만의 링크 페이지 만들기 →</a></p></div>`;
  }
  async function blocked(pid) {
    try {
      const r = await fetch('blocked.txt', { cache: 'no-store' });
      if (!r.ok) return false;
      return (await r.text()).split(/\s+/).includes(pid);
    } catch (e) { return false; }
  }
  async function show() {
    const h = location.hash.slice(1);
    if (!h) { location.replace('mylink.html'); return; }
    let d, pid;
    try { d = await LP.dec(h); pid = await LP.id(h); } catch (e) { fail('링크 페이지를 열 수 없어요', '링크가 중간에 잘렸거나 잘못 복사됐을 수 있어요. 받은 링크를 끝까지 다시 복사해 열어 보세요.'); return; }
    if (await blocked(pid)) { fail('신고되어 볼 수 없는 페이지예요', '이용약관을 어긴 내용이 있어 운영자가 차단했어요. 이 페이지에서 받은 안내대로 로그인하거나 돈을 보내지 마세요.'); return; }
    const report = mail ? `mailto:${mail}?subject=${encodeURIComponent('[링크 페이지 신고] ' + pid)}&body=${encodeURIComponent('신고 번호: ' + pid + '\n문제가 된 링크 주소: (붙여 넣어 주세요)\n신고 사유: \n')}` : '';
    LP.render(root, d, { report, title: true });
  }
  window.addEventListener('hashchange', show);
  show();
})();
