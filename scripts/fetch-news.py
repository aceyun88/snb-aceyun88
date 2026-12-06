# 파이낸스투데이·소상공인뉴스·한국IT산업뉴스·한국강사신문의 칼럼·보도와, 네이버 블로그·티스토리에 공개한
# '강의 후기'·'칼럼'만 모아 news.json을 만든다 (배포 전 실행: python3 scripts/fetch-news.py)
#
# 홈페이지 「칼럼·보도」에 올리는 것은 두 종류다.
#   — 언론 보도·칼럼: 파이낸스투데이·소상공인뉴스·한국IT산업뉴스·한국강사신문의 기사·칼럼 전부
#   — 블로그·티스토리: 실제 출강·교육의 '강의 후기'와 '칼럼'만. 단순 정보성 팁·사용법·트렌드 요약·실험노트·행사 안내는 싣지 않는다.
import io, json, re, sys, urllib.parse, urllib.request, html, os

UA = {'User-Agent': 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0 Safari/537.36', 'Accept-Language': 'ko-KR,ko;q=0.9', 'Accept': 'text/html,application/xhtml+xml,application/xml;q=0.9,*/*;q=0.8'}
ROOT = os.path.join(os.path.dirname(__file__), '..')

def get(url):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode('utf-8', 'ignore')

def unesc(s):
    return html.unescape(re.sub(r'\s+', ' ', s)).strip()

items = {}
OUT = os.path.join(ROOT, 'news.json')
# 기존 자료를 먼저 싣는다 — 어느 매체 수집이 실패해도 목록이 줄지 않는다
if os.path.exists(OUT):
    try:
        for it in json.load(io.open(OUT, encoding='utf-8')).get('items', []):
            if it.get('url'): items[it['url']] = it
        print('기존', len(items), '건', file=sys.stderr)
    except Exception as e:
        print('기존 파일 읽기 실패', e, file=sys.stderr)

def add(url, title, date, source, series, desc=''):
    key = url
    if key in items:
        # 이미 있는 항목도 제목·날짜·분류는 원문 기준으로 맞춘다(표기가 바뀐 글도 따라가게)
        old = items[key]
        if title: old['title'] = title
        if date: old['date'] = date
        if series: old['series'] = series
        return
    items[key] = {'title': title, 'date': date, 'url': url, 'source': source, 'series': series}
    if desc:
        items[key]['_desc'] = desc

def series_of(title):
    m = re.match(r'\[([^\]]+)\]', title)
    if m:
        tag = m.group(1)
        if '소셜비즈테크' in tag: return '소셜비즈테크 칼럼'
        if 'AI리터러시' in tag or 'AI 리터러시' in tag: return 'AI 리터러시 칼럼'
        if 'AI융합비즈마케팅' in tag: return 'AI융합비즈마케팅 칼럼'
        if 'AI비즈마케팅' in tag: return 'AI비즈마케팅 칼럼'
        if '인터뷰' in tag: return '현장 인터뷰'
        return tag
    return '기사'

# ── 블로그·티스토리 분류 ──────────────────────────────────────────────
# 홈페이지에는 강의 후기와 칼럼만 올린다. 정보성 팁·사용법·트렌드 요약·실험노트는 싣지 않는다.
# '강의·캠프·양성과정'만으로는 정보성 글까지 걸리므로, 실제 출강을 가리키는 낱말만 센다
REVIEW_WORDS = ['후기', '성료', '수료', '특강', '수업', '종강', '워크숍', '세미나', '포럼', '페스타',
                '콘서트', '강사 과정', '마스터 과정']
COLUMN_WORDS = ['칼럼', '기고', '인사이트']
EVENT_WORDS = ['위촉식', '발대식', '협약식', '간담회']
# 아직 열리지 않은 행사 안내·모집 글은 후기가 아니므로 뺀다
ANNOUNCE_WORDS = ['초대', '모집', '신청', '안내', '개최', '오픈', '마감', '예약', '알림', '소식',
                  '참가', '무료특강', '설명회', '공고']
DATE_AHEAD = re.compile(r'(\d{1,2}\s*월\s*\d{1,2}\s*일)|(\d{4}\.\s?\d{1,2}\.\s?\d{1,2})')

def classify_blog(title):
    """강의 후기 / AI 칼럼 / 행사 후기 중 하나면 돌려주고, 정보성 글이면 None."""
    t = unesc(title)
    if any(k in t for k in ANNOUNCE_WORDS):
        return None
    if DATE_AHEAD.search(t) and not any(k in t for k in ('후기', '성료')):
        return None                      # 날짜만 앞세운 행사 안내
    if any(k in t for k in COLUMN_WORDS):
        return 'AI 칼럼'
    if any(k in t for k in EVENT_WORDS):
        return '행사 후기'
    if any(k in t for k in REVIEW_WORDS):
        return '강의 후기'
    return None

# 기존 파일에 남아 있는 블로그·티스토리 항목도 같은 규칙으로 다시 판정한다(규칙이 바뀌면 정보성 글이 남지 않게)
for _k in [k for k, v in items.items() if v.get('source') in ('네이버 블로그', '티스토리') and not classify_blog(v.get('title', ''))]:
    items.pop(_k)

def plain(t):
    """제목 끝의 필자 꼬리표(- AI강사코치 윤성임)를 떼고, 분류에 쓰는 낱말만 남긴다."""
    return re.sub(r'\s*[-–—·|]\s*(AI)?(강사|강사코치|융합전문강사).*$', '', t).strip()

def norm(s):
    return re.sub(r'[^0-9A-Za-z가-힣]', '', str(s or '')).lower()

_seen_text = set()   # 같은 글이 제목만 바꿔 두 번 올라온 경우(네이버 블로그) 한 번만 싣는다

def add_blog(url, title, date, source, series, desc):
    body_key = norm(desc)[:110]
    if len(body_key) < 40:
        body_key = ''
    title_key = norm(plain(title))
    dup = (body_key and body_key in _seen_text) or (title_key and title_key in _seen_text)
    for k in (body_key, title_key):
        if k: _seen_text.add(k)
    if url in items:                      # 이미 실린 글은 제목·날짜·분류만 새로 맞춘다
        items[url].update({'title': title, 'date': date, 'series': series})
        return
    if dup:
        return
    add(url, title, date, source, series)

def rss_items(xml, source):
    out = []
    for m in re.finditer(r'<item>(.*?)</item>', xml, re.S):
        block = m.group(1)
        def tag(name):
            mm = re.search(r'<%s>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</%s>' % (name, name), block, re.S)
            # 티스토리 RSS는 &amp;middot; 처럼 한 번 더 감싸 보내므로 두 번 풀어 둔다
            return html.unescape(unesc(mm.group(1))) if mm else ''
        title = tag('title')
        if not title: continue
        link = tag('link').split('?fromRss')[0]
        pub = tag('pubDate')
        d = re.search(r'(\d{1,2}) (\w{3}) (\d{4})', pub)
        if d:
            months = {'Jan':'01','Feb':'02','Mar':'03','Apr':'04','May':'05','Jun':'06','Jul':'07','Aug':'08','Sep':'09','Oct':'10','Nov':'11','Dec':'12'}
            date = '%s-%s-%02d' % (d.group(3), months.get(d.group(2), '01'), int(d.group(1)))
        else:
            d = re.search(r'(\d{4})-(\d{2})-(\d{2})', pub)
            date = '%s-%s-%s' % d.groups() if d else ''
        desc = re.sub(r'<[^>]+>', ' ', tag('description'))
        cats = [unesc(c) for c in re.findall(r'<category>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</category>', block, re.S)]
        out.append((link, title, date, desc, cats))
    return out

# ── 1) 파이낸스투데이 — 기사검색은 POST로만 동작한다(GET 검색어는 무시되어 최신 목록이 돌아온다). page 1~5
FN = 'https://www.fntoday.co.kr'

def post(url, data):
    body = urllib.parse.urlencode(data).encode()
    hdr = dict(UA)
    hdr.update({'Content-Type': 'application/x-www-form-urlencoded', 'Referer': 'https://www.fntoday.co.kr/'})
    req = urllib.request.Request(url, data=body, headers=hdr)
    with urllib.request.urlopen(req, timeout=30) as r:
        return r.read().decode('utf-8', 'ignore')

FN_WORDS = ['윤성임', '소셜앤비즈', '한국AI융합비즈연구원', '소셜비즈테크']
for word in FN_WORDS:
    for page in range(1, 6):
        try:
            h = post(FN + '/news/articleList.html', {'sc_area': 'A', 'view_type': 'sm', 'sc_word': word, 'page': page})
        except Exception as e:
            print('skip fntoday', word, page, e, file=sys.stderr); break
        rows = re.findall(r'class="list-titles"[^>]*>\s*<a href="([^"]+)"[^>]*>\s*<strong>([^<]+)</strong>.*?class="list-dated">([^<]+)</div>', h, re.S)
        if not rows:
            break
        for href, title, dated in rows:
            title = unesc(title)
            m = re.search(r'(\d{4}-\d{2}-\d{2})', dated)
            add(FN + href, title, m.group(1) if m else '', '파이낸스투데이', series_of(title))

# ── 2) 한국강사신문 — 같은 CMS라 기사검색도 POST로 보낸다
LN = 'https://www.lecturernews.com'
for word in ['윤성임']:
    for page in range(1, 6):
        try:
            h = post(LN + '/news/articleList.html', {'sc_area': 'A', 'view_type': 'sm', 'sc_word': word, 'page': page})
        except Exception as e:
            print('skip lecturernews', word, page, e, file=sys.stderr); break
        rows = []
        for m in re.finditer(r'<h4 class="titles"><a href="([^"]+)"[^>]*>([^<]+)</a>', h):
            tail = h[m.end():m.end() + 1500]
            d = re.search(r'\d{4}\.\d{2}\.\d{2}', tail)   # <span class="byline"><em>2025.08.25 16:18</em>
            rows.append((m.group(1), m.group(2), d.group(0) if d else ''))
        if not rows:
            break
        for href, title, dated in rows:
            title = unesc(title)
            if not any(k in title for k in ['윤성임', '소셜앤비즈', '한국AI융합비즈연구원', '소셜비즈테크']):
                continue            # 다른 분·기관 기사가 섞여 오므로 제목으로 한 번 더 가린다
            m = re.search(r'(\d{4})[.\-](\d{2})[.\-](\d{2})', dated)
            date = f'{m.group(1)}-{m.group(2)}-{m.group(3)}' if m else ''
            add(LN + href, title, date, '한국강사신문', series_of(title))

# ── 3) 소상공인뉴스(sbma.kr) — 칼럼&인터뷰 목록 + 일반 기사 목록
SB = 'https://www.sbma.kr'
for url in [f'{SB}/news_gisa/gisa_list.htm?gisa_category=02000000&page={p}' for p in range(1, 6)] + \
           [f'{SB}/news_gisa/gisa_list.htm?gisa_category=01000000&page={p}' for p in range(1, 4)]:
    try:
        h = get(url)
    except Exception as e:
        print('skip', url, e, file=sys.stderr); continue
    for href, title, date in re.findall(r'<a href="(/news_gisa/gisa_view\.htm[^"]+)">\s*<span class="figure">.*?<span class="title">([^<]+)</span>.*?<span class="date">([^<]*)</span>', h, re.S):
        title = unesc(title)
        if not any(k in title for k in ['윤성임', '소셜앤비즈', '소셜비즈테크', '한국AI융합비즈연구원']):
            continue
        m = re.search(r'(\d{4})[.\-/](\d{2})[.\-/](\d{2})', date)
        add(SB + html.unescape(href), title, f'{m.group(1)}-{m.group(2)}-{m.group(3)}' if m else date.strip(), '소상공인뉴스', series_of(title))

# ── 4) 한국IT산업뉴스(koreaiin.com) — 매체 RSS에서 이름이 실린 기사·칼럼만 고른다
KI = 'https://koreaiin.com'
try:
    h = get(KI + '/?r=s084648&m=news&mod=rss')
    got = 0
    for m in re.finditer(r'<item>(.*?)</item>', h, re.S):
        block = m.group(1)
        def field(name):
            mm = re.search(r'<%s>(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?</%s>' % (name, name), block, re.S)
            # 티스토리 RSS는 &amp;middot; 처럼 한 번 더 감싸 보내므로 두 번 풀어 둔다
            return html.unescape(unesc(mm.group(1))) if mm else ''
        title = re.sub(r'\s*-\s*한국IT산업뉴스\s*$', '', field('title'))
        link = field('link')
        desc = re.sub(r'<[^>]+>', ' ', field('description'))
        if not (title and link):
            continue
        if not any(k in title or k in desc[:400] for k in ['윤성임', '소셜앤비즈', '한국AI융합비즈연구원', '소셜비즈테크']):
            continue
        dm = re.search(r'(\d{1,2}) (\w{3}) (\d{4})', field('pubDate'))
        if dm:
            months = {'Jan':'01','Feb':'02','Mar':'03','Apr':'04','May':'05','Jun':'06','Jul':'07','Aug':'08','Sep':'09','Oct':'10','Nov':'11','Dec':'12'}
            date = '%s-%s-%02d' % (dm.group(3), months.get(dm.group(2), '01'), int(dm.group(1)))
        else:
            dm = re.search(r'(\d{4})-(\d{2})-(\d{2})', field('pubDate'))
            date = '-'.join(dm.groups()) if dm else ''
        add(link, title, date, '한국IT산업뉴스', series_of(title) if title.startswith('[') else ('현장 인터뷰' if '인터뷰' in title else '기사'))
        got += 1
    print('한국IT산업뉴스', got, '건', file=sys.stderr)
except Exception as e:
    print('한국IT산업뉴스 수집 실패', e, file=sys.stderr)

# ── 5) 네이버 블로그 — 공개된 글 중 강의 후기·칼럼만
NB = 'https://rss.blog.naver.com/aceyun88.xml'
try:
    got = 0
    for link, title, date, desc, cats in rss_items(get(NB), '네이버 블로그'):
        series = classify_blog(title)
        if os.environ.get('SNB_NEWS_DEBUG'):
            print('  [블로그]', series or '—', '|', title[:60], file=sys.stderr)
        if not series:
            continue
        add_blog(link, title, date, '네이버 블로그', series, desc)
        got += 1
    print('네이버 블로그', got, '건', file=sys.stderr)
except Exception as e:
    print('네이버 블로그 수집 실패', e, file=sys.stderr)

# ── 6) 티스토리 — 공개된 글 중 강의 후기·칼럼만
TS = 'https://aceyun88.tistory.com/rss'
try:
    got = 0
    for link, title, date, desc, cats in rss_items(get(TS), '티스토리'):
        series = classify_blog(title)
        if not series and any('강의 리뷰' in c for c in cats):
            series = '강의 후기'
        if os.environ.get('SNB_NEWS_DEBUG'):
            print('  [티스토리]', series or '—', '|', title[:60], file=sys.stderr)
        if not series:
            continue
        add_blog(link, title, date, '티스토리', series, desc)
        got += 1
    print('티스토리', got, '건', file=sys.stderr)
except Exception as e:
    print('티스토리 수집 실패', e, file=sys.stderr)

for it in items.values():
    it.pop('_desc', None)

out = sorted(items.values(), key=lambda x: x['date'], reverse=True)
path = os.path.join(ROOT, 'news.json')

# ── 파이낸스투데이 기사 대표 사진 (저작권 사용 허락 받음) — 아직 사진이 없는 기사만, 한 번에 80건까지
def article_image(url):
    try:
        h = get(url)
    except Exception:
        return None
    m = re.search(r'<img[^>]+src="(https?://cdn\.fntoday\.co\.kr/news/photo/20\d{4}/[^"]+)"', h)
    if m: return m.group(1)
    m = re.search(r'property="og:image"\s+content="([^"]+)"', h) or re.search(r'content="([^"]+)"\s+property="og:image"', h)
    return m.group(1) if m else None

done = 0
for it in out:
    if it.get('source') == '파이낸스투데이' and 'image' not in it and done < 80:
        img = article_image(it['url'])
        it['image'] = img or ''
        done += 1
if done: print('기사 사진', done, '건 확인', file=sys.stderr)

io.open(path, 'w', encoding='utf-8').write(json.dumps({'updated': __import__('datetime').date.today().isoformat(), 'items': out}, ensure_ascii=False, indent=1))
print(len(out), 'items →', os.path.abspath(path))
for it in out[:8]:
    print(it['date'], it['source'], it['series'], '|', it['title'][:60])
