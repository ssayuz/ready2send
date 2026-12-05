/* Ready2Send — 내 링크 페이지 만들기. 입력한 내용은 주소(#) 안에만 담기고, 초안은 이 기기(localStorage)에만 저장돼요. */
(function () {
  const { $, toast, download } = TT;
  const KEY = 'r2s-mylink', MAXL = 12;
  const SAMPLE = { n: '소금빵 굽는 집', b: '동네 작은 빵집이에요.\n매일 오전 10시에 문을 열어요 🥐', a: '🥐', t: 0,
    l: [['인스타그램', 'instagram.com/'], ['네이버 지도에서 찾기', 'map.naver.com/'], ['전화 주문', '010-0000-0000']] };
  const box = $('#links'), pv = $('#pv');
  let photo = '', url = '', timer = 0;

  // 테마 고르기
  $('#t').innerHTML = LP.THEMES.map((t, i) => `<option value="${i}">${t[0]}</option>`).join('');

  function row(lab = '', u = '') {
    const r = document.createElement('div');
    r.className = 'lrow';
    r.style.cssText = "display:grid;grid-template-columns:1fr auto auto auto;grid-template-areas:'lab up dn x' 'u u u u';gap:6px;margin-bottom:12px;padding-bottom:12px;border-bottom:1px dashed var(--line);align-items:center";
    r.innerHTML = `<input type="text" style="grid-area:lab;min-width:0" class="lab" maxlength="50" placeholder="버튼 이름 (예: 인스타그램)" aria-label="버튼 이름">
<input type="text" style="grid-area:u;min-width:0" class="u" maxlength="600" placeholder="주소·메일·전화번호" aria-label="링크 주소" inputmode="url" autocomplete="off">
<button type="button" class="ib" data-a="up" aria-label="위로">↑</button><button type="button" class="ib" data-a="dn" aria-label="아래로">↓</button><button type="button" class="ib" data-a="x" aria-label="지우기">✕</button>`;
    r.querySelector('.lab').value = lab; r.querySelector('.u').value = u;
    box.append(r);
  }
  function collect() {
    return {
      n: $('#n').value.trim(), b: $('#b').value.trim(), t: +$('#t').value,
      a: photo || $('#emo').value.trim(),
      l: [...box.querySelectorAll('.lrow')].map(r => [r.querySelector('.lab').value, r.querySelector('.u').value]),
    };
  }
  function fill(d) {
    $('#n').value = d.n || ''; $('#b').value = d.b || ''; $('#t').value = d.t || 0;
    photo = (d.a || '').startsWith('data:') ? d.a : '';
    $('#emo').value = photo ? '' : (d.a || '');
    box.textContent = ''; (d.l || []).forEach(([a, b]) => row(a, b));
    if (!d.l || !d.l.length) row();
    photoUi();
  }
  function photoUi() {
    $('#phx').hidden = !photo;
    $('#emo').disabled = !!photo;
    $('#phinfo').textContent = photo ? `사진 넣음 (링크가 약 ${Math.round(photo.length / 1000)}천 자 길어져요)` : '';
  }
  function checkRows() {
    // 주소 칸 옆에 잘못된 주소 표시
    box.querySelectorAll('.lrow').forEach(r => {
      const u = r.querySelector('.u'), ok = !u.value.trim() || LP.safeUrl(u.value);
      u.style.borderColor = ok ? '' : '#e03131';
      u.title = ok ? '' : 'http(s) 주소, 이메일, 전화번호만 넣을 수 있어요';
    });
    $('#add').disabled = box.children.length >= MAXL;
  }

  async function update() {
    const d = collect();
    checkRows();
    LP.render(pv, d);
    const h = await LP.enc(d);
    url = new URL('me.html', location.href).href + '#' + h;
    $('#url').value = url;
    $('#open').href = url;
    const n = url.length;
    $('#len').innerHTML = h.length > LP.MAXH ? `<span class="warn">링크가 너무 길어요 (${n.toLocaleString()}자). 사진을 빼거나 글을 줄여 주세요.</span>`
      : n > 2000 ? `링크 길이 ${n.toLocaleString()}자 · <span class="warn">사진 때문에 길어요. 일부 문자·SNS에서는 잘릴 수 있으니 사진 대신 이모지를 쓰면 짧아져요.</span>`
        : `링크 길이 ${n.toLocaleString()}자 · 어디에 붙여도 괜찮은 길이예요.`;
    qr();
    try { localStorage.setItem(KEY, JSON.stringify(d)); } catch (e) { }
  }
  const later = () => { clearTimeout(timer); timer = setTimeout(update, 180); };

  // QR 코드 (자체 인코더)
  function qr() {
    const cv = $('#qr'), c = cv.getContext('2d');
    let code;
    try { code = QR.encode(url, 'L'); } catch (e) { code = null; }
    $('#qrs').disabled = !code;
    if (!code) { cv.width = cv.height = 0; $('#qri').textContent = '링크가 길어서 QR 코드에 다 들어가지 않아요. 사진을 빼면 QR을 만들 수 있어요.'; return; }
    const q = 4, full = code.size + q * 2, cell = Math.max(2, Math.floor(480 / full)), W = cell * full;
    cv.width = cv.height = W; c.fillStyle = '#fff'; c.fillRect(0, 0, W, W); c.fillStyle = '#000';
    for (let y = 0; y < code.size; y++) for (let x = 0; x < code.size; x++) if (code.modules[y][x]) c.fillRect((x + q) * cell, (y + q) * cell, cell, cell);
    $('#qri').textContent = `QR 버전 ${code.version} · 명함·전단·가게 계산대에 붙여 두세요.`;
  }

  // 사진: 가운데를 정사각형으로 잘라 작게
  async function addPhoto(file) {
    try {
      const img = await TT.loadImg(file), s = Math.min(img.naturalWidth, img.naturalHeight);
      const cv = document.createElement('canvas'); cv.width = cv.height = 112;
      cv.getContext('2d').drawImage(img, (img.naturalWidth - s) / 2, (img.naturalHeight - s) / 2, s, s, 0, 0, 112, 112);
      let q = .72, d = cv.toDataURL('image/jpeg', q);
      while (d.length > 9000 && q > .3) { q -= .1; d = cv.toDataURL('image/jpeg', q); }
      photo = d; photoUi(); update();
    } catch (e) { toast(e.message); }
  }

  // 이벤트
  ['#n', '#b', '#emo'].forEach(s => $(s).addEventListener('input', later));
  $('#t').addEventListener('change', update);
  box.addEventListener('input', later);
  box.addEventListener('click', e => {
    const b = e.target.closest('button'); if (!b) return;
    const r = b.closest('.lrow');
    if (b.dataset.a === 'x') r.remove();
    if (b.dataset.a === 'up' && r.previousElementSibling) box.insertBefore(r, r.previousElementSibling);
    if (b.dataset.a === 'dn' && r.nextElementSibling) box.insertBefore(r.nextElementSibling, r);
    if (!box.children.length) row();
    update();
  });
  $('#add').addEventListener('click', () => { if (box.children.length < MAXL) { row(); box.lastElementChild.querySelector('.lab').focus(); checkRows(); } });
  $('#ph').addEventListener('click', () => $('#phf').click());
  $('#phf').addEventListener('change', e => { if (e.target.files[0]) addPhoto(e.target.files[0]); e.target.value = ''; });
  $('#phx').addEventListener('click', () => { photo = ''; photoUi(); update(); });
  $('#copy').addEventListener('click', async () => {
    try { await navigator.clipboard.writeText(url); toast('링크를 복사했어요'); }
    catch (e) { $('#url').select(); toast('복사가 막혀 있어요. 선택된 주소를 직접 복사하세요'); }
  });
  $('#share').hidden = !navigator.share;
  $('#share').addEventListener('click', () => navigator.share({ title: $('#n').value || '내 링크', url }).catch(() => { }));
  $('#qrs').addEventListener('click', () => $('#qr').toBlob(b => download(b, 'my-link-qr.png')));
  $('#html').addEventListener('click', () => download(new Blob([LP.page(collect())], { type: 'text/html' }), 'index.html'));
  $('#reset').addEventListener('click', () => { if (confirm('입력한 내용을 모두 지울까요?')) { photo = ''; fill({ t: 0, l: [] }); update(); } });
  $('#loadbtn').addEventListener('click', async () => {
    const v = $('#load').value.trim(), i = v.indexOf('#');
    try { fill(await LP.dec(i >= 0 ? v.slice(i + 1) : v)); update(); toast('불러왔어요. 고친 뒤 새 링크를 다시 공유하세요'); $('#load').value = ''; }
    catch (e) { toast('불러올 수 없는 링크예요. 전체 주소를 붙여 넣어 주세요'); }
  });

  let saved = null;
  try { saved = JSON.parse(localStorage.getItem(KEY)); } catch (e) { }
  fill(saved && typeof saved === 'object' ? saved : SAMPLE);
  update();
})();
