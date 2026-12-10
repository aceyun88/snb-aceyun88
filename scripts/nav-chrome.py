#!/usr/bin/env python3
"""상단 메뉴 · 모바일 드로어 · 하단 탭바 — 모든 페이지의 단일 원천.

왜 한 곳에 두나
    index.html(손으로 쓴 한 장)과 build-static-pages.py 가 만드는 하위 페이지 5종,
    articles 2종이 모두 같은 메뉴를 쓴다. 마크업과 CSS 를 여기서만 고치고
    scripts/apply-nav.py 로 모든 페이지에 반영한다(2026-11-30 메뉴·모바일 UX 개편 1단계).

표준 7개(6개는 2026-11-30 확정, 같은 날 2단계에서 PK-PDCA를 묶음 메뉴로)
    소개 · 기관 의뢰(강조) · PK-PDCA(실습·자료실) · AI 업무지시서 · 칼럼·저서 · 강의요청
    2026-12-04 7번째 「실습 자료」(/practice/, 비밀번호로 여는 수강생 전용 — 박사님 결정)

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
NEWSLETTER = '/newsletter/'   # AI 인사이트 뉴스레터 — 네이버 블로그 공개 글을 다시 쓴 정적 아카이브(2026-12-11)
# 메뉴 이름 — 상단은 폭 예산(scripts/check-nav-budget.py)을 위해 짧게, 드로어는 전체 이름(2026-12-11 확정)
NEWSLETTER_TOP = 'AI 뉴스레터'
NEWSLETTER_FULL = 'AI 뉴스레터'
NEWSLETTER_DRAWER = 'AI 뉴스레터 — AI 인사이트 브리핑'
LOCK = ('<svg viewBox="0 0 24 24" width="15" height="15" aria-hidden="true" fill="none" stroke="currentColor" '
        'stroke-width="2.2" stroke-linecap="round" stroke-linejoin="round"><rect x="5" y="11" width="14" height="9" rx="2"/>'
        '<path d="M8 11V8a4 4 0 0 1 8 0v3"/></svg>')

# 2차 목록 — 소개 안에 들어가는 것들(현행 홈의 앵커를 하나도 잃지 않는다)
# (주소, 이름, 위치 키) — 위치 키는 aria-current 표시와, 데이터가 있을 때만 보이는 항목의 id 에 쓴다
INTRO = [
    ('/#expertise', '전문분야', ''),
    ('/#courses', '강의주제', ''),
    ('/#process', '교육방식', ''),
    ('/clients/', '출강 기관·갤러리', 'clients'),
    ('/#events', '강의·행사', 'navEvents'),
    ('/#schedule', '교육일정', ''),
]
# 강사진은 2026-12-07 박사님 결정으로 소개 밖 상단 1단 메뉴(소개 바로 다음)로 올렸다 — 강사 모집과 함께
TEAM = ('/#team', '강사진')
WORKS = [
    ('/books/', '저서', 'books'),
    ('/columns/', '칼럼·뉴스', 'columns'),
    ('/#ainews', 'AI 소식', ''),
    ('/articles/', '아티클', 'articles'),
]

CURRENT_KEYS = {'institutions', 'books', 'columns', 'clients', 'articles', 'practice', 'newsletter'}


def _path(path):
    """지금 페이지가 이 주소인가 — 하위 페이지의 현재 위치 표시."""
    return path.rstrip('/') == '/'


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


def header_html(current=''):
    """상단 띠 — 표준 7개. current 는 institutions·books·columns·clients·articles·practice 중 하나."""
    out = []
    out.append('<!-- NAV:BEGIN — scripts/nav-chrome.py 가 만든다. 이 블록은 직접 고치지 않는다 -->')
    out.append('<header class="topbar no-print">')
    out.append('  <div class="container nav">')
    out.append('    <button class="nav-toggle" id="navToggle" type="button" aria-expanded="false" '
               'aria-controls="drawer" aria-label="메뉴 열기"><span class="nav-toggle-bar" aria-hidden="true"></span></button>')
    out.append('    <a class="logo" href="/"><span class="logo-role">AI융합교육전문가</span><span class="logo-name">윤성임</span></a>')
    out.append('    <nav class="nav-links" aria-label="주요 메뉴">')
    # ① 소개
    out.append('      <details class="ndd"><summary>소개<span class="caret" aria-hidden="true"></span></summary>')
    out.append('        <div class="ndd-panel">')
    for href, label, key in INTRO:
        ident = key if key == 'navEvents' else ''
        hidden = ' hidden' if ident else ''
        cur = ' aria-current="page"' if key and key == current else ''
        out.append('          <a href="%s"%s%s%s>%s</a>' % (href, (' id="%s"' % ident) if ident else '', hidden, cur, label))
    out.append('        </div>')
    out.append('      </details>')
    # ①-2 강사진 — 강사진 소개와 강사 모집(2026-12-07)
    out.append('      ' + _link(*TEAM))
    # ② 기관 의뢰 — 금색 강조
    out.append('      ' + _link('/institutions/', '기관 의뢰', current == 'institutions', 'nav-cta'))
    # ③ PK-PDCA — 브릿지 홈·실습 모드·자료실을 한 묶음으로 (왕초보가 「어디부터」를 묻지 않게)
    out.append('      <details class="ndd"><summary>PK-PDCA<span class="caret" aria-hidden="true"></span></summary>')
    out.append('        <div class="ndd-panel">')
    out.append('          ' + _link(BRIDGE_START, '수강생 실습 모드 — 3분', extra='title="지시서 하나를 골라 빈칸을 채우고 AI에 붙여넣는 3단계"'))
    out.append('          ' + _link(BRIDGE_RES, '자료실 — 가이드·워크북·피클 사례'))
    out.append('          ' + _link(BRIDGE, 'PK-PDCA 브릿지 홈'))
    out.append('        </div>')
    out.append('      </details>')
    # ③-2 실습 자료 — 강의에서 받은 비밀번호로 여는 수강생 전용(2026-12-04)
    out.append('      ' + _link(PRACTICE, '실습 자료' + LOCK, current == 'practice',
                              extra='title="강의 시간에 안내한 비밀번호로 여는 수강생 전용 자료"'))
    # ④ AI 업무지시서
    out.append('      ' + _link(PACK, 'AI 업무지시서', extra='title="AI 업무 지시서 173선 — 프롬프트 팩"'))
    # ⑤ 칼럼·저서
    out.append('      <details class="ndd"><summary>칼럼·저서<span class="caret" aria-hidden="true"></span></summary>')
    out.append('        <div class="ndd-panel">')
    for href, label, key in WORKS:
        cur = ' aria-current="page"' if key and key == current else ''
        out.append('          <a href="%s"%s>%s</a>' % (href, cur, label))
    out.append('        </div>')
    out.append('      </details>')
    # ⑤-2 뉴스레터 — 네이버 블로그 공개 글을 다시 쓴 주간 AI 인사이트 브리핑(2026-12-11)
    out.append('      ' + _link(NEWSLETTER, NEWSLETTER_TOP, current == 'newsletter',
                              extra='title="AI 뉴스레터 — 이번 주 공개 글 17편을 다시 쓴 브리핑"'))
    out.append('    </nav>')
    # ⑥ 강의요청 — 금색 단추
    out.append('    <a class="nav-apply btn btn-gold" href="/#apply">강의요청</a>')
    out.append('    <a class="nav-search" href="/?ask=1#ask" data-open-ask aria-label="검색 — 무엇이 궁금하세요?">'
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
    for href, label, ident in entries:
        cur = ' aria-current="page"' if ident and ident == current else ''
        out.append('          <a href="%s"%s>%s</a>' % (href, cur, label))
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
    out.append('    <details open><summary>소개</summary>')
    out += _sub(INTRO, current)
    out.append('    </details>')
    out.append('    ' + _link(TEAM[0], '강사진 · 강사 모집'))
    out.append('    ' + _link('/institutions/', '기관 의뢰 — 1분 요청서', current == 'institutions', 'drawer-cta'))
    out.append('    <details open><summary>PK-PDCA</summary>')
    out.append('        <div class="drawer-sub">')
    out.append('          ' + _link(BRIDGE_START, '수강생 실습 모드 — 3분'))
    out.append('          ' + _link(BRIDGE_RES, '자료실 — 가이드·워크북·피클 사례'))
    out.append('          ' + _link(BRIDGE, 'PK-PDCA 브릿지 홈'))
    out.append('        </div>')
    out.append('    </details>')
    out.append('    ' + _link(PRACTICE, '실습 자료 — 수강생 전용' + LOCK, current == 'practice'))
    out.append('    ' + _link(PACK, 'AI 업무지시서 173선'))
    out.append('    <details open><summary>칼럼·저서</summary>')
    out += _sub(WORKS, current)
    out.append('    </details>')
    out.append('    ' + _link(NEWSLETTER, NEWSLETTER_DRAWER, current == 'newsletter'))
    out.append('  </div>')
    out.append('  <div class="drawer-foot"><a class="btn btn-gold" href="/#apply">강의요청</a></div>')
    out.append('</aside>')
    return out


ICO = {
    'home': '<path d="M3.5 10.5 12 3.6l8.5 6.9V20a1 1 0 0 1-1 1h-5v-6h-5v6h-5a1 1 0 0 1-1-1z"/>',
    'doc': '<path d="M6 3.5h8l4 4V20a.5.5 0 0 1-.5.5h-11A.5.5 0 0 1 6 20z"/><path d="M14 3.5V8h4"/><path d="M8.5 12.5h7M8.5 16h5"/>',
    'search': '<circle cx="11" cy="11" r="7"/><path d="M16.5 16.5 21 21"/>',
    'org': '<path d="M3.5 20.5h17"/><path d="M5.5 20.5V9l6.5-4 6.5 4v11.5"/><path d="M9.5 20.5v-5h5v5"/>',
    'play': '<path d="M4 4.5h10l5 5v10a.5.5 0 0 1-.5.5h-14a.5.5 0 0 1-.5-.5z"/><path d="M7.5 11.5h7M7.5 15h4.5"/><path d="M8 20.5v-3h5v3"/>',
}


def tabbar_html(current=''):
    def tab(key, href, label, cur, attrs=''):
        return ('  <a href="%s"%s%s><svg viewBox="0 0 24 24" aria-hidden="true" fill="none" stroke="currentColor" '
                'stroke-width="1.9" stroke-linecap="round" stroke-linejoin="round">%s</svg><span>%s</span></a>'
                % (href, ' aria-current="page"' if cur else '', attrs, ICO[key], label))

    out = ['<nav class="tabbar no-print" aria-label="빠른 메뉴">']
    out.append(tab('home', '/', '홈', not current))
    out.append(tab('play', BRIDGE_START, '실습', False, ' title="수강생 실습 모드 — 3분"'))
    out.append(tab('doc', PACK, '지시서', False, ' title="AI 업무지시서 173선"'))
    out.append(tab('search', '/?ask=1#ask', '검색', False, ' data-open-ask'))
    out.append(tab('org', '/institutions/', '기관 의뢰', current == 'institutions'))
    out.append('</nav>')
    return out


SCRIPT = """<script>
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
</script>"""


CSS = """/* ── NAV:CSS:BEGIN  상단 메뉴(표준 7개) · 모바일 드로어 · 하단 탭바
   scripts/nav-chrome.py 가 만든다. 이 블록은 직접 고치지 말고 그 파일을 고친 뒤
   scripts/apply-nav.py 를 돌린다(2026-11-30 메뉴·모바일 UX 개편 1단계). ── */
:root{--sitebar-h:64px;--tabbar-h:56px}
html{scroll-padding-top:calc(var(--sitebar-h) + 6px)}
.skip{position:absolute;left:-9999px;top:0;z-index:120;background:#fff;color:var(--navy);padding:12px 18px;border-radius:0 0 12px 0;font-weight:900}
.skip:focus{left:0}
.topbar{position:sticky;top:0;z-index:60;background:rgba(255,255,255,.94);backdrop-filter:blur(12px);border-bottom:1px solid var(--line);zoom:var(--fzinv,1)}
.topbar > .container{width:min(1260px,94%)}
.topbar .nav{height:var(--sitebar-h);display:flex;align-items:center;gap:14px}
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
.drawer-cta{background:linear-gradient(135deg,#fdf5e4,#fbe9c6);border:1.5px solid #e0b976;color:var(--gold-ink)!important}
.drawer-foot{padding:12px 16px calc(12px + env(safe-area-inset-bottom));border-top:1px solid var(--line)}
.drawer-foot .btn{width:100%;justify-content:center}
/* 하단 탭바 */
.tabbar{display:none;position:fixed;left:0;right:0;bottom:0;z-index:70;background:rgba(255,255,255,.98);border-top:1px solid var(--line);height:calc(var(--tabbar-h) + env(safe-area-inset-bottom));padding-bottom:env(safe-area-inset-bottom);zoom:var(--fzinv,1)}
.tabbar a{flex:1;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:1px;min-height:48px;color:var(--gray);font-size:12px;font-weight:800;letter-spacing:-.02em}
.tabbar a svg{width:22px;height:22px}
.tabbar a[aria-current="page"],.tabbar a:hover{color:var(--navy)}
.tabbar a[aria-current="page"] svg{stroke-width:2.4}
/* 1024~1279px — 메뉴와 로고·단추·검색이 한 줄에 넉넉히 들어가게 한 단계 줄인다(강사진 2026-12-07, 뉴스레터 2026-12-11 · 폭 예산은 scripts/check-nav-budget.py) */
@media(min-width:1024px) and (max-width:1279px){
  .topbar .logo .logo-role{display:none}
  .topbar .nav-links{font-size:15px;gap:1px}
  .topbar .nav-links > a,.topbar .nav-links > details > summary{padding:8px 7px}
  .topbar .nav-apply{padding:8px 14px;font-size:14px}
  .topbar .nav{gap:10px}
}
@media(max-width:1023px){
  :root{--sitebar-h:56px}
  .topbar .nav{gap:10px}
  .topbar .logo{font-size:17px}
  .topbar .logo .logo-role{display:none}
  .topbar .nav-links{display:none}
  .topbar .nav-apply{display:none}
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
