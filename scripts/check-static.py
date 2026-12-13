#!/usr/bin/env python3
"""정적 HTML 점검 — 태그 짝, 중복 id, 금지 표기, 참조 파일 존재. 브라우저 없이 도는 검사."""
import sys, os, re, json
from html.parser import HTMLParser
from collections import Counter

VOID = {'area','base','br','col','embed','hr','img','input','link','meta','param','source','track','wbr'}

class Check(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.stack = []
        self.errors = []
        self.ids = Counter()
    def handle_starttag(self, tag, attrs):
        d = dict(attrs)
        if 'id' in d:
            self.ids[d['id']] += 1
        if tag in VOID:
            return
        self.stack.append((tag, self.getpos()))
    def handle_endtag(self, tag):
        if tag in VOID:
            return
        if not self.stack:
            self.errors.append(f'</{tag}> 짝 없는 닫기 {self.getpos()}')
            return
        if self.stack[-1][0] == tag:
            self.stack.pop()
            return
        # 위쪽에 있으면 그 사이 태그가 안 닫힌 것
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] == tag:
                unclosed = [t for t, _ in self.stack[i + 1:]]
                self.errors.append(f'</{tag}> 앞에 안 닫힌 태그 {unclosed} (닫힘 위치 {self.getpos()})')
                del self.stack[i:]
                return
        self.errors.append(f'</{tag}> 대응하는 열기 없음 {self.getpos()}')

def check(path):
    src = open(path, encoding='utf-8').read()
    c = Check()
    c.feed(src)
    errs = list(c.errors)
    for tag, pos in c.stack:
        errs.append(f'<{tag}> 안 닫힘 (열림 {pos})')
    dups = [k for k, v in c.ids.items() if v > 1]
    if dups:
        errs.append(f'중복 id: {dups}')
    # 금지 표기
    for bad in ['30여 년', '30년', '60여 종', 'ICT 16년', '운성임', 'navr.com', 'CTA']:
        # 용어 사전(/ux-ui/)은 'CTA'라는 말 자체를 풀이하는 페이지라 예외
        if bad == 'CTA' and path.replace(os.sep, '/').endswith(('ux-ui/index.html', 'library/index.html')):
            continue
        if bad in src:
            errs.append(f'금지 표기 발견: {bad}')
    # 참조 파일
    for m in re.finditer(r'(?:href|src)="([^"#?][^"]*)"', src):
        u = m.group(1)
        if u.startswith(('http', 'mailto:', 'tel:', '//')) or '${' in u or "' +" in u:
            continue
        p = u.split('?')[0].split('#')[0]
        if not p or p.endswith('/'):
            p = os.path.join(p, 'index.html') if p else 'index.html'
        p = p.lstrip('/')
        cand = [os.path.join(os.path.dirname(os.path.abspath(path)), p), p, p + '.html']
        if not any(os.path.exists(x) for x in cand):
            errs.append(f'참조 파일 없음: {u}')
    return errs

if __name__ == '__main__':
    bad = 0
    for f in sys.argv[1:]:
        e = check(f)
        print(('OK   ' if not e else 'FAIL ') + f)
        for x in e:
            print('   -', x)
        bad += len(e)
    print('총 문제', bad)
    sys.exit(1 if bad else 0)
