#!/usr/bin/env python3
"""정적 하위 페이지 생성 — 저장소의 JSON 데이터로 검색 봇이 그대로 읽는 HTML을 만든다.

    python3 scripts/build-static-pages.py

만드는 것
    /books/index.html          저서·공저 목록 (books.json)
    /columns/index.html        칼럼·기사 아카이브 (news.json + articles/)
    /clients/index.html        출강 기관 목록 (clients.json + gallery.json)
    /institutions/index.html   기관 강의·컨설팅 의뢰 랜딩 (본문 index.html과 같은 내용)

데이터는 주 1회 자동 수집으로 갱신되므로, 수집 뒤 이 스크립트를 다시 돌려 정적 페이지도 맞춘다.
페이지 골격(상단 메뉴·푸터·canonical·구조화 데이터)은 이 파일 한 곳에서 나온다.
"""
import importlib
import json
import os
import re
import sys
from datetime import date

# 상단 메뉴·드로어·탭바는 scripts/nav-chrome.py 한 곳에서 나온다(2026-11-30 메뉴·모바일 UX 개편 1단계)
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
nav_chrome = importlib.import_module('nav-chrome')

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = 'https://socialnbiz.com'
TODAY = date.today().isoformat()
PHONE = '010-2777-5004'
MAIL = 'aceyun88@gmail.com'
FORM = 'https://forms.gle/zseFvFP8LaFWBUG29'


def esc(t):
    return (str(t or '').replace('&', '&amp;').replace('<', '&lt;')
            .replace('>', '&gt;').replace('"', '&quot;'))


def load(name):
    with open(os.path.join(ROOT, name), encoding='utf-8') as f:
        return json.load(f)


def nav_of(path):
    """페이지 주소로 지금 위치 키를 정한다(index.html 과 같은 표준 6개 메뉴)."""
    key = path.strip('/').split('/')[0]
    return nav_chrome.header_html(key if key in nav_chrome.CURRENT_KEYS else '')


def head(title, desc, path, ld, keywords='', noindex=False):
    url = BASE + path
    og_type = 'article' if '/articles/' in path else 'website'
    return f'''<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>{esc(title)}</title>
  <meta name="description" content="{esc(desc)}" />
  {"<meta name='robots' content='noindex, follow' />" if noindex else ""}
  {"<meta name='keywords' content='" + esc(keywords) + "' />" if keywords else ""}
  <link rel="canonical" href="{url}" />
  <link rel="icon" href="/favicon.svg" type="image/svg+xml" />
  <meta name="theme-color" content="#061b3a" />
  <meta name="naver-site-verification" content="a4c17320095ee4c29cf780cdb32ed52c19df0954" />
  <meta property="og:type" content="{og_type}" />
  <meta property="og:site_name" content="소셜앤비즈 · 윤성임" />
  <meta property="og:title" content="{esc(title)}" />
  <meta property="og:description" content="{esc(desc)}" />
  <meta property="og:url" content="{url}" />
  <meta property="og:image" content="{BASE}/profile-yun-sung-im.jpg" />
  <meta property="og:locale" content="ko_KR" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="stylesheet" href="/assets/static.css" />
  <script type="application/ld+json">
{json.dumps(ld, ensure_ascii=False, indent=2)}
  </script>
</head>
<body>
  <a class="skip" href="#main">본문으로 건너뛰기</a>
{nav_of(path)}
  <main id="main">
'''


def phead(eyebrow, h1, dek, crumbs, extra=''):
    trail = ' › '.join(
        [f'<a href="/">홈</a>'] + [f'<span>{esc(c)}</span>' if i == len(crumbs) - 1 else f'<a href="{u}">{esc(c)}</a>'
                                  for i, (c, u) in enumerate(crumbs)])
    return f'''    <div class="phead">
      <div class="container">
        <p class="crumb">{trail}</p>
        <p class="eyebrow">{esc(eyebrow)}</p>
        <h1>{h1}</h1>
        <p class="dek">{dek}</p>
        {extra}
      </div>
    </div>
'''


FOOT = f'''  </main>
  <footer class="sitefoot">
    <div class="container">
      <div class="fgrid">
        <div>
          <strong>AI융합교육전문가 윤성임</strong>
          <p>AI를 이해에서 실행으로, 개인과 조직의 성장으로 연결합니다. 공공기관·기업·대학·소상공인·농업·시니어 현장에서 교육합니다.</p>
        </div>
        <div>
          <strong>문의</strong>
          <p>📞 <a href="tel:01027775004">{PHONE}</a><br />✉️ <a href="mailto:{MAIL}">{MAIL}</a><br />📍 서울 구로구 디지털로 288, 2층 209-A236호(구로동, 대륭 포스트타워 1차)</p>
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
</body>
</html>
'''


def crumbs_ld(crumbs, path):
    items = [{'@type': 'ListItem', 'position': 1, 'name': '홈', 'item': BASE + '/'}]
    for i, (name, _) in enumerate(crumbs, start=2):
        items.append({'@type': 'ListItem', 'position': i, 'name': name,
                      'item': BASE + path if i == len(crumbs) + 1 else BASE + '/'})
    return {'@type': 'BreadcrumbList', 'itemListElement': items}


def write(path, html):
    full = os.path.join(ROOT, path.strip('/'), 'index.html')
    os.makedirs(os.path.dirname(full), exist_ok=True)
    with open(full, 'w', encoding='utf-8') as f:
        f.write(html)
    return os.path.relpath(full, ROOT), len(html.encode())


# ────────────────────────────── 저서 ──────────────────────────────
def build_books():
    data = load('books.json')
    items = [b for b in data['items'] if b.get('title') and not str(b['title']).startswith('[')]
    items.sort(key=lambda b: (b.get('date') or ''), reverse=True)

    def names_of(a):
        a = re.sub(r'\(\s*\)', ' ', a or '')
        a = re.sub(r'\s*외\s*$', '', a)
        ns = [x for x in re.split(r'[|,/·\s]+', a) if len(x.strip()) >= 2 and x not in ('번역', '감수', '편저', '엮음', '공저', '지음', '저자', '외')]
        out = []
        for n in ns:
            if n not in out:
                out.append(n)
        return out

    cards = []
    for b in items:
        ns = names_of(b.get('author'))
        if not ns:
            who = '지은이 윤성임'
        elif ns[0] == '윤성임':
            who = '지은이 윤성임' + (f" 외 {len(ns) - 1}인" if len(ns) > 1 else '')
        else:
            who = '지은이 ' + ', '.join(ns[:3]) + (f" 외 {len(ns) - 3}인" if len(ns) > 3 else '')
        cover = b.get('cover') or ''
        img = (f'<img src="{esc(cover)}" alt="{esc(b["title"])} 표지" loading="lazy" width="84" height="118" '
               f'onerror="this.style.display=\'none\'" />') if cover else ''
        title = esc(b['title'])
        ttl = f'<a href="{esc(b["url"])}" target="_blank" rel="noopener">{title} ↗</a>' if b.get('url') else title
        meta = ' · '.join(x for x in [esc(b.get('publisher')), esc((b.get('date') or '')[:7])] if x)
        cards.append(f'''      <li class="book">
        <div class="cv">{img}</div>
        <div class="bd"><h3>{ttl}</h3><p class="who">{esc(who)}</p><p>{meta}</p></div>
      </li>''')

    ld = {
        '@context': 'https://schema.org',
        '@graph': [
            {'@type': 'CollectionPage', '@id': BASE + '/books/#page', 'url': BASE + '/books/',
             'name': '윤성임 저서·공저 목록', 'inLanguage': 'ko',
             'isPartOf': {'@id': BASE + '/#site'}, 'publisher': {'@id': BASE + '/#org'},
             'about': '생성형 AI·AI 에이전트·소상공인 마케팅·시니어 AI 인문학 저서',
             'mainEntity': {'@type': 'ItemList', 'numberOfItems': len(items), 'itemListElement': [
                 {'@type': 'ListItem', 'position': i + 1, 'item': {
                     '@type': 'Book', 'name': b['title'],
                     'author': [{'@type': 'Person', 'name': n} for n in (names_of(b.get('author')) or ['윤성임'])],
                     'publisher': {'@type': 'Organization', 'name': b.get('publisher') or '소셜앤비즈'},
                     'datePublished': b.get('date') or '',
                     'url': b.get('url') or BASE + '/books/',
                     'inLanguage': 'ko'}}
                 for i, b in enumerate(items[:60])]}},
            {'@type': 'BreadcrumbList', 'itemListElement': [
                {'@type': 'ListItem', 'position': 1, 'name': '홈', 'item': BASE + '/'},
                {'@type': 'ListItem', 'position': 2, 'name': '저서', 'item': BASE + '/books/'}]},
        ]}

    body = phead('BOOKS', '윤성임 저서·공저',
                 '기술창업학 박사 윤성임이 쓰고 함께 쓴 책입니다. 생성형 AI 업무 활용, AI 에이전트와 조직의 AX, '
                 '소상공인·농업 마케팅, 시니어 AI 인문학까지 강의 현장에서 쓰는 내용을 책으로 남겼습니다.',
                 [('저서', '/books/')])
    body += '''    <section class="block">
      <div class="container">
        <h2>대표 저서</h2>
        <p class="lead">강의와 컨설팅에서 바로 쓰는 내용을 먼저 책으로 정리했습니다.</p>
        <ul class="rep">
          <li><b>『AI 에이전트 시대! 일과 조직을 재설계하라』</b><span>2026 · AI 에이전트를 조직 업무에 들이는 방법과 사람이 승인할 지점</span></li>
          <li><b>『PK-PDCA 방법론 기반 조직의 AX, AI 거버넌스로 완성하라』</b><span>2026 · AX 추진 절차와 AI 거버넌스, 실행 순서</span></li>
          <li><b>『업무 혁신과 성과 창출 비밀, 생성형 AI 활용 바이블』</b><span>보고서·기획·데이터·홍보를 생성형 AI로 처리하는 실무</span></li>
          <li><b>『MS365 코파일럿 사용설명서』</b><span>회사 문서·회의·메일을 코파일럿으로 다루는 방법</span></li>
        </ul>
        <p class="note">농촌진흥청 「농업인 생성형 AI 활용 매뉴얼」 3종은 감수로 참여했습니다.</p>
      </div>
    </section>
    <section class="block tint">
      <div class="container">
        <h2>저서·공저 전체 목록</h2>
        <p class="lead">교보문고 판매 정보를 기준으로 자동 수집해 최신순으로 정리합니다. 제목을 누르면 서점 페이지가 새 창에서 열립니다.</p>
        <ul class="bookgrid">
''' + '\n'.join(cards) + '''
        </ul>
        <p class="note">목록은 자동 수집이라 판매처에 따라 표지·판본이 다를 수 있습니다. 강의·집필 문의는 <a href="/institutions/">기관 의뢰</a>로 주십시오.</p>
      </div>
    </section>
'''
    title = '윤성임 저서·공저 목록 — 생성형 AI·AI 에이전트·소상공인 마케팅 | 소셜앤비즈'
    desc = ('기술창업학 박사 윤성임의 저서·공저 전체 목록입니다. 『AI 에이전트 시대! 일과 조직을 재설계하라』, '
            '『생성형 AI 활용 바이블』, 『MS365 코파일럿 사용설명서』 등 제목·출판사·출간일을 한눈에 봅니다.')
    html = head(title, desc, '/books/', ld,
                keywords='윤성임 저서, AI 에이전트 책, 생성형 AI 활용 바이블, MS365 코파일럿, 소상공인 마케팅 책, 시니어 AI 인문학')
    html += body + nav_chrome.endcap('page-books', '이 책들에서 쓴 프롬프트를 한 파일로 받으십시오',
                                    '강의에서 쓰는 AI 프롬프트 173장과 도구별 치트시트 4장을 이메일 한 칸으로 보내 드립니다. ') + FOOT
    return write('/books/', html)


# ────────────────────────────── 칼럼·기사 ──────────────────────────────
def dedupe_news(items):
    def norm(t):
        t = re.sub(r'^\[[^\]]+\]\s*', '', str(t))
        return re.sub(r'[^0-9A-Za-z가-힣]', '', t).lower()

    def same(a, b):
        return a == b or (len(a) >= 12 and len(b) >= 12 and (a.startswith(b[:14]) or b.startswith(a[:14])))

    # 같은 보도자료·칼럼이 여러 매체에 함께 실리면 위 매체 한 곳만 남긴다
    order = {'파이낸스투데이': 0, '한국IT산업뉴스': 1, '소상공인뉴스': 2, '한국강사신문': 3, '네이버 블로그': 4, '티스토리': 5}
    kept, out = [], []
    for x in sorted(items, key=lambda i: (order.get(i.get('source'), 9), '' if i.get('date') else '0')):
        n = norm(x['title'])
        if any(same(k, n) for k in kept):
            continue
        kept.append(n)
        out.append(x)
    out.sort(key=lambda x: x.get('date') or '', reverse=True)
    return out


PRESS_SOURCES = ('파이낸스투데이', '소상공인뉴스', '한국IT산업뉴스', '한국강사신문')
FILTERS = [('all', '전체'), ('press', '언론 보도·칼럼'), ('naver', '네이버 블로그'), ('tistory', '티스토리')]


def news_group(x):
    """목록에서 거르는 갈래 — 누르면 언론 / 네이버 블로그 / 티스토리로 나눠 본다."""
    if x.get('source') == '네이버 블로그': return 'naver'
    if x.get('source') == '티스토리': return 'tistory'
    return 'press'


def build_columns():
    data = load('news.json')
    items = [x for x in data['items'] if x.get('title') and x.get('url')]
    items = dedupe_news(items)
    counts = {k: 0 for k, _ in FILTERS}
    for x in items:
        counts[news_group(x)] += 1
    counts['all'] = len(items)

    years = {}
    for x in items:
        years.setdefault((x.get('date') or '')[:4] or '기타', []).append(x)

    rows = []
    for y in sorted(years, reverse=True):
        rows.append(f'        <div class="yeargroup"><h3>{esc(y)}년</h3><ul class="newslist">')
        for x in years[y]:
            t = re.sub(r'^\[[^\]]+\]\s*', '', x['title'])
            rows.append(f'''          <li data-s="{news_group(x)}"><a href="{esc(x['url'])}" target="_blank" rel="noopener">
            <span class="d">{esc(x.get('date'))}</span>
            <span class="s">{esc(x.get('series') or '기사')}</span>
            <span class="t">{esc(t)}<em>{esc(x.get('source'))} ↗</em></span></a></li>''')
        rows.append('        </ul></div>')

    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', '@id': BASE + '/columns/#page', 'url': BASE + '/columns/',
         'name': '윤성임 칼럼·기사 아카이브', 'inLanguage': 'ko',
         'isPartOf': {'@id': BASE + '/#site'}, 'publisher': {'@id': BASE + '/#org'},
         'mainEntity': {'@type': 'ItemList', 'numberOfItems': len(items), 'itemListElement': [
             {'@type': 'ListItem', 'position': i + 1, 'item': {
                 '@type': 'Article', 'headline': re.sub(r'^\[[^\]]+\]\s*', '', x['title']),
                 'datePublished': x.get('date'), 'url': x['url'],
                 'author': {'@type': 'Person', 'name': '윤성임', 'url': BASE + '/'},
                 'publisher': {'@type': 'Organization', 'name': x.get('source') or ''}}}
             for i, x in enumerate(items[:40])]}},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': '홈', 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': '칼럼·기사', 'item': BASE + '/columns/'}]}]}

    body = phead('COLUMNS & PRESS', '윤성임 칼럼·기사 아카이브',
                 '파이낸스투데이 「윤성임 소셜비즈테크」·「AI 리터러시」, 소상공인뉴스 「AI융합비즈마케팅」, '
                 '한국IT산업뉴스·한국강사신문에 쓴 칼럼과 기사, 네이버 블로그·티스토리에 공개한 강의 후기를 한곳에 모았습니다.',
                 [('칼럼·기사', '/columns/')])
    body += f'''    <section class="block">
      <div class="container">
        <h2>아티클 — 직접 쓴 원문</h2>
        <p class="lead">언론 칼럼과 별도로, AI 질문법·AI 리터러시·시니어 AI 인문학처럼 강의에서 자주 받는 질문을 원문으로 정리해 둡니다.</p>
        <ul class="rep">
          <li><b><a href="/articles/ai-question-method/">AI 질문법 — 같은 AI인데 결과가 다른 이유, 메타인지 4칸과 질문 3문장</a></b><span>프롬프트 요령보다 질문을 다듬는 과정이 결과를 바꾼다는 점을 표와 예시로 정리했습니다.</span></li>
          <li><b><a href="/articles/">아티클 전체 목록</a></b><span>AI 리터러시·AI 인문학·시니어 AI·업무 자동화 글을 모아 둡니다.</span></li>
        </ul>
      </div>
    </section>
    <section class="block tint">
      <div class="container">
        <h2>칼럼·보도·블로그 전체 목록</h2>
        <p class="lead">{len(items)}건을 최신순으로 정리했습니다. 제목을 누르면 원문이 새 창에서 열립니다. 블로그·티스토리는 강의 후기와 칼럼만 싣고, 사용법·정보성 글은 올리지 않습니다.</p>
''' + '        <div class="newsfilter" id="newsFilter" role="group" aria-label="글 종류로 거르기">' + ''.join(
        '<button type="button" class="' + ('on' if k == 'all' else '') + f'" data-f="{k}">{esc(label)} <em>{counts[k]}</em></button>'
        for k, label in FILTERS) + '</div>\n' + f'''        <p class="note" id="newsCount">{len(items)}건 보기</p>
        <p class="note">같은 칼럼·보도가 여러 매체에 함께 실린 경우 파이낸스투데이 → 한국IT산업뉴스 → 소상공인뉴스 순으로 한 건만 남겼습니다.</p>
''' + '\n'.join(rows) + '''
        <p class="note">목록은 매체 공개 정보와 블로그 RSS를 매일 자동으로 확인해 갱신합니다. 취재·기고 문의는 <a href="mailto:aceyun88@gmail.com">aceyun88@gmail.com</a>으로 주십시오.</p>
      </div>
    </section>
    <script>
    /* 칼럼·보도·블로그 목록 — 버튼으로 갈래를 골라 본다(스크립트가 없어도 전체 목록은 그대로 읽힌다) */
    (function(){
      var bar = document.getElementById('newsFilter');
      if(!bar) return;
      var rows = [].slice.call(document.querySelectorAll('.newslist li'));
      var groups = [].slice.call(document.querySelectorAll('.yeargroup'));
      var count = document.getElementById('newsCount');
      function apply(f){
        var n = 0;
        rows.forEach(function(li){ var on = (f === 'all') || (li.getAttribute('data-s') === f); li.hidden = !on; if(on) n++; });
        groups.forEach(function(g){ g.hidden = !g.querySelector('.newslist li:not([hidden])'); });
        if(count) count.textContent = n + '건 보기';
      }
      bar.addEventListener('click', function(e){
        var b = e.target.closest('button[data-f]');
        if(!b) return;
        [].forEach.call(bar.querySelectorAll('button'), function(x){ x.classList.toggle('on', x === b); });
        apply(b.getAttribute('data-f'));
      });
    })();
    </script>
'''
    title = '윤성임 칼럼·기사 아카이브 — AI 리터러시·AI 인문학·소상공인 마케팅 | 소셜앤비즈'
    desc = ('파이낸스투데이·소상공인뉴스·한국IT산업뉴스·한국강사신문에 쓴 윤성임의 칼럼과 기사, '
            '네이버 블로그·티스토리에 공개한 강의 후기를 최신순으로 모았습니다. AI 리터러시, AI 인문학, 소상공인·농업 마케팅 글 목록.')
    html = head(title, desc, '/columns/', ld,
                keywords='윤성임 칼럼, AI 리터러시 칼럼, AI 인문학, 소상공인 마케팅 칼럼, 파이낸스투데이, 소상공인뉴스, 강의 후기')
    html += body + nav_chrome.endcap('page-columns', '이 글에서 쓴 프롬프트를 한 파일로 받으십시오',
                                    '칼럼에 나온 프롬프트를 모은 AI 프롬프트 173장과 도구별 치트시트 4장을 이메일 한 칸으로 보내 드립니다. ') + FOOT
    return write('/columns/', html)


# ────────────────────────────── 출강 기관 ──────────────────────────────
GROUPS = [
    ('대학·교육기관', '대학·대학원·평생교육원·연수원·초중고',
     ['대학교', '대학원', '사이버대', '평생교육', '교육원', '연수원', '교육청', '교육지원청',
      '고등학교', '중학교', '초등학교', 'KAIST', '인재개발원', '교육센터', '아카데미']),
    ('언론·미디어', '신문사·언론재단',
     ['신문', '일보', '언론', '방송', '미디어']),
    ('농업·농촌·수산', '농업기술센터·농협·축협·산림조합·수협',
     ['농업기술', '농협', '축협', '산림조합', '수협', '임업', '농촌', '농수산', '귀농', '식량과학원', '농업인대학']),
    ('공공기관·지자체', '시청·군청·구청·공사·공단·재단·진흥원·복지관',
     ['시청', '군청', '구청', '도청', '광역시', '의회', '경찰청', '공사', '공단', '재단', '진흥원', '테크노파크',
      '문화원', '도서관', '복지관', '센터', '연구원', '연구소', '보증재단', '공제조합', '산학융합원', '원로회의', '발전']),
    ('협회·단체·포럼', '협회·포럼·연합회·조합·상공회의소',
     ['협회', '포럼', '연합회', '조합', '학회', '협의회', '상공회의소']),
    ('기업·금융', '그룹사·제조·금융·IT',
     ['그룹', '은행', '보험', '전자', '화학', '전기', '주식회사', '(주)', '포스코', '기아', 'LG', '삼성', '현대',
      'KT', '지멘스', '아모레', '거래소', '커리어', '랩', '컨설팅']),
]
OVER = {
    '농협대학교': '대학·교육기관', '농협창녕교육원': '대학·교육기관', '농협안성교육원': '대학·교육기관',
    '보험연수원': '대학·교육기관', '법무연수원': '대학·교육기관', '경기도교육연수원': '대학·교육기관',
    '서울특별시인재개발원': '대학·교육기관', '대구언론재단': '언론·미디어', '한국거래소': '기업·금융',
    '건설공제조합': '공공기관·지자체', '한국도자재단': '공공기관·지자체',
    '한국소셜미디어진흥원': '공공기관·지자체', '한국서부발전': '공공기관·지자체',
}


def classify(name):
    if name in OVER:
        return OVER[name]
    if re.fullmatch(r'.{2,}(시|군|구)', name):      # "수원시"·"의정부시"처럼 청이 붙지 않은 지자체
        return '공공기관·지자체'
    for label, _, keys in GROUPS:
        if any(k in name for k in keys):
            return label
    return '기타 기관·단체'


def build_clients():
    data = load('clients.json')
    items = [x for x in data['items']
             if x.get('show') and x.get('name') and not str(x['name']).startswith('[')]
    items.sort(key=lambda x: (x.get('latest') or ''), reverse=True)

    groups = {}
    for x in items:
        groups.setdefault(classify(x['name']), []).append(x)

    order = [g[0] for g in GROUPS] + ['기타 기관·단체']
    blocks = []
    for label in order:
        rows = groups.get(label) or []
        if not rows:
            continue
        desc = dict((g[0], g[1]) for g in GROUPS).get(label, '그 밖의 기관·단체')
        lis = []
        for x in rows:
            name = esc(x['name'])
            url = (x.get('articles') or [None])[0]
            lis.append(f'<li><a href="{esc(url)}" target="_blank" rel="noopener">{name}</a></li>' if url else f'<li>{name}</li>')
        blocks.append(f'''        <div class="sect" id="g{order.index(label) + 1}">
          <h3>{esc(label)} <span class="n">{len(rows)}곳</span></h3>
          <p class="sub">{esc(desc)}</p>
          <ul class="orglist">
{chr(10).join('            ' + x for x in lis)}
          </ul>
        </div>''')

    jump = '      <div class="jump">\n' + '\n'.join(
        f'        <a href="#g{order.index(label) + 1}">{esc(label)}</a>' for label in order if groups.get(label)) + '\n      </div>'

    gal = load('gallery.json')
    gitems = [g for g in gal['items'] if g.get('src') and not str(g['src']).startswith('[')][:6]
    galhtml = '\n'.join(
        f'''          <li><figure style="margin:0"><img src="/{esc(g['src'])}" alt="{esc(g.get('caption') or g.get('org') or '교육 현장')}" loading="lazy" width="800" height="600" /><figcaption>{esc(g.get('org') or '')} {esc((g.get('date') or '')[:7])}</figcaption></figure></li>'''
        for g in gitems)

    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', '@id': BASE + '/clients/#page', 'url': BASE + '/clients/',
         'name': '윤성임 출강 기관 목록', 'inLanguage': 'ko', 'isPartOf': {'@id': BASE + '/#site'},
         'publisher': {'@id': BASE + '/#org'},
         'mainEntity': {'@type': 'ItemList', 'numberOfItems': len(items), 'itemListElement': [
             {'@type': 'ListItem', 'position': i + 1,
              'item': {'@type': 'Organization', 'name': x['name']}} for i, x in enumerate(items)]}},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': '홈', 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': '출강 기관', 'item': BASE + '/clients/'}]}]}

    body = phead('CLIENTS', '출강 기관 — 공공기관·대학·기업·농업현장',
                 '지자체·공공기관, 대학과 평생교육원, 기업과 금융, 농업기술센터와 농협, 협회와 재단, 언론사까지 '
                 '현장에서 강의해 온 기관입니다. 기관 맞춤 교육은 <a href="/institutions/">기관 의뢰</a>로 문의하실 수 있습니다.',
                 [('출강 기관', '/clients/')])
    body += '''    <section class="block">
      <div class="container">
        <h2>분야별 출강 기관</h2>
        <p class="lead">기관 이름을 누르면 관련 기사가 새 창에서 열립니다.</p>
''' + jump + '\n' + '\n'.join(blocks) + '''
        <p class="note">기관명은 강의 일정과 보도자료 기준으로 정리하며, 이름을 공개하지 않기로 한 기관은 목록에서 뺐습니다.</p>
      </div>
    </section>
    <section class="block tint">
      <div class="container">
        <h2>교육 현장</h2>
        <p class="lead">강의·워크숍 현장 사진입니다.</p>
        <ul class="gal">
''' + galhtml + '''
        </ul>
        <p class="note"><a href="/#clients">본문 사이트의 출강 기관·갤러리 구역</a>에서 더 볼 수 있습니다.</p>
      </div>
    </section>
'''
    title = '윤성임 출강 기관 — 공공기관·대학·기업·농업현장 | 소셜앤비즈'
    desc = ('경찰청·농촌진흥청·한국가스공사 등 공공기관, 국립·사립 대학과 평생교육원, 기업·금융, '
            '농업기술센터·농협, 협회·재단, 언론사까지 윤성임이 강의한 기관 목록을 분야별로 정리했습니다.')
    html = head(title, desc, '/clients/', ld,
                keywords='AI 강사 출강, 공공기관 AI 교육, 대학 AI 특강, 농업인 AI 교육, 기업 AX 교육')
    html += body + nav_chrome.endcap('page-clients', '기관 교육에 쓰는 프롬프트를 먼저 받아 보십시오',
                                    '강의 현장에서 쓰는 AI 프롬프트 173장과 도구별 치트시트 4장을 이메일 한 칸으로 보내 드립니다. ') + FOOT
    return write('/clients/', html)


# ────────────────────────────── 기관 의뢰 ──────────────────────────────
ICON1 = '<svg viewBox="0 0 48 48" fill="none"><path d="M5 18 24 6l19 12Z" fill="currentColor" fill-opacity=".16" stroke="currentColor" stroke-width="2.8" stroke-linejoin="round"/><path d="M12 18v20M20 18v20M28 18v20M36 18v20" stroke="currentColor" stroke-width="3" stroke-linecap="round"/><path d="M7 41h34" stroke="currentColor" stroke-width="3.2" stroke-linecap="round"/></svg>'
ICON2 = '<svg viewBox="0 0 48 48" fill="none"><path d="M5 19h30l-2.3-7.4a1.5 1.5 0 0 0-1.4-1.1H8.7a1.5 1.5 0 0 0-1.4 1.1L5 19Z" fill="currentColor" fill-opacity=".16" stroke="currentColor" stroke-width="2.8" stroke-linejoin="round"/><path d="M7.5 19v19.5h25V19" stroke="currentColor" stroke-width="2.8" stroke-linecap="round" stroke-linejoin="round"/><path d="M15 38.5V31h10v7.5" stroke="currentColor" stroke-width="2.8" stroke-linejoin="round"/><path d="M3.5 38.5h33" stroke="currentColor" stroke-width="3.2" stroke-linecap="round"/><path d="M40 38.5V27" stroke="currentColor" stroke-width="2.6" stroke-linecap="round"/><path d="M40 31.5c-4.4 0-6.6-2.6-6.6-6.4 4 0 6.6 2.3 6.6 6.4Z" fill="currentColor" fill-opacity=".16" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"/><path d="M40 34.4c3.9-.4 5.8-2.8 6-6.6-3.7.2-5.8 2.3-6 6.6Z" fill="currentColor" fill-opacity=".16" stroke="currentColor" stroke-width="2.2" stroke-linejoin="round"/></svg>'
ICON3 = '<svg viewBox="0 0 48 48" fill="none"><path d="M7 41V16h13v25" fill="currentColor" fill-opacity=".16" stroke="currentColor" stroke-width="2.8" stroke-linejoin="round"/><path d="M25 41V25h9v16" fill="currentColor" fill-opacity=".16" stroke="currentColor" stroke-width="2.8" stroke-linejoin="round"/><path d="M4 41h40" stroke="currentColor" stroke-width="3.2" stroke-linecap="round"/><path d="M34 9 44 14M34 9l1 11M44 14l-9 6" stroke="currentColor" stroke-width="2.2" stroke-linecap="round"/><circle cx="34" cy="9" r="3" fill="currentColor"/><circle cx="44" cy="14" r="2.4" fill="currentColor"/><circle cx="35" cy="20" r="2.4" fill="currentColor"/></svg>'


def build_institutions():
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'Service', '@id': BASE + '/institutions/#service',
         'name': '기관·기업·소상공인 맞춤 AI 교육·컨설팅',
         'serviceType': 'AI 리터러시·AI 에이전트·AX 교육 및 컨설팅',
         'provider': {'@id': BASE + '/#org'}, 'url': BASE + '/institutions/',
         'areaServed': {'@type': 'Country', 'name': '대한민국'},
         'audience': [{'@type': 'Audience', 'audienceType': '공공기관·대학·도서관'},
                      {'@type': 'Audience', 'audienceType': '소상공인·6차산업·농업인'},
                      {'@type': 'Audience', 'audienceType': '기업·임직원'}],
         'hasOfferCatalog': {'@type': 'OfferCatalog', 'name': '대상별 교육 트랙', 'itemListElement': [
             {'@type': 'Offer', 'itemOffered': {'@type': 'Course', 'name': '공공기관·대학·도서관 — AI 리터러시·AI 에이전트·시니어 AI 인문학'}},
             {'@type': 'Offer', 'itemOffered': {'@type': 'Course', 'name': '소상공인·6차산업·농업 — 매출·홍보·실무 AI'}},
             {'@type': 'Offer', 'itemOffered': {'@type': 'Course', 'name': '기업·임직원 AX — AI 리더십·업무 자동화'}}]}},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': '홈', 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': '기관 의뢰', 'item': BASE + '/institutions/'}]}]}

    body = phead('FOR ORGANIZATIONS', '기관·기업·소상공인 강의·컨설팅 의뢰',
                 '가르칠 대상이 다르면 수업도 달라야 합니다. 공공기관·대학·도서관, 소상공인·농업, 기업 임직원 — '
                 '세 갈래 트랙으로 나누어 기관의 목적과 교육생 수준에 맞춰 설계합니다.',
                 [('기관 의뢰', '/institutions/')],
                 extra=f'<div class="acts"><a class="btn btn-gold" href="{FORM}" target="_blank" rel="noopener">출강 요청서 작성 (1분)</a>'
                       f'<a class="btn btn-outline" href="tel:01027775004">전화 {PHONE}</a></div>')

    body += f'''    <section class="block">
      <div class="container">
        <h2>세 갈래 트랙</h2>
        <p class="lead">트랙을 고르면 수업 목록과 남는 결과물이 달라집니다.</p>
        <div class="trackgrid">
          <article class="track">
            <div class="t-top"><span class="t-ico" aria-hidden="true">{ICON1}</span><span class="t-no">TRACK 01 · 공공·교육</span></div>
            <h3>공공기관·대학·도서관</h3>
            <p class="t-sub">AI 리터러시 · AI 에이전트 · 시니어 AI 인문학</p>
            <ul class="t-who"><li>지자체·공공기관</li><li>대학·평생교육원</li><li>도서관·문화원</li><li>협회·복지관</li></ul>
            <ul class="t-list">
              <li><b>AI 리터러시 기초</b> — 생성형 AI가 무엇이고, 무엇을 믿고 무엇을 의심해야 하는지</li>
              <li><b>공공 업무에 쓰는 AI</b> — 보도자료·공문·회의록·정책자료 요약과 초안</li>
              <li><b>AI 에이전트 실무</b> — 조사·자료 정리 같은 반복 업무를 맡기는 법</li>
              <li><b>시니어 AI 인문학</b> — 퇴직자·중장년의 경험과 노하우에 AI를 붙이는 수업</li>
              <li><b>교사·강사·평생교육 담당자</b> — 수업안·교재·평가 문항 만들기</li>
            </ul>
            <div class="t-out"><b>수업 뒤에 남는 것</b>기관 업무에 그대로 쓰는 프롬프트와 점검표, 교육생이 직접 만든 산출물</div>
          </article>
          <article class="track">
            <div class="t-top"><span class="t-ico" aria-hidden="true">{ICON2}</span><span class="t-no">TRACK 02 · 소상공인·농업</span></div>
            <h3>소상공인·6차산업·농업</h3>
            <p class="t-sub">매출 · 홍보 · 실무 AI</p>
            <ul class="t-who"><li>소상공인·자영업자</li><li>농업인·농협</li><li>농업기술센터</li><li>6차산업·체험농장</li><li>전통시장·상인회</li></ul>
            <ul class="t-list">
              <li><b>가게·상품 홍보 콘텐츠</b> — 소개글, 사진 보정, 릴스·숏폼 대본</li>
              <li><b>블로그·인스타·스마트스토어</b> — 검색에 걸리는 글쓰기와 상세페이지</li>
              <li><b>매출·고객 읽기</b> — 매출표와 리뷰를 AI로 정리해 다음 달 계획 세우기</li>
              <li><b>견적·안내문·서식</b> — 자주 쓰는 문서를 템플릿으로 만들어 두기</li>
              <li><b>농산물·체험 프로그램</b> — 시기별 판매 문구와 예약 안내</li>
            </ul>
            <div class="t-out"><b>수업 뒤에 남는 것</b>우리 가게·농장 전용 홍보 문구 세트와 한 달 게시 일정표</div>
          </article>
          <article class="track">
            <div class="t-top"><span class="t-ico" aria-hidden="true">{ICON3}</span><span class="t-no">TRACK 03 · 기업·임직원</span></div>
            <h3>기업·임직원 AX</h3>
            <p class="t-sub">AI 리더십 · 업무 자동화</p>
            <ul class="t-who"><li>중견·중소기업</li><li>관리자·팀장</li><li>공기업·공공법인</li><li>스타트업</li></ul>
            <ul class="t-list">
              <li><b>AI 리더십 워크숍</b> — 무엇을 AI에 맡기고 무엇을 사람이 승인할지 정하기</li>
              <li><b>직무별 생성형 AI 실무</b> — 영업·인사·재무·생산의 문서와 보고</li>
              <li><b>업무 자동화와 에이전트</b> — 반복 업무를 흐름으로 바꿔 맡기기</li>
              <li><b>보고 품질 표준화</b> — 부서마다 다른 보고서를 같은 규격으로</li>
              <li><b>AI 거버넌스·보안</b> — 사내 규칙, 개인정보와 저작권 점검</li>
            </ul>
            <div class="t-out"><b>수업 뒤에 남는 것</b>부서별 AI 활용 과제와 실행 순서를 담은 적용 로드맵</div>
          </article>
        </div>
        <div class="fmt"><span>2시간 특강</span><span>반나절·1일 실습</span><span>4~8주 정규 과정</span><span>관리자 워크숍</span><span>찾아가는 교육</span><span>온라인(Zoom) 진행</span></div>
      </div>
    </section>

    <section class="block tint">
      <div class="container">
        <div class="who">
          <img src="/profile-yun-sung-im.jpg" alt="윤성임 박사 프로필 사진" width="874" height="912" loading="lazy" />
          <div>
            <h2>강사 소개 — 윤성임 <small style="font-size:15px;color:var(--gray)">기술창업학 박사</small></h2>
            <ul><li>소셜앤비즈 대표</li><li>한국AI융합비즈연구원 대표</li><li>건양사이버대학교 겸임교수</li><li>AI 리터러시·AI 인문학 강사 코치</li></ul>
            <p>생성형 AI와 AI 에이전트, AI 리터러시, 시니어 AI 인문학을 현장 실습 중심으로 가르칩니다. 공공기관·기업·대학·도서관·농업 현장에서 교육해 온 경험으로, 교육생 손에 결과물이 남는 수업을 설계합니다.
               <a href="/#career" style="color:var(--blue);text-decoration:underline">이력과 전문성 더 보기 ›</a>
               <a href="/clients/" style="color:var(--blue);text-decoration:underline">출강 기관 보기 ›</a></p>
          </div>
        </div>

        <div class="req">
          <span class="tagline">1분 의뢰</span>
          <h2>네 가지만 적어 보내주시면 됩니다</h2>
          <p>기관명과 담당자, 희망 주제, 일정과 인원, 예산대 — 이 네 가지만 있으면 어떤 수업으로 채울지 함께 정리해 회신드립니다.</p>
          <ol><li>기관명·담당자</li><li>희망 주제(트랙)</li><li>일정·대상 인원</li><li>예산대</li></ol>
          <div class="btns">
            <a class="btn btn-gold" href="{FORM}" target="_blank" rel="noopener">출강 요청서 작성 (1분)</a>
            <a class="btn btn-outline" href="tel:01027775004">전화 {PHONE}</a>
            <a class="btn btn-outline" href="mailto:{MAIL}?subject=%EA%B8%B0%EA%B4%80%20%EA%B0%95%EC%9D%98%C2%B7%EC%BB%A8%EC%84%A4%ED%8C%85%20%EC%9D%98%EB%A2%B0&amp;body=%EA%B8%B0%EA%B4%80%EB%AA%85%3A%0A%EB%8B%B4%EB%8B%B9%EC%9E%90%20%EC%84%B1%ED%95%A8%2F%EC%A7%81%ED%95%A8%3A%0A%EC%97%B0%EB%9D%BD%EC%B2%98%3A%0A%ED%9D%AC%EB%A7%9D%20%EC%A3%BC%EC%A0%9C(%ED%8A%B8%EB%9E%99)%3A%0A%ED%9D%AC%EB%A7%9D%20%EC%9D%BC%EC%A0%95%3A%0A%EA%B5%90%EC%9C%A1%20%EB%8C%80%EC%83%81%20%EB%B0%8F%20%EC%9D%B8%EC%9B%90%3A%0A%EC%98%88%EC%82%B0%EB%8C%80%3A%0A%EB%AC%B8%EC%9D%98%20%EB%82%B4%EC%9A%A9%3A%0A">메일 초안 열기</a>
          </div>
          <p class="r-note">요청서와 메일은 새 창에서 열립니다. 보내주신 내용은 강의 검토와 회신 목적으로만 씁니다. <a href="/privacy">개인정보처리방침</a></p>
        </div>

        <div class="b2g" id="b2g">
          <h2>공공기관 수의계약·B2G 협업 안내</h2>
          <p>지자체·공공기관 담당자분이 계약까지 한 번에 진행하실 수 있도록 서류와 절차를 맞춰 드립니다.</p>
          <ul>
            <li><b>계약 서류</b> — 견적서, 강의계획서, 제안서, 사업자등록증·통장사본 등 요청하신 서류를 갖춰 보냅니다.</li>
            <li><b>수의계약 근거</b> — 지방계약법 시행령 제25조에 따라 추정가격 2천만 원 이하 용역은 수의계약이 가능하고, 같은 법 시행령 제30조에 따라 여성기업은 5천만 원 이하 1인 견적 수의계약 대상입니다.</li>
            <li><b>여성기업확인서</b> — 소셜앤비즈는 중소벤처기업부 여성기업확인서 발급을 준비하고 있습니다. 발급이 끝나면 확인서 사본을 함께 보내드리고, 공공기관 여성기업 제품 구매 실적에 잡히도록 안내드립니다.</li>
            <li><b>조달 등록</b> — 나라장터(G2B)·학교장터(S2B) 등록을 순서대로 준비하고 있습니다. 그 전이라도 기관과 직접 견적·계약은 가능합니다.</li>
            <li><b>교육 뒤 서류</b> — 결과보고, 수료 명단, 만족도 정리가 필요하시면 함께 준비합니다.</li>
            <li><b>사업장</b> — 소셜앤비즈(개인사업자) · 서울 구로구 디지털로 288, 2층 209-A236호(구로동, 대륭 포스트타워 1차)</li>
          </ul>
          <p class="b2g-note">제도와 기준은 시점에 따라 달라질 수 있습니다. 계약 전에 기관 담당자와 다시 확인하며, 확인되지 않은 내용은 안내하지 않습니다.</p>
        </div>
      </div>
    </section>
'''
    title = '기관·기업·소상공인 AI 교육·컨설팅 의뢰 — 3대 트랙 | 소셜앤비즈 윤성임'
    desc = ('공공기관·대학·도서관(AI 리터러시·AI 에이전트·시니어 AI 인문학), 소상공인·6차산업·농업(매출·홍보·실무 AI), '
            '기업·임직원 AX(AI 리더십·업무 자동화) 세 트랙으로 맞춤 교육을 설계합니다. 1분 의뢰 — 출강 요청서·전화·메일.')
    html = head(title, desc, '/institutions/', ld,
                keywords='기관 AI 교육 의뢰, 공공기관 AI 강사, 소상공인 AI 교육, 기업 AX 교육, AI 리터러시 강의, 수의계약 AI 교육')
    html += body + nav_chrome.endcap('page-institutions', '기관 교육에 쓰는 프롬프트를 먼저 받아 보십시오',
                                    '강의 현장에서 쓰는 AI 프롬프트 173장과 도구별 치트시트 4장을 이메일 한 칸으로 보내 드립니다. ') + FOOT
    return write('/institutions/', html)


# ──────────────────────── 무료 자료 신청 감사·내려받기 ────────────────────────
def build_thanks():
    ld = {'@context': 'https://schema.org', '@type': 'WebPage', '@id': BASE + '/thanks/#page',
          'url': BASE + '/thanks/', 'name': '무료 자료 내려받기', 'inLanguage': 'ko',
          'isPartOf': {'@id': BASE + '/#site'}, 'publisher': {'@id': BASE + '/#org'}}
    body = '''    <div class="thanks-hero">
      <div class="container">
        <p class="kick">신청 완료 — 고맙습니다</p>
        <h1>바로 내려받으십시오</h1>
        <p>아래에서 오늘 받으실 자료를 내려받고, 3분 안에 프롬프트 하나를 써 보십시오. 메일을 기다리실 필요 없습니다.</p>
      </div>
    </div>

    <section class="block">
      <div class="container">
        <h2>오늘 받으실 자료</h2>
        <ul class="dl-list">
          <li><a href="/library/files/ai-prompts-173.pdf" download>
            <b>AI 프롬프트 (AI Prompt) 173장 — PDF</b>
            <small>표지·3분 사용법·도구 4종 요약·분야별 목차까지 100여 쪽</small>
            <span class="dl-go">PDF 내려받기 ↓</span></a></li>
          <li><a href="/library/files/ai-prompts-173.txt" download>
            <b>AI 프롬프트 173장 — 복사용 TXT</b>
            <small>통째로 복사해 붙여 넣으실 때 · 휴대폰 메모장에도 열립니다</small>
            <span class="dl-go">TXT 내려받기 ↓</span></a></li>
          <li><a href="/library/files/cheatsheet-4tools.pdf" download>
            <b>도구별 치트시트 (Cheat Sheet) 4장 — PDF</b>
            <small>클로드 · 챗GPT · 제미나이·노트북LM · 힉스필드 — 각 1장, 복사용 프롬프트 3개씩</small>
            <span class="dl-go">치트시트 내려받기 ↓</span></a></li>
        </ul>
        <p class="fine">파일이 열리지 않으면 브라우저를 한 번 새로 고치거나, <a href="https://prompt.socialnbiz.com/" target="_blank" rel="noopener">프롬프트 팩 웹사이트</a>에서 173장을 바로 복사해 쓰실 수 있습니다.</p>
      </div>
    </section>

    <section class="block tint">
      <div class="container">
        <h2>3분 사용법 — 첫 결과까지</h2>
        <ol class="thanks-steps">
          <li><b>하나를 고르십시오.</b> 가장 자주 하는 일을 고릅니다. 회의가 많으면 「회의록 정리」, 글을 자주 쓰면 「주간보고 작성」.</li>
          <li><b>빈칸만 바꾸십시오.</b> [ ] 안에 회사명·대상·기간·금액 같은 사실만 넣습니다. 나머지 문장은 지우지 않습니다.</li>
          <li><b>통째로 붙여 넣으십시오.</b> 결과가 아쉬우면 "③번을 더 짧게"처럼 한 가지만 다시 시킵니다.</li>
        </ol>
        <div class="codebox"><b>예 — 회의록 정리</b><code>당신은 10년 차 전략기획팀 수석입니다. 아래 회의 내용을 정리해주세요.
[출력 형식] 1) 결정된 것 2) 해야 할 일(담당·기한) 3) 남은 쟁점 4) 놓친 리스크 1가지
[규칙] 회의에 없는 사실·수치는 만들지 말 것
[회의 내용] (여기에 붙여넣기)</code></div>
        <p class="fine">AI가 만든 숫자·인용·날짜는 원문과 한 번 대조하십시오. 이 자료의 프롬프트에는 "없으면 쓰지 마세요" 문장이 들어 있습니다. 그 문장은 지우지 마십시오.</p>
      </div>
    </section>

    <section class="block" id="tools">
      <div class="container">
        <h2>AI 도구 4종 30초 요약</h2>
        <p class="lead">같은 프롬프트도 도구에 따라 결과가 다릅니다. 오늘 할 일에 맞는 도구를 고르십시오. (2026-12-11 확인 · 기능과 요금은 바뀔 수 있습니다)</p>
        <table class="tool-table">
          <tr><th>도구</th><th>무엇에 강한가</th><th>처음 할 일</th></tr>
          <tr><td><b>클로드</b><br />Claude</td><td>긴 문서 읽기·문체 교정·회의록 정리. 계약서·보고서처럼 글이 긴 자료</td><td>claude.ai 로그인 → 새 대화에 파일 첨부</td></tr>
          <tr><td><b>챗GPT</b><br />ChatGPT</td><td>메일·공문·기획안 초안. 처음부터 끝까지 한 번에 쓰는 일</td><td>chatgpt.com 로그인 → 역할과 형식을 먼저 지정</td></tr>
          <tr><td><b>제미나이·노트북LM</b><br />Gemini · NotebookLM</td><td>내 PDF 묶음에서 근거 찾기, 회의 녹음 정리</td><td>notebooklm.google.com 에 자료를 올리고 "자료에만 근거해"</td></tr>
          <tr><td><b>힉스필드</b><br />Higgsfield</td><td>이미지 한 장에서 5초 클립. 카메라 움직임 지시</td><td>higgsfield.ai 가입 → 스틸 먼저, 그다음 클립</td></tr>
        </table>
      </div>
    </section>

    <section class="block tint">
      <div class="container">
        <h2>다음에 하실 일 셋</h2>
        <ol class="thanks-steps">
          <li><a href="/newsletter/">이번 주 AI 뉴스레터 읽기</a> — 이번 주 공개 글을 하루 한 통으로 다시 쓴 3줄 요약·실무 Q&amp;A.</li>
          <li><a href="https://prompt.socialnbiz.com/" target="_blank" rel="noopener">프롬프트 173장을 웹에서 찾아 쓰기</a> — 분야별 검색과 복사 단추.</li>
          <li><a href="/institutions/">기관 교육이 필요하시면 1분 출강 요청서</a> — 공공·기업·대학·소상공인 3트랙.</li>
        </ol>
        <p class="fine">받으신 이메일은 자료 발송과 새 자료·뉴스레터 안내에만 씁니다. 수신 거부는 앞으로 받으실 메일 하단에서, 또는 <a href="mailto:aceyun88@gmail.com">aceyun88@gmail.com</a>으로 언제든 하실 수 있습니다. 자세한 내용은 <a href="/privacy">개인정보처리방침</a>에 있습니다.</p>
      </div>
    </section>
'''
    title = '자료를 받으셨습니다 — 바로 내려받기 | 소셜앤비즈'
    desc = '신청하신 무료 자료를 바로 내려받는 페이지입니다. AI 프롬프트 173장 PDF·TXT와 도구별 치트시트 4장, 3분 사용법.'
    html = head(title, desc, '/thanks/', ld, noindex=True)
    html += body + FOOT
    return write('/thanks/', html)


if __name__ == '__main__':
    for fn in (build_books, build_columns, build_clients, build_institutions, build_thanks):
        path, size = fn()
        print(f'{path:32s} {size/1024:7.1f} KB')
