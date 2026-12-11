#!/usr/bin/env python3
"""CSS 정적 검사 — 괄호 짝, 변수 정의, 메뉴 숨김 규칙의 위치, 두 곳의 NAV:CSS 동일성.

    python3 scripts/check-css.py

브라우저를 열지 않고 확인할 수 있는 것만 본다. 화면 생김새는 사람이 본다.
"""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGES = [
    'index.html', 'books/index.html', 'columns/index.html', 'clients/index.html',
    'institutions/index.html', 'articles/index.html', 'articles/ai-question-method/index.html',
    'thanks/index.html', 'practice/index.html',
    '404.html', 'privacy.html', 'terms.html', 'email-policy.html',
]
CSS_FILES = ['assets/static.css']
BEGIN = '/* ── NAV:CSS:BEGIN'
END = '/* ── NAV:CSS:END ── */'
LEAD_BEGIN = '/* ── LEAD:CSS:BEGIN'
LEAD_END = '/* ── LEAD:CSS:END ── */'


def style_blocks(html):
    return re.findall(r'<style[^>]*>(.*?)</style>', html, re.S)


def brace_report(name, css):
    errs = []
    depth = 0
    for i, ch in enumerate(css):
        if ch == '{':
            depth += 1
        elif ch == '}':
            depth -= 1
            if depth < 0:
                errs.append('%s: 닫는 괄호가 더 많음 (위치 %d)' % (name, i))
                depth = 0
    if depth:
        errs.append('%s: 여는 괄호 %d개가 닫히지 않음' % (name, depth))
    # @media (...) 괄호 짝
    for m in re.finditer(r'@media([^{]*)\{', css):
        head = m.group(1)
        if head.count('(') != head.count(')'):
            errs.append('%s: @media 괄호 짝이 안 맞음 → %s' % (name, head.strip()[:60]))
    # 선택자 끝에 붙은 쉼표(.btn,{ }) — 이런 규칙은 통째로 무시된다
    for m in re.finditer(r',\s*\{', css):
        errs.append('%s: 선택자 끝 쉼표 (위치 %d) → %s' % (name, m.start(), css[max(0, m.start() - 40):m.start() + 1].strip()[-40:]))
    return errs


def declared_vars(css):
    return set(re.findall(r'(--[A-Za-z0-9_-]+)\s*:', css))


def used_vars(css):
    # var(--x) / var(--x, fallback) — fallback 있으면 정의 없어도 된다
    out = []
    for m in re.finditer(r'var\(\s*(--[A-Za-z0-9_-]+)\s*(,)?', css):
        out.append((m.group(1), bool(m.group(2))))
    return out


def nav_hiding_rules(css):
    """메뉴를 지우는 규칙이 1023px 블록 안에만 있는지."""
    problems = []
    for m in re.finditer(r'\.nav-links\s*\{[^}]*display\s*:\s*none', css):
        # 이 위치를 감싸는 가장 가까운 @media 를 찾는다
        head = css[:m.start()]
        opens = [i for i, ch in enumerate(head) if ch == '{']
        cand = None
        for i in opens:
            seg = head[:i]
            k = seg.rfind('@media')
            if k >= 0 and '}' not in seg[k:i]:
                cand = seg[k:i]
        if not cand or 'max-width:1023px' not in cand.replace(' ', ''):
            problems.append('메뉴 숨김 규칙이 1023px 블록 밖에 있음 → %s' % (cand or '블록 없음').strip()[:70])
    return problems


def main():
    problems = []
    for rel in PAGES:
        p = os.path.join(ROOT, rel)
        if not os.path.exists(p):
            continue
        html = open(p, encoding='utf-8').read()
        css = '\n'.join(style_blocks(html))
        if not css:
            continue
        problems += brace_report(rel, css)
        problems += ['%s: %s' % (rel, x) for x in nav_hiding_rules(css)]
        have = declared_vars(css)
        if rel != 'index.html':
            other = os.path.join(ROOT, 'assets/static.css')
            if os.path.exists(other):
                have |= declared_vars(open(other, encoding='utf-8').read())
        missing = sorted({v for v, fb in used_vars(css) if not fb and v not in have})
        if missing:
            problems.append('%s: 정의 없는 CSS 변수 %s' % (rel, ', '.join(missing)))

    for rel in CSS_FILES:
        p = os.path.join(ROOT, rel)
        css = open(p, encoding='utf-8').read()
        problems += brace_report(rel, css)
        problems += ['%s: %s' % (rel, x) for x in nav_hiding_rules(css)]
        have = declared_vars(css)
        missing = sorted({v for v, fb in used_vars(css) if not fb and v not in have})
        if missing:
            problems.append('%s: 정의 없는 CSS 변수 %s' % (rel, ', '.join(missing)))

    # 두 곳의 NAV:CSS · LEAD:CSS 가 같은가(한 곳만 고치면 화면이 어긋난다)
    idx = open(os.path.join(ROOT, 'index.html'), encoding='utf-8').read()
    st = open(os.path.join(ROOT, 'assets/static.css'), encoding='utf-8').read()
    norm = lambda s: re.sub(r'\s+', ' ', s).strip()
    for label, b0, e0 in (('NAV:CSS', BEGIN, END), ('LEAD:CSS', LEAD_BEGIN, LEAD_END)):
        a = idx[idx.find(b0):idx.find(e0)]
        b = st[st.find(b0):st.find(e0)]
        if not a or not b:
            problems.append('%s 블록이 index.html 또는 assets/static.css 에 없음' % label)
        elif norm(a) != norm(b):
            problems.append('%s 가 index.html 과 assets/static.css 에서 다름 — scripts/apply-nav.py 를 다시 돌린다' % label)

    # 브레이크포인트 목록(참고 출력) — @media 안의 폭만 센다
    bps = sorted({int(x) for x in re.findall(r'@media[^{]*?(?:max|min)-width\s*:\s*(\d+)px', idx + st)})
    print('쓰는 폭 경계(px):', ', '.join(map(str, bps)))

    if problems:
        print('FAIL — 문제 %d' % len(problems))
        for x in problems:
            print('  -', x)
        return 1
    print('OK — CSS 검사 문제 없음')
    return 0


if __name__ == '__main__':
    sys.exit(main())
