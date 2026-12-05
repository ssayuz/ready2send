/* Ready2Send — 견적서·영수증 만들기. 입력한 정보는 이 기기(localStorage)에만 저장하고, 인쇄·PDF·이미지로 냅니다. */
(function () {
  const { $, toast, esc, download } = TT;
  const KIND = window.BIZ_KIND || 'quote', KEY = 'r2s-biz-' + KIND, SUP = 'r2s-biz-supplier';
  const isQ = KIND === 'quote';
  const won = v => Math.round(v).toLocaleString('ko-KR');
  const D = ['', '일', '이', '삼', '사', '오', '육', '칠', '팔', '구'], S4 = ['', '십', '백', '천'], BIG = ['', '만', '억', '조'];
  function kor(n) {
    n = Math.round(n); if (!n) return '영';
    const s = String(n), g = []; for (let i = s.length; i > 0; i -= 4) g.unshift(s.slice(Math.max(0, i - 4), i));
    return g.map((x, gi) => { let t = ''; [...x.padStart(4, '0')].forEach((c, k) => { if (+c) t += D[+c] + S4[3 - k]; }); return t ? t + BIG[g.length - 1 - gi] : ''; }).join('');
  }
  const F = ['no', 'date', 'to', 'valid', 'memo', 'vat', 'word'], SF = ['biz', 'regno', 'ceo', 'addr', 'type', 'item', 'tel'];
  let stamp = '';
  const box = $('#items');
  function row(v = {}) {
    const r = document.createElement('div'); r.className = 'irow';
    r.style.cssText = `display:grid;grid-template-columns:${isQ ? '2fr 1fr' : '2fr'} 70px 1.1fr auto;gap:6px;margin-bottom:6px`;
    r.innerHTML = `<input class="nm" placeholder="품명" aria-label="품명" maxlength="60">${isQ ? '<input class="sp" placeholder="규격" aria-label="규격" maxlength="30">' : ''}<input class="q" type="number" min="0" step="any" placeholder="수량" aria-label="수량"><input class="p" inputmode="numeric" placeholder="단가" aria-label="단가"><button type="button" class="ib" aria-label="지우기">✕</button>`;
    r.querySelector('.nm').value = v.nm || ''; if (isQ) r.querySelector('.sp').value = v.sp || '';
    r.querySelector('.q').value = v.q ?? ''; r.querySelector('.p').value = v.p ? (+v.p).toLocaleString('ko-KR') : '';
    box.append(r);
  }
  const items = () => [...box.querySelectorAll('.irow')].map(r => ({ nm: r.querySelector('.nm').value.trim(), sp: isQ ? r.querySelector('.sp').value.trim() : '', q: +r.querySelector('.q').value || 0, p: +r.querySelector('.p').value.replace(/[^\d.\-]/g, '') || 0 })).filter(i => i.nm || i.p);
  function state() {
    const s = { items: items() }; F.forEach(k => { const e = $('#' + k); if (e) s[k] = e.value; });
    const sup = {}; SF.forEach(k => sup[k] = $('#' + k).value); sup.stamp = stamp; return [s, sup];
  }
  function totals(list, vat) {
    let supply = 0, tax = 0;
    const lines = list.map(i => { const amt = i.q * i.p; let s = amt, t = 0; if (vat === 'sep') t = Math.floor(amt * .1); else if (vat === 'inc') { s = Math.round(amt / 1.1); t = amt - s; } supply += s; tax += t; return { ...i, s, t }; });
    return { lines, supply, tax, total: supply + tax };
  }
  function draw() {
    const [s, sup] = state(), vat = s.vat || 'sep', T = totals(s.items, vat), e = esc;
    const date = s.date ? s.date.replace(/-/g, '. ') + '.' : '';
    const supT = `<table class="sup"><tr><th rowspan="5" class="v">공<br>급<br>자</th><th>등록번호</th><td colspan="3">${e(sup.regno)}</td></tr><tr><th>상호</th><td>${e(sup.biz)}</td><th>대표자</th><td class="st">${e(sup.ceo)}${sup.stamp ? `<img src="${sup.stamp}" alt="">` : ' (인)'}</td></tr><tr><th>주소</th><td colspan="3">${e(sup.addr)}</td></tr><tr><th>업태</th><td>${e(sup.type)}</td><th>종목</th><td>${e(sup.item)}</td></tr><tr><th>전화</th><td colspan="3">${e(sup.tel)}</td></tr></table>`;
    const head = `<tr><th style="width:2.2em">No</th><th>품명</th>${isQ ? '<th>규격</th>' : ''}<th style="width:4em">수량</th><th>단가</th><th>${vat === 'none' ? '금액' : '공급가액'}</th>${vat === 'none' ? '' : '<th>세액</th>'}</tr>`;
    const min = isQ ? 10 : 6, lines = T.lines.concat(Array(Math.max(0, min - T.lines.length)).fill(null));
    const body = lines.map((l, i) => l ? `<tr><td class="c">${i + 1}</td><td>${e(l.nm)}</td>${isQ ? `<td>${e(l.sp)}</td>` : ''}<td class="r">${l.q.toLocaleString('ko-KR')}</td><td class="r">${won(l.p)}</td><td class="r">${won(l.s)}</td>${vat === 'none' ? '' : `<td class="r">${won(l.t)}</td>`}</tr>` : `<tr><td>&nbsp;</td><td></td>${isQ ? '<td></td>' : ''}<td></td><td></td><td></td>${vat === 'none' ? '' : '<td></td>'}</tr>`).join('');
    const span = isQ ? 5 : 4;
    const foot = vat === 'none' ? `<tr class="sum"><th colspan="${span}">합계</th><td class="r">${won(T.total)}</td></tr>` : `<tr class="sum"><th colspan="${span}">소계</th><td class="r">${won(T.supply)}</td><td class="r">${won(T.tax)}</td></tr><tr class="sum"><th colspan="${span}">합계 (부가세 ${vat === 'inc' ? '포함' : '별도 계산'})</th><td class="r" colspan="2"><b>${won(T.total)}</b></td></tr>`;
    const title = isQ ? '견 적 서' : '영 수 증';
    $('#doc').className = 'bizdoc ' + KIND;
    $('#doc').innerHTML = `<h2 class="tt">${title}</h2>${isQ ? '' : '<p class="c small">(공급받는자 보관용)</p>'}
<div class="bhd"><div class="to">${s.no ? `<p>No. ${e(s.no)}</p>` : ''}<p class="nm"><b>${e(s.to) || '&nbsp;'}</b> 귀하</p><p>${date}</p>${isQ ? '<p>아래와 같이 견적합니다.</p>' : ''}</div>${supT}</div>
<div class="total"><span>합계금액</span><b>금 ${kor(T.total)}원정</b><span>(₩${won(T.total)})</span></div>
<table class="it">${head}${body}${foot}</table>
${isQ ? `<div class="memo">${s.valid ? `<p><b>견적 유효기간:</b> ${e(s.valid)}</p>` : ''}${s.memo ? `<p><b>비고:</b> ${e(s.memo).replace(/\n/g, '<br>')}</p>` : ''}</div>` : `<p class="c" style="margin-top:14px;font-size:15px">위 금액을 정히 <b>${s.word === '청구' ? '청구' : '영수'}</b>함.</p>${s.memo ? `<p class="small">비고: ${e(s.memo)}</p>` : ''}`}
<p class="mk">Ready2Send · ready2send.pe.kr</p>`;
    try { localStorage.setItem(KEY, JSON.stringify(s)); localStorage.setItem(SUP, JSON.stringify(sup)); } catch (x) { }
  }
  let tm; const later = () => { clearTimeout(tm); tm = setTimeout(draw, 120); };
  // 불러오기
  let s0 = {}, sup0 = {};
  try { s0 = JSON.parse(localStorage.getItem(KEY)) || {}; sup0 = JSON.parse(localStorage.getItem(SUP)) || {}; } catch (x) { }
  F.forEach(k => { const e = $('#' + k); if (e && s0[k] != null) e.value = s0[k]; });
  SF.forEach(k => { if (sup0[k] != null) $('#' + k).value = sup0[k]; });
  stamp = sup0.stamp || '';
  if (!$('#date').value) $('#date').value = new Date(Date.now() - new Date().getTimezoneOffset() * 6e4).toISOString().slice(0, 10);
  (s0.items && s0.items.length ? s0.items : [{ nm: isQ ? '홈페이지 제작' : '소금빵', sp: isQ ? '반응형 5쪽' : '', q: isQ ? 1 : 3, p: isQ ? 1500000 : 3500 }]).forEach(row);
  row();
  $('#stx').hidden = !stamp;
  document.addEventListener('input', e => {
    if (e.target.classList.contains('p')) { const v = e.target.value.replace(/[^\d]/g, ''); e.target.value = v ? (+v).toLocaleString('ko-KR') : ''; }
    if (e.target.closest('.irow') && box.lastElementChild === e.target.closest('.irow') && box.children.length < 30) row();
    later();
  });
  document.addEventListener('change', later);
  box.addEventListener('click', e => { if (e.target.closest('.ib')) { e.target.closest('.irow').remove(); if (!box.children.length) row(); draw(); } });
  $('#stb').onclick = () => $('#stf').click();
  $('#stf').onchange = async e => {
    const f = e.target.files[0]; e.target.value = ''; if (!f) return;
    try {
      const img = await TT.loadImg(f), c = document.createElement('canvas'), k = Math.min(1, 160 / Math.max(img.naturalWidth, img.naturalHeight));
      c.width = Math.round(img.naturalWidth * k); c.height = Math.round(img.naturalHeight * k); c.getContext('2d').drawImage(img, 0, 0, c.width, c.height);
      stamp = c.toDataURL('image/png'); $('#stx').hidden = false; draw();
    } catch (x) { toast(x.message); }
  };
  $('#stx').onclick = () => { stamp = ''; $('#stx').hidden = true; draw(); };
  $('#print').onclick = () => { draw(); window.print(); };
  $('#clear').onclick = () => { if (!confirm('품목과 받는 분을 지울까요? (공급자 정보는 남겨 둬요)')) return; box.textContent = ''; row(); $('#to').value = ''; $('#memo').value = ''; draw(); };
  $('#png').onclick = async () => {
    draw();
    const el = $('#doc'), w = el.offsetWidth, h = el.offsetHeight, css = [...document.styleSheets].flatMap(s => { try { return [...s.cssRules].map(r => r.cssText).filter(t => t.includes('bizdoc')); } catch (x) { return []; } }).join('');
    const svg = `<svg xmlns="http://www.w3.org/2000/svg" width="${w}" height="${h}"><foreignObject width="100%" height="100%"><div xmlns="http://www.w3.org/1999/xhtml"><style>${css}</style>${new XMLSerializer().serializeToString(el)}</div></foreignObject></svg>`;
    const img = new Image(); img.onload = () => {
      const c = document.createElement('canvas'), k = 2; c.width = w * k; c.height = h * k; const x = c.getContext('2d'); x.fillStyle = '#fff'; x.fillRect(0, 0, c.width, c.height); x.scale(k, k); x.drawImage(img, 0, 0);
      try { c.toBlob(b => download(b, `${isQ ? '견적서' : '영수증'}-${$('#date').value}.png`)); } catch (er) { toast('이 브라우저는 이미지 저장이 막혀 있어요. "인쇄 · PDF 저장"을 쓰세요'); }
    };
    img.onerror = () => toast('이미지로 만들 수 없어요. "인쇄 · PDF 저장"을 쓰세요');
    img.src = 'data:image/svg+xml;charset=utf-8,' + encodeURIComponent(svg);
  };
  window.__kor = kor; window.__tot = totals;
  draw();
})();
