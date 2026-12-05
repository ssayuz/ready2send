/* Ready2Send — 글 다듬기: PDF에서 복사한 글 줄바꿈 합치기, 공백·빈 줄 정리, 따옴표 바꾸기 등 */
(function () {
  const { $, toast } = TT;
  const O = {
    join: s => s.replace(/\r\n?/g, '\n').split(/\n\s*\n/).map(p => p.replace(/([^\n])-\n(?=[a-z])/g, '$1').replace(/\s*\n\s*/g, ' ')).join('\n\n'),
    trim: s => s.split('\n').map(l => l.trim()).join('\n'),
    space: s => s.replace(/[ \t\u00A0\u3000]+/g, ' '),
    blank: s => s.replace(/\n{3,}/g, '\n\n'),
    noblank: s => s.replace(/\n\s*\n+/g, '\n'),
    quote: s => s.replace(/[‘’‚‛]/g, "'").replace(/[“”„‟]/g, '"'),
    bullet: s => s.replace(/^[ \t]*([•·●○■□▪▶►\-*]|\d+[.)]|[①-⑳])\s*/gm, ''),
    emoji: s => s.replace(/[\p{Extended_Pictographic}\uFE0F\u200D]/gu, ''),
    zw: s => s.replace(/[\u200B-\u200D\uFEFF\u00AD]/g, ''),
    tab: s => s.replace(/\t/g, ' '),
  };
  const ORDER = ['zw', 'join', 'tab', 'space', 'trim', 'bullet', 'quote', 'emoji', 'blank', 'noblank'];
  function run() {
    let s = $('#in').value;
    for (const k of ORDER) if ($('#' + k)?.checked) s = O[k](s);
    s = s.replace(/^\s+|\s+$/g, '');
    $('#out').value = s;
    const a = $('#in').value;
    $('#st').textContent = `${a.length.toLocaleString()}자 → ${s.length.toLocaleString()}자 · 줄 ${a ? a.split('\n').length : 0} → ${s ? s.split('\n').length : 0}`;
  }
  document.querySelectorAll('#in, input[type=checkbox]').forEach(x => x.addEventListener('input', run));
  $('#copy').onclick = async () => { try { await navigator.clipboard.writeText($('#out').value); toast('복사했어요'); } catch (e) { $('#out').select(); } };
  $('#clr').onclick = () => { $('#in').value = ''; run(); $('#in').focus(); };
  window.__tc = O; run();
})();
