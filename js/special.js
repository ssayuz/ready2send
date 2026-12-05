/* Ready2Send — 특수문자·기호 모음: 누르면 복사 */
(function () {
  const { $, toast, esc } = TT;
  const G = [
    ['자주 쓰는 기호', '※ ★ ☆ ♥ ♡ ● ○ ◎ ◆ ◇ ■ □ ▲ △ ▼ ▽ ▶ ▷ ◀ ◁ → ← ↑ ↓ ↔ ⇒ ⇔ ✓ ✔ ✕ ✖ ☞ ☜ ♪ ♬ ☎ ☏ ✉ ☀ ☁ ☂ ☃'],
    ['문장 부호', '「 」 『 』 〈 〉 《 》 【 】 〔 〕 · ‥ … ‧ ― – — ~ 〜 ¿ ¡ § ¶ † ‡ ‘ ’ “ ” 〃 ′ ″'],
    ['단위', '℃ ℉ ㎜ ㎝ ㎞ ㎡ ㎥ ㎖ ㎗ ℓ ㎘ ㎎ ㎏ ㎐ ㎑ ㎒ ㎾ ㏊ ㏄ ㎠ ㎢ ‰ ㏂ ㏘ № ㏇ ™ ㈜ ℡'],
    ['돈·수학', '₩ ＄ € £ ¥ ¢ ± × ÷ ≠ ≤ ≥ ≒ ≈ ∞ ∴ ∵ √ ∑ ∏ ∫ ∂ ∇ ∈ ∋ ⊂ ⊃ ∪ ∩ ∧ ∨ ¬ ∀ ∃ ½ ⅓ ⅔ ¼ ¾ ¹ ² ³ ⁴ ₁ ₂ ₃'],
    ['동그라미 숫자', '① ② ③ ④ ⑤ ⑥ ⑦ ⑧ ⑨ ⑩ ⑪ ⑫ ⑬ ⑭ ⑮ ⑴ ⑵ ⑶ ⑷ ⑸ ⒜ ⒝ ⒞ ⓐ ⓑ ⓒ ⓓ ⓔ Ⓐ Ⓑ Ⓒ ❶ ❷ ❸ ❹ ❺ ❻ ❼ ❽ ❾ ❿'],
    ['한글 원·괄호', '㉠ ㉡ ㉢ ㉣ ㉤ ㉥ ㉦ ㉧ ㉨ ㉩ ㉪ ㉫ ㉬ ㉭ ㉮ ㉯ ㉰ ㉱ ㉲ ㉳ ㉴ ㉵ ㉶ ㉷ ㉸ ㉹ ㉺ ㉻ ㈀ ㈁ ㈂ ㈃ ㈎ ㈏ ㈐ ㈑'],
    ['로마 숫자', 'Ⅰ Ⅱ Ⅲ Ⅳ Ⅴ Ⅵ Ⅶ Ⅷ Ⅸ Ⅹ Ⅺ Ⅻ ⅰ ⅱ ⅲ ⅳ ⅴ ⅵ ⅶ ⅷ ⅸ ⅹ'],
    ['괘선·상자', '─ │ ┌ ┐ └ ┘ ├ ┤ ┬ ┴ ┼ ━ ┃ ┏ ┓ ┗ ┛ ┣ ┫ ┳ ┻ ╋ ═ ║ ╔ ╗ ╚ ╝ ░ ▒ ▓ █ ▀ ▄'],
    ['그리스 문자', 'Α Β Γ Δ Ε Θ Λ Π Σ Φ Ψ Ω α β γ δ ε ζ η θ λ μ π ρ σ τ φ χ ψ ω'],
    ['이모지 · 표정', '😀 😁 😂 🤣 😊 😍 🥰 😘 😎 🤔 😅 😭 😡 😱 🥺 😴 🤗 🙏 👍 👎 👏 🙌 💪 👀'],
    ['이모지 · 하트·표시', '❤️ 🧡 💛 💚 💙 💜 🖤 🤍 💯 ✨ 🔥 ⭐ 🌟 ✅ ❌ ⭕ ❗ ❓ ⚠️ 📌 📍 🔔 🎉 🎁'],
    ['이모지 · 생활', '☕ 🍞 🥐 🍰 🍚 🍜 🍺 🏠 🏢 🚗 🚌 ✈️ 📱 💻 📷 📚 ✏️ 📅 ⏰ 💰 💳 🛒 📦 🎓'],
    ['카톡·SNS 꾸밈', 'ʚɞ ♡ ˚ ₊ ‧ ⁺ ✧ ⋆ ˖ ° ✿ ❀ ❁ ꒰ ꒱ ᵔᴥᵔ ( ˘ ᵕ ˘ ) ⸝⸝ ♩ ♫ ⌒ ღ ❥ ⊹ ִֶָ ⋆。°'],
  ];
  const RK = 'r2s-special-recent';
  let recent = []; try { recent = JSON.parse(localStorage.getItem(RK)) || []; } catch (e) { }
  const btn = c => `<button type="button" class="sc" data-c="${esc(c)}" title="${esc(c)} 복사">${esc(c)}</button>`;
  function draw() {
    const q = $('#q').value.trim();
    $('#rec').innerHTML = recent.length ? `<h3>최근 쓴 기호</h3><div class="scw">${recent.map(btn).join('')}</div>` : '';
    $('#all').innerHTML = G.filter(([t, s]) => !q || t.includes(q) || s.includes(q)).map(([t, s]) => `<h3>${t}</h3><div class="scw">${s.split(' ').filter(Boolean).filter(c => !q || t.includes(q) || c.includes(q)).map(btn).join('')}</div>`).join('') || '<p class="mut">찾는 기호가 없어요.</p>';
  }
  document.addEventListener('click', async e => {
    const b = e.target.closest('.sc'); if (!b) return;
    const c = b.dataset.c;
    if ($('#collect').checked) { $('#bag').value += c; }
    else { try { await navigator.clipboard.writeText(c); toast(`${c} 복사했어요`); } catch (x) { $('#bag').value += c; toast('복사가 막혀서 아래 칸에 넣었어요'); } }
    recent = [c, ...recent.filter(x => x !== c)].slice(0, 24); try { localStorage.setItem(RK, JSON.stringify(recent)); } catch (x) { } draw();
  });
  $('#q').addEventListener('input', draw);
  $('#bagc').onclick = async () => { try { await navigator.clipboard.writeText($('#bag').value); toast('모은 글자를 복사했어요'); } catch (x) { $('#bag').select(); } };
  draw();
})();
