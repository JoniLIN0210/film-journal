#!/usr/bin/env python3
"""Give the data and asset files a version tag in the pages (data/movies.js?v=1a2b3c4d), taken from each file's content.
The browser can then keep them in its cache and only downloads a file again after it has actually changed.
Run automatically by update.py and posters.py; run by hand after editing assets/:  python3 tools/stamp.py
"""
import hashlib, os, re

ROOT = os.path.normpath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..'))
FILES = ['data/movies.js', 'data/posters.js', 'assets/common.js', 'assets/style.css']
PAGES = ['index.html', '2026.html', 'posters.html']


def stamp(log=print):
    ver = {}
    for f in FILES:
        p = os.path.join(ROOT, f)
        if os.path.exists(p): ver[f] = hashlib.md5(open(p, 'rb').read()).hexdigest()[:8]
    pat = re.compile(r'(' + '|'.join(re.escape(f) for f in ver) + r')(\?v=[0-9a-zA-Z]*)?(?=["\'])')
    changed = 0
    for page in PAGES:
        p = os.path.join(ROOT, page)
        s = open(p, encoding='utf-8').read()
        t = pat.sub(lambda m: f'{m.group(1)}?v={ver[m.group(1)]}', s)
        if t != s: open(p, 'w', encoding='utf-8').write(t); changed += 1
    if changed: log(f'版本号已更新（{changed} 个页面）')


if __name__ == '__main__':
    stamp()
