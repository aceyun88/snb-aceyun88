# 바이브 코딩 용어 사전의 작은 그림 도식 견본(HTML+CSS) — slug 로 vibe_data 의 용어와 짝을 짓는다
"""견본은 코딩 개념을 상자·화살표·터미널 창 같은 작은 도식으로 보여 준다.

    · 클래스·키프레임 이름은 모두 vb 로 시작하고 .dm 아래로만 한정한다(EXTRA_CSS).
    · 문자열 서식(%)을 쓰지 않는다 — 폭 80% 같은 CSS 값을 그대로 적기 위해서다.
    · 주소·이름·값은 모두 가상 예시다(.example 주소, •••• 로 가린 값).
"""


def V(*p):
    """견본 한 개의 바깥 틀(세로 쌓기)."""
    return '<div class="vb">' + ''.join(p) + '</div>'


def R(*p):
    """가로 한 줄."""
    return '<div class="vb-r">' + ''.join(p) + '</div>'


def C(*p):
    """세로 묶음."""
    return '<div class="vb-c">' + ''.join(p) + '</div>'


def B(t, k=''):
    """상자. k: dk(남색) gd(금색) gn(초록) rd(빨강) ds(점선)."""
    return '<span class="vb-box ' + k + '">' + t + '</span>'


def A(t='→'):
    """화살표."""
    return '<i class="vb-ar">' + t + '</i>'


def CH(t, k=''):
    """칩(둥근 딱지)."""
    return '<span class="vb-chip ' + k + '">' + t + '</span>'


def CAP(t):
    """아래 한 줄 설명."""
    return '<span class="vb-cap">' + t + '</span>'


def T(*lines):
    """터미널 창(검은 바탕, 고정폭)."""
    return '<span class="vb-term">' + ''.join('<span>' + x + '</span>' for x in lines) + '</span>'


def K(*lines):
    """코드 줄(밝은 바탕, 고정폭)."""
    return '<span class="vb-code">' + ''.join('<span>' + x + '</span>' for x in lines) + '</span>'


def URL(t):
    """주소창."""
    return '<span class="vb-url">' + t + '</span>'


def CYL(t, k=''):
    """원통(데이터베이스)."""
    return '<span class="vb-cyl ' + k + '">' + t + '</span>'


def WIN(t, k='', style=''):
    """화면 틀(브라우저 창)."""
    return '<span class="vb-win ' + k + '"' + (' style="' + style + '"' if style else '') + '><i class="vb-wb"></i><span class="vb-wd">' + t + '</span></span>'


def BTN(t, k=''):
    """버튼 모양."""
    return '<span class="vb-btn ' + k + '">' + t + '</span>'


def MT(w, k=''):
    """채워지는 막대. w: 폭(예 '80%')."""
    return '<span class="vb-mt"><i class="' + k + '" style="width:' + w + '"></i></span>'


def KEY(t):
    """자판 키."""
    return '<span class="vb-key">' + t + '</span>'


def SVG(inner, h='62'):
    return '<svg viewBox="0 0 220 ' + h + '" width="220" height="' + h + '" aria-hidden="true">' + inner + '</svg>'


def trio(hi):
    """화면 틀 ↔ 서버 상자 ↔ 원통. hi 번째(0·1·2)를 금색 테로 강조."""
    return R(WIN('화면', 'vb-hi' if hi == 0 else '', 'width:62px'), A('↔'),
             B('서버', 'dk vb-hi' if hi == 1 else 'dk'), A('↔'), CYL('DB', 'vb-hi' if hi == 2 else ''))


def two_addr(hi):
    """미리보기 주소와 실제 주소 두 줄. hi 번째를 강조."""
    return C(R(CH('미리보기', 'gd' if hi == 0 else ''), URL('preview-12.shop.example')),
             R(CH('실제 서비스', 'gn' if hi == 1 else ''), URL('shop.example')))


def auth(hi):
    return R(CH('🪪 인증 · 누구인가', 'gd' if hi == 0 else ''), CH('🚪 인가 · 어디까지', 'gd' if hi == 1 else ''))


LN = 'stroke="#0b376d" stroke-width="3" fill="none"'
TX = 'font-size="13" font-weight="700" fill="#061b3a"'

DEMOS = {
    # ── 웹의 기본
    'vibe-coding': V(R(B('말로 설명'), A(), B('AI', 'dk'), A(), B('코드', 'gd')), CAP('말하면 AI가 코드를 쓰고, 사람이 확인합니다')),
    'frontend': V(trio(0), CAP('눈에 보이고 손으로 누르는 화면 쪽')),
    'backend': V(trio(1), CAP('화면 뒤에서 계산·저장을 맡는 쪽')),
    'database': V(trio(2), CAP('자료를 차곡차곡 쌓아 두는 창고')),
    'server': V(R(CH('손님 1'), CH('손님 2'), A(), B('🖥 서버', 'dk')), CAP('늘 켜 두고 요청에 답하는 컴퓨터')),
    'client': V(R(B('📱 폰', 'gd'), B('💻 PC', 'gd'), A(), B('서버', 'dk')), CAP('요청을 보내는 쪽이 클라이언트')),
    'domain': V(URL('<b class="vb-hl">kkotjip</b>.example'), CAP('사이트의 이름 주소 (가상 예시)')),
    'dns': V(R(URL('shop.example'), A(), URL('203.0.113.7')), CAP('이름을 숫자 주소로 바꿔 주는 전화번호부')),
    'hosting': V(R(B('내 사이트 파일', 'gd'), A(), B('☁ 빌린 서버', 'dk')), CAP('사이트를 올려 둘 자리를 빌리기')),
    'https': V(URL('🔒 https://shop.example'), CAP('주고받는 내용을 잠가서 보냅니다')),
    'url': V(R(CH('https://'), CH('shop.example', 'dk'), CH('/menu', 'gd')), CAP('방식 · 사이트 이름 · 쪽 위치')),
    'request-response': V(R(B('브라우저'), C(A('요청 →'), A('← 응답')), B('서버', 'dk')), CAP('달라고 하면 돌려주는 한 번의 왕복')),
    'responsive': V(R(WIN('폰', '', 'width:38px'), WIN('태블릿', '', 'width:66px'), WIN('PC', '', 'width:104px')), CAP('화면 크기에 맞춰 배치가 바뀝니다')),
    # ── 만드는 재료
    'html': V(K('&lt;h1&gt;제목&lt;/h1&gt;', '&lt;p&gt;본문 글&lt;/p&gt;'), CAP('무엇이 있는지 뼈대를 적습니다')),
    'css': V(K('h1 { color: navy; }'), R(B('제목'), A(), '<b class="vb-big">제목</b>'), CAP('색·크기·배치를 꾸밉니다')),
    'javascript': V(R(BTN('누르기', 'dk'), A(), CH('“안녕하세요!”', 'gd')), CAP('눌렀을 때 움직이게 하는 언어')),
    'typescript': V(K('나이: number = <b class="vb-wav">"스물"</b>'), CAP('✗ 숫자 자리에 글자 — 실행 전에 알려 줍니다')),
    'framework': V(B('메뉴 자리', 'ds vb-w'), R(B('본문 자리', 'ds'), B('옆 자리', 'ds')), CAP('미리 짜인 틀에 내용만 채웁니다')),
    'library': V(R(B('내 코드'), A('←'), CH('달력', 'gd'), CH('차트', 'gd'), CH('지도', 'gd')), CAP('필요한 기능만 꺼내 쓰는 도구 모음')),
    'package': V(R(B('📦 패키지', 'gd'), A(), B('내 프로젝트')), CAP('포장된 코드 꾸러미를 설치해서 씁니다')),
    'component': V(R(BTN('버튼', 'dk'), BTN('버튼', 'dk'), BTN('버튼', 'dk')), CAP('한 번 만든 부품을 여러 곳에 다시 씁니다')),
    'api': V(R(B('내 앱'), C(A('요청 →'), A('← 응답')), B('날씨 서비스', 'dk')), CAP('프로그램끼리 주고받는 정해진 창구')),
    'json': V(K('{', '  "이름": "민들레 김밥",', '  "가격": 4500', '}')),
    'markdown': V(R(K('# 제목', '- 할 일'), A(), '<span class="vb-box vb-l"><b class="vb-big">제목</b><br>• 할 일</span>'), CAP('기호 몇 개로 글의 모양을 정합니다')),
    'template': V(R(B('{가게 이름}', 'ds'), B('{메뉴}', 'ds')), CAP('빈칸만 채우면 되는 시작 틀')),
    'open-source': V(B('소스 코드 공개', 'gn'), R(CH('보기'), CH('고치기'), CH('나누기')), CAP('쓰는 조건은 라이선스에서 확인')),
    'form': V(R(C('<span class="vb-in">이름</span>', '<span class="vb-in">연락처</span>'), BTN('보내기', 'dk')), CAP('사용자가 적어서 보내는 칸')),
    'source-code': V(K('&lt;h1&gt;꽃집&lt;/h1&gt;', 'button.onclick = 열기'), CAP('사람이 읽고 고칠 수 있는 원본 글')),
    # ── 내 컴퓨터에서
    'terminal': V(T('<b class="vb-g">&gt;</b> npm run dev', '<span class="vb-dim">서버를 시작합니다…</span>'), CAP('글자로 컴퓨터에 일을 시키는 창')),
    'command': V(T('<b class="vb-g">&gt;</b> git status'), R(CH('git · 프로그램'), CH('status · 시킬 일', 'gd'))),
    'path': V(K('📁 Projects', ' └ 📁 my-site', '    └ 📄 index.html'), CAP('Projects/my-site/index.html')),
    'working-dir': V(T('<span class="vb-dim">D:/Projects/my-site</span> <b class="vb-g">&gt;</b> _'), CAP('지금 서 있는 폴더 — 명령은 여기서 실행됩니다')),
    'code-editor': V(R(K('📄 index.html', '📄 style.css'), K('1 &lt;h1&gt;', '2  꽃집')), CAP('코드를 쓰고 고치는 프로그램')),
    'runtime': V(R(B('코드'), A(), B('실행 환경', 'dk'), A(), B('동작 ▶', 'gn')), CAP('코드를 실제로 돌려 주는 바탕')),
    'dependency-install': V(T('<b class="vb-g">&gt;</b> npm install', '<b class="vb-ok">✓ 패키지 42개 설치</b>'), CAP('필요한 꾸러미를 한 번에 내려받기')),
    'config-file': V(K('port = 3000', 'language = "ko"'), CAP('프로그램의 설정을 적어 둔 파일')),
    'local-server': V(B('💻 내 컴퓨터', 'dk'), URL('localhost:3000'), CAP('내 PC에서만 열리는 연습용 주소')),
    'port': V(URL('localhost:<b class="vb-hl">3000</b>'), R(CH('3000', 'gd'), CH('5173'), CH('8080')), CAP('한 컴퓨터 안의 문 번호')),
    'hot-reload': V(R(B('💾 저장'), A(), B('화면 자동 갱신 ↻', 'gn')), CAP('고치면 새로고침 없이 바로 보입니다')),
    'env-var': V(K('🔒 API_KEY=••••••••', 'SITE_URL=https://shop.example'), CAP('코드 밖에 따로 두는 설정값')),
    'build': V(R(B('소스'), A(), B('빌드 ⚙', 'dk'), A(), B('완성본', 'gd')), CAP('올릴 수 있는 꼴로 묶고 다듬기')),
    'file-extension': V(R(CH('index<b class="vb-hl">.html</b>', 'mo'), CH('style<b class="vb-hl">.css</b>', 'mo'), CH('data<b class="vb-hl">.json</b>', 'mo')), CAP('점 뒤 글자가 파일 종류를 알려 줍니다')),
    # ── 저장·되돌리기
    'git': V(SVG('<path d="M20 22H200" ' + LN + '/><circle cx="30" cy="22" r="7" fill="#0b376d"/><circle cx="110" cy="22" r="7" fill="#0b376d"/>'
                 '<circle cx="190" cy="22" r="8" fill="#f3cf7d" stroke="#c9922e" stroke-width="2"/>'
                 '<text x="16" y="52" ' + TX + '>어제</text><text x="96" y="52" ' + TX + '>오늘</text><text x="176" y="52" ' + TX + '>지금</text>', '58'),
              CAP('고친 내역을 시점마다 기록하는 도구')),
    'repository': V(B('📁 my-site · 파일 + 기록 전체', 'gd'), CAP('파일과 변경 기록이 함께 담긴 보관함')),
    'commit': V(SVG('<path d="M14 24H206" ' + LN + '/><circle cx="30" cy="24" r="6" fill="#0b376d"/><circle cx="84" cy="24" r="6" fill="#0b376d"/>'
                    '<circle cx="138" cy="24" r="6" fill="#0b376d"/><circle cx="192" cy="24" r="10" fill="#f3cf7d" stroke="#c9922e" stroke-width="3" class="vb-pl"/>', '46'),
                 CAP('지금 상태를 선 위의 한 점으로 저장')),
    'commit-message': V(K('● 메뉴 가격 수정', '● 첫 화면 사진 교체'), CAP('무엇을 왜 바꿨는지 한 줄 메모')),
    'branch': V(SVG('<path d="M14 44H206" ' + LN + '/><path d="M70 44C96 44 96 16 122 16H200" stroke="#c9922e" stroke-width="3" fill="none"/>'
                    '<circle cx="70" cy="44" r="6" fill="#0b376d"/><circle cx="150" cy="16" r="6" fill="#c9922e"/><circle cx="170" cy="44" r="6" fill="#0b376d"/>'
                    '<text x="14" y="32" ' + TX + '>main</text><text x="126" y="36" ' + TX + '>실험</text>', '58'),
                 CAP('원본은 두고 갈라져 나와 따로 작업')),
    'merge': V(SVG('<path d="M14 44H206" ' + LN + '/><path d="M50 44C70 44 70 16 90 16H120C140 16 140 44 160 44" stroke="#c9922e" stroke-width="3" fill="none"/>'
                   '<circle cx="50" cy="44" r="6" fill="#0b376d"/><circle cx="105" cy="16" r="6" fill="#c9922e"/>'
                   '<circle cx="160" cy="44" r="8" fill="#228b5e"/><text x="146" y="24" ' + TX + '>합침</text>', '58'),
                CAP('갈라졌던 작업을 다시 하나로')),
    'conflict': V('<span class="vb-code"><span class="vb-del">&lt;&lt;&lt; 내 것: 4,500원</span><span class="vb-add">&gt;&gt;&gt; 상대: 5,000원</span></span>',
                   CAP('같은 줄을 다르게 고쳤을 때 — 하나를 골라야 합니다')),
    'remote': V(R(B('💻 내 PC'), A('↔'), B('☁ 원격 저장소', 'dk')), CAP('인터넷에 둔 저장소 사본')),
    'push': V(R(B('💻 내 PC'), A('⬆ →'), B('☁ 원격', 'dk')), CAP('내 기록을 올려 보내기')),
    'pull': V(R(B('💻 내 PC'), A('← ⬇'), B('☁ 원격', 'dk')), CAP('새 기록을 내려받아 맞추기')),
    'clone': V(R(B('☁ 원격', 'dk'), A(), B('💻 통째 사본', 'gd')), CAP('저장소를 처음 통째로 내려받기')),
    'pull-request': V(R(CH('검토 요청', 'gd'), B('실험 → main')), R(BTN('승인 ✓', 'gn'), BTN('수정 요청')), CAP('합치기 전에 봐 달라는 요청')),
    'revert': V(R(CH('①'), CH('②', 'gn'), CH('③ ✗', 'rd'), A('↩'), CH('② 상태로', 'gn')), CAP('잘못된 변경을 취소하고 이전으로')),
    'gitignore': V(R(K('.env', 'node_modules/'), A(), CH('기록 제외', 'gd')), CAP('여기 적힌 파일은 기록·공개에서 빠집니다')),
    'stash': V(R(B('하던 일'), A(), B('📥 서랍', 'gd'), A(), B('꺼내기')), CAP('끝내지 못한 변경을 잠깐 치워 두기')),
    # ── 올리기
    'deploy': V(R(B('💻'), A(), B('☁', 'dk'), A(), URL('shop.example')), CAP('만든 것을 인터넷에 공개')),
    'preview-deploy': V(two_addr(0), CAP('공개 전에 확인하는 임시 주소')),
    'production': V(two_addr(1), CAP('손님이 실제로 쓰는 주소')),
    'environment': V(R(CH('개발'), A(), CH('시험', 'gd'), A(), CH('실제', 'gn')), CAP('같은 사이트의 세 가지 무대')),
    'static-site': V(R(B('📄 완성된 파일', 'gd'), A(), B('그대로 전달')), CAP('미리 만들어 둔 쪽을 그대로 보여 줍니다')),
    'serverless': V(R(B('요청'), A(), B('ƒ 잠깐 실행', 'gd'), A(), B('끝')), CAP('부를 때만 켜지는 작은 서버 코드')),
    'cdn': V(B('원본 서버', 'dk'), R(CH('서울 사본', 'gd'), CH('도쿄 사본', 'gd'), CH('런던 사본', 'gd')), CAP('가까운 곳의 사본에서 빠르게')),
    'cache': V(R(B('원본'), A(), B('⚡ 사본', 'gd')), CAP('한 번 받은 것을 두고 다시 써서 빠르게')),
    'build-log': V(T('<span class="vb-dim">10:02 설치 중…</span>', '<b class="vb-ok">10:03 ✓ 빌드 성공</b>'), CAP('올리는 동안 일어난 일의 기록')),
    'rollback': V(R(CH('v1'), CH('v2 ✓', 'gn'), CH('v3 ✗', 'rd')), A('↩ v2로 되돌림'), CAP('문제가 생기면 이전 판으로')),
    'ci-cd': V(R(CH('올리기'), A(), CH('자동 점검 ✓', 'gn'), A(), CH('자동 배포', 'gd')), CAP('올리면 점검과 배포가 저절로')),
    'redirect': V(R(URL('/old'), A('↪'), URL('/new')), CAP('옛 주소로 와도 새 주소로 넘겨 줍니다')),
    'usage-limit': V(MT('80%'), CAP('이번 달 사용량 80% (예시)'), CAP('넘으면 멈추거나 요금이 붙습니다')),
    # ── 오류와 고치기
    'error-message': V(T('<b class="vb-er">✗ Error: 파일을 찾을 수 없음</b>', '<span class="vb-dim">  index.html 12번째 줄</span>'), CAP('그대로 복사해 AI에게 보여 주세요')),
    'stack-trace': V(T('<b class="vb-er">Error: 값이 없음</b>', '<span class="vb-dim"> at 계산() cart.js:12</span>', '<span class="vb-dim"> at 주문() order.js:40</span>'),
                      CAP('오류까지 거쳐 온 길')),
    'bug': V(R('<i class="vb-emo">🐛</i>', K('합계 = 수량 <b class="vb-er">+</b> 단가')), CAP('뜻과 다르게 동작하는 잘못')),
    'console': V(T('<b class="vb-g">&gt;</b> console.log(합계)', '<b class="vb-g">13500</b>'), CAP('프로그램이 남기는 말을 보는 창')),
    'devtools': V(R(WIN('화면', '', 'width:84px'), K('Elements', 'Console', 'Network')), CAP('브라우저 속 점검 창 (F12)')),
    'debugging': V(R(B('🐛 증상'), A(), B('🔍 원인'), A(), B('수정 ✓', 'gn')), CAP('원인을 찾아 바로잡는 과정')),
    'log': V(T('<span class="vb-dim">09:00</span> 로그인', '<span class="vb-dim">09:02</span> 주문 저장', '<span class="vb-dim">09:03</span> <b class="vb-er">결제 실패</b>'),
              CAP('시간 순서로 남긴 기록')),
    'reproduce': V(R(CH('① 메뉴 열기'), CH('② 수량 0'), CH('③ 담기')), R(A(), CH('매번 같은 오류', 'rd')), CAP('같은 순서로 다시 일으켜 보기')),
    'test': V(C('<span class="vb-li ok">✓ 합계 계산</span>', '<span class="vb-li ok">✓ 빈 장바구니</span>', '<span class="vb-li no">✗ 수량 0일 때</span>'),
               CAP('기대한 대로 되는지 자동 확인')),
    'edge-case': V(R(CH('수량 1 ✓', 'gn'), CH('수량 0 ?', 'gd'), CH('수량 −3 ?', 'gd')), CAP('드물지만 꼭 생기는 경우')),
    'refactor': V(R(B('뒤엉킨 코드'), A(), B('정돈된 코드', 'gn')), CAP('동작은 그대로, 속만 정리')),
    'lint': V(K('let 합계 = 3<b class="vb-wav">;;</b>'), CAP('⚠ 규칙에 어긋난 곳에 밑줄을 그어 줍니다')),
    'status-code': V(R(CH('200 성공', 'gn'), CH('404 없음', 'gd'), CH('500 서버 오류', 'rd')), CAP('요청 결과를 알리는 세 자리 숫자')),
    'hard-refresh': V(R(KEY('Ctrl'), A('+'), KEY('Shift'), A('+'), KEY('R')), CAP('저장된 사본을 버리고 새로 받기')),
    # ── AI 코딩 도구 개념
    'agent': V(R(B('목표'), A(), B('AI 에이전트', 'dk')), R(CH('읽기'), CH('고치기'), CH('실행')), CAP('스스로 여러 단계를 이어서 합니다')),
    'prompt': V('<span class="vb-bub">{동네 꽃집} 소개 쪽을 만들어 줘</span>', CAP('AI에게 건네는 요청 글')),
    'model': V(R(CH('빠른 모델'), CH('균형 모델', 'gd'), CH('깊은 모델', 'dk')), CAP('AI의 두뇌 — 종류마다 속도·실력이 다릅니다')),
    'token': V(R(CH('바이', 'tk'), CH('브', 'tk'), CH(' 코', 'tk'), CH('딩', 'tk'), CH('은', 'tk')), CAP('AI가 글을 세는 조각 단위')),
    'context-window': V(MT('88%', 'vb-fill'), CAP('대화·파일이 쌓일수록 차오릅니다')),
    'compaction': V(MT('90%'), CAP('↓ 요약해서 줄이기'), MT('30%', 'gn')),
    'project-instructions': V(K('# 프로젝트 지침', '- 존댓말로 답하기', '- 배포 전에 물어보기'), CAP('AI가 매번 먼저 읽는 약속')),
    'plan-mode': V(R(K('1. 파일 읽기', '2. 고칠 곳 정리', '3. 승인 받기'), A(), BTN('▶ 실행', 'gn')), CAP('먼저 계획만 세우고 승인 뒤 실행')),
    'spec': V(K('목표: 예약 접수', '필수: 이름·날짜', '완료 기준: 시험 3번 통과'), CAP('무엇을 만들지 적은 문서')),
    'permission': V(T('파일을 지워도 될까요?'), R(BTN('허용', 'gn'), BTN('거부', 'rd'))),
    'diff': V('<span class="vb-code"><span class="vb-del">− 가격: 4,000원</span><span class="vb-add">+ 가격: 4,500원</span></span>', CAP('빨강은 지운 줄, 초록은 넣은 줄')),
    'checkpoint': V(R(CH('📍 지점 1'), CH('📍 지점 2', 'gd'), A('↩'), CH('돌아가기')), CAP('되돌아올 수 있게 찍어 둔 지점')),
    'skill': V(R(B('AI', 'dk'), A('+'), CH('📘 문서 스킬', 'gd'), CH('📗 표 스킬', 'gd')), CAP('일하는 방법을 담은 설명서 묶음')),
    'mcp': V(R(B('AI', 'dk'), A('↔'), CH('MCP', 'gd'), A('↔'), B('메일·일정·파일')), CAP('바깥 도구와 잇는 공통 연결 규격')),
    'subagent': V(B('주 에이전트', 'dk'), R(CH('↳ 조사 담당', 'gd'), CH('↳ 검토 담당', 'gd')), CAP('일을 나눠 맡는 보조 AI')),
    'hook': V(R(CH('파일 저장'), A(), B('⚓ 자동 실행: 검사', 'gd')), CAP('정한 순간에 저절로 끼어드는 명령')),
    'hallucination': V('<span class="vb-bub">“그 함수는 분명히 있습니다”</span>', CH('✗ 실제로는 없음', 'rd'), CAP('그럴듯하게 지어낸 답 — 확인 필수')),
    'session': V(R(CH('시작'), A('— 대화 한 묶음 —'), CH('끝')), CAP('새 세션은 앞 대화를 기억하지 못합니다')),
    # ── 보안·주의
    'api-key': V(K('🔑 API_KEY=••••••••••••'), CAP('서비스를 쓸 때 내는 비밀 열쇠')),
    'secret': V(R(CH('비밀번호'), CH('API 키'), CH('토큰')), K('🔒 ••••••••'), CAP('남에게 보이면 안 되는 값')),
    'dotenv': V(K('<span class="vb-cm"># .env</span>', 'API_KEY=••••••••', 'DB_PASSWORD=••••••'), CAP('비밀값을 모아 두는 파일 — 공개 금지')),
    'client-exposure': V(K('<span class="vb-cm">// 브라우저에 실린 코드</span>', 'key = "<b class="vb-er">••••••</b>"'), CAP('👀 화면 쪽 코드는 누구나 볼 수 있습니다')),
    'authn': V(auth(0), CAP('로그인으로 본인임을 확인')),
    'authz': V(auth(1), CAP('확인된 사람에게 허락된 범위')),
    'access-control': V(C('<span class="vb-li ok">관리자 · 읽기 + 쓰기</span>', '<span class="vb-li">손님 · 읽기만</span>'), CAP('누가 무엇까지 할 수 있는지 정하기')),
    'personal-data': V(K('이름: 홍○○', '전화: 010-••••-••••'), CAP('가리고, 꼭 필요한 만큼만 모읍니다')),
    'input-validation': V(R('<span class="vb-in er">전화: abc</span>', CH('✗ 숫자만', 'rd')), CAP('받은 값이 맞는 꼴인지 먼저 검사')),
    'two-factor': V(R(B('① 비밀번호'), A('+'), B('② 📱 확인 숫자', 'gd')), CAP('두 가지를 모두 통과해야 로그인')),
    'repo-visibility': V(R(CH('🔒 비공개 · 나만'), CH('🌐 공개 · 누구나', 'gd')), CAP('저장소를 누가 볼 수 있는지')),
    'backup': V(R(B('원본'), A(), B('사본 1', 'gd'), B('사본 2', 'gd')), CAP('다른 곳에 사본을 두기')),
    'destructive-action': V(T('<b class="vb-g">&gt;</b> 폴더 전체 삭제', '<b class="vb-er">⚠ 되돌릴 수 없습니다</b>'), CAP('실행 전에 멈추고 확인')),
    'license': V(R(CH('✓ 써도 됨', 'gn'), CH('✓ 출처 표시', 'gd'), CH('✗ 되팔기 금지', 'rd')), CAP('가져다 쓸 때의 약속 (예시)')),
    'spending-cap': V('<span class="vb-mt vb-cap-mk"><i style="width:60%"></i></span>', CAP('한도에 닿으면 자동으로 멈춤 (예시)')),
}

EXTRA_CSS = r'''
<style>
.dm .vb{display:flex;flex-direction:column;align-items:center;gap:6px;width:100%;max-width:262px;font-size:13px;line-height:1.35;font-weight:700;color:#0d1730}
.dm .vb-r{display:flex;align-items:center;justify-content:center;gap:5px;flex-wrap:wrap;max-width:100%}
.dm .vb-c{display:flex;flex-direction:column;gap:4px;align-items:stretch}
.dm .vb-box{display:inline-block;box-sizing:border-box;background:#fff;border:1.5px solid #0b376d;border-radius:8px;padding:5px 9px;font-size:13px;font-weight:800;color:#061b3a;text-align:center}
.dm .vb-box.dk{background:#0b376d;color:#fff}
.dm .vb-box.gd{background:#f3cf7d;border-color:#c9922e}
.dm .vb-box.gn{background:#228b5e;border-color:#228b5e;color:#fff}
.dm .vb-box.rd{background:#c7381f;border-color:#c7381f;color:#fff}
.dm .vb-box.ds{border-style:dashed;background:#eef2f8}
.dm .vb-box.vb-w{width:100%}
.dm .vb-box.vb-l{text-align:left}
.dm .vb-hi{outline:3px solid #c9922e;outline-offset:2px}
.dm .vb-ar{color:#0b376d;font-weight:900;font-size:13.5px;white-space:nowrap}
.dm .vb-chip{display:inline-block;background:#fff;border:1.5px solid #0b376d;border-radius:999px;padding:3px 10px;font-size:12.5px;font-weight:800;color:#061b3a;white-space:nowrap}
.dm .vb-chip.dk{background:#0b376d;color:#fff}
.dm .vb-chip.gd{background:#f3cf7d;border-color:#c9922e}
.dm .vb-chip.gn{background:#228b5e;border-color:#228b5e;color:#fff}
.dm .vb-chip.rd{background:#c7381f;border-color:#c7381f;color:#fff}
.dm .vb-chip.mo,.dm .vb-chip.tk{font-family:ui-monospace,Consolas,monospace}
.dm .vb-chip.tk{border-radius:6px;padding:3px 7px;background:#eef2f8;border-style:dashed}
.dm .vb-cap{font-size:12.5px;font-weight:700;color:#0b376d;text-align:center}
.dm .vb-term,.dm .vb-code,.dm .vb-url,.dm .vb-key{font-family:ui-monospace,Consolas,monospace;font-size:12.5px;font-weight:700;line-height:1.5}
.dm .vb-term,.dm .vb-code{display:block;box-sizing:border-box;max-width:100%;border-radius:8px;padding:6px 10px;text-align:left;white-space:pre-wrap;word-break:break-all}
.dm .vb-term{background:#0d1730;color:#fff;min-width:72%}
.dm .vb-code{background:#fff;color:#061b3a;border:1.5px solid #b9c6dc}
.dm .vb-term>span,.dm .vb-code>span{display:block}
.dm .vb-term .vb-g{color:#f3cf7d}
.dm .vb-term .vb-ok{color:#8fe0bd}
.dm .vb-term .vb-er{color:#ffb3a3}
.dm .vb-term .vb-dim{color:#c5d0e3}
.dm .vb-code .vb-er{color:#c7381f}
.dm .vb-code .vb-cm{color:#3d5275}
.dm .vb-wav{text-decoration:underline wavy #c7381f;text-underline-offset:3px;color:#c7381f}
.dm .vb-hl{background:#f3cf7d;color:#061b3a;border-radius:3px;padding:0 2px}
.dm .vb-del,.dm .vb-add{border-radius:4px;padding:1px 6px;margin:1px 0}
.dm .vb-del{background:#fde3dd;color:#8f2413}
.dm .vb-add{background:#dcf3e8;color:#14633f}
.dm .vb-url{display:inline-block;background:#fff;border:1.5px solid #0b376d;border-radius:999px;padding:3px 11px;color:#061b3a;white-space:nowrap}
.dm .vb-key{display:inline-block;background:#fff;border:1.5px solid #0b376d;border-bottom-width:4px;border-radius:7px;padding:4px 9px;color:#061b3a}
.dm .vb-cyl{position:relative;display:grid;place-items:center;width:50px;height:46px;padding-top:8px;box-sizing:border-box;background:#0b376d;color:#fff;font-size:13px;font-weight:800;border-radius:25px/9px}
.dm .vb-cyl::before{content:"";position:absolute;left:0;right:0;top:0;height:16px;border-radius:50%;background:#33507f;border:1.5px solid #f3cf7d;box-sizing:border-box}
.dm .vb-win{display:inline-flex;flex-direction:column;box-sizing:border-box;background:#fff;border:1.5px solid #0b376d;border-radius:7px;overflow:hidden;vertical-align:middle}
.dm .vb-wb{display:block;height:9px;background:#0b376d}
.dm .vb-wd{display:block;padding:7px 3px;text-align:center;font-size:12.5px;font-weight:800;color:#061b3a;white-space:nowrap}
.dm .vb-btn{display:inline-block;background:#fff;border:1.5px solid #0b376d;border-radius:999px;padding:5px 14px;font-size:13px;font-weight:900;color:#061b3a;box-shadow:0 2px 0 rgba(6,27,58,.25)}
.dm .vb-btn.dk{background:#0b376d;color:#fff}
.dm .vb-btn.gn{background:#228b5e;border-color:#228b5e;color:#fff}
.dm .vb-btn.rd{background:#c7381f;border-color:#c7381f;color:#fff}
.dm .vb-in{display:block;box-sizing:border-box;min-width:104px;background:#fff;border:1.5px solid #8fa0bd;border-radius:7px;padding:4px 9px;font-size:12.5px;font-weight:700;color:#3d5275;text-align:left}
.dm .vb-in.er{border-color:#c7381f;color:#8f2413}
.dm .vb-li{display:block;background:#fff;border:1.5px solid #b9c6dc;border-radius:6px;padding:2px 10px;font-size:12.5px;font-weight:800;color:#061b3a;text-align:left;min-width:150px}
.dm .vb-li.ok{color:#14633f;border-color:#228b5e}
.dm .vb-li.no{color:#8f2413;border-color:#c7381f;background:#fde3dd}
.dm .vb-mt{position:relative;display:block;box-sizing:border-box;width:100%;max-width:220px;height:16px;background:#fff;border:1.5px solid #0b376d;border-radius:999px;overflow:hidden}
.dm .vb-mt i{display:block;height:100%;background:#0b376d;border-radius:999px}
.dm .vb-mt i.gn{background:#228b5e}
.dm .vb-mt i.vb-fill{animation:vbfill 5s ease-in-out infinite alternate}
.dm .vb-cap-mk::after{content:"";position:absolute;top:0;bottom:0;left:78%;width:3px;background:#c7381f}
.dm .vb-bub{display:inline-block;background:#fff;border:1.5px solid #0b376d;border-radius:14px 14px 14px 3px;padding:6px 12px;font-size:13px;font-weight:800;color:#061b3a}
.dm .vb-big{font-size:17px;font-weight:900;color:#0b376d}
.dm .vb-emo{font-size:28px;line-height:1}
.dm .vb-pl{animation:vbpulse 2.4s ease-in-out infinite alternate}
@keyframes vbfill{from{width:22%}to{width:88%}}
@keyframes vbpulse{from{opacity:.55}to{opacity:1}}
@media (prefers-reduced-motion:reduce){.dm .vb-fill,.dm .vb-pl{animation:none}}
</style>
'''
