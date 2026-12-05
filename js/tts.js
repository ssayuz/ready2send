/* Ready2Send — 글 읽어 주기 (브라우저 음성 합성) */
(function () {
  const { $, toast } = TT;
  const sy = window.speechSynthesis;
  if (!sy) { $('#vw').innerHTML = '<p class="warn">이 브라우저는 읽어 주기를 지원하지 않아요. 크롬·사파리·엣지 최신판에서 열어 주세요.</p>'; return; }
  let voices = [];
  function load() {
    voices = sy.getVoices().filter(v => /^ko/i.test(v.lang)).concat(sy.getVoices().filter(v => !/^ko/i.test(v.lang)));
    if (!voices.length) return;
    const local = voices.findIndex(v => /^ko/i.test(v.lang) && v.localService);
    $('#voice').innerHTML = voices.map((v, i) => `<option value="${i}">${v.name} (${v.lang})${v.localService ? ' · 기기 음성' : ' · 온라인 음성'}</option>`).join('');
    $('#voice').value = String(local >= 0 ? local : 0); note();
  }
  function note() { const v = voices[+$('#voice').value]; $('#vnote').innerHTML = v && !v.localService ? '⚠️ <b>온라인 음성</b>은 글을 음성 회사 서버로 보내 소리를 만들어요. 개인정보가 든 글은 "기기 음성"을 고르세요.' : '🔒 기기 음성은 글을 밖으로 보내지 않고 이 기기에서 읽어요.'; }
  load(); sy.onvoiceschanged = load; $('#voice').addEventListener('change', note);
  ['#rate', '#pitch'].forEach(s => $(s).addEventListener('input', () => { $(s + 'v').textContent = (+$(s).value).toFixed(1); }));
  // 긴 글은 문장 단위로 나눠 읽기 (일부 브라우저의 길이 제한 회피)
  function chunks(t) { return t.replace(/\s+/g, ' ').match(/[^.!?。\n]{1,180}[.!?。]?/g) || []; }
  $('#play').onclick = () => {
    const t = $('#ta').value.trim(); if (!t) { toast('읽을 글을 넣어 주세요.'); return; }
    sy.cancel(); const v = voices[+$('#voice').value];
    chunks(t).forEach((c, i, a) => { const u = new SpeechSynthesisUtterance(c); if (v) { u.voice = v; u.lang = v.lang; } else u.lang = 'ko-KR'; u.rate = +$('#rate').value; u.pitch = +$('#pitch').value; if (i === a.length - 1) u.onend = () => { $('#state').textContent = '다 읽었어요.'; }; sy.speak(u); });
    $('#state').textContent = '읽는 중…';
  };
  $('#pause').onclick = () => { if (sy.paused) { sy.resume(); $('#state').textContent = '읽는 중…'; } else { sy.pause(); $('#state').textContent = '잠시 멈춤'; } };
  $('#stop').onclick = () => { sy.cancel(); $('#state').textContent = '멈췄어요.'; };
  const ta = $('#ta'), cnt = () => { const n = ta.value.replace(/\s/g, '').length; $('#len').textContent = `${n.toLocaleString()}자 · 약 ${Math.max(1, Math.round(n / 350))}분`; };
  ta.addEventListener('input', cnt); cnt();
})();
