/* Ready2Send — 타이머·스톱워치 (시계 기준으로 재서 탭을 바꿔도 정확해요) */
(function () {
  const { $, toast } = TT;
  const f2 = n => String(n).padStart(2, '0');
  const show = ms => { ms = Math.max(0, ms); const h = Math.floor(ms / 36e5), m = Math.floor(ms / 6e4) % 60, s = Math.floor(ms / 1e3) % 60, c = Math.floor(ms / 10) % 100; return `${h ? h + ':' : ''}${f2(m)}:${f2(s)}<small>.${f2(c)}</small>`; };
  // 스톱워치
  let sw0 = 0, swAcc = 0, swOn = false, laps = [];
  const swNow = () => swAcc + (swOn ? Date.now() - sw0 : 0);
  $('#sws').onclick = () => { if (swOn) { swAcc += Date.now() - sw0; swOn = false; } else { sw0 = Date.now(); swOn = true; } $('#sws').textContent = swOn ? '멈춤' : '시작'; };
  $('#swl').onclick = () => { if (!swOn && !swAcc) return; if (swOn) { laps.unshift(swNow()); drawLaps(); } else { swAcc = 0; laps = []; drawLaps(); } };
  function drawLaps() { $('#laps').innerHTML = laps.map((t, i) => `<div class="item"><span style="flex:1">랩 ${laps.length - i}</span><span>+${show(t - (laps[i + 1] || 0)).replace(/<[^>]+>/g, '')}</span><b style="margin-left:12px">${show(t).replace(/<[^>]+>/g, '')}</b></div>`).join(''); }
  // 타이머
  let tEnd = 0, tLeft = 0, tOn = false, ac;
  const beep = () => { try { ac = ac || new AudioContext(); [0, .35, .7, 1.4, 1.75, 2.1].forEach(t => { const o = ac.createOscillator(), g = ac.createGain(); o.frequency.value = 880; o.connect(g); g.connect(ac.destination); g.gain.setValueAtTime(.25, ac.currentTime + t); g.gain.exponentialRampToValueAtTime(.001, ac.currentTime + t + .3); o.start(ac.currentTime + t); o.stop(ac.currentTime + t + .3); }); } catch (e) { } navigator.vibrate && navigator.vibrate([300, 150, 300]); };
  const total = () => ((+$('#th').value || 0) * 3600 + (+$('#tm').value || 0) * 60 + (+$('#ts').value || 0)) * 1000;
  $('#tst').onclick = () => {
    try { ac = ac || new AudioContext(); ac.resume(); } catch (e) { }
    if (tOn) { tLeft = tEnd - Date.now(); tOn = false; } else { if (!tLeft) tLeft = total(); if (!tLeft) return toast('시간을 넣으세요'); tEnd = Date.now() + tLeft; tOn = true; }
    $('#tst').textContent = tOn ? '멈춤' : '시작';
  };
  $('#trs').onclick = () => { tOn = false; tLeft = 0; $('#tst').textContent = '시작'; document.title = $('#tst').dataset.t; };
  document.querySelectorAll('[data-p]').forEach(b => b.onclick = () => { const s = +b.dataset.p; $('#th').value = Math.floor(s / 3600); $('#tm').value = Math.floor(s / 60) % 60; $('#ts').value = s % 60; tOn = false; tLeft = 0; $('#tst').click(); });
  $('#tst').dataset.t = document.title;
  function tick() {
    $('#swv').innerHTML = show(swNow());
    if (tOn) { const l = tEnd - Date.now(); if (l <= 0) { tOn = false; tLeft = 0; $('#tst').textContent = '시작'; $('#tv').innerHTML = '끝!'; document.title = '⏰ 끝! ' + $('#tst').dataset.t; beep(); toast('시간이 다 됐어요'); } else { $('#tv').innerHTML = show(l + 999).replace(/<small>.*<\/small>/, ''); document.title = '⏳ ' + show(l + 999).replace(/<small>.*<\/small>/, ''); } }
    else if (tLeft) $('#tv').innerHTML = show(tLeft + 999).replace(/<small>.*<\/small>/, '');
    else if ($('#tv').textContent !== '끝!') $('#tv').innerHTML = show(total()).replace(/<small>.*<\/small>/, '');
    requestAnimationFrame(tick);
  }
  tick();
})();
