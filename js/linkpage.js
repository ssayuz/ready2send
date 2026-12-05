/* Ready2Send — 링크 페이지 공용 코드 (만들기 화면과 me.html이 함께 씀)
   페이지 내용은 서버에 저장하지 않고 주소의 # 뒤에 압축해 담아요. # 뒤는 서버로 전송되지 않습니다. */
(function () {
  const SITE = 'https://ready2send.pe.kr/';
  const MAXH = 24000; // # 뒤 글자 수 한도
  const THEMES = [
    ['노을', '#fff7f2', '#1b1b1b', '#ffe3d6', '#d63d1a', '#ffffff', '#6b6b6b'],
    ['밤', '#15171c', '#f1f1f1', '#262a33', '#2d3340', '#ffffff', '#a5a9b3'],
    ['숲', '#eef6ee', '#17301c', '#d3ead3', '#2f7d44', '#ffffff', '#4d6b53'],
    ['바다', '#eef4fb', '#142338', '#d5e4f6', '#1c64c4', '#ffffff', '#4d607a'],
    ['벚꽃', '#fdf0f5', '#3a1b29', '#f8d6e4', '#d6457f', '#ffffff', '#7d5a69'],
    ['흑백', '#ffffff', '#111111', '#eeeeee', '#111111', '#ffffff', '#666666'],
    ['종이', '#f6f1e7', '#2b2418', '#e8dfcc', '#ffffff', '#2b2418', '#6e6353'],
  ];
  const CSS = `.lp{box-sizing:border-box;min-height:100%;background:var(--bg);color:var(--fg);font-family:'Noto Sans KR',system-ui,-apple-system,'Malgun Gothic',sans-serif;padding:44px 18px 28px;display:flex;flex-direction:column;align-items:center}
.lp *{box-sizing:border-box}.lp .in{width:100%;max-width:520px;text-align:center;flex:1}
.lp .av{width:96px;height:96px;border-radius:50%;margin:0 auto 14px;display:grid;place-items:center;font-size:50px;line-height:1;background:var(--card);overflow:hidden}
.lp .av img{width:100%;height:100%;object-fit:cover;display:block}
.lp h1{font-size:23px;margin:0 0 6px;font-weight:700;word-break:keep-all;overflow-wrap:anywhere}
.lp .bio{white-space:pre-line;color:var(--sub);margin:0 0 24px;line-height:1.65;font-size:15px;overflow-wrap:anywhere}
.lp a.l{display:block;background:var(--btn);color:var(--bf);text-decoration:none;border-radius:14px;padding:13px 16px;margin:0 0 12px;font-weight:700;font-size:16px;border:1px solid rgba(0,0,0,.08);overflow-wrap:anywhere;transition:transform .1s}
.lp a.l:hover{transform:translateY(-1px)}.lp a.l small{display:block;font-weight:400;opacity:.72;font-size:12px;margin-top:2px}
.lp .wm{width:100%;max-width:520px;margin-top:30px;text-align:center;font-size:13px;color:var(--sub)}
.lp .wm a.mk{display:inline-block;color:var(--fg);font-weight:700;text-decoration:none;background:var(--card);border-radius:999px;padding:8px 16px}
.lp .wm p{font-size:11px;margin:10px 0 0;opacity:.85;line-height:1.6}.lp .wm p a{color:inherit}`;

  // ── 정리·검사: 정해진 칸만, 길이 제한, 안전한 주소만
  function safeUrl(u) {
    u = String(u || '').trim();
    if (!u) return '';
    if (/^[\w.+-]+@[\w-]+(\.[\w-]+)+$/.test(u)) u = 'mailto:' + u;
    else if (/^\+?[\d][\d\- ]{6,}$/.test(u)) u = 'tel:' + u.replace(/[^\d+]/g, '');
    else if (!/^[a-z][a-z0-9+.-]*:/i.test(u)) u = 'https://' + u;
    try {
      const x = new URL(u);
      if (!['http:', 'https:', 'mailto:', 'tel:'].includes(x.protocol)) return '';
      if (/^https?:$/.test(x.protocol) && (!x.hostname.includes('.') || x.username || x.password)) return '';
      return x.href;
    } catch (e) { return ''; }
  }
  function clean(d) {
    d = d && typeof d === 'object' ? d : {};
    const s = (v, n) => typeof v === 'string' ? v.slice(0, n) : '';
    const o = { n: s(d.n, 40), b: s(d.b, 300), t: Math.min(THEMES.length - 1, Math.max(0, d.t | 0)), a: '', l: [] };
    const a = s(d.a, 30000);
    if (/^data:image\/(jpeg|webp|png);base64,[A-Za-z0-9+/=]+$/.test(a)) o.a = a;
    else if (!a.startsWith('data:')) o.a = [...a].slice(0, 3).join('');
    if (Array.isArray(d.l)) for (const x of d.l.slice(0, 15)) {
      if (!Array.isArray(x)) continue;
      const u = safeUrl(s(x[1], 600)), lab = s(x[0], 50).trim();
      if (u) o.l.push([lab, u]);
    }
    return o;
  }

  // ── 주소에 담기 (JSON → deflate → base64url)
  const b64u = u8 => { let s = ''; for (let i = 0; i < u8.length; i += 0x8000) s += String.fromCharCode.apply(null, u8.subarray(i, i + 0x8000)); return btoa(s).replace(/\+/g, '-').replace(/\//g, '_').replace(/=+$/, ''); };
  const ub64 = s => Uint8Array.from(atob(s.replace(/-/g, '+').replace(/_/g, '/')), c => c.charCodeAt(0));
  const pipe = async (u8, C) => new Uint8Array(await new Response(new Blob([u8]).stream().pipeThrough(new C('deflate-raw'))).arrayBuffer());
  async function enc(d) {
    const raw = new TextEncoder().encode(JSON.stringify(clean(d)));
    if (window.CompressionStream) { try { return '1' + b64u(await pipe(raw, CompressionStream)); } catch (e) { } }
    return '0' + b64u(raw);
  }
  async function dec(h) {
    h = String(h || '').replace(/^#/, '');
    if (!h || h.length > MAXH) throw new Error('len');
    let u8 = ub64(h.slice(1));
    if (h[0] === '1') u8 = await pipe(u8, DecompressionStream); else if (h[0] !== '0') throw new Error('ver');
    if (u8.length > 200000) throw new Error('big');
    return clean(JSON.parse(new TextDecoder().decode(u8)));
  }
  async function id(h) {
    const b = new Uint8Array(await crypto.subtle.digest('SHA-256', new TextEncoder().encode(String(h).replace(/^#/, ''))));
    return [...b.slice(0, 8)].map(x => x.toString(16).padStart(2, '0')).join('');
  }

  function style() {
    if (document.getElementById('lp-css')) return;
    const st = document.createElement('style'); st.id = 'lp-css'; st.textContent = CSS; document.head.append(st);
  }
  const mk = (tag, cls, txt) => { const e = document.createElement(tag); if (cls) e.className = cls; if (txt != null) e.textContent = txt; return e; };
  function host(u) {
    const x = new URL(u);
    if (x.protocol === 'mailto:') return '✉️ ' + decodeURIComponent(x.pathname);
    if (x.protocol === 'tel:') return '📞 ' + x.pathname.replace(/^(0\d{1,2})(\d{3,4})(\d{4})$/, '$1-$2-$3');
    return x.hostname.replace(/^www\./, '');
  }

  // ── 그리기: 글은 모두 textContent, 주소는 검사한 것만
  function render(el, d, opt = {}) {
    style();
    d = clean(d);
    const th = THEMES[d.t];
    el.className = 'lp'; el.textContent = '';
    el.style.cssText = `--bg:${th[1]};--fg:${th[2]};--card:${th[3]};--btn:${th[4]};--bf:${th[5]};--sub:${th[6]}`;
    const inn = mk('div', 'in'), av = mk('div', 'av');
    if (d.a.startsWith('data:')) { const im = new Image(); im.src = d.a; im.alt = ''; av.append(im); } else av.textContent = d.a || '🙂';
    inn.append(av, mk('h1', '', d.n || '내 링크'));
    if (d.b) inn.append(mk('p', 'bio', d.b));
    for (const [lab, u] of d.l) {
      const a = mk('a', 'l', lab || host(u));
      a.href = u; a.rel = 'nofollow noopener noreferrer ugc'; a.target = '_blank';
      a.append(mk('small', '', host(u)));
      inn.append(a);
    }
    const wm = mk('div', 'wm'), mkr = mk('a', 'mk', '🔗 Ready2Send로 나만의 링크 페이지 무료로 만들기');
    mkr.href = SITE + 'mylink.html';
    const note = mk('p', '', '이 페이지는 이용자가 직접 만들었고, 내용의 책임은 만든 사람에게 있어요. 버튼 아래 작은 글씨로 실제 이동할 주소를 꼭 확인하세요.');
    if (opt.report) {
      const r = mk('a', '', '신고하기'); r.href = opt.report;
      note.append(' · ', r);
    }
    wm.append(mkr, note);
    el.append(inn, wm);
    if (opt.title) document.title =(d.n || '내 링크') + ' — 링크';
    return el;
  }

  // ── 내 호스팅에 올릴 HTML 파일 한 개
  function page(d) {
    d = clean(d);
    const box = render(document.createElement('div'), d);
    const t = (d.n || '내 링크').replace(/[&<>"]/g, c => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;' }[c]));
    return `<!DOCTYPE html>\n<html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>${t}</title><meta name="generator" content="Ready2Send ${SITE}mylink.html">
<style>html,body{margin:0;height:100%}${CSS}</style></head><body>${box.outerHTML}</body></html>\n`;
  }

  window.LP = { THEMES, clean, safeUrl, enc, dec, id, render, page, host, MAXH };
})();
