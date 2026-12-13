#!/usr/bin/env python3
"""상단 메뉴 · 모바일 드로어 · 하단 탭바 — 모든 페이지의 단일 원천.

왜 한 곳에 두나
    index.html(손으로 쓴 한 장)과 build-static-pages.py 가 만드는 하위 페이지 4종,
    articles 2종, newsletter(목록·호수·상세)가 모두 같은 메뉴를 쓴다. 마크업과 CSS 를
    여기서만 고치고 scripts/apply-nav.py 로 모든 페이지에 반영한다.

표준 6개 (2026-12-11 퍼널 개편 — 방문자 동선 순서)
    강의 · AI 자료실 · AI 뉴스레터 · 출강·의뢰 · 저서·칼럼 · 소개
    우측: [기관 의뢰](외곽선) [무료 자료 받기](골드) 검색
    모바일 탭바 5개: 홈 · 자료실 · 뉴스레터 · 검색 · 출강 의뢰
    왜 바꿨나 — 예전 8개 메뉴(소개·강사진·기관 의뢰·PK-PDCA·실습 자료·AI 업무지시서·
    칼럼·저서·뉴스레터)는 첫 방문자에게 인지 부하가 컸고, 'AI 업무지시서'라는 말을
    교육생이 모른다. 공개 화면의 이름은 'AI 프롬프트' 하나로 쓴다(2026-12-11 대표님 지시).

원칙
    · 스크립트가 죽어도 메뉴가 열린다 — 2차 목록은 <details> 다.
    · 1023px 아래에서 메뉴를 지우지 않는다 — ☰ 드로어와 하단 탭바로 옮긴다.
    · 외부 스크립트·글꼴을 쓰지 않는다. 아이콘은 인라인 SVG 다.
"""

BRIDGE = 'https://bridge.socialnbiz.com/'
BRIDGE_START = 'https://bridge.socialnbiz.com/start'       # 수강생 실습 모드(3분)
BRIDGE_RES = 'https://bridge.socialnbiz.com/resources'     # 가이드·워크북·피클 사례
PACK = 'https://prompt.socialnbiz.com/'   # 2단계에서 bridge /prompts 로 옮긴다
FORM = 'https://forms.gle/zseFvFP8LaFWBUG29'
PRACTICE = '/practice/'   # 수강생 전용 실습 자료 — 비밀번호로 여는 암호화 페이지(2026-12-04)
NEWSLETTER = '/newsletter/'   # AI 인사이트 뉴스레터 아카이브(2026-12-11)
FREE = '/#free'           # 홈 '무료로 먼저' 띠 — 이메일 한 칸 폼이 있는 자리(2026-12-11)

# 메뉴 이름 — 상단은 폭 예산(scripts/check-nav-budget.py)을 위해 짧게, 드로어는 전체 이름
NEWSLETTER_TOP = 'AI 뉴스레터'
NEWSLETTER_FULL = 'AI 뉴스레터'
NEWSLETTER_DRAWER = 'AI 뉴스레터 — 주간 AI 인사이트 브리핑'
FREE_TOP = '무료 자료 받기'
LOCK = ('<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true" fill="none" stroke="currentColor" '
        'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="11" width="14" height="9" rx="2"/>'
        '<path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>')

# 2차 목록 — (주소, 이름, 위치 키, 새 창 여부)
LECTURE = [
    ('/#courses', '강의 주제 — 15강·8강', ''),
    ('/#process', '교육 방식 — 실습 중심', ''),
    ('/#team', '강사진·강사 모집', ''),
    ('/clients/', '교육 현장·출강 기관', 'clients'),
    ('/columns/', '강의 후기·칼럼', 'columns'),
]
LIBRARY = [
    (PACK, 'AI 프롬프트 173장', '', True),
    ('/practice/', '수강생 실습 자료 (잠금)', 'practice', False),
    (BRIDGE_START, '3분 실습 체크리스트', '', True),
    (BRIDGE_RES, '가이드·워크북·피클 사례', '', True),
    ('/library/', '용어 사전 9종 — 전체 보기', 'library', False),
    ('/ux-ui/', 'UX/UI 디자인 용어', 'ux-ui', False),
    ('/motion/', '모션 그래픽', 'motion', False),
    ('/prompt-builder/', '프롬프트 조립기 10종', 'prompt-builder', False),
    ('/#free', '무료 자료 받기 — 이메일 한 칸', ''),
]
REQUEST = [
    ('/institutions/', '기관 의뢰 — 3트랙', 'institutions', False),
    ('/institutions/#b2g', '공공 수의계약(B2G) 안내', 'institutions', False),
    ('/clients/', '출강 기관·현장', 'clients', False),
    (FORM, '1분 출강 요청서', '', True),
]
WORKS = [
    ('/books/', '저서·공저', 'books', False),
    ('/columns/', '칼럼·뉴스', 'columns', False),
    ('/articles/', '아티클', 'articles', False),
    ('/#ainews', 'AI 소식 — 매일 10건', '', False),
]
INTRO = [
    ('/#career', '경력·학력·전문성', ''),
    ('/#expertise', '교육 철학', ''),
    ('/#clients', '출강 기관·현장', 'clients'),
    (BRIDGE, '무료 AI 도구(PK-PDCA)', '', True),
]

CURRENT_KEYS = {'institutions', 'books', 'columns', 'clients', 'articles', 'practice', 'newsletter', 'thanks', 'ux-ui', 'motion', 'library', 'prompt-builder', 'video-edit', 'work-tools', 'vibe-coding', 'app-features', 'design-styles', 'automation', 'web-animation'}


def _link(href, label, cur=False, cls='', ident='', extra=''):
    parts = ['<a href="%s"' % href]
    if cls:
        parts.append(' class="%s"' % cls)
    if ident:
        parts.append(' id="%s"' % ident)
    if cur:
        parts.append(' aria-current="page"')
    if extra:
        parts.append(' ' + extra)
    parts.append('>%s</a>' % label)
    return ''.join(parts)


def _ext(href):
    return href.startswith('http')


def _dropdown(summary, entries, current, panel_id):
    out = ['      <details class="ndd"><summary>%s<span class="caret" aria-hidden="true"></span></summary>' % summary]
    out.append('        <div class="ndd-panel" id="%s">' % panel_id)
    for href, label, key, *rest in entries:
        ext = rest[0] if rest else _ext(href)
        cur = ' aria-current="page"' if key and key == current else ''
        tail = ' target="_blank" rel="noopener"' if ext else ''
        out.append('          <a href="%s"%s%s>%s</a>' % (href, cur, tail, label))
    out.append('        </div>')
    out.append('      </details>')
    return out


def header_html(current=''):
    """상단 띠 — 표준 6개. current 는 institutions·books·columns·clients·articles·practice·newsletter·thanks 중 하나."""
    out = []
    out.append('<!-- NAV:BEGIN — scripts/nav-chrome.py 가 만든다. 이 블록은 직접 고치지 않는다 -->')
    out.append('<header class="topbar no-print">')
    out.append('  <div class="container nav">')
    out.append('    <button class="nav-toggle" id="navToggle" type="button" aria-expanded="false" '
               'aria-controls="drawer" aria-label="메뉴 열기"><span class="nav-toggle-bar" aria-hidden="true"></span></button>')
    out.append('    <a class="logo" href="/"><span class="logo-role">AI융합교육전문가</span><span class="logo-name">윤성임</span></a>')
    out.append('    <nav class="nav-links" aria-label="주요 메뉴">')
    out += _dropdown('강의', LECTURE, current, 'mn-lecture')
    out += _dropdown('AI 자료실', LIBRARY, current, 'mn-library')
    out.append('      ' + _link(NEWSLETTER, NEWSLETTER_TOP, current == 'newsletter',
                                 extra='title="AI 뉴스레터 — 이번 주 AI 소식을 한 통으로"'))
    out += _dropdown('출강·의뢰', REQUEST, current, 'mn-request')
    out += _dropdown('저서·칼럼', WORKS, current, 'mn-works')
    out += _dropdown('소개', INTRO, current, 'mn-intro')
    out.append('    </nav>')
    out.append('    <a class="nav-cta" href="/institutions/"%s>기관 의뢰</a>'
               % (' aria-current="page"' if current == 'institutions' else ''))
    out.append('    <a class="nav-apply btn btn-gold" href="%s">%s</a>' % (FREE, FREE_TOP))
    out.append('    <a class="nav-search" href="/?ask=1#ask" data-open-ask aria-label="검색 — 무엇이 궁금하세요?" '
               'title="검색">'
               '<svg viewBox="0 0 24 24" width="21" height="21" aria-hidden="true" fill="none" stroke="currentColor" '
               'stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M16.5 16.5 21 21"/></svg></a>')
    out.append('  </div>')
    out.append('</header>')
    out += drawer_html(current)
    out += tabbar_html(current)
    out.append(SCRIPT)
    out.append('<!-- NAV:END -->')
    return '\n'.join(out)


def _sub(entries, current):
    out = ['        <div class="drawer-sub">']
    for href, label, ident, *rest in entries:
        ext = rest[0] if rest else _ext(href)
        cur = ' aria-current="page"' if ident and ident == current else ''
        tail = ' target="_blank" rel="noopener"' if ext else ''
        out.append('          <a href="%s"%s%s>%s</a>' % (href, cur, tail, label))
    out.append('        </div>')
    return out


def drawer_html(current=''):
    out = []
    out.append('<div class="scrim no-print" id="drawerScrim" aria-hidden="true"></div>')
    out.append('<aside class="drawer no-print" id="drawer" aria-label="전체 메뉴" aria-hidden="true">')
    out.append('  <div class="drawer-head"><span class="drawer-title">전체 메뉴</span>'
               '<button type="button" class="drawer-close" id="drawerClose" aria-label="메뉴 닫기">✕</button></div>')
    out.append('  <div class="drawer-body">')
    out.append('    <a class="drawer-search" href="/?ask=1#ask" data-open-ask>'
               '<svg viewBox="0 0 24 24" width="19" height="19" aria-hidden="true" fill="none" stroke="currentColor" '
               'stroke-width="2.2" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M16.5 16.5 21 21"/></svg>'
               ' 무엇이 궁금하세요?</a>')
    out.append('    ' + _link('/', '홈', not current))
    out.append('    <details open><summary>강의</summary>')
    out += _sub(LECTURE, current)
    out.append('    </details>')
    out.append('    <details open><summary>AI 자료실 — 무료</summary>')
    out += _sub(LIBRARY, current)
    out.append('    </details>')
    out.append('    ' + _link(NEWSLETTER, NEWSLETTER_DRAWER, current == 'newsletter'))
    out.append('    <details open><summary>출강·의뢰</summary>')
    out += _sub(REQUEST, current)
    out.append('    </details>')
    out.append('    <details open><summary>저서·칼럼</summary>')
    out += _sub(WORKS, current)
    out.append('    </details>')
    out.append('    <details open><summary>소개</summary>')
    out += _sub(INTRO, current)
    out.append('    </details>')
    out.append('  </div>')
    out.append('  <div class="drawer-foot"><a class="btn btn-gold" href="%s">무료 자료 받기 — 이메일 한 칸</a></div>' % FREE)
    out.append('</aside>')
    return out


def lead_form(location, label='자료 받기', agree=True):
    """무료 자료 폼 — 사이트 어디에서나 같은 이름(snb-lead)을 쓴다. Netlify 가 이름으로 묶는다."""
    out = ['<form name="snb-lead" method="POST" action="/thanks/" data-netlify="true" '
           'netlify-honeypot="bot-field" class="lead-inline" data-form-location="%s" '
           'aria-label="무료 자료 받기">' % location]
    out.append('  <input type="hidden" name="form-name" value="snb-lead" />')
    out.append('  <p class="sr-only"><label>이 칸은 비워 두십시오 <input name="bot-field" /></label></p>')
    out.append('  <label>이메일 (Email) <input type="email" name="email" required autocomplete="email" placeholder="name@example.com" /></label>')
    out.append('  <button class="btn btn-gold" type="submit">%s</button>' % label)
    if agree:
        out.append('  <label class="agree" style="flex:1 1 100%;font-size:14.5px;line-height:1.6;margin:4px 0 0"><input type="checkbox" name="agree" required value="yes" style="width:17px;height:17px" /> '
                   '뉴스레터와 새 자료 안내를 이메일로 받는 데 동의합니다. 언제든 수신을 거부할 수 있습니다.</label>')
    out.append('</form>')
    return '\n'.join(out)


def endcap(location, title='이 글에서 쓴 프롬프트를 한 파일로 받으십시오',
           note='AI 프롬프트 173장 모음과 도구별 치트시트 4장을 이메일 한 칸으로 보내 드립니다. ', form=True):
    """글 말미 공통 전환 상자 — 뉴스레터·칼럼·저서·기관 페이지·아티클 모든 글 끝에 같은 모양.

    form=False 는 그 페이지에 이미 같은 폼이 있을 때다(뉴스레터 호수·상세). 한 페이지에 같은
    이름의 폼을 두 번 두지 않으려고 단추로 그 자리(#subscribe)를 가리킨다.
    """
    if form:
        body = lead_form(location)
    else:
        body = ('<p class="alt" style="margin:0 0 10px"><a class="btn btn-gold" href="#subscribe">'
                '무료 자료 받기 — 이메일 한 칸</a></p>')
    return '''    <aside class="endcap" data-form-location="%s">
      <p class="kick">다음 한 걸음</p>
      <h2>%s</h2>
      <p>%s</p>
      %s
      <p class="alt">기관 교육이 필요하십니까? <a href="/institutions/">1분 출강 요청서</a> · 전화 <a href="tel:01027775004">010-2777-5004</a></p>
      <p class="fine">자료는 신청 다음 화면에서 바로 내려받습니다. 이메일은 자료 발송과 새 자료·뉴스레터 안내에만 쓰며, <a href="/privacy">개인정보처리방침</a>에 따라 처리합니다.</p>
    </aside>
''' % (location, title, note, body)


ICO = {
    'home': '<path d="M3.5 10.5 12 3.6l8.5 6.9V20a1 1 0 0 1-1 1h-5v-6h-5v6h-5a1 1 0 0 1-1-1z"/>',
    'doc': '<path d="M6 3.5h8l4 4V20a.5.5 0 0 1-.5.5h-11A.5.5 0 0 1 6 20z"/><path d="M14 3.5V8h4"/><path d="M8.5 12.5h7M8.5 16h5"/>',
    'search': '<circle cx="11" cy="11" r="7"/><path d="M16.5 16.5 21 21"/>',
    'org': '<path d="M3.5 20.5h17"/><path d="M5.5 20.5V9l6.5-4 6.5 4v11.5"/><path d="M9.5 20.5v-5h5v5"/>',
    'mail': '<rect x="3" y="5.5" width="18" height="13" rx="2.5"/><path d="m3.6 7 8.4 6 8.4-6"/>',
}


def tabbar_html(current=''):
    def tab(key, href, label, cur, attrs=''):
        return ('  <a href="%s"%s%s><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" '
                'stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">%s</svg><span>%s</span></a>'
                % (href, ' aria-current="page"' if cur else '', attrs, ICO[key], label))

    out = ['<nav class="tabbar no-print" aria-label="빠른 메뉴">']
    out.append(tab('home', '/', '홈', not current))
    out.append(tab('doc', '/#free', '자료실', False, ' title="AI 자료실 — 무료 프롬프트 173장·치트시트·용어"'))
    out.append(tab('mail', NEWSLETTER, '뉴스레터', current == 'newsletter'))
    out.append(tab('search', '/?ask=1#ask', '검색', False, ' data-open-ask'))
    out.append(tab('org', '/institutions/', '출강 의뢰', current == 'institutions'))
    out.append('</nav>')
    return out


# 측정 훅 — GA4 측정 ID 하나만 넣으면 켜진다. 아이디를 지어 넣지 않는다(2026-12-11)
SCRIPT = r"""<script>
/* 메뉴 드로어 — 2차 목록은 <details> 라 스크립트가 죽어도 펼쳐진다. 여기서는 열기·닫기·포커스만 맡는다 */
(function(){
  var body = document.body, tgl = document.getElementById('navToggle'), dr = document.getElementById('drawer');
  if(!tgl || !dr) return;
  var sc = document.getElementById('drawerScrim'), cl = document.getElementById('drawerClose'), last = null;
  function set(on){
    body.dataset.drawer = on ? 'open' : 'closed';
    tgl.setAttribute('aria-expanded', on ? 'true' : 'false');
    tgl.setAttribute('aria-label', on ? '메뉴 닫기' : '메뉴 열기');
    dr.setAttribute('aria-hidden', on ? 'false' : 'true');
    if(on){ last = document.activeElement; var f = dr.querySelector('a, button'); if(f) f.focus(); }
    else if(last && last.focus && last !== body){ last.focus(); }
  }
  tgl.onclick = function(){ set(body.dataset.drawer !== 'open'); };
  if(cl) cl.onclick = function(){ set(false); };
  if(sc) sc.onclick = function(){ set(false); };
  dr.onclick = function(e){ if(e.target.closest('a')) set(false); };
  document.addEventListener('keydown', function(e){
    if(e.key === 'Escape'){
      if(body.dataset.drawer === 'open'){ set(false); return; }
      var o = document.querySelectorAll('.topbar details[open]');
      for(var i = 0; i < o.length; i++) o[i].removeAttribute('open');
      return;
    }
    /* 포커스가 드로어 밖으로 새지 않게 */
    if(e.key === 'Tab' && body.dataset.drawer === 'open'){
      var f = dr.querySelectorAll('a, button, summary, [tabindex]:not([tabindex="-1"])');
      if(!f.length) return;
      var first = f[0], lastEl = f[f.length - 1];
      if(e.shiftKey && document.activeElement === first){ e.preventDefault(); lastEl.focus(); }
      else if(!e.shiftKey && document.activeElement === lastEl){ e.preventDefault(); first.focus(); }
    }
  });
  /* 바깥을 누르면 위 메뉴(2차 목록)를 접는다 */
  document.addEventListener('click', function(e){
    if(!e.target.closest) return;
    if(e.target.closest('.topbar .ndd')) return;
    var o = document.querySelectorAll('.topbar .ndd[open]');
    for(var i = 0; i < o.length; i++) o[i].removeAttribute('open');
  });
  /* 드로어를 연 채 화면을 넓히면(태블릿 가로·창 최대화) 스크림이 남지 않게 닫는다 */
  window.addEventListener('resize', function(){
    if(window.innerWidth >= 1024 && body.dataset.drawer === 'open') set(false);
  });
})();

/* ── 측정 훅 (GA4) ─────────────────────────────────────────────────────────
   지금은 SNB_GA4 가 비어 있으므로 외부 스크립트를 부르지 않는다. 사이트에는
   아무 것도 전송되지 않고, 아래 이벤트는 dataLayer 에만 쌓인다(부작용 없음).
   나중에 GA4 속성의 측정 ID(G-로 시작하는 값)를 받으면 이 줄의 따옴표 안에
   그대로 넣기만 하면 켜진다. netlify.toml 의 CSP 도 이미 열어 두었다.
   이벤트 4개: lead_submit(무료 자료 폼) · apply_click(출강 요청서) ·
              outbound_click(프롬프트·브릿지·블로그로 나감) · read_75(글 75% 스크롤) */
(function(){
  var SNB_GA4 = '';   /* ← 예: 'G-XXXXXXXXXX' — 비워 두면 아무 것도 전송하지 않는다 */
  window.dataLayer = window.dataLayer || [];
  function gtag(){ window.dataLayer.push(arguments); }
  window.snbTrack = gtag;
  if(SNB_GA4){
    var s = document.createElement('script');
    s.async = true;
    s.src = 'https://www.googletagmanager.com/gtag/js?id=' + encodeURIComponent(SNB_GA4);
    document.head.appendChild(s);
    gtag('js', new Date());
    gtag('config', SNB_GA4, { anonymize_ip: true });
  }
  function where(el){
    var box = el.closest('[data-form-location], section, aside');
    return (box && box.getAttribute('data-form-location')) || (box && (box.id || '')) || 'page';
  }
  document.addEventListener('click', function(e){
    var a = e.target.closest ? e.target.closest('a') : null;
    if(!a) return;
    var h = a.getAttribute('href') || '';
    if(/forms\.gle|docs\.google\.com\/forms/.test(h)){
      gtag('event', 'apply_click', { link_url: a.href, section: where(a) });
    } else if(/^(https?:)?\/\/(prompt|bridge)\.socialnbiz\.com|^https?:\/\/blog\.naver\.com/.test(h)){
      gtag('event', 'outbound_click', { link_url: a.href });
    }
  }, true);
  document.addEventListener('submit', function(e){
    var f = e.target;
    if(f && f.getAttribute && f.getAttribute('name') === 'snb-lead'){
      gtag('event', 'lead_submit', { form_location: f.getAttribute('data-form-location') || 'page' });
    }
  }, true);
  /* 글 75% 지점 — 한 번만 */
  var done = false;
  function chk(){
    if(done) return;
    var d = document.documentElement;
    var seen = (window.scrollY + window.innerHeight) / d.scrollHeight;
    if(seen >= 0.75){ done = true; gtag('event', 'read_75', { page: location.pathname }); window.removeEventListener('scroll', chk); }
  }
  window.addEventListener('scroll', chk, { passive: true });
})();
</script>"""


CSS = """/* ── NAV:CSS:BEGIN  상단 메뉴(표준 6개) · 모바일 드로어 · 하단 탭바
   scripts/nav-chrome.py 가 만든다. 이 블록은 직접 고치지 말고 그 파일을 고친 뒤
   scripts/apply-nav.py 를 돌린다(2026-12-11 퍼널 개편 — 표준 6개 메뉴). ── */
:root{--sitebar-h:64px;--tabbar-h:56px}
html{scroll-padding-top:calc(var(--sitebar-h) + 6px)}
.skip{position:absolute;left:-9999px;top:0;z-index:120;background:#fff;color:var(--navy);padding:12px 18px;border-radius:0 0 12px 0;font-weight:900}
.skip:focus{left:0}
.topbar{position:sticky;top:0;z-index:60;background:rgba(255,255,255,.94);backdrop-filter:blur(12px);border-bottom:1px solid var(--line);zoom:var(--fzinv,1)}
.topbar > .container{width:min(1260px,94%)}
.topbar .nav{height:var(--sitebar-h);display:flex;align-items:center;gap:12px}
.topbar .logo{display:inline-flex;align-items:baseline;gap:7px;font-weight:900;color:var(--navy);font-size:19px;letter-spacing:-.04em;white-space:nowrap;flex:none}
.topbar .logo .logo-role{font-size:13px;font-weight:800;color:var(--gray);letter-spacing:0}
.topbar .logo .logo-name{color:var(--gold)}
.topbar .nav-links{display:flex;flex:1;justify-content:center;align-items:center;gap:1px;min-width:0;font-size:16.5px;color:var(--navy);font-weight:800;letter-spacing:-.015em}
.topbar .nav-links > a,.topbar .nav-links > details > summary{display:inline-flex;align-items:center;gap:6px;padding:9px 11px;border-radius:999px;white-space:nowrap;cursor:pointer;line-height:1.2;min-height:42px}
.topbar .nav-links > details > summary{list-style:none}
.topbar .nav-links > details > summary::-webkit-details-marker{display:none}
.topbar .nav-links > a:hover,.topbar .nav-links > details > summary:hover,.topbar .nav-links > details[open] > summary{background:#EEF3F8;color:var(--blue)}
.topbar .nav-links > a[aria-current="page"]{background:#EEF3F8;color:var(--blue)}
.topbar .nav-links .caret{width:7px;height:7px;border-right:2px solid currentColor;border-bottom:2px solid currentColor;transform:translateY(-2px) rotate(45deg);transition:transform .18s ease}
.topbar .nav-links details[open] .caret{transform:translateY(1px) rotate(-135deg)}
.topbar .ndd{position:relative}
.topbar .ndd-panel{position:absolute;top:calc(100% + 8px);left:0;min-width:250px;display:flex;flex-direction:column;gap:2px;background:#fff;border:1px solid var(--line);border-radius:18px;box-shadow:0 20px 44px rgba(6,27,58,.18);padding:8px;z-index:61}
.topbar .ndd-panel a{display:flex;align-items:center;min-height:44px;padding:10px 14px;border-radius:12px;font-size:15.5px;font-weight:800;color:var(--navy);white-space:nowrap}
.topbar .ndd-panel a:hover{background:var(--light);color:var(--blue)}
.topbar .ndd-panel a[aria-current="page"]{background:#EEF3F8;color:var(--blue)}
.topbar .nav-cta{padding:10px 15px;font-size:15px;white-space:nowrap;flex:none;border:1.6px solid var(--line);border-radius:999px;color:var(--navy);font-weight:800}
.topbar .nav-cta:hover,.topbar .nav-cta[aria-current="page"]{border-color:var(--gold);color:var(--gold-ink);background:#fffaf1}
.topbar .nav-apply{padding:11px 17px;font-size:15px;white-space:nowrap;flex:none}
.topbar .nav-search{display:inline-flex;align-items:center;justify-content:center;flex:none;width:44px;height:44px;border-radius:999px;border:1.5px solid var(--line);color:var(--navy);background:#fff}
.topbar .nav-search:hover{background:var(--light);border-color:var(--gold);color:var(--gold-ink)}
.nav-toggle{display:none;align-items:center;justify-content:center;width:44px;height:44px;flex:none;border:1.5px solid var(--line);border-radius:12px;background:#fff;cursor:pointer;padding:0}
.nav-toggle-bar,.nav-toggle-bar::before,.nav-toggle-bar::after{display:block;width:20px;height:2.4px;border-radius:2px;background:var(--navy)}
.nav-toggle-bar{position:relative}
.nav-toggle-bar::before,.nav-toggle-bar::after{content:'';position:absolute;left:0}
.nav-toggle-bar::before{top:-6.5px}
.nav-toggle-bar::after{top:6.5px}
body[data-drawer="open"] .nav-toggle-bar{background:transparent}
body[data-drawer="open"] .nav-toggle-bar::before{transform:translateY(6.5px) rotate(45deg)}
body[data-drawer="open"] .nav-toggle-bar::after{transform:translateY(-6.5px) rotate(-45deg)}
/* 드로어 */
.scrim{display:none;position:fixed;inset:0;background:rgba(6,27,58,.45);z-index:90;zoom:var(--fzinv,1)}
body[data-drawer="open"] .scrim{display:block}
.drawer{position:fixed;top:0;left:0;bottom:0;width:min(340px,88vw);z-index:95;display:flex;flex-direction:column;background:#fff;box-shadow:0 0 44px rgba(6,27,58,.34);transform:translateX(-102%);transition:transform .22s ease;zoom:var(--fzinv,1)}
body[data-drawer="open"] .drawer{transform:none}
body[data-drawer="open"]{overflow:hidden}
.drawer-head{display:flex;align-items:center;justify-content:space-between;gap:10px;padding:14px 16px;border-bottom:1px solid var(--line)}
.drawer-title{font-weight:900;color:var(--navy);font-size:17px}
.drawer-close{width:44px;height:44px;border:1.5px solid var(--line);border-radius:12px;background:#fff;color:var(--navy);font-size:17px;font-weight:900;cursor:pointer;line-height:1}
.drawer-body{flex:1;overflow-y:auto;padding:10px 12px 16px;display:flex;flex-direction:column;gap:2px}
.drawer-body > a,.drawer-body > details > summary{display:flex;align-items:center;gap:8px;min-height:48px;padding:10px 12px;border-radius:12px;font-size:16.5px;font-weight:800;color:var(--navy);cursor:pointer;list-style:none}
.drawer-body > details > summary::-webkit-details-marker{display:none}
.drawer-body > details > summary::after{content:'▾';margin-left:auto;color:var(--gray);font-size:14px}
.drawer-body > details[open] > summary::after{content:'▴'}
.drawer-body > a:hover,.drawer-body > details > summary:hover{background:var(--light)}
.drawer-body > a[aria-current="page"]{background:#EEF3F8;color:var(--blue)}
.drawer-sub{display:flex;flex-direction:column;padding:2px 0 6px 10px;border-left:2px solid var(--line);margin:0 0 6px 14px}
.drawer-sub a{display:flex;align-items:center;min-height:44px;padding:8px 12px;border-radius:10px;font-size:15.5px;font-weight:700;color:#344054}
.drawer-sub a:hover{background:var(--light);color:var(--blue)}
.drawer-sub a[aria-current="page"]{color:var(--blue);font-weight:900}
.drawer-search{margin:2px 0 8px;background:var(--light);border:1px solid var(--line);color:var(--navy)!important}
.drawer-foot{padding:12px 16px calc(12px + env(safe-area-inset-bottom));border-top:1px solid var(--line)}
.drawer-foot .btn{width:100%;justify-content:center;font-size:15.5px}
/* 하단 탭바 */
.tabbar{display:none;position:fixed;left:0;right:0;bottom:0;z-index:70;background:rgba(255,255,255,.98);border-top:1px solid var(--line);height:calc(var(--tabbar-h) + env(safe-area-inset-bottom));padding-bottom:env(safe-area-inset-bottom);zoom:var(--fzinv,1)}
.tabbar a{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1px;min-height:48px;color:var(--gray);font-size:12px;font-weight:800;letter-spacing:-.02em}
.tabbar a svg{width:22px;height:22px}
.tabbar a[aria-current="page"],.tabbar a:hover{color:var(--navy)}
.tabbar a[aria-current="page"] svg{stroke-width:2.4}
/* 1024~1279px — 메뉴·단추·검색이 한 줄에 넉넉히 들어가게 한 단계 줄인다(폭 예산은 scripts/check-nav-budget.py) */
@media(min-width:1024px) and (max-width:1279px){
  .topbar .logo .logo-role{display:none}
  .topbar .nav-links{font-size:15px;gap:1px}
  .topbar .nav-links > a,.topbar .nav-links > details > summary{padding:8px 7px}
  .topbar .nav-apply{padding:8px 13px;font-size:14px}
  .topbar .nav-cta{padding:8px 12px;font-size:14px}
  .topbar .nav{gap:9px}
}
@media(max-width:1023px){
  :root{--sitebar-h:56px}
  .topbar .nav{gap:10px}
  .topbar .logo{font-size:17px}
  .topbar .logo .logo-role{display:none}
  .topbar .nav-links{display:none}
  .topbar .nav-apply,.topbar .nav-cta{display:none}
  .nav-toggle{display:inline-flex}
  .tabbar{display:flex}
  body{padding-bottom:calc(var(--tabbar-h) + env(safe-area-inset-bottom))}
  /* 떠 있는 단추·질문창이 탭바에 가리지 않게 */
  .ask-fab{bottom:calc(var(--tabbar-h) + env(safe-area-inset-bottom) + 12px)!important}
  .floating{bottom:calc(var(--tabbar-h) + env(safe-area-inset-bottom) + 76px)!important}
  .ask-panel{bottom:calc(var(--tabbar-h) + env(safe-area-inset-bottom) + 70px)!important}
}
@media(min-width:1024px){ .nav-toggle{display:none} .drawer,.scrim{display:none} }
@media(prefers-reduced-motion:reduce){.drawer{transition:none}.topbar .nav-links .caret{transition:none}}
@media print{.topbar,.drawer,.scrim,.tabbar,.nav-toggle{display:none!important}}
/* ── NAV:CSS:END ── */"""


# ── 전환 부품 CSS — 무료 자료 띠 · 이메일 한 칸 폼 · 글 말미 CTA ─────────────
# index.html 의 <style> 과 assets/static.css 양쪽에 같은 블록으로 들어간다(apply-nav.py).
LEAD_CSS = """/* ── LEAD:CSS:BEGIN  무료 자료 띠(freestrip) · 이메일 폼(lead-form) · 글 말미 전환 상자(endcap)
   scripts/nav-chrome.py 가 만든다. 이 블록은 직접 고치지 말고 그 파일을 고친 뒤
   scripts/apply-nav.py 를 돌린다(2026-12-11 퍼널 개편 P0). ── */
.kick{display:inline-block;margin:0 0 14px;padding:6px 14px;border-radius:999px;font-size:13.5px;font-weight:800;letter-spacing:.04em;color:var(--gold-ink);background:rgba(201,146,46,.12)}
.freestrip{padding:46px 0 34px;background:linear-gradient(180deg,#fff,#f6f8fb);border-bottom:1px solid var(--line)}
.freestrip h2{font-size:clamp(23px,3vw,31px);letter-spacing:-.03em;margin:0 0 6px;color:var(--navy);line-height:1.32;word-break:keep-all}
.freestrip .sub{margin:0 0 24px;color:#4a5568;font-size:16.5px;line-height:1.75;word-break:keep-all}
.free3{list-style:none;display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin:0 0 20px;padding:0}
.free3 li{display:flex;flex-direction:column;background:#fff;border:1.5px solid var(--line);border-radius:18px;padding:22px 20px;transition:transform .2s,border-color .2s,box-shadow .2s}
.free3 li:hover{transform:translateY(-3px);box-shadow:0 14px 30px rgba(6,27,58,.09);border-color:rgba(201,146,46,.5)}
.free3 b{display:block;font-size:19.5px;margin-bottom:7px;color:var(--navy);line-height:1.38}
.free3 span{display:block;font-size:15.5px;color:var(--gray);margin-bottom:14px;line-height:1.65}
.free3 .go{margin-top:auto;font-weight:900;color:var(--gold-ink);font-size:16.5px;line-height:1.5}
.free3 .go-row .go{margin-top:0}
.free3 .go:hover{text-decoration:underline}
.free3 .go + .go{margin-top:6px}
.lead-form{display:flex;flex-wrap:wrap;gap:12px;align-items:flex-end;background:#fff;border:1.5px solid var(--line);border-radius:20px;padding:16px 18px;max-width:760px}
.lead-form .lf-field{flex:1 1 220px;min-width:0;display:flex;flex-direction:column;gap:5px}
.lead-form label{font-size:14.5px;font-weight:800;color:#40506b}
.lead-form input[type=email],.lead-form input[type=text],.lead-form select{font:inherit;font-size:16.5px;padding:12px 14px;border:1.5px solid #cfd6e2;border-radius:12px;background:#fff;color:inherit;width:100%}
.lead-form input:focus,.lead-form select:focus{outline:3px solid rgba(201,146,46,.28);border-color:var(--gold);outline-offset:1px}
.lead-form .agree{flex:1 1 100%;display:flex;gap:8px;align-items:flex-start;font-size:14.5px;color:#40506b;font-weight:600;line-height:1.6}
.lead-form .agree input{margin-top:3px;flex:none;width:18px;height:18px}
.lead-form .btn{flex:none}
.lead-inline{display:flex;gap:10px;flex-wrap:wrap;align-items:center;background:#fff;border:1.5px solid var(--line);border-radius:999px;padding:8px 8px 8px 18px;max-width:620px}
.lead-inline label{flex:1 1 200px;min-width:150px;display:flex;align-items:center;gap:8px;font-size:15px;color:#40506b;font-weight:700}
.lead-inline input[type=email]{border:0;outline:0;font:inherit;font-size:16.5px;padding:10px 0;flex:1;min-width:120px;background:transparent;color:var(--text)}
.lead-inline .btn{padding:13px 22px;font-size:16.5px;white-space:nowrap}
.fine{font-size:14.5px;color:#4a5568;margin:12px 0 0;line-height:1.7}
.sr-only{position:absolute;width:1px;height:1px;padding:0;margin:-1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap;border:0}
/* 버튼 기본 — 하위 페이지(assets/static.css)에는 .btn 규칙이 없어 글자만 보이던 문제를 고쳤다(2026-12-11) */
.btn{display:inline-flex;align-items:center;justify-content:center;gap:8px;border:0;border-radius:999px;padding:14px 22px;font:inherit;font-size:16.5px;font-weight:900;line-height:1.35;text-align:center;cursor:pointer;transition:transform .18s ease,box-shadow .18s ease,background-color .18s ease}
.btn-gold{background:linear-gradient(135deg,#d6a042,#b77c1e);color:#fff;box-shadow:0 8px 18px rgba(201,146,46,.25)}
.btn-gold:hover{transform:translateY(-2px);box-shadow:0 10px 24px rgba(201,146,46,.32);color:#fff}
.btn-outline{background:#fff;color:var(--navy);border:1.5px solid var(--line)}
.btn-outline:hover{transform:translateY(-2px);border-color:var(--gold);box-shadow:0 8px 18px rgba(6,27,58,.12)}
.btn:focus-visible,.btn-outline:focus-visible{outline:3px solid #8a6414;outline-offset:2px}
.free3 .go-row{display:flex;flex-wrap:wrap;gap:6px 18px;margin-top:auto}
/* 글 말미 전환 상자 — 모든 글 끝에서 같은 자리, 같은 문구 */
.endcap{background:#fff;border:1.5px solid var(--line);border-top:4px solid var(--gold);border-radius:22px;padding:34px 36px;margin:56px auto 72px;max-width:min(1120px,92%)}
.container .endcap{margin-left:0;margin-right:0;max-width:none}
.endcap h2{font-size:clamp(23px,2.7vw,29px);margin:0 0 10px;letter-spacing:-.03em;color:var(--navy);line-height:1.38;word-break:keep-all}
.endcap p{color:#4a5568;margin:0 0 18px;font-size:16.5px;line-height:1.75;word-break:keep-all}
.endcap .alt{font-size:16px;margin:18px 0 0;color:var(--text)}
.endcap .alt a{font-weight:900;color:var(--gold-ink);text-decoration:underline}
.endcap .alt a.btn{color:#fff;text-decoration:none}
@media(max-width:860px){
  .free3{grid-template-columns:1fr}
  .endcap{padding:26px 20px;margin:40px 0 56px}
  .lead-form{padding:14px 14px;border-radius:18px}
  .lead-form .btn{width:100%;justify-content:center}
  .lead-inline{border-radius:18px;padding:14px}
  .lead-inline .btn{width:100%;justify-content:center}
}
/* 자료 신청 감사 페이지(/thanks/) */
.thanks-hero{padding:44px 0 8px}
.thanks-hero h1{font-size:clamp(26px,3.6vw,38px);letter-spacing:-.03em;margin:0 0 10px;color:var(--navy);line-height:1.3;word-break:keep-all}
.thanks-hero p{margin:0 0 6px;color:#4a5568;font-size:17px;line-height:1.8;word-break:keep-all}
.dl-list{list-style:none;display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:14px;padding:0;margin:8px 0 0}
.dl-list a{display:flex;flex-direction:column;gap:4px;background:#fff;border:1.5px solid var(--line);border-radius:16px;padding:18px 18px;color:var(--navy);transition:transform .15s,border-color .15s,box-shadow .15s}
.dl-list a:hover{transform:translateY(-2px);border-color:rgba(201,146,46,.55);box-shadow:0 10px 24px rgba(6,27,58,.09)}
.dl-list b{font-size:17.5px;font-weight:900;line-height:1.45}
.dl-list small{font-size:15px;color:#4a5568;line-height:1.6}
.dl-list .dl-go{margin-top:8px;font-weight:900;color:var(--gold-ink);font-size:16px}
.tool-table{width:100%;border-collapse:collapse;font-size:16px;margin:6px 0 0}
.tool-table th,.tool-table td{border:1px solid #d8dee8;padding:11px 13px;text-align:left;vertical-align:top;line-height:1.7}
.tool-table th{background:var(--light);color:var(--navy);font-weight:900}
.tool-table td b{color:var(--navy)}
.thanks-steps{font-size:16.5px;line-height:1.85;padding-left:22px;margin:6px 0 0;color:#243047;word-break:keep-all}
.thanks-steps li{margin:0 0 10px}
.thanks-steps a{color:var(--blue);font-weight:900;text-decoration:underline}
.codebox{background:#fff;border:1.5px solid #d8dee8;border-radius:14px;padding:16px 18px;margin:14px 0 0}
.codebox b{display:block;font-size:15px;color:var(--navy);margin-bottom:8px}
.codebox code{display:block;white-space:pre-wrap;font-size:15px;line-height:1.75;color:#243047;font-family:inherit}
@media(max-width:640px){.tool-table{font-size:15px}.tool-table th,.tool-table td{padding:9px 10px}.thanks-steps{font-size:16px}}
/* ── LEAD:CSS:END ── */"""
