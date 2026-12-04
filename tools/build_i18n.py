"""由 tools/i18n_source.json 產生 js/i18n.js

簡體中文（zh-CN）會用 OpenCC（tw2sp，台灣正體→大陸簡體含慣用詞）自動轉換，
若 source 中某項已手寫 zh-CN 則以手寫為準。

需要：pip install opencc-python-reimplemented
用法：python tools/build_i18n.py
"""
import json, os
import opencc

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
cc = opencc.OpenCC('tw2sp')


def main():
    import sys
    sys.stdout.reconfigure(encoding='utf-8')
    src = json.load(open(os.path.join(ROOT, 'tools', 'i18n_source.json'), encoding='utf-8'))
    ui = {}
    for k, v in src['ui'].items():
        v = dict(v)
        v.setdefault('zh-CN', cc.convert(v['zh-TW']))
        ui[k] = v
    phrases = {}
    for tw, v in src['phrases'].items():
        v = dict(v)
        v.setdefault('zh-CN', cc.convert(tw))
        phrases[tw] = v
    out = os.path.join(ROOT, 'js', 'i18n.js')
    with open(out, 'w', encoding='utf-8') as f:
        f.write('// 由 tools/build_i18n.py 自動產生，請改 tools/i18n_source.json\n')
        f.write('window.I18N = ')
        json.dump({'ui': ui, 'phrases': phrases}, f, ensure_ascii=False, indent=1)
        f.write(';\n')
    print('ui %d, phrases %d' % (len(ui), len(phrases)))


if __name__ == '__main__':
    main()
