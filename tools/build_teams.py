"""由 tools/team_data.py 與 tools/cons_data.py 產生 js/teams.js，
並把隊名、標籤、說明、命座說明的翻譯合併進 tools/i18n_source.json。

用法：python tools/build_teams.py   （之後再執行 python tools/build_i18n.py）
"""
import json, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'tools'))
import team_data, cons_data  # noqa: E402

TAGS = {
    # 主C候選（自由組合時優先當主C）
    'dps': ['neuvillette', 'mavuika', 'arlecchino', 'skirk', 'hutao', 'raiden', 'alhaitham', 'nahida', 'ayaka', 'ganyu', 'wriothesley',
            'lyney', 'clorinde', 'navia', 'chiori', 'varesa', 'chasca', 'mualani', 'kinich', 'emilie', 'yoimiya', 'childe', 'ayato', 'yae',
            'keqing', 'cyno', 'tighnari', 'wanderer', 'xiao', 'eula', 'itto', 'diluc', 'klee', 'dehya', 'nilou', 'flins', 'nefer', 'zibai',
            'varka', 'lohen', 'sandrone', 'vesna', 'mitya', 'columbina', 'xiangling', 'beidou', 'razor', 'gaming', 'freminet',
            'yanfei', 'sethos', 'sigewinne', 'mizuki', 'traveler-cryo', 'durin', 'ineffa', 'albedo', 'aloy', 'heizou', 'anastasya', 'danica'],
    # 治療（C0 就能擔任生存位；命座才有治療的角色寫在 CONS_ROLES）
    'healer': ['bennett', 'barbara', 'qiqi', 'jean', 'kokomi', 'diona', 'noelle', 'sayu', 'shinobu', 'dori', 'yaoyao', 'baizhu', 'mika',
               'charlotte', 'sigewinne', 'xianyun', 'citlali', 'escoffier', 'jahoda', 'linnea', 'vodyanitsa', 'alyosha', 'xilonen',
               'chevreuse', 'ifa', 'kachina', 'lanyan', 'dahlia', 'kirara'],
    'shield': ['zhongli', 'noelle', 'diona', 'layla', 'kirara', 'thoma', 'xinyan', 'citlali', 'lanyan', 'ineffa', 'nicole', 'valeriy',
               'dahlia', 'candace', 'beidou', 'danica'],
    'vv': ['kazuha', 'sucrose', 'venti', 'jean', 'heizou', 'lynette', 'lanyan', 'traveler-anemo', 'ifa', 'jahoda', 'prune', 'xianyun', 'mizuki', 'sayu'],
    'buffer': ['bennett', 'kazuha', 'furina', 'xilonen', 'citlali', 'faruzan', 'sara', 'shenhe', 'yunjin', 'gorou', 'mona', 'sucrose',
               'nicole', 'prune', 'chevreuse', 'mika', 'iansan', 'illuga', 'escoffier', 'nahida', 'yelan', 'xianyun', 'columbina', 'durin', 'anastasya', 'danica'],
    'moonsign': ['ineffa', 'lauma', 'aino', 'flins', 'nefer', 'jahoda', 'columbina', 'zibai', 'illuga', 'linnea'],
}

POWER = {
    'furina': 6, 'kazuha': 6, 'bennett': 6, 'xilonen': 5, 'citlali': 5, 'nahida': 5, 'yelan': 5, 'xingqiu': 5, 'zhongli': 4,
    'escoffier': 5, 'columbina': 5, 'sucrose': 4, 'fischl': 4, 'shinobu': 3, 'xiangling': 4, 'baizhu': 3, 'kokomi': 3,
    'faruzan': 3, 'yae': 4, 'nicole': 4, 'odette': 4, 'vodyanitsa': 4, 'lauma': 4, 'illuga': 3, 'linnea': 4, 'aino': 3,
    'jahoda': 2, 'prune': 3, 'durin': 4, 'chevreuse': 3, 'anastasya': 5, 'danica': 5,
}

HEADER = """// =====================================================================
// 配隊資料庫（自動產生，請改 tools/team_data.py、tools/cons_data.py 後執行 tools/build_teams.py）
// 主要參考 GameWith「最強パーティ編成」與各角色凸評價（2026-12 / Ver.7.3），並以 KeqingMains 補充。
//
// slots 語法（每隊 4 格，第 1 格為主C）：
//   "a|b~.9|c@6~.8"  依序為候選，「~數字」是替補品質（1 = 最佳），「@N」需要 N 命以上
//   "#tag"           任何擁有標籤 tag 的角色（見 TAGS）
// sus / flex：生存位的格子編號；隊上已有人（因命座）負責生存時，生存位可改放 flex 中的角色
// =====================================================================
"""


def js(v):
    return json.dumps(v, ensure_ascii=False)


def main():
    sys.stdout.reconfigure(encoding='utf-8')
    chars = open(os.path.join(ROOT, 'js', 'characters.js'), encoding='utf-8').read()
    keys = set(re.findall(r'"key": "([^"]+)"', chars))

    # ---- 檢查角色 key ----
    def check(k, where):
        if k not in keys:
            raise SystemExit('未知角色 key：%s（%s）' % (k, where))
    for t in team_data.T:
        for s in t['slots'] + ([t['flex']] if t.get('flex') else []):
            for o in s.split('|'):
                o = re.sub(r'(@\d)?(~[\d.]+)?$', '', o.strip())
                if not o.startswith(('#', '*')):
                    check(o, t['id'])
        for k in re.findall(r'\{([\w-]+)\}', t['name'] + t.get('note', '')):
            check(k, t['id'])
    for (k, *_rest) in cons_data.CONS:
        check(k, 'CONS')

    # ---- 連招（tools/rotations.json）----
    rot_trans = {}
    rp = os.path.join(ROOT, 'tools', 'rotations.json')
    rots = json.load(open(rp, encoding='utf-8')) if os.path.exists(rp) else {}
    ids = {t['id'] for t in team_data.T}
    tok = r'(?:(?:hE|E|Q|N[1-6]|CA|P|D|J)+(?:\*\d+)?(?:~\d+s)?|~\d+s)'
    step_re = re.compile(r'^[1-4]:%s(?: %s)*$' % (tok, tok))
    for tid, r in rots.items():
        if tid not in ids:
            raise SystemExit('rotations.json 有不存在的隊伍：' + tid)
        for st in r['rot'].split(' > '):
            if not step_re.match(st.strip()):
                raise SystemExit('連招格式錯誤（%s）：%s' % (tid, st))
        note = r.get('note') or {}
        if note.get('zh'):
            for k in re.findall(r'\{([\w-]+)\}', note['zh']):
                check(k, tid + ' 連招說明')
            if not note.get('ja') or not note.get('en'):
                raise SystemExit('連招說明缺翻譯：' + tid)
            rot_trans[note['zh']] = (note['ja'], note['en'])
    for t in team_data.T:
        r = rots.get(t['id'])
        if r:
            t['rot'] = r['rot']
            if (r.get('note') or {}).get('zh'):
                t['rotNote'] = r['note']['zh']
            if r.get('src'):
                t['rotSrc'] = r['src']

    # ---- CONS ----
    cons = {}
    trans = {}
    for k, lvl, pts, tw, ja, en in cons_data.CONS:
        cons.setdefault(k, {})[str(lvl)] = [pts, tw]
        trans[tw] = (ja, en)
    roles = cons_data.ROLES
    for k, lst in roles.items():
        check(k, 'ROLES')
        for r in lst:
            for txt in [r.get('text'), (r.get('penalty') or {}).get('text')]:
                if txt and txt not in trans and txt not in cons_data.PEN_I18N:
                    raise SystemExit('CONS_ROLES 說明缺翻譯：' + txt)
    trans.update(cons_data.PEN_I18N)

    # ---- 輸出 teams.js ----
    out = [HEADER, 'window.TAGS = {']
    for k, v in TAGS.items():
        out.append('  %s: %s,' % (k, js(v)))
    out.append('};\n')
    out.append('// 泛用強度微調（萬用欄位排序用）')
    out.append('window.POWER = %s;\n' % js(POWER))
    out.append('// 命座加分：{ 層數: [加分, 說明] }（依 GameWith 凸評價換算）')
    out.append('window.CONS = {')
    for k, v in cons.items():
        out.append('  %s: %s,' % (js(k), js(v)))
    out.append('};\n')
    out.append('// 命座造成的定位變化：sustain=可擔任生存位；selfSustain=主C自保；dps=可當主C；penalty=對特定主C的懲罰')
    out.append('window.CONS_ROLES = {')
    for k, v in roles.items():
        out.append('  %s: %s,' % (js(k), js(v)))
    out.append('};\n')
    out.append('window.TEAMS = [')
    for t in team_data.T:
        out.append('  ' + js(t) + ',')
    out.append('];\n')
    with open(os.path.join(ROOT, 'js', 'teams.js'), 'w', encoding='utf-8') as f:
        f.write('\n'.join(out))

    # ---- 合併翻譯 ----
    p = os.path.join(ROOT, 'tools', 'i18n_source.json')
    src = json.load(open(p, encoding='utf-8'))
    old = src['phrases']
    trans.update({k: tuple(v) for k, v in team_data.NEW_PHRASES.items()})
    trans.update(rot_trans)
    used = {'自由組合', '＋'}
    for t in team_data.T:
        used.update(s.strip() for s in re.split(r'\{[\w-]+\}', t['name']) if s.strip())
        used.update(t['tags'])
        if t.get('note'):
            used.add(t['note'])
    used.update(trans.keys())
    phrases, missing = {}, []
    for s in sorted(used):
        if s in trans:
            phrases[s] = {'ja': trans[s][0], 'en': trans[s][1]}
        elif s in old:
            phrases[s] = {k: v for k, v in old[s].items() if k in ('ja', 'en')}
        else:
            missing.append(s)
    if missing:
        raise SystemExit('缺少翻譯：' + '、'.join(missing))
    src['phrases'] = phrases
    json.dump(src, open(p, 'w', encoding='utf-8'), ensure_ascii=False, indent=2)
    print('teams %d (rotations %d), cons %d chars, roles %d, phrases %d' % (
        len(team_data.T), len(rots), len(cons), len(roles), len(phrases)))
    missing_rot = [t['id'] for t in team_data.T if t['id'] not in rots]
    if missing_rot:
        print('尚無連招：' + ', '.join(missing_rot))


if __name__ == '__main__':
    main()
