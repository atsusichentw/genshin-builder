(function () {
  'use strict';

  const STORE_KEY = 'genshin-team-builder-v1';
  const ELEMENTS = [
    ['pyro', '火'], ['hydro', '水'], ['anemo', '風'], ['electro', '雷'], ['dendro', '草'], ['cryo', '冰'], ['geo', '岩'],
  ];
  const EL_ORDER = Object.fromEntries(ELEMENTS.map(([k], i) => [k, i]));
  const { charMap, isSustain } = window.Solver;

  const $ = (s) => document.querySelector(s);
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));
  const fmt = (s) => esc(s || '').replace(/\{([\w-]+)\}/g, (m, k) => (charMap[k] ? charMap[k].name : k));

  // ---------- 狀態 ----------
  let state = { roster: {}, teams: 2, sustain: true };
  let autoBuild = false;
  const filter = { q: '', elements: new Set(), rarity: new Set(), onlyOwned: false, sort: 'new' };

  function load() {
    try {
      const s = JSON.parse(localStorage.getItem(STORE_KEY));
      if (s && s.roster) state = Object.assign(state, s);
    } catch (e) { /* ignore */ }
    // 分享連結優先
    const m = location.hash.match(/r=([^&]+)/);
    if (m) {
      const r = decodeRoster(decodeURIComponent(m[1]));
      const n = location.hash.match(/n=(\d+)/);
      if (n) state.teams = Math.max(1, Math.min(10, +n[1]));
      if (Object.keys(r).length) { state.roster = r; save(); toast('已從分享連結載入角色'); autoBuild = true; }
      history.replaceState(null, '', location.pathname);
    }
    // 移除不存在的角色
    Object.keys(state.roster).forEach((k) => { if (!charMap[k]) delete state.roster[k]; });
  }
  function save() { localStorage.setItem(STORE_KEY, JSON.stringify(state)); }

  function encodeRoster(r) {
    return Object.keys(r).map((k) => k + '.' + r[k].con + (r[k].pin ? '.p' : '')).join(',');
  }
  function decodeRoster(str) {
    const r = {};
    str.split(',').forEach((part) => {
      const [k, c, p] = part.trim().split('.');
      if (charMap[k]) r[k] = { con: Math.max(0, Math.min(6, parseInt(c, 10) || 0)), pin: p === 'p' };
    });
    return r;
  }

  // ---------- 角色格 ----------
  function sortedChars() {
    const list = window.CHARACTERS.slice();
    switch (filter.sort) {
      case 'old': return list;
      case 'element': return list.sort((a, b) => EL_ORDER[a.element] - EL_ORDER[b.element] || b.rarity - a.rarity);
      case 'rarity': return list.sort((a, b) => b.rarity - a.rarity || (a.release < b.release ? 1 : -1));
      default: return list.reverse();
    }
  }

  function visibleChars() {
    const q = filter.q.trim().toLowerCase();
    return sortedChars().filter((c) =>
      (!q || c.name.toLowerCase().includes(q) || c.en.toLowerCase().includes(q) || c.key.includes(q)) &&
      (!filter.elements.size || filter.elements.has(c.element)) &&
      (!filter.rarity.size || filter.rarity.has(c.rarity)) &&
      (!filter.onlyOwned || state.roster[c.key]));
  }

  function cardHTML(c) {
    const r = state.roster[c.key];
    const con = r ? r.con : 0;
    let cons = '';
    for (let i = 1; i <= 6; i++) cons += `<button data-con="${i}" class="${r && i <= con ? 'on' : ''}" title="${i} 命（再點一次可降回）">${i}</button>`;
    return `<div class="card r${c.rarity} ${r ? 'owned' : ''}" data-key="${c.key}">
      <button class="face" title="${esc(c.name)}（點擊切換擁有）">
        <img src="${c.img}" alt="${esc(c.name)}" loading="lazy">
        <span class="el el-${c.element}"></span>
        <span class="clabel">C${con}</span>
      </button>
      <button class="pin ${r && r.pin ? 'on' : ''}" title="一定要上場">★</button>
      <div class="name">${esc(c.name)}</div>
      <div class="cons">${cons}</div>
    </div>`;
  }

  function renderRoster() {
    $('#roster').innerHTML = visibleChars().map(cardHTML).join('') || '<p class="hint">沒有符合條件的角色</p>';
    updateCount();
  }
  function updateCard(key) {
    const el = document.querySelector(`.card[data-key="${key}"]`);
    if (el) el.outerHTML = cardHTML(charMap[key]);
    updateCount();
  }
  function updateCount() {
    const n = Object.keys(state.roster).length;
    $('#owned-count').textContent = n;
    $('#build-hint').textContent = n < 4
      ? '請先在上方點選至少 4 位擁有的角色。'
      : `已選 ${n} 位角色，最多可配出 ${Math.floor(n / 4)} 隊。`;
  }

  $('#roster').addEventListener('click', (e) => {
    const card = e.target.closest('.card');
    if (!card) return;
    const key = card.dataset.key;
    const conBtn = e.target.closest('[data-con]');
    if (conBtn) {
      if (!state.roster[key]) return;
      const v = +conBtn.dataset.con;
      // 再點一次同一格 → 降一層
      state.roster[key].con = state.roster[key].con === v ? v - 1 : v;
    } else if (e.target.closest('.pin')) {
      if (state.roster[key]) state.roster[key].pin = !state.roster[key].pin;
    } else if (e.target.closest('.face')) {
      if (state.roster[key]) delete state.roster[key];
      else state.roster[key] = { con: 0, pin: false };
    } else return;
    save();
    if (filter.onlyOwned && !state.roster[key]) renderRoster(); else updateCard(key);
  });

  // ---------- 篩選 ----------
  $('#element-filter').innerHTML = ELEMENTS.map(([k, n]) =>
    `<button class="chip" data-el="${k}"><span class="dot el-${k}"></span>${n}</button>`).join('');
  $('#element-filter').addEventListener('click', (e) => {
    const b = e.target.closest('[data-el]'); if (!b) return;
    const k = b.dataset.el;
    filter.elements.has(k) ? filter.elements.delete(k) : filter.elements.add(k);
    b.classList.toggle('active');
    renderRoster();
  });
  $('#rarity-filter').addEventListener('click', (e) => {
    const b = e.target.closest('[data-rarity]'); if (!b) return;
    const k = +b.dataset.rarity;
    filter.rarity.has(k) ? filter.rarity.delete(k) : filter.rarity.add(k);
    b.classList.toggle('active');
    renderRoster();
  });
  $('#search').addEventListener('input', (e) => { filter.q = e.target.value; renderRoster(); });
  $('#only-owned').addEventListener('change', (e) => { filter.onlyOwned = e.target.checked; renderRoster(); });
  $('#sort').addEventListener('change', (e) => { filter.sort = e.target.value; renderRoster(); });

  $('#btn-select-visible').addEventListener('click', () => {
    visibleChars().forEach((c) => { if (!state.roster[c.key]) state.roster[c.key] = { con: 0, pin: false }; });
    save(); renderRoster();
  });
  $('#btn-clear').addEventListener('click', () => {
    if (!Object.keys(state.roster).length) return;
    if (!confirm('確定要清除所有已擁有的角色嗎？')) return;
    state.roster = {}; save(); renderRoster();
    $('#results').innerHTML = '';
  });

  // ---------- 匯出 / 匯入 / 分享 ----------
  const dlg = $('#io-dialog');
  $('#btn-export').addEventListener('click', () => {
    $('#io-title').textContent = '匯出角色資料（複製下方文字保存）';
    $('#io-text').value = encodeRoster(state.roster);
    $('#io-apply').style.display = 'none';
    dlg.showModal();
    $('#io-text').select();
  });
  $('#btn-import').addEventListener('click', () => {
    $('#io-title').textContent = '匯入角色資料（貼上之前匯出的文字）';
    $('#io-text').value = '';
    $('#io-apply').style.display = '';
    dlg.showModal();
  });
  dlg.addEventListener('close', () => {
    if (dlg.returnValue !== 'apply') return;
    const r = decodeRoster($('#io-text').value);
    if (!Object.keys(r).length) { toast('格式不正確，沒有讀到角色'); return; }
    state.roster = r; save(); renderRoster(); toast(`已匯入 ${Object.keys(r).length} 位角色`);
  });
  $('#btn-share').addEventListener('click', async () => {
    const url = location.origin + location.pathname + '#n=' + state.teams + '&r=' + encodeURIComponent(encodeRoster(state.roster));
    try { await navigator.clipboard.writeText(url); toast('分享連結已複製'); }
    catch (e) { prompt('複製這個連結：', url); }
  });

  // ---------- 配隊設定 ----------
  function setTeams(n) {
    state.teams = Math.max(1, Math.min(10, n));
    $('#team-count').textContent = state.teams;
    save();
  }
  $('#team-minus').addEventListener('click', () => setTeams(state.teams - 1));
  $('#team-plus').addEventListener('click', () => setTeams(state.teams + 1));
  document.querySelector('.presets').addEventListener('click', (e) => {
    const b = e.target.closest('[data-n]'); if (b) setTeams(+b.dataset.n);
  });
  $('#opt-sustain').addEventListener('change', (e) => { state.sustain = e.target.checked; save(); });

  $('#btn-build').addEventListener('click', build);

  function build() {
    const n = Object.keys(state.roster).length;
    if (n < 4) { toast('請至少選擇 4 位角色'); return; }
    const want = state.teams;
    const res = window.Solver.solve(state.roster, want, { sustain: state.sustain });
    renderResults(res, want);
    $('#results').scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  function roleOf(key, i) {
    if (i === 0) return '主C';
    if (isSustain(key)) return '生存';
    return '輔助';
  }

  function teamHTML(t, idx) {
    const why = [];
    t.picks.forEach((p, i) => {
      if (p.src > 0) {
        const first = t.tpl.parsed && t.tpl.parsed[i][0];
        if (first && first.type === 'char' && charMap[first.value]) {
          why.push(`以 ${charMap[p.key].name} 替代攻略首選 ${charMap[first.value].name}${first.minC ? '（C' + first.minC + '）' : ''}`);
        }
      }
      if (state.roster[p.key] && state.roster[p.key].pin) why.push(`${charMap[p.key].name} 為你指定必上的角色`);
    });
    why.push(...t.why);
    const members = t.picks.map((p, i) => {
      const c = charMap[p.key];
      const con = state.roster[p.key] ? state.roster[p.key].con : 0;
      return `<div class="member r${c.rarity} ${p.src > 0 ? 'sub' : ''}">
        <div class="av"><img src="${c.img}" alt="${esc(c.name)}">
          <span class="role">${roleOf(p.key, i)}</span>
          <span class="el el-${c.element}"></span>
          <span class="clabel">C${con}</span></div>
        <div class="mname">${esc(c.name)}</div>
      </div>`;
    }).join('');
    const tags = (t.tpl.tags || []).map((x) => `<span class="tag">${esc(x)}</span>`).join('');
    const sustainWarn = state.sustain && !t.picks.some((p) => isSustain(p.key)) ? '<li>這隊沒有治療或護盾，打高難度時要注意生存</li>' : '';
    return `<article class="team">
      <div class="team-top">
        <span class="team-no">第 ${idx + 1} 隊</span>
        <span class="team-name">${fmt(t.tpl.name)}</span>
        <span class="tier tier-${t.tpl.tier}" title="攻略強度評級">${t.tpl.tier}</span>
      </div>
      <div class="tags">${tags}<span class="score">推薦分數 ${Math.round(t.score)}</span></div>
      <div class="members" style="margin-top:10px">${members}</div>
      ${t.tpl.note ? `<p class="team-note">${fmt(t.tpl.note)}</p>` : ''}
      ${why.length || sustainWarn ? `<ul class="team-why">${why.map((w) => `<li>${esc(w)}</li>`).join('')}${sustainWarn}</ul>` : ''}
    </article>`;
  }

  function renderResults(res, want) {
    let html = `<div class="result-head"><h2>推薦配隊</h2>
      <span class="total">共 ${res.teams.length} 隊・從 ${res.candidateCount} 種可行組合中挑選</span></div>`;
    if (res.teams.length < want) {
      html += `<div class="warn">你的角色數量只夠組出 ${res.teams.length} 隊（每隊 4 人、角色不重複）。</div>`;
    }
    if (res.pinnedMissing.length) {
      html += `<div class="warn">以下指定必上的角色沒能排進隊伍（找不到適合的組合）：${res.pinnedMissing.map((k) => esc(charMap[k].name)).join('、')}</div>`;
    }
    html += `<div class="teams">${res.teams.map(teamHTML).join('')}</div>`;
    if (res.leftovers.length) {
      html += `<div class="leftover"><h3>未上場的角色（${res.leftovers.length}）</h3><div class="mini-list">${
        res.leftovers.map((k) => `<div class="mini r${charMap[k].rarity}" title="${esc(charMap[k].name)}"><img src="${charMap[k].img}" alt="${esc(charMap[k].name)}" loading="lazy"></div>`).join('')
      }</div></div>`;
    }
    $('#results').innerHTML = html;
  }

  // ---------- Toast ----------
  let toastTimer;
  function toast(msg) {
    const t = $('#toast');
    t.textContent = msg; t.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => t.classList.remove('show'), 2200);
  }

  // ---------- 初始化 ----------
  load();
  $('#team-count').textContent = state.teams;
  $('#opt-sustain').checked = state.sustain;
  renderRoster();
  if (autoBuild) build();
})();
