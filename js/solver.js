// 配隊演算法：
// 1. 每個隊伍範本（js/teams.js）依玩家擁有的角色展開成數個實際組合並計分
// 2. 從所有組合中挑出 N 隊「角色互不重複」且總分最高的組合（分支界定搜尋）
// 3. 湊不滿時，用剩下的角色組出「自由組合」隊伍
(function () {
  'use strict';

  const TIER_BASE = { S: 100, A: 88, B: 76, C: 64 };
  const ROLE_LABEL = ['主C', '', '', ''];

  const charMap = {};
  window.CHARACTERS.forEach((c) => { charMap[c.key] = c; });

  // 解析 slot 字串，例如 "xingqiu|yelan~.95|#healer~.7|*hydro~.6|fischl@6"
  function parseSlot(str) {
    return str.split('|').map((raw) => {
      let s = raw.trim();
      let q = 1, minC = 0;
      const qm = s.match(/~([\d.]+)$/);
      if (qm) { q = parseFloat(qm[1]); s = s.slice(0, qm.index); }
      const cm = s.match(/@(\d)$/);
      if (cm) { minC = parseInt(cm[1], 10); s = s.slice(0, cm.index); }
      if (s[0] === '#') return { type: 'tag', value: s.slice(1), q, minC };
      if (s[0] === '*') return { type: 'element', value: s.slice(1), q, minC };
      return { type: 'char', value: s, q, minC };
    });
  }

  // 預先解析所有範本，並檢查 key 是否存在（方便維護資料時抓錯字）
  // sus：生存位的格子編號；flex：隊上已有別人負責生存時，生存位可改放的角色
  const TEMPLATES = window.TEAMS.map((t) => {
    const slots = t.slots.map(parseSlot);
    if (t.sus != null && t.flex) {
      parseSlot(t.flex).forEach((o) => { o.flex = true; slots[t.sus].push(o); });
    }
    slots.forEach((opts) => opts.forEach((o) => {
      if (o.type === 'char' && !charMap[o.value]) console.warn('[teams.js] 未知角色 key：', o.value, '於', t.id);
      if (o.type === 'tag' && !window.TAGS[o.value]) console.warn('[teams.js] 未知標籤：', o.value, '於', t.id);
    }));
    return Object.assign({}, t, { parsed: slots });
  });

  const tagSets = {};
  Object.keys(window.TAGS).forEach((k) => { tagSets[k] = new Set(window.TAGS[k]); });
  // 旅行者在遊戲中只有一位：不同元素的旅行者視為同一個角色
  const ident = (key) => (key.startsWith('traveler-') ? 'traveler' : key);
  const hasTag = (key, tag) => tagSets[tag] && tagSets[tag].has(key);
  const isSustain = (key) => hasTag(key, 'healer') || hasTag(key, 'shield');

  // ---- 命座造成的定位變化（CONS_ROLES）----
  const CONS_ROLES = window.CONS_ROLES || {};
  const rolesAt = (key, con) => (CONS_ROLES[key] || []).filter((r) => con >= r.at);
  /** 是否能擔任生存位（考慮命座），回傳觸發的命座規則或 true */
  function sustainOf(key, con) {
    if (isSustain(key)) return true;
    return rolesAt(key, con).find((r) => r.sustain) || false;
  }
  /** 主C自己就能維持生存（不需要另外的生存位） */
  const selfSustainOf = (key, con) => rolesAt(key, con).find((r) => r.selfSustain) || false;
  const dpsOf = (key, con) => hasTag(key, 'dps') || rolesAt(key, con).some((r) => r.dps);

  // 命座加分：CONS 表中有特別註記的用表格，其餘用通用公式
  function consBonus(key, con, isCarry) {
    const table = window.CONS[key];
    const c = charMap[key];
    let pts = 0; const notes = [];
    if (table) {
      Object.keys(table).forEach((lvl) => {
        if (con >= +lvl) {
          const [p, text] = table[lvl];
          pts += p;
          if (text) notes.push({ key, lvl: +lvl, text });
        }
      });
      // 沒列在表上的層數給一點基本分
      pts += con * (c.rarity === 5 ? 0.3 : 0.1);
    } else {
      pts += con * (c.rarity === 5 ? 0.8 : 0.25);
    }
    if (isCarry) pts *= 1.5;
    return { pts, notes };
  }

  // 角色「泛用強度」：給萬用欄位（#tag / *element）排序用
  function power(key, roster) {
    const c = charMap[key];
    const con = roster[key].con;
    return (c.rarity === 5 ? 10 : 6) + con * 0.6 + (window.POWER && window.POWER[key] || 0);
  }

  function resolveOptions(opts, roster) {
    const out = [];
    const seen = new Set();
    const push = (key, q, src) => {
      if (seen.has(key)) return;
      seen.add(key);
      out.push({ key, q, src });
    };
    opts.forEach((o, idx) => {
      if (o.flex) { // 生存位的替代選項，另外處理（避免被前面同名選項吃掉）
        const pool = o.type === 'char' ? [o.value] : Object.keys(roster).filter((k) =>
          o.type === 'tag' ? hasTag(k, o.value) : (o.value === 'any' || charMap[k].element === o.value));
        pool.filter((k) => roster[k] && roster[k].con >= o.minC)
          .sort((a, b) => power(b, roster) - power(a, roster))
          .forEach((k) => out.push({ key: k, q: o.q, src: idx, flex: true }));
        return;
      }
      if (o.type === 'char') {
        const r = roster[o.value];
        if (r && r.con >= o.minC) push(o.value, o.q, idx);
      } else {
        const pool = Object.keys(roster).filter((k) =>
          roster[k].con >= o.minC &&
          (o.type === 'tag' ? hasTag(k, o.value) : (o.value === 'any' || charMap[k].element === o.value)));
        pool.sort((a, b) => power(b, roster) - power(a, roster));
        pool.forEach((k) => push(k, o.q - 0.001 * (pool.length ? 0 : 0), idx));
      }
    });
    return out.slice(0, 14);
  }

  // 檢查命座帶來的懲罰（例如 6 命班尼特的火元素附魔會干擾非火近戰主C）
  function penaltiesOf(picks, roster) {
    const carry = charMap[picks[0].key];
    let pts = 0; const notes = [];
    picks.forEach((p, i) => {
      rolesAt(p.key, roster[p.key].con).forEach((r) => {
        const pen = r.penalty;
        if (!pen || i === 0) return;
        const hit = (!pen.weapons || pen.weapons.includes(carry.weapon)) &&
          (!pen.notElements || !pen.notElements.includes(carry.element)) &&
          (!pen.except || !pen.except.includes(carry.key)) &&
          (!pen.only || pen.only.includes(carry.key));
        if (hit) { pts += pen.pts; notes.push({ key: p.key, lvl: r.at, text: pen.text, warn: true }); }
      });
    });
    return { pts, notes };
  }

  function scoreTeam(tpl, picks, roster, opts) {
    // ---- 生存判定（考慮命座）----
    const susInfo = picks.map((p, i) => (tpl.sus != null && i === tpl.sus && p.flex) ? false : sustainOf(p.key, roster[p.key].con));
    const selfSus = selfSustainOf(picks[0].key, roster[picks[0].key].con);
    const sustained = susInfo.some(Boolean) || !!selfSus;
    // 生存位改放其他角色，前提是隊上已有人（因命座）負責生存
    const flexPick = tpl.sus != null && picks[tpl.sus].flex;
    if (flexPick && !sustained) return null;
    // 生存位仍放專職生存角色，但其他隊員「因命座」已能負責生存（或主C自保）→ 生存位重複，扣分
    const consCovered = susInfo.some((v, i) => v && v !== true && i !== tpl.sus) || !!selfSus;
    const redundant = tpl.sus != null && tpl.flex && !flexPick && consCovered;

    const base = TIER_BASE[tpl.tier] || 70;
    let wsum = 0, wq = 0;
    picks.forEach((p, i) => { const w = i === 0 ? 2 : 1; wsum += w; wq += w * p.q; });
    let score = base * (wq / wsum);
    const why = [];
    let consPts = 0;
    picks.forEach((p, i) => {
      const b = consBonus(p.key, roster[p.key].con, i === 0);
      consPts += b.pts;
      why.push(...b.notes);
    });
    score += consPts;
    const pen = penaltiesOf(picks, roster);
    score -= pen.pts;
    why.push(...pen.notes);
    if (redundant) score -= 7;
    // 說明：哪位角色因命座而負責生存，讓生存位得以改放其他角色
    if (flexPick) {
      const who = picks.findIndex((p, i) => susInfo[i] && susInfo[i] !== true);
      if (who >= 0) why.push({ key: picks[who].key, lvl: susInfo[who].at, text: susInfo[who].text, freed: picks[tpl.sus].key });
      else if (selfSus) why.push({ key: picks[0].key, lvl: selfSus.at, text: selfSus.text, freed: picks[tpl.sus].key });
    } else {
      picks.forEach((p, i) => { const r = susInfo[i]; if (r && r !== true && r.text) why.push({ key: p.key, lvl: r.at, text: r.text, role: 'sustain' }); });
      if (selfSus && selfSus.text) why.push({ key: picks[0].key, lvl: selfSus.at, text: selfSus.text, role: 'self' });
    }
    let pinned = 0;
    picks.forEach((p) => { if (roster[p.key].pin) pinned++; });
    score += pinned * 30;
    if (opts.sustain && !sustained && !tpl.noSustainOk) score -= 8;
    return { score, why, consPts, sustained };
  }

  // 把一個範本展開成多組實際隊伍
  function expandTemplate(tpl, roster, opts) {
    const optLists = tpl.parsed.map((slot) => resolveOptions(slot, roster));
    if (optLists.some((l) => l.length === 0)) return [];
    const results = [];
    const used = new Set();
    const picks = [];
    let nodes = 0;
    (function dfs(i) {
      if (nodes++ > 4000) return;
      if (i === optLists.length) {
        const s = scoreTeam(tpl, picks, roster, opts);
        if (s) results.push({ tpl, picks: picks.slice(), score: s.score, why: s.why, sustained: s.sustained });
        return;
      }
      for (const o of optLists[i]) {
        if (used.has(ident(o.key))) continue;
        used.add(ident(o.key)); picks.push(o);
        dfs(i + 1);
        picks.pop(); used.delete(ident(o.key));
      }
    })(0);
    // 同一組成員只保留最高分的排列
    const best = new Map();
    results.forEach((r) => {
      const sig = r.picks.map((p) => p.key).slice(1).sort().join(',') + '|' + r.picks[0].key;
      if (!best.has(sig) || best.get(sig).score < r.score) best.set(sig, r);
    });
    return [...best.values()].sort((a, b) => b.score - a.score).slice(0, 8);
  }

  // 從候選中挑 N 隊不重複角色、總分最高
  function pickTeams(cands, n) {
    cands.sort((a, b) => b.score - a.score);
    cands = cands.slice(0, 700);
    const keysOf = cands.map((c) => c.picks.map((p) => ident(p.key)));
    let best = { sum: -Infinity, sel: [] };
    let bestPartial = { count: 0, sum: -Infinity, sel: [] };
    const used = new Set();
    const sel = [];
    let nodes = 0;
    const LIMIT = 400000;
    (function dfs(start, sum) {
      if (nodes++ > LIMIT) return;
      if (sel.length > bestPartial.count || (sel.length === bestPartial.count && sum > bestPartial.sum)) {
        bestPartial = { count: sel.length, sum, sel: sel.slice() };
      }
      if (sel.length === n) {
        if (sum > best.sum) best = { sum, sel: sel.slice() };
        return;
      }
      for (let i = start; i < cands.length; i++) {
        // 上界：剩下每隊都拿目前這個分數
        if (sum + cands[i].score * (n - sel.length) <= best.sum) return;
        const ks = keysOf[i];
        if (ks.some((k) => used.has(k))) continue;
        // 同一範本不重複出現兩次
        if (sel.some((s) => s.tpl.id === cands[i].tpl.id)) continue;
        ks.forEach((k) => used.add(k)); sel.push(cands[i]);
        dfs(i + 1, sum + cands[i].score);
        sel.pop(); ks.forEach((k) => used.delete(k));
      }
    })(0, 0);
    return best.sel.length ? best.sel : bestPartial.sel;
  }

  // 選好隊伍後：若某格的首選（或排序更前面的候選）其實有擁有、卻沒被派上場，
  // 就換回攻略的首選，避免「拿替補（例如高命四星）頂替閒置的首選五星」
  function upgradeToPreferred(chosen, roster, opts) {
    const used = new Set();
    chosen.forEach((t) => t.picks.forEach((p) => used.add(ident(p.key))));
    const rank = (o) => o.q * 10 + (charMap[o.key].rarity === 5 ? 0.5 : 0);
    let changed = true, guard = 0;
    while (changed && guard++ < 50) {
      changed = false;
      for (const team of chosen) {
        const lists = team.tpl.parsed.map((slot) => resolveOptions(slot, roster));
        for (let i = 0; i < team.picks.length; i++) {
          const cur = team.picks[i];
          if (roster[cur.key].pin) continue;
          const better = lists[i]
            .filter((o) => !!o.flex === !!cur.flex && !used.has(ident(o.key)) && rank(o) > rank(cur))
            .sort((a, b) => rank(b) - rank(a));
          for (const o of better) {
            const picks = team.picks.slice();
            picks[i] = o;
            const s = scoreTeam(team.tpl, picks, roster, opts);
            if (!s) continue;
            if (opts.sustain && team.sustained && !s.sustained) continue;
            used.delete(ident(cur.key)); used.add(ident(o.key));
            Object.assign(team, { picks, score: s.score, why: s.why, sustained: s.sustained });
            changed = true;
            break;
          }
        }
      }
    }
  }

  // 剩餘角色湊成「自由組合」
  function fallbackTeams(roster, usedKeys, need, opts) {
    const usedId = new Set([...usedKeys].map(ident));
    const left = Object.keys(roster).filter((k) => !usedId.has(ident(k)));
    const teams = [];
    const take = (pred) => {
      let bestK = null, bestP = -1;
      left.forEach((k) => { if (pred(k) && power(k, roster) > bestP) { bestP = power(k, roster); bestK = k; } });
      if (bestK) {
        // 取走一位旅行者時，其他元素的旅行者也一併移除
        for (let i = left.length - 1; i >= 0; i--) if (ident(left[i]) === ident(bestK)) left.splice(i, 1);
      }
      return bestK;
    };
    for (let t = 0; t < need && left.length >= 1; t++) {
      const members = [];
      const dps = take((k) => dpsOf(k, roster[k].con)) ||
        take((k) => !sustainOf(k, roster[k].con) && !hasTag(k, 'buffer')) || take(() => true);
      if (!dps) break;
      members.push(dps);
      const el = charMap[dps].element;
      const needSus = opts.sustain && !selfSustainOf(dps, roster[dps].con) && !sustainOf(dps, roster[dps].con);
      const sus = needSus ? take((k) => !!sustainOf(k, roster[k].con)) : null;
      const buffer = take((k) => hasTag(k, 'buffer') || hasTag(k, 'vv'));
      if (buffer) members.push(buffer);
      while (members.length < (sus ? 3 : 4) && left.length) {
        const k = take((x) => charMap[x].element !== el && !dpsOf(x, roster[x].con)) || take(() => true);
        if (!k) break;
        members.push(k);
      }
      if (sus) members.push(sus);
      teams.push({
        tpl: { id: 'free-' + t, name: `{${dps}} 自由組合`, tier: 'C', tags: ['自由組合'], freeNote: true },
        picks: members.map((k, i) => ({ key: k, q: 1, src: 0 })),
        score: 40,
        why: [],
        free: true,
        sustained: members.some((k, i) => sustainOf(k, roster[k].con) || (i === 0 && selfSustainOf(k, roster[k].con))),
      });
    }
    return teams;
  }

  /**
   * @param {Object} roster  { key: { con: 0-6, pin: bool } }
   * @param {number} n       隊伍數
   * @param {Object} opts    { sustain: bool }
   */
  function solve(roster, n, opts) {
    opts = opts || {};
    const cands = [];
    TEMPLATES.forEach((tpl) => { cands.push(...expandTemplate(tpl, roster, opts)); });
    const chosen = pickTeams(cands, n).map((t) => Object.assign({}, t));
    upgradeToPreferred(chosen, roster, opts);
    const usedKeys = new Set();
    chosen.forEach((t) => t.picks.forEach((p) => usedKeys.add(p.key)));
    let extra = [];
    if (chosen.length < n) extra = fallbackTeams(roster, usedKeys, n - chosen.length, opts);
    extra.forEach((t) => t.picks.forEach((p) => usedKeys.add(p.key)));
    const teams = chosen.concat(extra);
    const usedIds = new Set([...usedKeys].map(ident));
    const leftovers = Object.keys(roster).filter((k) => !usedKeys.has(k) && !(ident(k) === 'traveler' && usedIds.has('traveler')));
    const pinnedMissing = Object.keys(roster).filter((k) => roster[k].pin && !usedKeys.has(k));
    return { teams, leftovers, pinnedMissing, candidateCount: cands.length };
  }

  window.Solver = { solve, charMap, hasTag, isSustain, sustainOf, parseSlot, TEMPLATES, ROLE_LABEL };
})();
