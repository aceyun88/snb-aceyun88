#!/usr/bin/env python3
"""AI 뉴스레터 정적 페이지 — /newsletter/ 목록 · 날짜별 종합 호수 5개 · 상세 21편.

    python3 scripts/build-blog.py

읽는 곳
    scripts/blog_data.py   글 21편의 제목·요약·본문(Q&A·키워드 30개·대표 이미지)
    scripts/nav-chrome.py  상단 메뉴·드로어·탭바(모든 페이지가 같은 것을 쓴다)
    ai-daily.json          날짜별 글로벌 AI 단신(하루 1통 하단에 3~5건)

쓰는 곳
    newsletter/index.html          아카이브 — 최신 호수 · 5개 호수 카드 · 21편 목록
    newsletter/{YYYY-MM-DD}/        데일리 종합 뉴스레터 5개(제1호~제5호)
    newsletter/{logNo}/             상세 인사이트 21편(네이버 logNo 17 + 12-11 저녁 4편)
    sitemap.xml · llms.txt          NEWSLETTER 마커 사이를 다시 쓴다(멱등)

원칙
    · 외부 스크립트·글꼴 없이 정적 HTML 만 쓴다. 스크립트가 죽어도 글이 읽힌다.
    · 수치는 blog_data.py 에 적힌 원문 값만 쓴다. 페이지가 값을 새로 만들지 않는다.
"""
import html as htmllib
import importlib
import json
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, 'scripts'))
import blog_data  # noqa: E402

nav = importlib.import_module('nav-chrome')

BASE = 'https://socialnbiz.com'
SITE = 'socialnbiz.com'
FORM = 'https://forms.gle/zseFvFP8LaFWBUG29'
NEWSLETTER = 'https://blog.naver.com/aceyun88'
VERIFY = 'a4c17320095ee4c29cf780cdb32ed52c19df0954'

WEEKDAY = {'2026-12-07': '월', '2026-12-08': '화', '2026-12-09': '수', '2026-12-10': '목', '2026-12-11': '금'}
MONTHDAY = lambda d: '%d월 %d일' % (int(d[5:7]), int(d[8:10]))
LONGDATE = lambda d: '%d년 %d월 %d일 (%s)' % (int(d[:4]), int(d[5:7]), int(d[8:10]), WEEKDAY.get(d, ''))


def e(s):
    return htmllib.escape(s, quote=True)


def minutes(texts):
    n = sum(len(t) for t in texts)
    return max(2, min(12, round(n / 480)))


def short_title(t):
    t = t.split('｜')[0]
    if ',' in t and len(t.split(',')[0]) >= 10:
        t = t.split(',')[0]
    return t.strip()


def plain_text(p):
    """읽는 시간·글자 수 계산용 — body_html 이 있으면 태그를 걷어낸다."""
    if p.get('body_html'):
        return htmllib.unescape(re.sub(r'<[^>]+>', ' ', p['body_html']))
    return ''.join(x for s in p['sections'] for x in s.get('paras', []) + s.get('bullets', []))


def topic_minutes(p):
    """데일리 호수의 '약 N분' — 기존 17편은 본문 문단만 세던 기준을 지킨다."""
    if p.get('body_html'):
        return minutes([plain_text(p)])
    return minutes([x for s in p['sections'] for x in s.get('paras', [])])


def thumb_url(p):
    return '%s/newsletter/assets/%s.jpg' % (BASE, p['logNo'])


def og_url(p):
    """SNS·검색 공유용 대표 이미지 — 1200x630 이 따로 있으면 그것을 쓴다."""
    if p.get('og_image'):
        return '%s/newsletter/assets/%s' % (BASE, p['og_image'])
    return thumb_url(p)


def post_url(p):
    return '%s/newsletter/%s/' % (BASE, p['logNo'])


def daily_url(d):
    return '%s/newsletter/%s/' % (BASE, d)


def daily_read(entries, d):
    """한 통에 실제로 실린 글(3줄 요약·왜 중요한가·오늘의 팁)만 세어 분으로 바꾼다."""
    texts = [x for p in entries for x in p['summary']] + [p['why'] for p in entries] + list(d['tips'])
    return max(3, min(9, round(sum(len(t) for t in texts) / 480)))


# ── 공통 뼈대 ──────────────────────────────────────────────────────────────
def shell(title, desc, canonical, head_extra='', body='', og_type='website', og_image=None, current='newsletter'):
    og_image = og_image or BASE + '/profile-yun-sung-im.jpg'
    return '''<!DOCTYPE html>
<html lang="ko">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>%s</title>
  <meta name="description" content="%s" />
%s  <link rel="canonical" href="%s" />
  <link rel="icon" href="/favicon.svg" type="image/svg+xml" />
  <meta name="theme-color" content="#061b3a" />
  <meta name="naver-site-verification" content="%s" />
  <meta property="og:type" content="%s" />
  <meta property="og:site_name" content="소셜앤비즈 · 윤성임" />
  <meta property="og:title" content="%s" />
  <meta property="og:description" content="%s" />
  <meta property="og:url" content="%s" />
  <meta property="og:image" content="%s" />
  <meta property="og:locale" content="ko_KR" />
  <meta name="twitter:card" content="summary_large_image" />
  <link rel="stylesheet" href="/assets/static.css" />
%s</head>
<body>
  <a class="skip" href="#main">본문으로 건너뛰기</a>
%s
  <main id="main">
%s  </main>
%s
</body>
</html>
''' % (e(title), e(desc), head_extra, canonical, VERIFY, og_type, e(title), e(desc), canonical,
       og_image, '', nav.header_html(current), body, footer())


def footer():
    return '''  <footer class="sitefoot">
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
          <p><a href="/">홈</a><a href="/institutions/">기관 의뢰</a><a href="/books/">저서</a><a href="/columns/">칼럼·기사</a><a href="/newsletter/">AI 뉴스레터</a><a href="/clients/">출강 기관</a><a href="/articles/">아티클</a><a href="/#apply">강의요청</a></p>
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


def subscribe_banner(where):
    """구독 안내 — 무료 자료/뉴스레터 폼(snb-lead) 하나로 받는다. 2026-12-11 퍼널 개편."""
    return '''      <section class="nl-sub" id="subscribe" aria-labelledby="sub-h" data-form-location="newsletter-%s">
        <h2 id="sub-h">AI 뉴스레터 (Newsletter) 구독</h2>
        <p>매주 금요일 아침, 그 주의 AI 소식을 한 통으로 정리해 보내 드립니다. 새 프롬프트와 치트시트도 함께 갑니다. 광고 없이, 언제든 한 번에 그만두실 수 있습니다.</p>
        <p class="nl-sub-links">지난 호는 웹에서 계속 무료로 읽으실 수 있습니다.</p>
        %s
      </section>
''' % (where, nav.lead_form('newsletter-' + where, '구독하기'))


def endcap(where):
    # 그 페이지 위에 이미 구독 폼(#subscribe)이 있으므로 같은 이름의 폼을 두 번 두지 않는다
    return nav.endcap(where, '이 글에서 쓴 프롬프트를 한 파일로 받으십시오',
                      'AI 프롬프트 173장 모음과 도구별 치트시트 4장을 이메일 한 칸으로 보내 드립니다. ', form=False)


def ask_cta(title='출강·자문 문의', note='AI 리터러시·AI 인문학·AI 리더십 교육과 조직 자문을 받으실 수 있습니다. 1분 요청서로 남겨 주시면 일정과 범위를 함께 정리해 답드립니다.'):
    return '''      <section class="nl-ask" aria-labelledby="ask-h">
        <p class="nl-ask-tag">LECTURE &amp; ADVISORY</p>
        <h2 id="ask-h">%s</h2>
        <p>%s</p>
        <p class="nl-ask-links"><a class="nl-btn nl-btn-gold" href="%s" target="_blank" rel="noopener">1분 출강 요청서 작성 →</a><a class="nl-btn nl-btn-ghost" href="tel:01027775004">전화 010-2777-5004</a></p>
      </section>
''' % (title, note, FORM)


# ── 상세 페이지 ────────────────────────────────────────────────────────────
def ld_post(p):
    ld = {
        '@context': 'https://schema.org',
        '@graph': [
            {
                '@type': 'BlogPosting',
                '@id': post_url(p) + '#post',
                'url': post_url(p),
                'headline': p['title'],
                'description': p['summary'][0],
                'inLanguage': 'ko',
                'datePublished': '%sT%s:00+09:00' % (p['date'], p['time']),
                'dateModified': p['date'],
                'articleSection': p['cat'],
                'keywords': ', '.join(p['keywords']),
                'wordCount': len(plain_text(p)),
                'image': {'@type': 'ImageObject', 'url': og_url(p), 'width': p.get('thumb_w', 800), 'height': p.get('thumb_h', 800)},
                'mainEntityOfPage': {'@id': post_url(p)},
                'author': {
                    '@type': 'Person', 'name': '윤성임', 'alternateName': 'Dr. Sung-im Yoon',
                    'jobTitle': 'AI융합교육전문가 · 기술창업학 박사', 'url': BASE + '/',
                },
                'publisher': {
                    '@type': 'Organization', 'name': '소셜앤비즈', 'url': BASE + '/',
                    'logo': {'@type': 'ImageObject', 'url': BASE + '/profile-yun-sung-im.jpg'},
                },
                'isPartOf': {'@id': BASE + '/newsletter/#blog'},
                'about': [{'@type': 'Thing', 'name': k} for k in p['keywords'][:6]],
            },
            {
                '@type': 'FAQPage',
                '@id': post_url(p) + '#faq',
                'mainEntity': [
                    {'@type': 'Question', 'name': f['q'],
                     'acceptedAnswer': {'@type': 'Answer', 'text': f['a']}} for f in p['faq']
                ],
            },
            {
                '@type': 'BreadcrumbList',
                '@id': post_url(p) + '#crumbs',
                'itemListElement': [
                    {'@type': 'ListItem', 'position': 1, 'name': '홈', 'item': BASE + '/'},
                    {'@type': 'ListItem', 'position': 2, 'name': 'AI 뉴스레터', 'item': BASE + '/newsletter/'},
                    {'@type': 'ListItem', 'position': 3, 'name': '%s 종합 뉴스레터' % MONTHDAY(p['daily']),
                     'item': daily_url(p['daily'])},
                    {'@type': 'ListItem', 'position': 4, 'name': short_title(p['title']), 'item': post_url(p)},
                ],
            },
        ],
    }
    return json.dumps(ld, ensure_ascii=False, indent=1)


def post_page(p, idx):
    posts = blog_data.POSTS
    newer = posts[idx - 1] if idx > 0 else None
    older = posts[idx + 1] if idx + 1 < len(posts) else None

    if p.get('body_html'):
        sections_html = p['body_html']
    else:
        sections = []
        for s in p['sections']:
            sections.append('          <h2>%s</h2>' % e(s['h2']))
            for t in s.get('paras', []):
                sections.append('          <p>%s</p>' % e(t))
            if s.get('bullets'):
                sections.append('          <ul class="nl-list">')
                for b in s['bullets']:
                    sections.append('            <li>%s</li>' % e(b))
                sections.append('          </ul>')
        sections_html = '\n'.join(sections)

    faq = []
    for f in p['faq']:
        faq.append('          <div class="nl-q"><h3>Q. %s</h3><p>A. %s</p></div>' % (e(f['q']), e(f['a'])))

    terms = blog_data.TERMS.get(p['logNo'], [])
    term_html = ''
    if terms:
        rows = ''.join('<div><dt>%s</dt><dd>%s</dd></div>' % (e(k), e(d)) for k, _en, d in terms)
        term_html = '''        <section class="nl-terms" aria-labelledby="term-h">
          <h2 id="term-h">이 글의 용어</h2>
          <dl>%s</dl>
        </section>
''' % rows

    chips = ''.join('<li>%s</li>' % e(k) for k in p['keywords'])
    read = minutes([plain_text(p)] + [f['a'] for f in p['faq']])

    # 원문(네이버 블로그)이 없는 글은 출처 목록으로 대신한다
    if p.get('naver'):
        src_line = '이 글은 <a href="%s" target="_blank" rel="noopener">네이버 블로그 원문</a>(%s 발행)을 뉴스레터 형식으로 다시 정리한 것입니다.' % (p['naver'], p['date'])
    else:
        src_line = '이 글은 소셜앤비즈 AI 뉴스레터에 실은 원고입니다.'
    if p.get('sources'):
        src_line += ' 출처: ' + ' · '.join(
            '<a href="%s" target="_blank" rel="noopener">%s</a>' % (e(x['url']), e(x['label'])) for x in p['sources'])
    src_line += ' 문의 <a href="mailto:aceyun88@gmail.com">aceyun88@gmail.com</a>.'

    nav_prev = ''
    if older or newer:
        cells = []
        if older:
            cells.append('<a href="/newsletter/%s/"><small>이전 글</small><b>%s</b></a>' % (older['logNo'], e(short_title(older['title']))))
        if newer:
            cells.append('<a href="/newsletter/%s/"><small>다음 글</small><b>%s</b></a>' % (newer['logNo'], e(short_title(newer['title']))))
        nav_prev = '        <nav class="nl-nav" aria-label="이웃 글">%s</nav>\n' % ''.join(cells)

    body = '''    <article class="nl">
      <header class="nl-head">
        <div class="container">
          <p class="nl-back"><a href="/newsletter/%s/">← %s 종합 뉴스레터로 돌아가기</a></p>
          <p class="crumb"><a href="/">홈</a> › <a href="/newsletter/">AI 뉴스레터</a> › <a href="/newsletter/%s/">%s 종합</a> › <span>%s</span></p>
          <p class="nl-kicker"><span class="nl-badge">AI 뉴스레터</span><span>%s</span><span>데일리 제%d호 수록</span><span>%s</span></p>
          <h1>%s</h1>
          <p class="nl-dek">%s</p>
          <ul class="nl-meta">
            <li>발행 %s %s</li>
            <li>읽는 시간 약 %d분</li>
            <li>글 윤성임 박사 (Dr. Sung-im Yoon)</li>
            <li>소셜앤비즈 (SocialnBiz)</li>
          </ul>
        </div>
      </header>

      <div class="container nl-wrap">
        <div class="nl-hero">
          <section class="nl-sum" aria-labelledby="sum-h">
            <h2 id="sum-h">핵심 3줄 요약 · Executive Summary</h2>
            <ol>%s</ol>
          </section>
          <figure class="nl-fig">
            <img src="/newsletter/assets/%s.jpg" width="%d" height="%d" alt="%s" loading="eager" />
            <figcaption>%s</figcaption>
          </figure>
        </div>

        <div class="nl-body">
%s
        </div>

        <section class="nl-faq" aria-labelledby="faq-h">
          <h2 id="faq-h">실무 Q&amp;A</h2>
%s
        </section>
%s
        <section class="nl-kw" aria-labelledby="kw-h">
          <h2 id="kw-h">한·영 키워드 30</h2>
          <p class="nl-kw-note">이 글을 찾는 말 30개를 한글·영문으로 함께 적었습니다.</p>
          <ul class="nl-chips">%s</ul>
        </section>

        <p class="nl-src">%s</p>
%s%s%s
      </div>
%s
    </article>
''' % (p['daily'], MONTHDAY(p['daily']), p['daily'], MONTHDAY(p['daily']), e(short_title(p['title'])), LONGDATE(p['date']),
       blog_data.ISSUE[p['daily']], e(p['cat']), p['title'], e(p['dek']),
       p['date'], p['time'], read,
       ''.join('<li>%s</li>' % e(x) for x in p['summary']),
       p['logNo'], p.get('thumb_w', 800), p.get('thumb_h', 800), e(p['thumb_alt']), e(p['thumb_alt']),
       sections_html, '\n'.join(faq), term_html, chips,
       src_line, nav_prev, subscribe_banner('post'), ask_cta(), endcap('newsletter-post'))

    title = '%s | AI 뉴스레터 — 윤성임 박사' % p['title']
    desc = p['summary'][0]
    head_extra = '  <meta name="keywords" content="%s" />\n  <meta property="article:published_time" content="%sT%s:00+09:00" />\n  <meta property="article:section" content="%s" />\n  <meta property="article:author" content="윤성임" />\n  <script type="application/ld+json">\n%s\n  </script>\n' % (
        e(', '.join(p['keywords'])), p['date'], p['time'], e(p['cat']), ld_post(p))
    return shell(title, desc, post_url(p), head_extra, body, 'article', og_url(p))


# ── 데일리 종합 뉴스레터 ────────────────────────────────────────────────────
def ai_daily():
    with open(os.path.join(ROOT, 'ai-daily.json'), encoding='utf-8') as f:
        return json.load(f)


def ai_picks(date, n=5):
    data = ai_daily()
    days = {d['date']: d for d in data['days']}
    used = date if date in days else None
    if not used:
        past = [d for d in days if d < date]
        used = max(past) if past else max(days)
    items = sorted(days[used]['items'], key=lambda i: i.get('tier', 2))[:n]
    note = None
    if used != date:
        note = '%s 수집분이 아직 올라오지 않아, 가장 가까운 %s 최신 수집분을 보여 드립니다.' % (MONTHDAY(date), MONTHDAY(used))
    return items, used, note


def daily_page(d, entries):
    issue = d['issue']
    posts = sorted(entries, key=lambda p: p['time'])
    toc = ''.join('<li><a href="#t%d"><b>%s</b><span>%s</span></a></li>' % (
        i + 1, e(short_title(p['title'])), e(p['oneline'])) for i, p in enumerate(posts))

    topics = []
    for i, p in enumerate(posts):
        acts = '<a class="nl-btn" href="/newsletter/%s/">상세 글 보러 가기 →</a>' % p['logNo']
        if p.get('naver'):
            acts += '<a class="nl-btn nl-btn-ghost" href="%s" target="_blank" rel="noopener">네이버 블로그 원문 ↗</a>' % p['naver']
        topics.append('''        <section class="nl-topic" id="t%d">
          <div class="nl-topic-head">
            <span class="nl-topic-n">%d</span>
            <div>
              <p class="nl-topic-cat">%s · 약 %d분</p>
              <h2><a href="/newsletter/%s/">%s</a></h2>
            </div>
          </div>
          <ul class="nl-list nl-list-3">%s</ul>
          <div class="nl-why"><b>WHY IT MATTERS · 왜 중요한가</b><p>%s</p></div>
          <p class="nl-acts">%s</p>
        </section>''' % (
            i + 1, i + 1, e(p['cat']),
            topic_minutes(p),
            p['logNo'], e(p['title']),
            ''.join('<li>%s</li>' % e(x) for x in p['summary']),
            e(p['why']), acts))

    news_items, used, note = ai_picks(d['date'])
    news = []
    for it in news_items:
        news.append('''            <li><a href="%s" target="_blank" rel="noopener">
              <span class="aiday-main"><b>%s</b><small>%s</small></span>
              <span class="aiday-src">%s · %s</span></a></li>''' % (
            e(it['url']), e(it['title']), e(it.get('title_en') or ''),
            e(it.get('source', '')), e((it.get('at') or '')[11:16])))
    news_note = '<p class="note">%s</p>' % e(note) if note else ''
    news_date = MONTHDAY(used)

    tips = ''.join('<li>%s</li>' % e(t) for t in d['tips'])
    read = daily_read(posts, d)

    prev_next = []
    others = sorted(blog_data.DAILY, key=lambda x: x['date'])
    k = [x['date'] for x in others].index(d['date'])
    if k > 0:
        prev_next.append('<a href="/newsletter/%s/"><small>이전 호</small><b>제%d호 · %s</b></a>' % (
            others[k - 1]['date'], others[k - 1]['issue'], MONTHDAY(others[k - 1]['date'])))
    if k + 1 < len(others):
        prev_next.append('<a href="/newsletter/%s/"><small>다음 호</small><b>제%d호 · %s</b></a>' % (
            others[k + 1]['date'], others[k + 1]['issue'], MONTHDAY(others[k + 1]['date'])))
    nav_block = '        <nav class="nl-nav" aria-label="이웃 호수">%s</nav>\n' % ''.join(prev_next) if prev_next else ''

    th = posts[0]['logNo']
    body = '''    <article class="nl">
      <header class="nl-head">
        <div class="container">
          <p class="crumb"><a href="/">홈</a> › <a href="/newsletter/">AI 뉴스레터</a> › <span>제%d호 · %s</span></p>
          <p class="nl-kicker"><span class="nl-badge">AI 뉴스레터</span><span>제%d호</span><span>%s</span><span>약 %d분</span><span>%d개 주제</span></p>
          <h1>%s</h1>
          <p class="nl-dek">%s</p>
          <ul class="nl-meta">
            <li>발행 %s</li>
            <li>수록 %d편</li>
            <li>글 윤성임 박사 (Dr. Sung-im Yoon)</li>
            <li>소셜앤비즈 (SocialnBiz)</li>
          </ul>
        </div>
      </header>

      <div class="container nl-wrap">
        <section class="nl-toc" aria-labelledby="toc-h">
          <h2 id="toc-h">오늘의 한눈에 보기 · In Today's Issue</h2>
          <ol>%s</ol>
        </section>

%s

        <section class="nl-tips" aria-labelledby="tips-h">
          <h2 id="tips-h">오늘의 실무 적용 팁</h2>
          <ol>%s</ol>
        </section>

        <section class="nl-aiday" aria-labelledby="aiday-h">
          <h2 id="aiday-h">📡 오늘의 글로벌 AI 단신</h2>
          <p class="nl-aiday-lead">%s 수집분에서 고른 %d건입니다. 제목을 누르면 원문이 새 창에서 열립니다.</p>
%s          <ul class="aiday-list">
%s
          </ul>
          <p class="note">단신은 공식 블로그·매체의 발표를 자동으로 모아 옮긴 것입니다. 번역·요약은 수집 시점 기준이므로 원문 링크로 확인해 주십시오.</p>
        </section>

        <p class="nl-issues"><a class="nl-btn nl-btn-ghost" href="/newsletter/">← AI 뉴스레터 전체 호수 보기</a></p>
%s%s%s
      </div>
%s
    </article>
''' % (issue, LONGDATE(d['date']), issue, LONGDATE(d['date']), read, len(posts),
       e(d['headline']), e(d['dek']), LONGDATE(d['date']), len(posts),
       toc, '\n\n'.join(topics), tips, news_date, len(news_items), news_note,
       '\n'.join(news), nav_block, subscribe_banner('daily'), ask_cta(), endcap('newsletter-daily'))

    title = '제%d호 %s — %s | AI 뉴스레터' % (issue, d['headline'], MONTHDAY(d['date']))
    desc = '%s %s 수록 %d편의 핵심 3줄 요약과 왜 중요한가, 글로벌 AI 단신을 한 통에 정리했습니다.' % (
        d['dek'], MONTHDAY(d['date']), len(posts))

    ld = {
        '@context': 'https://schema.org',
        '@graph': [
            {
                '@type': 'BlogPosting',
                '@id': daily_url(d['date']) + '#issue',
                'url': daily_url(d['date']),
                'headline': '제%d호 %s' % (issue, d['headline']),
                'description': desc,
                'inLanguage': 'ko',
                'datePublished': d['date'] + 'T07:00:00+09:00',
                'dateModified': d['date'],
                'image': og_url(posts[0]),
                'author': {'@type': 'Person', 'name': '윤성임', 'alternateName': 'Dr. Sung-im Yoon', 'url': BASE + '/'},
                'publisher': {'@type': 'Organization', 'name': '소셜앤비즈', 'url': BASE + '/'},
                'isPartOf': {'@id': BASE + '/newsletter/#blog'},
            },
            {
                '@type': 'ItemList',
                '@id': daily_url(d['date']) + '#topics',
                'name': '%s 종합 뉴스레터 수록 글' % MONTHDAY(d['date']),
                'numberOfItems': len(posts),
                'itemListElement': [
                    {'@type': 'ListItem', 'position': i + 1, 'url': post_url(p), 'name': p['title']}
                    for i, p in enumerate(posts)
                ],
            },
        ],
    }
    head_extra = '  <script type="application/ld+json">\n%s\n  </script>\n' % json.dumps(ld, ensure_ascii=False, indent=1)
    return shell(title, desc, daily_url(d['date']), head_extra, body, 'article', og_url(posts[0]))


# ── 목록 ──────────────────────────────────────────────────────────────────
def index_page():
    posts = blog_data.POSTS
    daily = sorted(blog_data.DAILY, key=lambda d: d['date'], reverse=True)
    latest = daily[0]
    latest_posts = [p for p in posts if p['daily'] == latest['date']]

    issue_cards = []
    for d in daily:
        ps = [p for p in posts if p['daily'] == d['date']]
        names = ' · '.join(short_title(p['title']) for p in ps)
        issue_cards.append('''          <li class="issue-card">
            <a href="/newsletter/%s/">
              <span class="issue-no">제%d호</span>
              <span class="issue-date">%s</span>
              <b>%s</b>
              <small>%s</small>
              <em>%d편 · 약 %d분 →</em>
            </a>
          </li>''' % (d['date'], d['issue'], LONGDATE(d['date']), e(d['headline']), e(names), len(ps),
                      daily_read(ps, d)))

    groups = []
    for d in daily:
        ps = [p for p in posts if p['daily'] == d['date']]
        rows = ''.join('''            <li><a href="/newsletter/%s/">
              <span class="pl-cat">%s</span>
              <span class="pl-t"><b>%s</b><small>%s</small></span>
              <span class="pl-go">읽기 →</span></a></li>''' % (p['logNo'], e(p['cat']), e(p['title']), e(p['oneline'])) for p in ps)
        groups.append('''          <div class="pl-group">
            <h3><a href="/newsletter/%s/">%s · 제%d호</a> <span>%d편</span></h3>
            <ul class="pl-list">
%s
            </ul>
          </div>''' % (d['date'], LONGDATE(d['date']), d['issue'], len(ps), rows))

    hero_topics = ''.join('<li><b>%s</b><span>%s</span></li>' % (e(short_title(p['title'])), e(p['oneline'])) for p in latest_posts)

    body = '''    <section class="nl-head nl-head-index">
      <div class="container">
        <p class="crumb"><a href="/">홈</a> › <span>AI 뉴스레터</span></p>
        <p class="nl-kicker"><span class="nl-badge">AI 뉴스레터 (AI Newsletter)</span><span>2026년 12월 1주차</span><span>%d개 호수 · %d편</span></p>
        <h1>윤성임 박사의 AI 인사이트 뉴스레터</h1>
        <p class="nl-dek">이번 주에 쓴 글 %d편을 하루 한 통의 종합 뉴스레터로 다시 묶었습니다. 하루치 호수에서 핵심 3줄 요약과 ‘왜 중요한가’를 먼저 읽고, 상세 인사이트로 들어가십시오.</p>
        <ul class="nl-meta"><li>매주 평일 발행</li><li>2026년 12월 7일 ~ 12월 11일</li><li>글 윤성임 박사 (Dr. Sung-im Yoon)</li><li>소셜앤비즈 (SocialnBiz)</li></ul>
      </div>
    </section>

    <div class="container nl-wrap">
      <section class="issue-hero" aria-labelledby="latest-h">
        <div>
          <p class="issue-hero-top"><span class="issue-round">최신호 · 제%d호</span><span>%s · 약 %d분</span></p>
          <h2 id="latest-h"><a href="/newsletter/%s/">%s</a></h2>
          <ul class="issue-hero-list">%s</ul>
          <p class="nl-acts"><a class="nl-btn" href="/newsletter/%s/">제%d호 전체 읽기 →</a><a class="nl-btn nl-btn-ghost" href="/newsletter/">지난 호수 전체 보기</a></p>
        </div>
        <a class="issue-hero-thumb" href="/newsletter/%s/"><img src="/newsletter/assets/%s.jpg" width="%d" height="%d" alt="제%d호 대표 이미지" /></a>
      </section>

      <section class="block" aria-labelledby="issues-h">
        <h2 id="issues-h">이번 주 호수</h2>
        <p class="lead">하루 한 통, %d개 호수입니다. 최신 호부터 놓았습니다.</p>
        <ul class="issue-grid">
%s
        </ul>
      </section>

      <section class="block" aria-labelledby="posts-h">
        <h2 id="posts-h">이번 주 %d편 — 날짜별</h2>
        <p class="lead">글 제목을 누르면 뉴스레터 형식의 상세 인사이트로 갑니다. 원문은 각 글 하단의 네이버 블로그 링크나 출처에서 열립니다.</p>
        %s
      </section>

      <section class="nl-about" aria-labelledby="about-h">
        <h2 id="about-h">한 통에 담는 것</h2>
        <div class="nl-about-grid">
          <div><b>핵심 3줄 요약</b><p>바쁜 날에도 3분이면 오늘의 판단을 잡을 수 있게 먼저 놓습니다.</p></div>
          <div><b>왜 중요한가</b><p>뉴스가 내 업무·교육·사업에 어떤 의미인지 한 문단으로 붙입니다.</p></div>
          <div><b>실무 Q&amp;A</b><p>강의와 자문에서 반복해 받는 질문을 그대로 옮겼습니다.</p></div>
          <div><b>한·영 키워드 30</b><p>검색과 AI 답변에서 찾히도록 한글·영문 키워드를 함께 답니다.</p></div>
        </div>
      </section>

%s%s
    </div>
%s
''' % (len(daily), len(posts), len(posts),
       latest['issue'], LONGDATE(latest['date']), daily_read(latest_posts, latest),
       latest['date'], e(latest['headline']), hero_topics,
       latest['date'], latest['issue'],
       latest['date'], latest_posts[0]['logNo'], latest_posts[0].get('thumb_w', 800), latest_posts[0].get('thumb_h', 800), latest['issue'],
       len(daily), '\n'.join(issue_cards), len(posts), '\n'.join(groups),
       subscribe_banner('index'), ask_cta(), endcap('newsletter-index'))

    title = 'AI 뉴스레터 — 윤성임 박사의 AI 인사이트 | 소셜앤비즈'
    desc = '이번 주에 쓴 글을 하루 한 통의 AI 뉴스레터로 다시 묶었습니다. 2026년 12월 1주차 %d개 호수·%d편, 핵심 3줄 요약과 왜 중요한가, 실무 Q&A와 글로벌 AI 단신.' % (len(daily), len(posts))

    ld = {
        '@context': 'https://schema.org',
        '@graph': [
            {
                '@type': 'Blog',
                '@id': BASE + '/newsletter/#blog',
                'url': BASE + '/newsletter/',
                'name': '윤성임 박사의 AI 인사이트 뉴스레터',
                'description': desc,
                'inLanguage': 'ko',
                'author': {'@type': 'Person', 'name': '윤성임', 'alternateName': 'Dr. Sung-im Yoon', 'url': BASE + '/'},
                'publisher': {'@type': 'Organization', 'name': '소셜앤비즈', 'url': BASE + '/'},
                'blogPost': [
                    {'@type': 'BlogPosting', 'headline': d['headline'], 'url': daily_url(d['date']),
                     'datePublished': d['date']} for d in daily
                ],
            },
            {
                '@type': 'CollectionPage',
                '@id': BASE + '/newsletter/#page',
                'url': BASE + '/newsletter/',
                'name': 'AI 뉴스레터 아카이브',
                'isPartOf': {'@id': BASE + '/#site'},
                'mainEntity': {
                    '@type': 'ItemList',
                    'numberOfItems': len(posts),
                    'itemListElement': [
                        {'@type': 'ListItem', 'position': i + 1, 'item': {
                            '@type': 'Article', 'headline': p['title'], 'url': post_url(p),
                            'datePublished': p['date'],
                            'author': {'@type': 'Person', 'name': '윤성임', 'url': BASE + '/'}}}
                        for i, p in enumerate(posts)
                    ],
                },
            },
        ],
    }
    head_extra = '  <meta name="keywords" content="AI 뉴스레터, 데일리 AI 브리핑, AI 인사이트, 윤성임 뉴스레터, AI 리터러시, AI 리더십, AI 인문학, AI 에이전트, 생성형 AI, AI 교육" />\n  <script type="application/ld+json">\n%s\n  </script>\n' % json.dumps(ld, ensure_ascii=False, indent=1)
    return shell(title, desc, BASE + '/newsletter/', head_extra, body, 'website')


# ── sitemap · llms.txt ────────────────────────────────────────────────────
def update_sitemap():
    path = os.path.join(ROOT, 'sitemap.xml')
    src = open(path, encoding='utf-8').read()
    posts = blog_data.POSTS
    urls = ['  <url><loc>%s/newsletter/</loc><lastmod>2026-12-11</lastmod><changefreq>daily</changefreq><priority>0.9</priority></url>' % BASE]
    for d in sorted(blog_data.DAILY, key=lambda x: x['date'], reverse=True):
        urls.append('  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>weekly</changefreq><priority>0.8</priority></url>' % (daily_url(d['date']), d['date']))
    for p in posts:
        urls.append('  <url><loc>%s</loc><lastmod>%s</lastmod><changefreq>monthly</changefreq><priority>0.7</priority></url>' % (post_url(p), p['date']))
    block = '  <!-- NEWSLETTER:BEGIN -->\n' + '\n'.join(urls) + '\n  <!-- NEWSLETTER:END -->'
    if '<!-- NEWSLETTER:BEGIN -->' in src:
        src = re.sub(r'  <!-- NEWSLETTER:BEGIN -->.*?<!-- NEWSLETTER:END -->', block, src, flags=re.S)
    else:
        src = src.replace('</urlset>', block + '\n</urlset>')
    open(path, 'w', encoding='utf-8').write(src)


def update_llms():
    path = os.path.join(ROOT, 'llms.txt')
    src = open(path, encoding='utf-8').read()
    posts = blog_data.POSTS
    lines = ['## AI 뉴스레터 — 데일리 종합 %d호 · 상세 %d편' % (len(blog_data.DAILY), len(posts)),
             '- [AI 뉴스레터](%s/newsletter/): 이번 주 공개 글을 하루 한 통의 종합 뉴스레터와 상세 인사이트로 다시 쓴 아카이브. 핵심 3줄 요약, 왜 중요한가, 실무 Q&A, 글로벌 AI 단신.' % BASE]
    for d in sorted(blog_data.DAILY, key=lambda x: x['date'], reverse=True):
        lines.append('  - [제%d호 · %s](%s): %s' % (d['issue'], LONGDATE(d['date']), daily_url(d['date']), d['headline']))
    for p in posts:
        lines.append('  - [%s](%s): %s' % (p['title'], post_url(p), p['oneline']))
    block = '<!-- NEWSLETTER:BEGIN -->\n' + '\n'.join(lines) + '\n<!-- NEWSLETTER:END -->'
    if '<!-- NEWSLETTER:BEGIN -->' in src:
        src = re.sub(r'<!-- NEWSLETTER:BEGIN -->.*?<!-- NEWSLETTER:END -->', block, src, flags=re.S)
    else:
        src = src.rstrip() + '\n\n' + block + '\n'
    open(path, 'w', encoding='utf-8').write(src)


# ── 실행 ──────────────────────────────────────────────────────────────────
def main():
    posts = blog_data.POSTS
    written = []

    def put(rel, text):
        path = os.path.join(ROOT, rel)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        open(path, 'w', encoding='utf-8').write(text)
        written.append(rel)

    put('newsletter/index.html', index_page())
    for d in blog_data.DAILY:
        entries = [p for p in posts if p['daily'] == d['date']]
        put('newsletter/%s/index.html' % d['date'], daily_page(d, entries))
    for i, p in enumerate(posts):
        put('newsletter/%s/index.html' % p['logNo'], post_page(p, i))

    update_sitemap()
    update_llms()
    print('쓴 페이지 %d개 + sitemap.xml + llms.txt' % len(written))
    for w in written:
        print('  -', w)


if __name__ == '__main__':
    main()
