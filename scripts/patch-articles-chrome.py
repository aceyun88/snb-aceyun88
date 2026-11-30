#!/usr/bin/env python3
"""아티클 페이지에 본문 사이트와 같은 상단 메뉴·아래 푸터·브랜드 색을 입힌다.
한 번만 돌리면 되는 보정 스크립트(생성된 articles/*.html을 직접 고친 뒤에는 다시 돌리지 않는다)."""
import importlib, os, re, sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))

# 상단 메뉴는 scripts/nav-chrome.py 한 곳에서 나온다(2026-11-30 메뉴·모바일 UX 개편 1단계)
nav_chrome = importlib.import_module('nav-chrome')

HEADER = nav_chrome.header_html('articles')


FOOTER = '''
  <footer class="sitefoot">
    <div class="container">
      <div class="fgrid">
        <div>
          <strong>AI융합교육전문가 윤성임</strong>
          <p>AI를 이해에서 실행으로, 개인과 조직의 성장으로 연결합니다. 공공기관·기업·대학·소상공인·농업·시니어 현장에서 교육합니다.</p>
        </div>
        <div>
          <strong>문의</strong>
          <p>📞 <a href="tel:01027775004">010-2777-5004</a><br />✉️ <a href="mailto:aceyun88@gmail.com">aceyun88@gmail.com</a><br />📍 서울 구로구 디지털로 288, 2층 209-A236호(구로동, 대륭 포스트타워 1차)</p>
        </div>
        <div class="flinks">
          <strong>바로가기</strong>
          <p><a href="/">홈</a><a href="/institutions/">기관 의뢰</a><a href="/books/">저서</a><a href="/columns/">칼럼·기사</a><a href="/clients/">출강 기관</a><a href="/articles/">아티클</a><a href="/#apply">강의요청</a></p>
        </div>
      </div>
      <div class="flegal">
        <span>ⓒ 2026 소셜앤비즈 · 대표 윤성임 · All rights reserved.</span>
        <a href="/privacy">개인정보처리방침</a>
        <a href="/terms">이용약관</a>
        <a href="/email-policy">이메일무단수집거부</a>
      </div>
    </div>
  </footer>
'''

for rel in ('articles/index.html', 'articles/ai-question-method/index.html'):
    p = os.path.join(ROOT, rel)
    s = open(p, encoding='utf-8').read()
    if 'class="sitebar"' in s:
        print('이미 적용됨:', rel)
        continue
    # 브랜드 색을 본문 사이트와 맞춘다
    s = s.replace('--navy:#002D5A', '--navy:#061b3a').replace('--gold:#BF9343', '--gold:#c9922e')
    s = s.replace('#002D5A', '#061b3a').replace('#BF9343', '#c9922e')
    s = s.replace('theme-color" content="#002D5A"', 'theme-color" content="#061b3a"')
    # 사이트 메일 하나로 통일
    s = s.replace('aceyun88@naver.com', 'aceyun88@gmail.com')
    # 공용 스타일시트는 페이지 자체 <style>보다 앞에 둔다 — 페이지 고유 규칙이 이기도록
    s = s.replace('<style>', '<link rel="stylesheet" href="/assets/static.css" />\n  <style>', 1)
    s = s.replace('<body>\n', '<body>\n' + HEADER, 1)
    s = s.replace('\n</body>', FOOTER + '</body>', 1)
    open(p, 'w', encoding='utf-8').write(s)
    print('적용:', rel)
