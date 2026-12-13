#!/usr/bin/env python3
"""모든 페이지에 같은 상단 메뉴·드로어·하단 탭바를 넣는다.

    python3 scripts/apply-nav.py

하는 일
    1) index.html · books · columns · clients · institutions · articles 두 쪽 · practice ·
       newsletter(목록·호수·상세) · thanks 의 머리 부분을 scripts/nav-chrome.py 의
       표준 6개 메뉴로 바꾼다(<!-- NAV:BEGIN --> … <!-- NAV:END -->).
    2) index.html 의 <style> 끝과 assets/static.css 끝에 NAV:CSS · LEAD:CSS 블록을 넣는다.

두 번 돌려도 결과가 같다(멱등). 페이지 본문은 건드리지 않는다.
"""
import glob
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import importlib

nav_chrome = importlib.import_module('nav-chrome')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# (파일, 현재 위치 키)
PAGES = [
    ('index.html', ''),
    ('books/index.html', 'books'),
    ('columns/index.html', 'columns'),
    ('clients/index.html', 'clients'),
    ('institutions/index.html', 'institutions'),
    ('articles/index.html', 'articles'),
    ('articles/ai-question-method/index.html', 'articles'),
    ('practice/index.html', 'practice'),
    ('thanks/index.html', 'thanks'),
    ('ux-ui/index.html', 'ux-ui'),
    ('motion/index.html', 'motion'),
    ('library/index.html', 'library'),
    ('prompt-builder/index.html', 'prompt-builder'),
    ('video-edit/index.html', 'video-edit'),
    ('work-tools/index.html', 'work-tools'),
    ('vibe-coding/index.html', 'vibe-coding'),
    ('app-features/index.html', 'app-features'),
    ('design-styles/index.html', 'design-styles'),
    ('automation/index.html', 'automation'),
    ('web-animation/index.html', 'web-animation'),
]

# AI 뉴스레터(/newsletter/) — build-blog.py 가 만드는 목록·호수·상세 페이지도 같은 메뉴를 쓴다
if os.path.exists(os.path.join(ROOT, 'newsletter/index.html')):
    PAGES.append(('newsletter/index.html', 'newsletter'))
for _p in sorted(glob.glob(os.path.join(ROOT, 'newsletter/*/index.html'))):
    PAGES.append((os.path.relpath(_p, ROOT).replace(os.sep, '/'), 'newsletter'))

BEGIN, END = '<!-- NAV:BEGIN', '<!-- NAV:END -->'
CSS_BLOCKS = [
    ('/* ── NAV:CSS:BEGIN', '/* ── NAV:CSS:END ── */', nav_chrome.CSS),
    ('/* ── LEAD:CSS:BEGIN', '/* ── LEAD:CSS:END ── */', nav_chrome.LEAD_CSS),
]


def put_block(src, block):
    """마커 사이를 바꾼다. 마커가 없으면 옛 <header> 를 대신 찾아 그 자리에 넣는다."""
    i, j = src.find(BEGIN), src.find(END)
    if i >= 0 and j > i:
        return src[:i] + block + src[j + len(END):]
    m = re.search(r'<header class="(?:topbar|sitebar)"[^>]*>.*?</header>', src, re.S)
    if not m:
        raise SystemExit('옛 머리(header)를 찾지 못했습니다 — 손으로 확인해 주세요')
    # 머리 앞의 들여쓰기를 지운다—생성 스크립트(build-static-pages.py)의 출력과 같은 모양으로 둔다
    pre = re.sub(r'[ \t]+$', '', src[:m.start()])
    return pre + block + src[m.end():]


def put_css(src, block, begin, end):
    i, j = src.find(begin), src.find(end)
    if i >= 0 and j > i:
        return src[:i] + block + src[j + len(end):]
    k = src.rfind('</style>')
    if k < 0:
        return src.rstrip() + '\n\n' + block + '\n'
    return src[:k] + block + '\n' + src[k:]


def main():
    changed = []
    for rel, cur in PAGES:
        p = os.path.join(ROOT, rel)
        if not os.path.exists(p):
            print('건너뜀(없음):', rel)
            continue
        src = open(p, encoding='utf-8').read()
        out = put_block(src, nav_chrome.header_html(cur))
        if rel == 'index.html':
            for begin, end, css in CSS_BLOCKS:
                out = put_css(out, css, begin, end)
        if out != src:
            open(p, 'w', encoding='utf-8').write(out)
            changed.append(rel)
        else:
            print('그대로:', rel)

    css_path = os.path.join(ROOT, 'assets/static.css')
    css = open(css_path, encoding='utf-8').read()
    new_css = css
    for begin, end, block in CSS_BLOCKS:
        new_css = put_css(new_css, block, begin, end)
    if new_css != css:
        open(css_path, 'w', encoding='utf-8').write(new_css)
        changed.append('assets/static.css')

    print('바꾼 파일 %d개' % len(changed))
    for c in changed:
        print('  -', c)


if __name__ == '__main__':
    main()
