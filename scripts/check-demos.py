#!/usr/bin/env python3
# 용어 사전 견본 파일(*_demos.py)이 규칙을 지키는지 점검하는 도구
"""python -X utf8 scripts/check-demos.py <이름>     예: web3d  →  web3d_data.py + web3d_demos.py

점검: 견본 slug 가 용어에 있는가 · 태그가 짝이 맞는가 · id 속성·<script> 가 없는가 · 금지 표기가 없는가.
"""
import importlib, os, sys
from html.parser import HTMLParser
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
VOID = {'br', 'img', 'input', 'hr', 'path', 'circle', 'rect', 'line', 'polyline', 'polygon', 'ellipse', 'stop', 'use', 'animate'}

class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.st = []; self.err = []
    def handle_starttag(self, t, a):
        if t not in VOID: self.st.append(t)
        if any(k == 'id' for k, _ in a): self.err.append('id 속성')
        if t in ('script', 'style', 'iframe', 'a'): self.err.append('<%s> 금지' % t)
    def handle_startendtag(self, t, a):
        if any(k == 'id' for k, _ in a): self.err.append('id 속성')
    def handle_endtag(self, t):
        if t in VOID: return
        if not self.st or self.st[-1] != t: self.err.append('닫는 태그 어긋남 </%s> (열린 것 %s)' % (t, self.st[-3:]))
        else: self.st.pop()

name = sys.argv[1]
m = importlib.import_module(name + '_data'); d = importlib.import_module(name + '_demos')
slugs = {t['slug'] for t in m.terms()}; bad = 0
for k in sorted(set(d.DEMOS) - slugs): print('용어에 없는 slug:', k); bad += 1
for k, h in d.DEMOS.items():
    p = P(); p.feed(h)
    if p.st or p.err: print(k, '안 닫힘', p.st, p.err); bad += 1
src = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), name + '_demos.py'), encoding='utf-8').read()
for b in ['CTA', '30년', '30여 년', '<script']:
    if b in src: print('금지 표기:', b); bad += 1
print('용어 %d · 견본 %d · 견본 없는 용어 %d · 문제 %d' % (len(slugs), len(d.DEMOS), len(slugs - set(d.DEMOS)), bad))
if len(sys.argv) > 2: print('견본 없는 용어:', ' '.join(sorted(slugs - set(d.DEMOS))))
sys.exit(1 if bad else 0)
