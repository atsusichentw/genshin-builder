(function () {
  'use strict';

  const STORE_KEY = 'genshin-team-builder-v1';
  const LANG_KEY = 'gtb-lang';
  const THEME_KEY = 'gtb-theme';
  const LANGS = ['zh-TW', 'zh-CN', 'ja', 'en'];
  const HTML_LANG = { 'zh-TW': 'zh-Hant-TW', 'zh-CN': 'zh-Hans-CN', ja: 'ja', en: 'en' };
  const ELEMENTS = ['pyro', 'hydro', 'anemo', 'electro', 'dendro', 'cryo', 'geo'];
  const EL_ORDER = Object.fromEntries(ELEMENTS.map((k, i) => [k, i]));
  const { charMap, sustainOf } = window.Solver;
  const { ui: UI, phrases: PHRASES } = window.I18N;

  const $ = (s) => document.querySelector(s);
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ '&': '&amp;', '<': '&lt;', '>': '&gt;', '"': '&quot;', "'": '&#39;' }[c]));

  // ---------- 語言 ----------
  function detectLang() {
    const saved = localStorage.getItem(LANG_KEY);
    if (LANGS.includes(saved)) return saved;
    for (const l of navigator.languages || [navigator.language || '']) {
      const s = l.toLowerCase();
      if (s.startsWith('zh')) return /cn|sg|hans/.test(s) ? 'zh-CN' : 'zh-TW';
      if (s.startsWith('ja')) return 'ja';
      if (s.startsWith('en')) return 'en';
    }
    return 'zh-TW';
  }
  let lang = detectLang();

  /** 介面字串，{n} 等參數以 vars 代入 */
  function t(id, vars) {
    const e = UI[id];
    let s = e ? (e[lang] || e['zh-TW']) : id;
    if (vars) s = s.replace(/\{(\w+)\}/g, (m, k) => (k in vars ? vars[k] : m));
    return s;
  }
  /** 攻略資料中的繁中片語 → 目前語言 */
  function tp(s) {
    if (lang === 'zh-TW' || !s) return s;
    const e = PHRASES[s.trim()];
    return e && e[lang] ? e[lang] : s;
  }
  const nameOf = (key) => { const c = charMap[key]; return c ? (c.names[lang] || c.names['zh-TW']) : key; };
  /** 把「{key} 片語」形式的字串翻譯並代入角色名，回傳安全的 HTML */
  function fmt(s) {
    if (!s) return '';
    const whole = tp(s);
    if (whole !== s) return esc(whole).replace(/\{([\w-]+)\}/g, (m, k) => esc(nameOf(k)));
    // 逐段翻譯：「{a}＋{b} 星輝超導」
    return s.split(/(\{[\w-]+\})/).map((seg) => {
      const m = seg.match(/^\{([\w-]+)\}$/);
      if (m) return esc(nameOf(m[1]));
      if (!seg.trim()) return esc(seg);
      const lead = seg.match(/^\s*/)[0], trail = seg.match(/\s*$/)[0];
      return esc(lead + tp(seg.trim()) + trail);
    }).join('').replace(/\s{2,}/g, ' ');
  }

  function applyStaticI18n() {
    document.documentElement.lang = HTML_LANG[lang];
    document.title = t('title');
    document.querySelector('meta[name="description"]').content = t('metaDesc');
    document.querySelectorAll('[data-i18n]').forEach((el) => { el.textContent = t(el.dataset.i18n); });
    document.querySelectorAll('[data-i18n-ph]').forEach((el) => { el.placeholder = t(el.dataset.i18nPh); });
    document.querySelectorAll('[data-i18n-title]').forEach((el) => { el.title = t(el.dataset.i18nTitle); });
    document.querySelectorAll('[data-i18n-n]').forEach((el) => { el.textContent = t('teamsN', { n: el.dataset.i18nN }); });
    $('#lang-select').value = lang;
    renderElementChips();
    updateThemeButton();
  }

  // ---------- 主題 ----------
  const getTheme = () => document.documentElement.dataset.theme || 'dark';
  function setTheme(th) {
    document.documentElement.dataset.theme = th;
    localStorage.setItem(THEME_KEY, th);
    updateThemeButton();
  }
  function updateThemeButton() {
    const th = getTheme();
    const label = th === 'dark' ? t('themeLight') : t('themeDark');
    $('#btn-theme').title = label;
    $('#btn-theme').setAttribute('aria-label', label);
    $('#meta-theme').content = th === 'dark' ? '#12141c' : '#f3efe6';
  }
  $('#btn-theme').addEventListener('click', () => setTheme(getTheme() === 'dark' ? 'light' : 'dark'));
  // 使用者沒有手動選過時，跟隨系統
  matchMedia('(prefers-color-scheme: light)').addEventListener('change', (e) => {
    if (!localStorage.getItem(THEME_KEY)) { document.documentElement.dataset.theme = e.matches ? 'light' : 'dark'; updateThemeButton(); }
  });

  // ---------- 狀態 ----------
  let state = { roster: {}, teams: 2, sustain: true };
  let autoBuild = false;
  let lastResult = null;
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
      if (Object.keys(r).length) { state.roster = r; save(); setTimeout(() => toast(t('loadedShare')), 300); autoBuild = true; }
      history.replaceState(null, '', location.pathname);
    }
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
      (!q || c.key.includes(q) || Object.values(c.names).some((n) => n.toLowerCase().includes(q))) &&
      (!filter.elements.size || filter.elements.has(c.element)) &&
      (!filter.rarity.size || filter.rarity.has(c.rarity)) &&
      (!filter.onlyOwned || state.roster[c.key]));
  }

  function cardHTML(c) {
    const r = state.roster[c.key];
    const con = r ? r.con : 0;
    const name = esc(nameOf(c.key));
    let cons = '';
    for (let i = 1; i <= 6; i++) cons += `<button data-con="${i}" class="${r && i <= con ? 'on' : ''}" title="${esc(t('conTip', { n: i }))}" aria-label="C${i}">${i}</button>`;
    return `<div class="card r${c.rarity} ${r ? 'owned' : ''}" data-key="${c.key}">
      <button class="face" title="${name} — ${esc(t('cardTip'))}" aria-pressed="${!!r}">
        <img src="${c.img}" alt="${name}" loading="lazy" decoding="async">
        <span class="el el-${c.element}"></span>
        <span class="clabel">C${con}</span>
      </button>
      <button class="pin ${r && r.pin ? 'on' : ''}" title="${esc(t('pinTip'))}" aria-label="${esc(t('pinTip'))}">★</button>
      <div class="name">${name}</div>
      <div class="cons">${cons}</div>
      <div class="cstep"><button data-step="-1" aria-label="-">−</button><b>C${con}</b><button data-step="1" aria-label="+">＋</button></div>
    </div>`;
  }

  function renderRoster() {
    $('#roster').innerHTML = visibleChars().map(cardHTML).join('') || `<p class="hint">${esc(t('noMatch'))}</p>`;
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
    $('#build-hint').textContent = n < 4 ? t('hintNeed4') : t('hintSelected', { n, m: Math.floor(n / 4) });
  }

  $('#roster').addEventListener('click', (e) => {
    const card = e.target.closest('.card');
    if (!card) return;
    const key = card.dataset.key;
    const r = state.roster[key];
    const conBtn = e.target.closest('[data-con]');
    const stepBtn = e.target.closest('[data-step]');
    if (conBtn) {
      if (!r) return;
      const v = +conBtn.dataset.con;
      r.con = r.con === v ? v - 1 : v; // 再點一次同一格 → 降一層
    } else if (stepBtn) {
      if (!r) return;
      r.con = Math.max(0, Math.min(6, r.con + +stepBtn.dataset.step));
    } else if (e.target.closest('.pin')) {
      if (r) r.pin = !r.pin;
    } else if (e.target.closest('.face')) {
      if (r) delete state.roster[key];
      else state.roster[key] = { con: 0, pin: false };
    } else return;
    save();
    if (filter.onlyOwned && !state.roster[key]) renderRoster(); else updateCard(key);
  });

  // ---------- 篩選 ----------
  function renderElementChips() {
    $('#element-filter').innerHTML = ELEMENTS.map((k) =>
      `<button class="chip ${filter.elements.has(k) ? 'active' : ''}" data-el="${k}"><span class="dot el-${k}"></span>${esc(t('el_' + k))}</button>`).join('');
  }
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
    if (!confirm(t('confirmClear'))) return;
    state.roster = {}; save(); renderRoster();
    lastResult = null;
    $('#results').innerHTML = '';
  });

  // ---------- 分享 ----------
  $('#btn-share').addEventListener('click', async () => {
    const url = location.origin + location.pathname + '#n=' + state.teams + '&r=' + encodeURIComponent(encodeRoster(state.roster));
    try { await navigator.clipboard.writeText(url); toast(t('shareCopied')); }
    catch (e) { prompt(t('copyPrompt'), url); }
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
  // 桌面版與手機版各有一個「治療／護盾」勾選框，保持同步
  ['#opt-sustain', '#opt-sustain-m'].forEach((id) => $(id).addEventListener('change', (e) => {
    state.sustain = e.target.checked; save();
    $('#opt-sustain').checked = $('#opt-sustain-m').checked = state.sustain;
  }));
  $('#btn-build').addEventListener('click', () => build(true));

  function build(scroll) {
    const n = Object.keys(state.roster).length;
    if (n < 4) { toast(t('need4')); return; }
    lastResult = { res: window.Solver.solve(state.roster, state.teams, { sustain: state.sustain }), want: state.teams };
    renderResults();
    if (scroll) $('#results').scrollIntoView({ behavior: 'smooth', block: 'start' });
  }

  function roleOf(key, i) {
    if (i === 0) return t('roleDps');
    const con = state.roster[key] ? state.roster[key].con : 0;
    if (sustainOf(key, con)) return t('roleSustain');
    return t('roleSupport');
  }

  /** 連招動作代號 → 目前語言，例如 "N2CA*3~12s" → 「普攻2段＋重擊 ×3（站場約 12 秒）」 */
  function actText(tok) {
    let dur = '', rep = '';
    tok = tok.replace(/~(\d+)s$/, (m, n) => { dur = t('actDur', { n }); return ''; });
    tok = tok.replace(/\*(\d+)$/, (m, n) => { rep = ' ×' + n; return ''; });
    const parts = (tok.match(/hE|E|Q|N\d|CA|P|D|J/g) || []).map((a) =>
      a[0] === 'N' && a.length > 1 ? t('actN', { n: a.slice(1) }) : t('act' + a));
    const cjk = lang !== 'en';
    const s = parts.join(cjk ? '＋' : ' + ') + rep;
    return s && dur ? (cjk ? `${s}（${dur}）` : `${s} (${dur})`) : (s || dur);
  }

  function rotHTML(tm) {
    if (!tm.tpl.rot) return '';
    const steps = tm.tpl.rot.split(/\s*>\s*/).map((st) => {
      const m = st.match(/^(\d):\s*(.+)$/);
      if (!m) return '';
      const p = tm.picks[+m[1] - 1];
      if (!p) return '';
      const c = charMap[p.key];
      const acts = m[2].trim().split(/\s+/).map(actText).filter(Boolean).join('　');
      return `<li class="rstep"><img src="${c.img}" alt=""><b>${esc(nameOf(p.key))}</b><span>${esc(acts)}</span></li>`;
    }).join('');
    const hasSub = tm.picks.some((p) => p.src > 0 || p.flex);
    const note = tm.tpl.rotNote ? fmt(tm.tpl.rotNote) : '';
    const src = tm.tpl.rotSrc ? ` <a href="${esc(tm.tpl.rotSrc)}" target="_blank" rel="noopener">${esc(t('rotSrc'))}</a>`
      : ' ' + esc(t('rotInferred'));
    return `<details class="rot"><summary>${esc(t('rotTitle'))}</summary>
      <ol class="rsteps">${steps}</ol>
      ${note ? `<p class="rnote">${note}</p>` : ''}
      <p class="rmeta">${hasSub ? esc(t('rotSub')) : ''}${src}</p>
    </details>`;
  }

  function teamHTML(tm, idx) {
    const why = [];
    tm.picks.forEach((p, i) => {
      if (p.src > 0 && !p.flex) {
        const first = tm.tpl.parsed && tm.tpl.parsed[i][0];
        if (first && first.type === 'char' && charMap[first.value]) {
          why.push(t('whySub', { a: nameOf(p.key), b: nameOf(first.value) + (first.minC ? ` (C${first.minC})` : '') }));
        }
      }
      if (state.roster[p.key] && state.roster[p.key].pin) why.push(t('whyPin', { a: nameOf(p.key) }));
    });
    // 同一命座若已有「生存位改放」說明，就不再重複列出
    const freedKeys = new Set(tm.why.filter((w) => w.freed).map((w) => w.key + ':' + w.lvl));
    tm.why.forEach((w) => {
      if (!w.freed && freedKeys.has(w.key + ':' + w.lvl)) return;
      if (w.freed) why.push(t('whyFreed', { a: nameOf(w.key), n: w.lvl, t: tp(w.text), b: nameOf(w.freed) }));
      else why.push((w.warn ? '⚠ ' : '') + t('whyCons', { a: nameOf(w.key), n: w.lvl, t: tp(w.text) }));
    });
    if (state.sustain && !tm.sustained) why.push(t('noSustain'));

    const members = tm.picks.map((p, i) => {
      const c = charMap[p.key];
      const con = state.roster[p.key] ? state.roster[p.key].con : 0;
      const name = esc(nameOf(p.key));
      return `<div class="member r${c.rarity}">
        <div class="av"><img src="${c.img}" alt="${name}">
          <span class="role">${esc(roleOf(p.key, i))}</span>
          <span class="el el-${c.element}"></span>
          <span class="clabel">C${con}</span>
          ${p.src > 0 && !p.flex ? `<span class="subb">${esc(t('subBadge'))}</span>` : ''}</div>
        <div class="mname">${name}</div>
      </div>`;
    }).join('');
    const tags = (tm.tpl.tags || []).map((x) => `<span class="tag">${esc(tp(x))}</span>`).join('');
    const note = tm.tpl.freeNote ? esc(t('freeNote')) : fmt(tm.tpl.note);
    return `<article class="team">
      <div class="team-top">
        <span class="team-no">${esc(t('teamNo', { n: idx + 1 }))}</span>
        <span class="team-name">${fmt(tm.tpl.name)}</span>
        <span class="tier tier-${tm.tpl.tier}" title="${esc(t('tierTip'))}">${tm.tpl.tier}</span>
      </div>
      <div class="tags">${tags}<span class="score">${esc(t('score', { n: Math.round(tm.score) }))}</span></div>
      <div class="members">${members}</div>
      ${note ? `<p class="team-note">${note}</p>` : ''}
      ${why.length ? `<ul class="team-why">${why.map((w) => `<li>${esc(w)}</li>`).join('')}</ul>` : ''}
      ${rotHTML(tm)}
    </article>`;
  }

  function renderResults() {
    if (!lastResult) return;
    const { res, want } = lastResult;
    let html = `<div class="result-head"><h2>${esc(t('resultsTitle'))}</h2>
      <span class="total">${esc(t('resultsTotal', { n: res.teams.length, m: res.candidateCount }))}</span></div>`;
    if (res.teams.length < want) html += `<div class="warn">${esc(t('notEnough', { n: res.teams.length }))}</div>`;
    if (res.pinnedMissing.length) {
      html += `<div class="warn">${esc(t('pinnedMissing'))}${res.pinnedMissing.map((k) => esc(nameOf(k))).join(esc(t('listSep')))}</div>`;
    }
    html += `<div class="teams">${res.teams.map(teamHTML).join('')}</div>`;
    if (res.leftovers.length) {
      html += `<div class="leftover"><h3>${esc(t('leftover', { n: res.leftovers.length }))}</h3><div class="mini-list">${
        res.leftovers.map((k) => `<div class="mini r${charMap[k].rarity}" title="${esc(nameOf(k))}"><img src="${charMap[k].img}" alt="${esc(nameOf(k))}" loading="lazy"></div>`).join('')
      }</div></div>`;
    }
    $('#results').innerHTML = html;
  }

  // ---------- 切換語言 ----------
  $('#lang-select').addEventListener('change', (e) => {
    lang = e.target.value;
    localStorage.setItem(LANG_KEY, lang);
    applyStaticI18n();
    renderRoster();
    renderResults();
  });

  // ---------- Toast ----------
  let toastTimer;
  function toast(msg) {
    const el = $('#toast');
    el.textContent = msg; el.classList.add('show');
    clearTimeout(toastTimer);
    toastTimer = setTimeout(() => el.classList.remove('show'), 2400);
  }

  // ---------- PWA ----------
  let installEvt = null;
  window.addEventListener('beforeinstallprompt', (e) => {
    e.preventDefault();
    installEvt = e;
    $('#btn-install').hidden = false;
  });
  $('#btn-install').addEventListener('click', async () => {
    if (!installEvt) return;
    installEvt.prompt();
    await installEvt.userChoice;
    installEvt = null;
    $('#btn-install').hidden = true;
  });
  window.addEventListener('appinstalled', () => { $('#btn-install').hidden = true; });

  if ('serviceWorker' in navigator && location.protocol !== 'file:') {
    window.addEventListener('load', () => {
      const firstInstall = !navigator.serviceWorker.controller;
      navigator.serviceWorker.register('sw.js').then((reg) => {
        const sw = reg.installing || reg.waiting;
        if (sw && firstInstall) {
          sw.addEventListener('statechange', () => { if (sw.state === 'activated') toast(t('offlineReady')); });
        }
      }).catch((err) => console.warn('SW register failed', err));
    });
  }

  // ---------- 初始化 ----------
  load();
  applyStaticI18n();
  $('#team-count').textContent = state.teams;
  $('#opt-sustain').checked = $('#opt-sustain-m').checked = state.sustain;
  renderRoster();
  if (autoBuild) build(false);
})();
