"""更新角色清單與頭像（新角色上線後執行）

用法：  python tools/update_characters.py
資料來源：Project Amber（gi.yatta.moe）
會重新產生 js/characters.js，並下載缺少的頭像到 assets/avatars/。
新角色加入後，記得到 js/teams.js 補上他的配隊範本與 TAGS。
"""
import json, os, re, time, urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
API = 'https://gi.yatta.moe/api/v2/%s/avatar'
UA = {'User-Agent': 'genshin-team-builder'}
EL = {'Wind': 'anemo', 'Rock': 'geo', 'Electric': 'electro', 'Grass': 'dendro', 'Water': 'hydro', 'Fire': 'pyro', 'Ice': 'cryo'}
ELZH = {'anemo': '風', 'geo': '岩', 'electro': '雷', 'dendro': '草', 'hydro': '水', 'pyro': '火', 'cryo': '冰'}
WP = {'SWORD_ONE_HAND': 'sword', 'CLAYMORE': 'claymore', 'POLE': 'polearm', 'CATALYST': 'catalyst', 'BOW': 'bow'}
# 較長的英文名縮寫成好記的 key（teams.js 使用這些 key）
RENAME = {'kaedeharakazuha': 'kazuha', 'kamisatoayaka': 'ayaka', 'raidenshogun': 'raiden', 'kujousara': 'sara',
          'sangonomiyakokomi': 'kokomi', 'aratakiitto': 'itto', 'yaemiko': 'yae', 'kamisatoayato': 'ayato',
          'kukishinobu': 'shinobu', 'shikanoinheizou': 'heizou', 'yumemizukimizuki': 'mizuki', 'tartaglia': 'childe'}


def get(url):
    return urllib.request.urlopen(urllib.request.Request(url, headers=UA), timeout=30).read()


def main():
    cht = json.loads(get(API % 'cht'))['data']['items']
    en = json.loads(get(API % 'en'))['data']['items']
    chars = []
    for k, x in sorted(cht.items(), key=lambda kv: kv[1]['release']):
        if x['element'] not in EL or k.startswith('10000005'):
            continue  # 略過無元素角色（奇偶）與重複的男主旅行者
        el = EL[x['element']]
        if k.startswith('10000007'):
            key, name, ename = 'traveler-' + el, '旅行者（%s）' % ELZH[el], 'Traveler (%s)' % el.capitalize()
        else:
            ename = en[k]['name'] if k in en else x['route']
            key = re.sub(r'[^a-z0-9]+', '', ename.lower())
            key = RENAME.get(key, key)
            name = x['name']
        fn = x['icon'].replace('UI_AvatarIcon_', '') + '.png'
        path = os.path.join(ROOT, 'assets', 'avatars', fn)
        if not os.path.exists(path):
            print('下載頭像', fn)
            open(path, 'wb').write(get('https://gi.yatta.moe/assets/UI/%s.png' % x['icon']))
        chars.append(dict(key=key, name=name, en=ename, rarity=x['rank'], element=el, weapon=WP[x['weaponType'][7:]],
                          region=x.get('region', ''), release=time.strftime('%Y-%m-%d', time.gmtime(x['release'])),
                          img='assets/avatars/' + fn))
    with open(os.path.join(ROOT, 'js', 'characters.js'), 'w', encoding='utf-8') as f:
        f.write('// 角色資料（名稱與頭像來源：Project Amber / gi.yatta.moe）\n// 由 tools/update_characters.py 自動產生\nwindow.CHARACTERS = [\n')
        for c in chars:
            f.write('  ' + json.dumps(c, ensure_ascii=False) + ',\n')
        f.write('];\n')
    print('共 %d 位角色' % len(chars))


if __name__ == '__main__':
    main()
