# 프로그램 기능 용어 사전(/app/)의 미니 견본(HTML 조각) — slug 로 app_data 의 용어와 짝을 짓는다
"""견본은 그 기능의 「작은 화면 조각」이다. 눌러지는 것은 실제로 눌러진다.

    · 모양은 build-glossary.py 의 .dm 부품이 맡고, 이 사전에만 쓰는 부품(.ap-…)은 아래 EXTRA_CSS 에 모았다.
    · data-pick  — 자식 단추 가운데 누른 것 하나만 켠다.
    · data-flip  — 누를 때마다 켜짐/꺼짐.
    · data-say   — 누르면 그 글을 토스트로 보여 준다.
    · 값은 모두 가상이다(김○○, 가상 매장, example.com). 비밀번호·결제 칸은 미리 채운 예시만 둔다.
"""


def col(*x):
    return '<div class="col w ap-g">' + ''.join(x) + '</div>'


def row(*x):
    return '<div class="row ap-wr">' + ''.join(x) + '</div>'


def b(t, cls='', say=''):
    return ('<button type="button" class="pb ap-s' + (' ' + cls if cls else '') + '"' +
            (' data-say="' + say + '"' if say else '') + '>' + t + '</button>')


def inp(v, label, ro=False, cls='', kind='text'):
    return ('<input class="ap-in' + (' ' + cls if cls else '') + '" type="' + kind + '" value="' + v +
            '" aria-label="' + label + '"' + (' readonly' if ro else '') + '>')


def mi(t):
    return '<span class="mi">' + t + '</span>'


def ok(t):
    return '<b class="ap-ok">' + t + '</b>'


def ck(t, on=False):
    return ('<button type="button" class="ap-ck" data-flip aria-pressed="' + ('true' if on else 'false') +
            '">' + t + '</button>')


def pick(items, on=0, off=()):
    out = '<div class="row ap-wr" data-pick>'
    for i, t in enumerate(items):
        out += ('<button type="button" class="ch" aria-pressed="' + ('true' if i == on else 'false') + '"' +
                (' disabled' if i in off else '') + '>' + t + '</button>')
    return out + '</div>'


def flips(items, on=()):
    out = '<div class="row ap-wr">'
    for i, t in enumerate(items):
        out += ('<button type="button" class="ch" data-flip aria-pressed="' + ('true' if i in on else 'false') +
                '">' + t + '</button>')
    return out + '</div>'


def li(left, right=''):
    return '<div class="ap-li"><span>' + left + '</span><span class="sp"></span>' + right + '</div>'


def xb(t, say, cls=''):
    return ('<button type="button" class="ap-x' + (' ' + cls if cls else '') + '" data-say="' + say + '">' +
            t + '</button>')


def steps(names, now):
    out = '<div class="ap-stp">'
    for i, n in enumerate(names):
        if i:
            out += '<i class="ln' + (' on' if i <= now else '') + '"></i>'
        c = ' on' if i < now else (' now' if i == now else '')
        out += '<span class="ap-sp"><i class="st' + c + '">' + ('✓' if i < now else str(i + 1)) + '</i>' + n + '</span>'
    return out + '</div>'


def flow(a, c, ar='→'):
    return ('<div class="row ap-fl"><span class="ap-bx">' + a + '</span><b class="ap-ar">' + ar +
            '</b><span class="ap-bx gd">' + c + '</span></div>')


def bub(t, me=False):
    return '<span class="ap-bub' + (' me' if me else '') + '">' + t + '</span>'


def tile(n, t):
    return '<span class="ap-tile"><b>' + n + '</b>' + t + '</span>'


def bars(hs, lab=None):
    out = '<div class="ap-bars">'
    for i, h in enumerate(hs):
        out += '<i style="height:' + str(h) + 'px"></i>'
    out += '</div>'
    if lab:
        out += '<div class="ap-lab">' + ''.join('<span>' + s + '</span>' for s in lab) + '</div>'
    return out


def bdg(t, c='g'):
    return '<span class="bdg ap-' + c + '">' + t + '</span>'


QR = '<span class="ap-qr"><i></i><i></i><i></i></span>'

CAL = ('<div class="ap-cal w"><div class="ap-wk"><span>일</span><span>월</span><span>화</span><span>수</span>'
       '<span>목</span><span>금</span><span>토</span></div><div class="ap-dy" data-pick>')
for _d in range(14, 28):
    CAL += ('<button type="button" aria-pressed="' + ('true' if _d == 18 else 'false') + '"' +
            (' disabled' if _d in (14, 21, 16) else '') + '>' + str(_d) + '</button>')
CAL += '</div></div>'

DEMOS = {
    # ── 회원·로그인 ──
    'signup': col(inp('kim@example.com', '이메일 예시'), inp('••••••••', '비밀번호 예시', True),
                  b('가입하기', 'gold', '가입 완료 — 환영합니다')),
    'login': col(inp('kim@example.com', '아이디 예시'), inp('••••••••', '비밀번호 예시', True),
                 b('로그인', '', '로그인했습니다 — 김○○ 님')),
    'social-login': col(b('간편 로그인 A로 계속하기', 'line', '간편 로그인 A 계정으로 들어왔습니다'),
                        b('간편 로그인 B로 계속하기', 'line', '간편 로그인 B 계정으로 들어왔습니다')),
    'email-verify': col('<div class="bar ap-t">✉ kim@example.com 으로 인증 메일을 보냈습니다</div>',
                        b('메일 속 단추 누르기', '', '이메일 인증 완료 ✓')),
    'password-reset': col(inp('kim@example.com', '가입한 이메일 예시'),
                          b('재설정 메일 받기', '', '비밀번호를 새로 정하는 주소를 메일로 보냈습니다')),
    'two-factor': col('<div class="ap-otp"><span>4</span><span>8</span><span>2</span><span>9</span><span>1</span><span>5</span></div>',
                      mi('비밀번호 다음에 한 번 더 — 휴대폰에 뜬 숫자 6자리')),
    'roles': col(pick(['관리자', '직원', '손님'], 1), mi('등급마다 보이는 메뉴와 할 수 있는 일이 다릅니다')),
    'remember-me': col(ck('로그인 상태 유지', True), b('로그인', '', '다음에 열어도 로그인된 채로 시작합니다')),
    'session-timeout': col('<div class="snk">1분 뒤 자동으로 로그아웃됩니다</div>',
                           b('계속 쓰기', 'line', '시간을 늘렸습니다')),
    'profile-edit': col('<div class="row"><span class="av" style="background:#0b376d">김</span>' +
                        inp('김○○', '이름 예시') + '</div>', b('저장', '', '내 정보를 고쳤습니다')),
    'consent': col(ck('[필수] 이용 약관에 동의', True), ck('[필수] 개인정보 수집에 동의', True),
                   ck('[선택] 광고 알림 받기')),
    'withdraw': '<div class="dim w"><div class="dlg" style="width:86%"><b>정말 탈퇴할까요?</b>' +
                mi('내 글과 정보가 지워집니다') + '<div class="row">' + b('취소', 'line') +
                b('탈퇴', 'ap-red', '탈퇴 처리했습니다 (견본)') + '</div></div></div>',

    # ── 자료 다루기 ──
    'crud': col(li('오늘 할 일 메모'), row(xb('＋ 만들기', '새 메모를 만들었습니다', 'on'), xb('보기', '메모를 열었습니다'),
                                         xb('고치기', '메모를 고쳤습니다'), xb('지우기', '메모를 지웠습니다'))),
    'draft': col('<div class="bar ap-t">쓰던 글 · 아직 올리지 않음</div>',
                 row(b('임시 저장', 'line', '임시 저장했습니다 — 나중에 이어 쓰세요'), b('올리기', '', '글을 올렸습니다'))),
    'autosave': col(inp('오늘 회의에서 정한 것은', '쓰는 중인 글 예시'), ok('저장됨 ✓ 방금 전')),
    'trash': col(li('<s>지난달 견적서</s>', xb('되살리기', '휴지통에서 되살렸습니다', 'on')),
                 mi('휴지통 · 30일 뒤 완전히 지워집니다')),
    'undo': '<div class="snk row">항목을 지웠습니다 <button type="button" class="ap-u" data-say="되돌렸습니다 — 항목이 다시 생겼습니다">실행 취소</button></div>',
    'duplicate': col(flow('견적서', '견적서 (사본)', '＋'), mi('똑같은 것을 하나 더 만들어 고쳐 씁니다')),
    'validation': col(inp('kim@', '잘못 적은 이메일 예시', False, 'err'),
                      '<span class="errt">이메일 주소 형식이 아닙니다 — 예: kim@example.com</span>'),
    'bulk-action': col(ck('지난주 주문', True), ck('그저께 주문', True),
                       row(mi('2개 고름'), b('한꺼번에 지우기', 'line', '2개를 한 번에 지웠습니다'))),
    'export-data': col(b('⬇ 엑셀 파일로 내보내기', '', '회원 목록 128건을 파일로 내려받았습니다'), mi('회원 목록 128건')),
    'import-data': col('<div class="ap-drop">⬆ 엑셀 파일 올리기</div>', ok('128건을 불러왔습니다 ✓')),
    'history': col('<div class="tl"><span>오늘 14:02 · 김○○ 고침</span><span>어제 09:30 · 박○○ 고침</span></div>',
                   row(xb('어제 판으로 되돌리기', '어제 09:30 판으로 되돌렸습니다'))),
    'backup': col(ok('마지막 백업 · 오늘 새벽 3시 ✓'), b('지금 백업', 'line', '사본을 따로 저장했습니다')),

    # ── 찾기·고르기 ──
    'search': col('<div class="row">' + inp('김밥', '검색어 예시', False, '', 'search') + b('찾기', '', '김밥 — 3건을 찾았습니다') +
                  '</div>', mi('결과 3건')),
    'autocomplete': '<div class="w">' + inp('김', '검색어 예시', False, 'ap-top', 'search') +
                    '<div class="menu"><span><b>김</b>밥</span><span><b>김</b>치찌개</span><span><b>김</b>치볶음밥</span></div></div>',
    'filter': col(flips(['한식', '분식', '카페'], (0,)), mi('고른 조건에 맞는 것만 보입니다')),
    'sort': col('<div class="seg" data-pick><button type="button" aria-pressed="true">최신순</button>'
                '<button type="button" aria-pressed="false">인기순</button><button type="button" aria-pressed="false">가격순</button></div>',
                mi('같은 목록을 순서만 바꿔 보여 줍니다')),
    'category': col('<div class="tabs" data-pick><button type="button" aria-pressed="true">한식</button>'
                    '<button type="button" aria-pressed="false">분식</button><button type="button" aria-pressed="false">카페</button></div>',
                    mi('한 항목은 한 칸에만 들어갑니다')),
    'tag': col(flips(['#점심', '#포장', '#신메뉴'], (0, 2)), mi('한 항목에 여러 개를 붙일 수 있습니다')),
    'favorite': li('가상 매장', '<button type="button" class="ap-fav" data-flip aria-pressed="true" aria-label="즐겨찾기">★</button>'),
    'recent': col(mi('최근 본 항목'), '<div class="row">' + tile('김밥', '방금') + tile('떡볶이', '어제') + tile('라면', '3일 전') + '</div>'),
    'recommend': col(mi('이 상품을 본 분이 함께 본 것'), '<div class="row">' + tile('어묵', '추천') + tile('튀김', '추천') + '</div>'),
    'share-link': '<div class="row w">' + inp('example.com/s/ab12', '공유 주소 예시', True) +
                  b('복사', '', '주소를 복사했습니다 — 붙여 넣어 보내세요') + '</div>',

    # ── 알림·소통 ──
    'push': '<div class="ap-push w"><b>가상 매장</b><span>주문하신 음식이 준비됐습니다</span><small>지금</small></div>',
    'email-notify': '<div class="bar w ap-t">✉ <b>[가상 매장] 예약이 확정됐습니다</b><br>받는 사람 kim@example.com</div>',
    'sms-verify': col(bub('[가상 매장] 인증 번호 482915'),
                      '<div class="row">' + inp('482915', '인증 번호 예시') + b('확인', '', '휴대폰 번호를 확인했습니다 ✓') + '</div>'),
    'inbox': col('<div class="row"><b class="ap-t">알림함</b>' + bdg('새 알림 2', 'r') + '</div>',
                 li('● 새 댓글이 달렸습니다'), li('● 예약이 확정됐습니다')),
    'comment': col(bub('<b>김○○</b> 잘 봤습니다. 도움이 됐어요'),
                   '<div class="row">' + inp('댓글을 적어 보세요', '댓글 예시') + b('등록', '', '댓글을 달았습니다') + '</div>'),
    'chat': col(bub('지금 주문 되나요?'), bub('네, 됩니다. 몇 분이세요?', True)),
    'notice': '<div class="bar w ap-t"><span class="pill">공지</span> 12월 25일은 쉽니다<br>' + mi('맨 위에 고정 · 모두에게 보임') + '</div>',
    'contact-form': col(inp('kim@example.com', '답장 받을 메일 예시'), inp('단체 주문이 되나요?', '문의 내용 예시'),
                        b('문의 보내기', '', '문의를 접수했습니다 — 메일로 답을 드립니다')),
    'review': col('<div class="row ap-stars">' + ''.join(
        '<button type="button" data-flip aria-pressed="' + ('true' if i < 4 else 'false') + '" aria-label="별 ' + str(i + 1) + '개">★</button>'
        for i in range(5)) + '</div>', mi('“친절하고 양이 많아요” — 김○○')),
    'reaction': '<div class="row"><button type="button" class="hrt" data-flip aria-pressed="false" aria-label="좋아요">♥</button>' + mi('좋아요 12') + '</div>',
    'chatbot': col(bub('무엇이 궁금하신가요? (자동 응답)'),
                   row(xb('영업 시간', '자동 응답: 평일 10시~20시에 엽니다'), xb('위치', '자동 응답: 가상 매장은 가상로 1에 있습니다'))),

    # ── 결제·판매 ──
    'cart': col(li('김밥 3,000원', '<span class="ap-qty">' + xb('−', '수량을 1 줄였습니다') + '<b>2</b>' + xb('＋', '수량을 1 늘렸습니다') + '</span>'),
                '<div class="row"><span class="sp"></span><b class="ap-sum">합계 6,000원</b></div>'),
    'checkout': col(pick(['카드', '계좌 이체', '간편 결제']), b('테스트 결제 6,000원', '', '테스트 결제 완료 — 실제 돈은 나가지 않습니다')),
    'coupon': '<div class="ap-cpn"><span><b>10% 할인</b><small>WELCOME10 · 연말까지</small></span>' + xb('받기', '쿠폰을 받았습니다 — 결제 때 쓸 수 있습니다', 'on') + '</div>',
    'points': col('<div class="row">' + tile('1,200점', '보유 적립금') + '</div>', mi('이번 구매로 60점이 더 쌓입니다')),
    'subscription': col('<div class="bar ap-t"><b>월 구독</b> · 매달 5일 자동 결제</div>',
                        row(ok('구독 중 ✓'), b('해지', 'line', '다음 결제일부터 끊깁니다 (견본)'))),
    'refund': col(li('주문 1024번 · 6,000원'), b('환불 요청', 'line', '환불을 접수했습니다 — 확인 뒤 돌려드립니다')),
    'order-status': steps(['접수', '준비 중', '완료'], 1),
    'inventory': '<table class="tb"><tr><th>품목</th><th>남은 수</th></tr><tr><td>김밥</td><td>12</td></tr><tr><td>떡볶이</td><td>' + bdg('품절', 'r') + '</td></tr></table>',
    'receipt': '<div class="ap-rcp"><b>가상 매장</b><span>김밥 × 2<i>6,000원</i></span><span class="tt">합계<i>6,000원</i></span><small>결제 완료 · 12월 14일</small></div>',
    'shipping-track': col('<span class="pill">배송 중</span>', '<div class="tl"><span>오늘 · 가까운 터미널 도착</span><span>어제 · 상품 인수</span></div>'),
    'product-option': col('<div class="row">' + mi('색') + pick(['빨강', '파랑']) + '</div>',
                          '<div class="row">' + mi('크기') + pick(['S', 'M', 'L'], 1) + '</div>'),

    # ── 예약·일정 ──
    'booking-calendar': CAL,
    'time-slot': col(pick(['10:00', '11:00', '14:00', '15:00'], 1, (2,)), mi('흐린 시간은 이미 찼습니다')),
    'capacity': col('<div class="ap-prg"><i style="width:80%"></i></div>', '<div class="row"><b class="ap-t">8 / 10명</b>' + bdg('2자리 남음', 'g') + '</div>'),
    'waitlist': col(bdg('정원 마감', 'r'), b('대기 신청', '', '대기 3번으로 올렸습니다 — 자리가 나면 알려 드립니다')),
    'recurring': col(flips(['월', '화', '수', '목', '금'], (0, 2)), mi('매주 고른 요일에 자동으로 생깁니다')),
    'reminder': col(bub('[가상 매장] 내일 오후 2시 예약이 있습니다'), mi('하루 전에 자동으로 보냄')),
    'reschedule': col(li('12월 20일 오후 2시 · 2명'),
                      row(b('날짜 바꾸기', 'line', '예약을 12월 21일로 옮겼습니다'), b('취소', 'ap-red', '예약을 취소했습니다'))),
    'business-hours': '<table class="tb"><tr><th>요일</th><th>여는 시간</th></tr><tr><td>평일</td><td>10:00~20:00</td></tr><tr><td>일요일</td><td>' + bdg('휴무', 'r') + '</td></tr></table>',
    'check-in': '<div class="row">' + QR + '<div class="col">' + mi('입구에서 찍으면') + ok('김○○ 출석 ✓') + '</div></div>',
    'calendar-sync': col(flow('우리 앱 예약', '내 달력', '⇄'), mi('한쪽에서 잡으면 다른 쪽에도 생깁니다')),

    # ── 운영·관리 ──
    'admin-panel': '<div class="ap-adm w"><div class="sd" data-pick><button type="button" aria-pressed="true">회원</button>'
                   '<button type="button" aria-pressed="false">주문</button><button type="button" aria-pressed="false">글</button></div>'
                   '<div class="col"><b class="ap-t">운영자만 보는 화면</b>' + li('김○○', bdg('직원', 'g')) + li('박○○', bdg('손님', 'n')) + '</div></div>',
    'dashboard': col('<div class="row">' + tile('128', '방문') + tile('14', '주문') + tile('3', '문의') + '</div>', bars([10, 16, 12, 22, 18, 26, 20])),
    'analytics': col('<b class="ap-t">이번 주 방문 · 오늘 128명</b>', bars([12, 18, 14, 24, 20, 30, 22], ['월', '화', '수', '목', '금', '토', '일'])),
    'user-manage': '<table class="tb"><tr><th>회원</th><th>관리</th></tr><tr><td>김○○ · 직원</td><td>' + xb('정지', '김○○ 계정을 정지했습니다 (견본)') +
                   '</td></tr><tr><td>박○○ · 손님</td><td>' + xb('정지', '박○○ 계정을 정지했습니다 (견본)') + '</td></tr></table>',
    'report-block': col(bub('광고성 글입니다 …'), row(xb('신고', '신고를 접수했습니다 — 운영자가 확인합니다'), xb('차단', '이 사람의 글이 더는 보이지 않습니다'))),
    'audit-log': '<div class="tl ap-mono"><span>14:02 김○○ · 가격 고침</span><span>14:05 박○○ · 회원 삭제</span><span>14:09 김○○ · 로그인</span></div>',
    'approval': col(li('휴가 신청 · 김○○', bdg('대기', 'n')), row(b('승인', 'ap-grn', '승인했습니다 — 신청한 사람에게 알립니다'), b('반려', 'line', '반려했습니다 — 이유를 함께 보냅니다'))),
    'cms': '<table class="tb"><tr><th>글 제목</th><th>상태</th></tr><tr><td>겨울 메뉴 안내</td><td>' + bdg('공개', 'g') + '</td></tr><tr><td>새해 인사</td><td>' + bdg('임시', 'n') + '</td></tr></table>',
    'banned-words': col(bub('이 가게 정말 <b>***</b> 같아요'), mi('정해 둔 낱말은 자동으로 가려집니다')),
    'maintenance': '<div class="col" style="align-items:center"><b class="ap-big">점검 중입니다</b>' + mi('오전 2시~4시 · 곧 돌아옵니다') + '</div>',

    # ── 파일·외부 연결 ──
    'upload': col('<div class="ap-drop">파일을 여기에 끌어 놓기</div>', b('파일 고르기', 'line', '사진.jpg 를 올렸습니다 (견본)')),
    'image-resize': '<div class="row"><span class="ap-img" style="width:92px;height:68px">4000px<br>8MB</span><b class="ap-ar">→</b><span class="ap-img sm" style="width:58px;height:44px">1200px<br>0.3MB</span></div>',
    'qr-code': '<div class="row">' + QR + '<div class="col">' + mi('휴대폰으로 찍으면') + '<b class="ap-t">메뉴판이 열립니다</b></div></div>',
    'map': '<div class="ap-map w"><i class="ap-pin"></i><b>가상 매장</b></div>',
    'api-integration': col(flow('우리 앱', '날씨 서비스', '⇄'), mi('우리가 물어보면 저쪽이 답을 줍니다')),
    'webhook': col(flow('결제 완료', '우리 앱에 알림'), mi('일이 생기면 저쪽이 먼저 알려 줍니다')),
    'sheet-link': col(flow('신청 폼 제출', '시트에 한 줄 추가'), mi('받은 내용이 표에 자동으로 쌓입니다')),
    'pdf-gen': '<div class="row"><span class="ap-doc">견적서<br>PDF</span>' + b('문서 만들기', '', '견적서.pdf 를 만들었습니다 — 이름·금액이 채워졌습니다') + '</div>',
    'i18n': '<div class="col ap-lang" style="align-items:center"><div class="seg" data-pick><button type="button" aria-pressed="true">가 한국어</button>'
            '<button type="button" aria-pressed="false">A English</button></div><b class="ko ap-big">어서 오세요</b><b class="en ap-big">Welcome</b></div>',
    'offline': col('<div class="row">' + bdg('인터넷 끊김', 'n') + ok('그래도 열립니다 ✓') + '</div>', mi('다시 연결되면 적어 둔 것을 자동으로 올립니다')),
    'ai-assist': col(inp('후기 30개를 세 줄로 요약해 줘', 'AI에게 시킬 말 예시'), b('AI에게 시키기', 'gold', 'AI 요약: 친절하고 양이 많다는 후기가 많습니다')),
}

EXTRA_CSS = r'''
<style>
/* ── 프로그램 기능 견본(.ap-…) ── */
.dm .ap-g{gap:5px}.dm .ap-wr{flex-wrap:wrap;gap:6px}
.dm .ap-in{font:inherit;font-size:13.5px;font-weight:500;border:1.5px solid #9fb0cc;border-radius:8px;padding:3px 9px;background:#fff;color:#1d2939;width:100%;min-width:0;min-height:29px;flex:1}
.dm .ap-in.err{border-color:#c7381f;background:#fff6f4}.dm .ap-in.ap-top{border-radius:8px 8px 0 0}
.dm .pb.ap-s{padding:5px 13px;font-size:13.5px;justify-content:center;white-space:nowrap}
.dm .pb.ap-red{background:#c7381f;border-color:#c7381f}.dm .pb.ap-grn{background:#1a7a50;border-color:#1a7a50}
.dm .ap-t{font-size:13.5px;font-weight:700;color:#1d2939;line-height:1.45}
.dm .ap-ok{color:#1a7a50;font-weight:900;font-size:13.5px}
.dm .ap-big{font-size:19px;font-weight:900;color:#061b3a}
.dm .ap-sum{font-size:15px;font-weight:900;color:#061b3a}
.dm .ap-x{border:1.5px solid #9fb0cc;background:#fff;color:#0b376d;border-radius:8px;padding:3px 9px;font-size:12.5px;font-weight:800;white-space:nowrap}
.dm .ap-x.on{background:#0b376d;border-color:#0b376d;color:#fff}
.dm .ap-u{background:none;border:0;color:#f3cf7d;font-weight:900;font-size:14px;text-decoration:underline;padding:0 0 0 10px}
.dm .ap-ck{display:flex;align-items:center;gap:7px;background:none;border:0;padding:1px 0;font-size:13.5px;font-weight:700;color:#1d2939;text-align:left}
.dm .ap-ck::before{content:"";flex:none;width:18px;height:18px;border-radius:5px;border:2px solid #9fb0cc;background:#fff;display:grid;place-items:center;font-size:12.5px;font-weight:900;color:#fff;line-height:1}
.dm .ap-ck[aria-pressed="true"]::before{content:"✓";background:#0b376d;border-color:#0b376d}
.dm .ch:disabled{opacity:.45;cursor:not-allowed;text-decoration:line-through}
.dm .ap-li{display:flex;align-items:center;gap:6px;background:#fff;border:1px solid #d5dbe6;border-radius:9px;padding:4px 9px;font-size:13.5px;font-weight:700;color:#1d2939;width:100%}
.dm .ap-li s{color:#667085}
.dm .ap-otp{display:flex;gap:5px;justify-content:center}
.dm .ap-otp span{width:30px;height:38px;border-radius:8px;border:1.5px solid #9fb0cc;background:#fff;display:grid;place-items:center;font-size:19px;font-weight:900;color:#061b3a}
.dm .ap-otp span:last-child{border-color:#c9922e;box-shadow:0 0 0 3px rgba(201,146,46,.25)}
.dm .ap-drop{border:2px dashed #8fa0bd;border-radius:10px;background:#fff;padding:11px 8px;text-align:center;font-size:13.5px;font-weight:800;color:#0b376d}
.dm .ap-cpn{display:flex;align-items:center;gap:12px;border:2px dashed #c9922e;border-radius:12px;background:#fffaf0;padding:9px 13px}
.dm .ap-cpn span{display:flex;flex-direction:column}.dm .ap-cpn b{font-size:18px;font-weight:900;color:#061b3a}
.dm .ap-cpn small{font-size:12.5px;font-weight:700;color:#5b4310}
.dm .ap-bub{align-self:flex-start;max-width:92%;background:#fff;border:1px solid #d5dbe6;border-radius:12px 12px 12px 3px;padding:5px 10px;font-size:13.5px;color:#1d2939;line-height:1.4}
.dm .ap-bub.me{align-self:flex-end;background:#0b376d;border-color:#0b376d;color:#fff;border-radius:12px 12px 3px 12px}
.dm .ap-push{display:grid;grid-template-columns:1fr auto;gap:1px 8px;background:#061b3a;color:#fff;border-radius:12px;padding:9px 13px;font-size:13.5px;box-shadow:0 8px 18px rgba(6,27,58,.25)}
.dm .ap-push b{font-weight:900;color:#f3cf7d}.dm .ap-push small{grid-column:2;grid-row:1;font-size:12.5px;color:#d5dbe6}.dm .ap-push span{grid-column:1/-1}
.dm .ap-tile{flex:1;min-width:0;display:flex;flex-direction:column;align-items:center;background:#fff;border:1px solid #d5dbe6;border-radius:9px;padding:4px 6px;font-size:12.5px;font-weight:700;color:#344054}
.dm .ap-tile b{font-size:16px;font-weight:900;color:#061b3a}
.dm .ap-bars{display:flex;align-items:flex-end;gap:5px;height:32px;border-bottom:2px solid #9fb0cc;width:100%}
.dm .ap-bars i{flex:1;background:#0b376d;border-radius:3px 3px 0 0}.dm .ap-bars i:nth-last-child(2){background:#c9922e}
.dm .ap-lab{display:flex;gap:5px;width:100%;font-size:12.5px;font-weight:700;color:#344054}.dm .ap-lab span{flex:1;text-align:center}
.dm .ap-prg{width:100%;height:12px;border-radius:999px;background:#d5dbe6;overflow:hidden}.dm .ap-prg i{display:block;height:100%;background:#0b376d}
.dm .bdg.ap-g{background:#dff3e8;color:#14603f}.dm .bdg.ap-r{background:#fde4df;color:#a32a14}.dm .bdg.ap-n{background:#e4e9f2;color:#0b376d}
.dm .ap-stp{display:flex;align-items:flex-start;gap:5px}.dm .ap-stp .ln{margin-top:13px}
.dm .ap-sp{display:flex;flex-direction:column;align-items:center;gap:4px;font-size:12.5px;font-weight:800;color:#344054}
.dm .ap-fl{justify-content:center}
.dm .ap-bx{background:#fff;border:1.5px solid #0b376d;border-radius:9px;padding:6px 9px;font-size:13px;font-weight:800;color:#061b3a;text-align:center}
.dm .ap-bx.gd{border-color:#c9922e;background:#fffaf0}
.dm .ap-ar{font-size:19px;font-weight:900;color:#c9922e}
.dm .ap-fav{width:34px;height:34px;border-radius:50%;border:1.5px solid #9fb0cc;background:#fff;font-size:19px;line-height:1;color:#b9c2d0;padding:0}
.dm .ap-fav[aria-pressed="true"]{color:#c9922e;border-color:#c9922e;background:#fffaf0}
.dm .ap-stars{gap:1px}.dm .ap-stars button{background:none;border:0;padding:0 1px;font-size:25px;line-height:1;color:#b9c2d0}
.dm .ap-stars button[aria-pressed="true"]{color:#c9922e}
.dm .ap-qty{display:inline-flex;align-items:center;gap:6px}.dm .ap-qty b{min-width:14px;text-align:center;font-weight:900;color:#061b3a}
.dm .ap-rcp{display:flex;flex-direction:column;gap:2px;width:170px;background:#fff;border:1px solid #d5dbe6;border-bottom:2px dashed #8fa0bd;border-radius:8px 8px 0 0;padding:7px 11px;font-size:13px;color:#1d2939}
.dm .ap-rcp b{text-align:center;color:#061b3a}.dm .ap-rcp span{display:flex;justify-content:space-between}
.dm .ap-rcp .tt{border-top:1px dashed #8fa0bd;padding-top:2px;font-weight:900}.dm .ap-rcp small{font-size:12.5px;color:#14603f;font-weight:800;text-align:center}
.dm .ap-cal{display:flex;flex-direction:column;gap:3px}
.dm .ap-wk,.dm .ap-dy{display:grid;grid-template-columns:repeat(7,1fr);gap:3px}
.dm .ap-wk span{text-align:center;font-size:12.5px;font-weight:800;color:#344054}.dm .ap-wk span:first-child{color:#a32a14}
.dm .ap-dy button{height:28px;border-radius:8px;border:1px solid #d5dbe6;background:#fff;font-size:13px;font-weight:800;color:#061b3a;padding:0}
.dm .ap-dy button:disabled{background:#eef1f6;color:#667085;text-decoration:line-through;cursor:not-allowed}
.dm .ap-dy button[aria-pressed="true"]{background:#0b376d;border-color:#0b376d;color:#fff;box-shadow:0 0 0 2px #c9922e}
.dm .ap-qr{flex:none;position:relative;width:66px;height:66px;border:4px solid #fff;outline:1px solid #d5dbe6;border-radius:4px;background:#fff conic-gradient(#061b3a 25%,#fff 0 50%,#061b3a 0 75%,#fff 0) 0 0/11px 11px}
.dm .ap-qr i{position:absolute;width:20px;height:20px;background:#fff;border:4px solid #061b3a;box-shadow:inset 0 0 0 3px #fff,inset 0 0 0 9px #061b3a,0 0 0 2px #fff}
.dm .ap-qr i:nth-child(1){left:0;top:0}.dm .ap-qr i:nth-child(2){right:0;top:0}.dm .ap-qr i:nth-child(3){left:0;bottom:0}
.dm .ap-adm{display:grid;grid-template-columns:62px 1fr;gap:8px;align-items:start}
.dm .ap-adm .sd{display:flex;flex-direction:column;gap:3px;background:#061b3a;border-radius:9px;padding:5px}
.dm .ap-adm .sd button{background:none;border:0;border-radius:6px;color:#d5dbe6;font-size:12.5px;font-weight:800;padding:3px 0}
.dm .ap-adm .sd button[aria-pressed="true"]{background:#fff;color:#061b3a}
.dm .ap-mono{font-family:ui-monospace,Consolas,monospace;font-size:12.5px;color:#1d2939}
.dm .ap-img{display:grid;place-items:center;text-align:center;background:#0b376d;color:#fff;border-radius:8px;font-size:12.5px;font-weight:800;line-height:1.3}
.dm .ap-img.sm{background:#1a7a50}
.dm .ap-map{position:relative;height:84px;border-radius:10px;overflow:hidden;background:#e3efe6 linear-gradient(90deg,transparent 46%,#fff 46% 54%,transparent 54%);display:grid;place-items:end center}
.dm .ap-map::before{content:"";position:absolute;left:0;right:0;top:40%;height:9px;background:#fff}
.dm .ap-map b{position:relative;background:#fff;border-radius:999px;padding:1px 10px;margin-bottom:5px;font-size:12.5px;color:#061b3a;box-shadow:0 2px 5px rgba(6,27,58,.2)}
.dm .ap-pin{position:absolute;left:50%;top:12px;width:24px;height:24px;margin-left:-12px;background:#c7381f;border:2px solid #fff;border-radius:50% 50% 50% 0;transform:rotate(-45deg);box-shadow:0 3px 6px rgba(6,27,58,.3)}
.dm .ap-pin::after{content:"";position:absolute;left:6px;top:6px;width:8px;height:8px;border-radius:50%;background:#fff}
.dm .ap-doc{flex:none;display:grid;place-items:center;text-align:center;width:54px;height:68px;background:#fff;border:1.5px solid #9fb0cc;border-top:9px solid #c7381f;border-radius:5px;font-size:12.5px;font-weight:900;color:#061b3a;line-height:1.3}
.dm .ap-lang .en{display:none}
.dm .ap-lang:has(.seg button:last-child[aria-pressed="true"]) .en{display:block}
.dm .ap-lang:has(.seg button:last-child[aria-pressed="true"]) .ko{display:none}
</style>
'''
