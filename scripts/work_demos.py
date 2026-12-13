# 업무 도구 용어 사전의 작은 견본(표 조각·문서 조각·메일 조각) — slug 로 work_data 의 용어와 짝을 짓는다
"""견본은 그림 파일이 아니라 HTML+CSS 조각이다. 기능이 적용된 모습을 표·문서·메일 한 조각으로 보여 준다.

    · 공통 부품: 시트 격자(.wk-sheet) · 문서 종이(.wk-doc) · 메일 창(.wk-mail) · 슬라이드 틀(.wk-sl) · 칩(.wk-ch) · 파일(.wk-f)
    · 클래스·키프레임 이름은 모두 wk 로 시작하고 선택자는 .dm 아래로 한정한다(다른 사전 견본과 충돌 방지).
    · 표 안 값은 모두 가상의 값이다(김○○, 사과, 12,000). % 서식은 쓰지 않는다(CSS 의 % 와 헷갈리지 않게).
"""
import re

_NUM = re.compile(r'^[\d,.%]+$')


def W(*parts):
    """견본 한 칸 — 위에서 아래로 쌓는다."""
    return '<div class="wk">' + ''.join(parts) + '</div>'


def R(*parts):
    """가로 한 줄."""
    return '<div class="wk-r">' + ''.join(parts) + '</div>'


def C(*parts):
    """세로 묶음(가로 줄 안에서 쓴다)."""
    return '<div class="wk-c">' + ''.join(parts) + '</div>'


def cap(text):
    return '<small class="wk-cp">' + text + '</small>'


def ar(ch='→'):
    return '<i class="wk-ar">' + ch + '</i>'


def chip(text, cls=''):
    return '<i class="wk-ch ' + cls + '">' + text + '</i>'


def fx(text):
    return '<span class="wk-fx"><i>fx</i> ' + text + '</span>'


def fl(text, cls=''):
    """파일·폴더 한 개."""
    return '<span class="wk-f ' + cls + '">' + text + '</span>'


def nt(text, cls=''):
    """한 줄 쪽지 상자(좋은 예·나쁜 예)."""
    return '<span class="wk-nt ' + cls + '">' + text + '</span>'


def sheet(rows, hl=None, cls='', rn=False):
    """시트 격자. rows[0] 은 머리 줄. hl = {(줄, 칸): 클래스} 또는 {줄: 클래스}. rn=True 면 첫 칸은 줄 번호."""
    hl = hl or {}
    out = []
    for r, row in enumerate(rows):
        tag = 'th' if r == 0 else 'td'
        tds = ''
        for c, v in enumerate(row):
            k = hl.get((r, c)) or hl.get(r) or ''
            if rn and c == 0:
                k = 'wk-rn'
            elif r and _NUM.match(v):
                k = (k + ' wk-n').strip()
            tds += '<' + tag + (' class="' + k + '"' if k else '') + '>' + v + '</' + tag + '>'
        out.append('<tr>' + tds + '</tr>')
    return '<table class="wk-sheet ' + cls + '">' + ''.join(out) + '</table>'


def col(c, rows, cls):
    """칸 번호 c 의 여러 줄을 같은 색으로."""
    return {(r, c): cls for r in rows}


def doc(inner, style=''):
    return '<div class="wk-doc"' + (' style="' + style + '"' if style else '') + '>' + inner + '</div>'


def page(inner, style=''):
    return '<div class="wk-pg"' + (' style="' + style + '"' if style else '') + '>' + inner + '</div>'


def ln(width='100%'):
    return '<i class="wk-ln" style="width:' + width + '"></i>'


def mail(*pairs, bar=''):
    rows = ''.join('<span><b>' + k + '</b>' + v + '</span>' for k, v in pairs)
    return '<div class="wk-mail">' + ('<b class="wk-mb">' + bar + '</b>' if bar else '') + rows + '</div>'


def sl(inner='', width=64, cls=''):
    return '<div class="wk-sl ' + cls + '" style="width:' + str(width) + 'px">' + inner + '</div>'


T = '<i class="wk-bt"></i>'      # 슬라이드 제목 막대
B = '<i class="wk-bb"></i>'      # 슬라이드 본문 막대
LG = '<i class="wk-lg"></i>'     # 슬라이드 로고 점
BK = '<i class="wk-bk"></i>'     # 슬라이드 내용 상자


def bars(heights, cls=''):
    return '<div class="wk-bars ' + cls + '">' + ''.join('<i style="height:' + str(h) + 'px"></i>' for h in heights) + '</div>'


DEMOS = {
    # ── 엑셀·시트 기본 ──
    'cell-ref': W(sheet([['', 'A', 'B'], ['1', '단가', '1,000'], ['2', '금액', '=B1*3']], {(1, 2): 'wk-sel', (2, 2): 'wk-y'}, rn=True),
                  cap('숫자 대신 칸 주소 B1 을 적는다')),
    'abs-ref': W(sheet([['수량', '금액 수식'], ['3', '=A2*<b>$F$1</b>'], ['5', '=A3*<b>$F$1</b>']], col(1, (1, 2), 'wk-y')),
                 cap('$F$1 은 복사해도 그대로')),
    'cond-format': W(sheet([['이름', '달성률'], ['김○○', '120%'], ['이○○', '68%'], ['박○○', '95%']], {(1, 1): 'wk-g', (2, 1): 'wk-rd'})),
    'data-validation': W(R(sheet([['이름', '상태'], ['김○○', '완료 ▾']], {(1, 1): 'wk-sel'}),
                           '<div class="wk-dd"><span>진행 중</span><span class="wk-nv">완료</span><span>보류</span></div>')),
    'freeze-panes': W(sheet([['', '품목', '금액'], ['37', '사과', '12,000'], ['38', '배', '9,000']], cls='wk-dk', rn=True),
                      cap('↕ 아래로 내려도 첫 줄은 그대로')),
    'filter': W(sheet([['', '지역 ▾', '금액 ▾'], ['2', '서울', '12,000'], ['5', '서울', '8,000']], rn=True),
                cap('지역 = 서울 · 나머지 줄은 숨김')),
    'sort': W(R(sheet([['금액'], ['9,000'], ['12,000'], ['5,000']]), ar(),
                sheet([['금액 ▼'], ['12,000'], ['9,000'], ['5,000']], col(0, (1, 2, 3), 'wk-y')))),
    'autofill': W(sheet([['번호', '날짜'], ['1', '3/1'], ['2', '3/2'], ['3', '3/3']], {1: 'wk-sel', 2: 'wk-y', 3: 'wk-y'})),
    'number-format': W(sheet([['입력한 값', '보이는 모양'], ['12000', '12,000원'], ['0.25', '25%'], ['46082', '2026-03-01']],
                             col(1, (1, 2, 3), 'wk-y'))),
    'merge-cells': W('<table class="wk-sheet"><tr><th colspan="3" class="wk-y wk-ct">1분기 매출</th></tr>'
                     '<tr><td>1월</td><td>2월</td><td>3월</td></tr><tr><td class="wk-n">120</td><td class="wk-n">135</td><td class="wk-n">150</td></tr></table>',
                     cap('세 칸을 합쳐 큰 제목 칸으로')),
    'table-format': W(sheet([['품목 ▾', '수량 ▾'], ['사과', '3'], ['배', '5'], ['+ 새 줄', '자동 적용']], {2: 'wk-st', 3: 'wk-y'}, cls='wk-dk')),
    'named-range': W(fx('=금액*세율'), R(chip('세율 = F1', 'wk-y'), chip('금액 = C2:C9'))),
    'paste-special': W(R(sheet([['원래 칸'], ['=B2*C2']]), ar(), sheet([['붙인 칸'], ['36,000']], {(1, 0): 'wk-y'})),
                       cap('수식은 빼고 결과 숫자만')),
    'sheet-protect': W(sheet([['수량', '금액 (수식)'], ['3', '🔒 36,000'], ['5', '🔒 60,000']], col(1, (1, 2), 'wk-st')),
                       cap('수식 칸만 잠금')),
    'print-area': W('<div class="wk-pa">' + sheet([['품목', '수량', '금액'], ['사과', '3', '36,000']]) + '</div>',
                    cap('점선 안쪽만 종이 한 장에')),

    # ── 함수·분석 ──
    'vlookup': W(R(sheet([['코드', '단가'], ['A01', '1,200'], ['B02', '900']], {1: 'wk-g'}, cls='wk-dk'), ar(),
                   sheet([['코드', '단가'], ['A01', '1,200']], {(1, 1): 'wk-y'})),
                 cap('A01 을 찾아 단가를 가져온다')),
    'xlookup': W(fx('=XLOOKUP(A2, 코드, 단가)'), R(chip('찾을 값', 'wk-y'), chip('찾을 열'), chip('가져올 열', 'wk-g'))),
    'index-match': W(sheet([['', '이름', '점수'], ['1', '김○○', '80'], ['2', '이○○', '90']], {2: 'wk-y'}, rn=True),
                     cap('MATCH 2번째 줄 → INDEX 90')),
    'sumif': W(R(sheet([['품목', '금액'], ['사과', '12,000'], ['배', '9,000'], ['사과', '8,000']], {1: 'wk-y', 3: 'wk-y'}),
                 C(cap('사과 합계'), chip('20,000', 'wk-nv')))),
    'countif': W(R(sheet([['이름', '상태'], ['김○○', '완료'], ['이○○', '진행'], ['박○○', '완료']], {(1, 1): 'wk-g', (3, 1): 'wk-g'}),
                   C(cap('완료'), chip('2개', 'wk-nv')))),
    'if-func': W(fx('=IF(A2&gt;=60,"합격","불합격")'), sheet([['점수', '결과'], ['85', '합격'], ['52', '불합격']], {(1, 1): 'wk-g', (2, 1): 'wk-rd'})),
    'iferror': W(R(sheet([['단가'], ['#N/A']], {(1, 0): 'wk-rd'}), ar(), sheet([['단가'], ['확인 필요']], {(1, 0): 'wk-y'})),
                 cap('오류 글자 대신 안내 문구')),
    'pivot-table': W(R(sheet([['부서', '금액'], ['영업', '10'], ['총무', '4'], ['영업', '6']]), ar(),
                       sheet([['부서', '합계'], ['영업', '16'], ['총무', '4']], cls='wk-dk'))),
    'slicer': W(R(chip('서울', 'wk-nv'), chip('부산'), chip('대구')), sheet([['지역', '합계'], ['서울', '20,000']], cls='wk-dk')),
    'chart-type': W(R(
        C(bars((18, 34, 26)), cap('비교')),
        C('<svg viewBox="0 0 60 40" width="60" height="40" aria-hidden="true"><polyline points="4,32 20,22 36,26 56,8" fill="none" stroke="#0b376d" stroke-width="3"/>'
          '<circle cx="56" cy="8" r="3.5" fill="#c9922e"/></svg>', cap('흐름')),
        C('<i class="wk-pie"></i>', cap('비율')))),
    'combo-chart': W('<svg viewBox="0 0 150 56" width="150" height="56" aria-hidden="true">'
                     '<rect x="12" y="30" width="22" height="24" fill="#0b376d"/><rect x="46" y="20" width="22" height="34" fill="#0b376d"/>'
                     '<rect x="80" y="26" width="22" height="28" fill="#0b376d"/><rect x="114" y="12" width="22" height="42" fill="#0b376d"/>'
                     '<polyline points="23,24 57,14 91,18 125,5" fill="none" stroke="#c9922e" stroke-width="3"/>'
                     '<circle cx="23" cy="24" r="3" fill="#c9922e"/><circle cx="57" cy="14" r="3" fill="#c9922e"/>'
                     '<circle cx="91" cy="18" r="3" fill="#c9922e"/><circle cx="125" cy="5" r="3" fill="#c9922e"/></svg>',
                     cap('막대 = 매출 · 선 = 달성률')),
    'dedupe': W(sheet([['이름', '전화'], ['김○○', '1234'], ['김○○ ✕', '1234'], ['이○○', '5678']], {2: 'wk-rd wk-x'})),
    'text-to-columns': W('<span class="wk-fx">김○○,010,서울</span>', ar('↓'),
                         sheet([['이름', '전화', '지역'], ['김○○', '010', '서울']], {1: 'wk-y'})),
    'concat': W(fx('=A2&amp;B2'), sheet([['성', '이름', '합친 칸'], ['김', '○○', '김○○']], {(1, 2): 'wk-y'})),
    'date-func': W(R(chip('오늘 3/1'), ar(), chip('마감 3/15')), chip('14일 남음', 'wk-g')),
    'subtotal': W(sheet([['지역 ▾', '금액'], ['서울', '12,000'], ['서울', '8,000'], ['<b>보이는 줄 합계</b>', '<b>20,000</b>']], {3: 'wk-y'})),
    'macro': W(R(chip('● 기록', 'wk-rd'), ar(), chip('▶ 실행', 'wk-g')), cap('정렬 → 색칠 → 인쇄를 한 번에')),

    # ── 문서 작성 ──
    'style': W(R(doc('<b class="wk-h1">1. 사업 개요</b>' + ln() + ln('70%'), 'max-width:130px'),
                 C(chip('제목 1', 'wk-nv'), chip('제목 2'), chip('본문')))),
    'toc': W(doc('<span class="wk-tc"><b>1. 개요</b><i></i><b>1</b></span><span class="wk-tc"><b>2. 추진 계획</b><i></i><b>3</b></span>'
                 '<span class="wk-tc"><b>3. 예산</b><i></i><b>7</b></span>')),
    'mail-merge': W(R(doc('<b>{이름}</b> 님께<br>초대합니다', 'max-width:96px'), ar(),
                      C(fl('김○○ 님께'), fl('이○○ 님께'), fl('박○○ 님께')))),
    'track-changes': W(doc('회의는 <s class="wk-del">3시</s> <u class="wk-ins">4시</u>에 엽니다.'), cap('지운 글은 빨강 · 넣은 글은 파랑')),
    'header-footer': W(doc('<span class="wk-hf">머리글 · 보고서 이름</span>' + ln() + ln('60%') + '<span class="wk-hf">바닥글 · - 2 -</span>',
                           'max-width:180px')),
    'footnote': W(doc('매출이 늘었습니다.<sup class="wk-sup">1)</sup><span class="wk-fn"><sup class="wk-sup">1)</sup> 출처: ○○ 통계</span>')),
    'page-break': W(R(page(ln() + ln('60%') + '<b class="wk-brk">쪽 나누기</b>', 'width:100px'),
                      page('<b>2장 제목</b>' + ln() + ln('70%'), 'width:100px'))),
    'section-break': W(R(page('세로', 'width:44px;height:60px;justify-content:center'),
                         page('가로', 'width:76px;height:46px;justify-content:center')), cap('구역이 다르면 방향도 다르게')),
    'indent-tab': W(doc('<span class="wk-in">제목 줄</span><span class="wk-in" style="margin-left:20px">들여 쓴 줄</span>'
                        '<span class="wk-in" style="margin-left:40px">한 번 더 들여 쓴 줄</span>')),
    'numbering': W(doc('<b>1. 추진 배경</b><br><span style="margin-left:14px">가. 현황</span><br><span style="margin-left:28px">1) 세부 내용</span>')),
    'caption': W('<b class="wk-cap">표 1. 월별 매출</b>', sheet([['월', '매출'], ['1월', '120'], ['2월', '135']])),
    'template': W(R(fl('📄 보고서 틀', 'wk-y'), ar(), C(fl('3월 보고서'), fl('4월 보고서'), fl('5월 보고서')))),
    'find-replace': W(mail(('찾을 말', '고객님'), ('바꿀 말', '회원님')), chip('모두 바꾸기 · 12곳', 'wk-nv')),

    # ── 발표 자료 ──
    'slide-master': W(R(sl(LG + T + B + B, 86), ar(), sl(LG + T + B, 42), sl(LG + T + B, 42), sl(LG + T + B, 42)),
                      cap('마스터 한 곳을 고치면 전부 바뀜')),
    'layout': W(R(C(sl('<i class="wk-bt" style="margin:auto"></i>', 70), cap('제목만')),
                  C(sl(T + BK, 70), cap('제목+내용')),
                  C(sl(T + '<span class="wk-two">' + BK + BK + '</span>', 70), cap('두 칸')))),
    'placeholder': W(sl('<span class="wk-ph">제목을 입력하십시오</span><span class="wk-ph">내용</span>', 170, 'wk-flat')),
    'theme': W(R('<span class="wk-th"><i style="background:#061b3a"></i><i style="background:#0b376d"></i><i style="background:#c9922e"></i><b>가 Aa</b></span>',
                 '<span class="wk-th"><i style="background:#228b5e"></i><i style="background:#e3f4ea"></i><i style="background:#c7381f"></i>'
                 '<b style="font-family:serif">가 Aa</b></span>'), cap('색·글꼴을 한 벌로')),
    'speaker-notes': W(sl(T + B + B, 110), nt('노트: 여기서 사례부터 말하기', 'wk-y')),
    'presenter-view': W(R(C(sl(T + B + B, 96), cap('청중 화면')),
                          C(R(sl(T + B, 54), C(chip('노트', 'wk-y'), chip('다음 쪽'))), cap('내 화면')))),
    'transition': W('<div class="wk-tr">' + sl('<b>1</b>', 104) + sl('<b>2</b>', 104, 'wk-push') + '</div>', cap('다음 쪽으로 넘어가는 효과')),
    'animation': W(sl('<span class="wk-s1">① 문제</span><span class="wk-s2">② 방법</span><span class="wk-s3">③ 결과</span>', 150, 'wk-tx')),
    'align-distribute': W(R('<span class="wk-al"><i style="margin-top:9px"></i><i style="margin-left:2px"></i><i style="margin:16px 0 0 14px"></i></span>',
                            ar(), '<span class="wk-al wk-ok"><i></i><i></i><i></i></span>'), cap('줄 맞춤 + 같은 간격')),
    'group': W('<span class="wk-gp"><i></i><i style="border-radius:50%;background:#c9922e"></i><i style="background:#228b5e"></i></span>',
               cap('점선 안은 한 덩어리로 이동')),
    'slide-size': W(R('<span class="wk-fr" style="width:80px;height:45px">16:9</span><span class="wk-fr" style="width:60px;height:45px">4:3</span>'
                      '<span class="wk-fr" style="width:36px;height:50px">A4</span>')),
    'handout': W(R(page('<span class="wk-g6"><i></i><i></i><i></i><i></i><i></i><i></i></span>', 'width:62px;padding:6px'),
                   cap('종이 한 장에<br>슬라이드 6쪽'))),

    # ── 메일·일정 ──
    'cc-bcc': W(mail(('받는 사람', '김○○'), ('참조', '이○○ 팀장'), ('숨은 참조', '박○○'))),
    'reply-all': W(R(chip('답장 → 1명'), chip('전체 답장 → 4명', 'wk-nv')), cap('받는 사람 + 참조 모두에게')),
    'mail-rule': W(chip('조건: 제목에 "견적"'), ar('↓'), chip('자동으로 📁 견적 폴더', 'wk-y')),
    'label-folder': W('<div class="wk-mail"><span>' + chip('거래처', 'wk-y') + '견적 문의</span><span>' + chip('세금', 'wk-g')
                      + '신고 안내</span><span>' + chip('강의', 'wk-rd') + '일정 확인</span></div>'),
    'auto-reply': W('<span class="wk-bub">문의드립니다.</span><span class="wk-bub wk-me">자동 응답: 3/5까지 부재중입니다.</span>'),
    'signature': W(doc('감사합니다.<span class="wk-fn"><b>김○○</b> 대리 · 가상상사<br>010-0000-0000</span>')),
    'scheduled-send': W(R(chip('보내기 ▾', 'wk-nv'),
                          '<div class="wk-dd"><span>지금 보내기</span><span class="wk-y">내일 오전 9:00 ✓</span></div>')),
    'mail-thread': W('<div class="wk-mail"><span><b>김○○</b>견적 문의 ' + chip('3') + '</span><span style="padding-left:20px">↳ 이○○ · 답장</span>'
                     '<span style="padding-left:32px">↳ 김○○ · 답장</span></div>'),
    'subject-line': W(nt('✕ 안녕하세요', 'wk-rd'), nt('○ [요청] 3/5까지 견적서 회신', 'wk-g')),
    'attachment-link': W(fl('📎 영상.mp4 · 2GB ✕', 'wk-rd'), ar('↓'), fl('🔗 링크로 공유', 'wk-g')),
    'calendar-invite': W(doc('<b>주간 회의</b> · 3/5(목) 14:00', 'text-align:center'),
                         R(chip('수락', 'wk-g'), chip('미정'), chip('거절', 'wk-rd'))),
    'recurring-event': W(sheet([['', '월', '화', '수'], ['1주', '↻ 회의', '', ''], ['2주', '↻ 회의', '', ''], ['3주', '↻ 회의', '', '']],
                               col(1, (1, 2, 3), 'wk-y'), rn=True)),
    'shared-calendar': W(sheet([['', '월', '화'], ['김○○', '회의', ''], ['이○○', '', '출장'], ['박○○', '휴가', '휴가']],
                               {(1, 1): 'wk-y', (2, 2): 'wk-g', (3, 1): 'wk-rd', (3, 2): 'wk-rd'}, rn=True)),

    # ── 협업·파일 ──
    'share-permission': W('<div class="wk-mail"><span><b>김○○</b>' + chip('보기') + '</span><span><b>이○○</b>' + chip('댓글', 'wk-y')
                          + '</span><span><b>박○○</b>' + chip('편집', 'wk-g') + '</span></div>'),
    'link-share': W('<div class="wk-dd"><span class="wk-nv">🔒 초대한 사람만</span><span>🏢 우리 조직</span><span>🌐 링크가 있는 누구나</span></div>'),
    'version-history': W('<div class="wk-mail"><span class="wk-y"><b>오늘 14:20</b>김○○ · 현재</span><span><b>어제 17:05</b>이○○ ↩ 되돌리기</span>'
                         '<span><b>3/1 09:10</b>김○○</span></div>'),
    'comment-mention': W(R(doc('매출 <span class="wk-y">1,200</span>' + ln() + ln('60%'), 'max-width:92px'),
                           '<span class="wk-bub wk-me" style="max-width:128px"><b>@이○○</b> 숫자 확인 부탁드려요</span>')),
    'co-edit': W(doc('매출이<i class="wk-cur wk-cg">김</i> 전달보다<i class="wk-cur wk-cr">이</i> 늘었습니다.'), cap('두 사람이 동시에 고치는 중')),
    'cloud-sync': W(R(fl('💻 내 컴퓨터'), ar('⇄'), fl('☁ 클라우드')), chip('✓ 같은 상태', 'wk-g')),
    'shared-drive': W(mail(('주인', '팀 (개인 아님)'), ('구성원', '김○○ · 이○○ · 박○○'), bar='📁 팀 공용 폴더')),
    'file-naming': W(nt('✕ 보고서_최종_진짜최종.docx', 'wk-rd'), nt('○ 20260301_보고서_v02.docx', 'wk-g')),
    'pdf-convert': W(R(fl('📝 문서.docx'), ar(), fl('📕 문서.pdf', 'wk-y')), cap('모양이 굳어 어디서나 같게')),
    'ocr': W(R('<span class="wk-ph2">견적서 12,000원</span>', ar(), doc('<span class="wk-y">견적서 12,000원</span>', 'max-width:124px;white-space:nowrap;padding:6px 8px')),
             cap('사진 속 글자 → 복사되는 글자')),
    'pdf-merge-split': W(R(fl('A.pdf'), '<b>+</b>', fl('B.pdf'), ar(), fl('합본.pdf', 'wk-y')), R(fl('합본.pdf'), ar(), fl('3~5쪽.pdf', 'wk-g'))),
    'zip': W(R(C(fl('📄 문서'), fl('🖼 사진'), fl('📊 표')), ar(), fl('🗜 자료.zip', 'wk-y'))),
    'survey-form': W(R(doc('<b>만족도는?</b><br>◉ 좋음<br>○ 보통', 'max-width:86px'), ar(),
                       sheet([['응답', '만족도'], ['1', '좋음'], ['2', '보통']], rn=True))),
    'backup': W(R(fl('💻 원본'), ar(), C(fl('☁ 사본 1', 'wk-g'), fl('💾 사본 2', 'wk-g')))),

    # ── 데이터 다루기 ──
    'csv': W('<span class="wk-fx">김○○,사과,12000</span>', ar('↓'), sheet([['이름', '품목', '금액'], ['김○○', '사과', '12000']])),
    'encoding': W(R(doc('ê¹€ ì‚¬ê³¼', 'max-width:96px;white-space:nowrap;background:#fbe9e5;color:#a02a15'), ar(),
                    doc('김○○ 사과', 'max-width:96px;white-space:nowrap;background:#e3f4ea;color:#14613f')), cap('UTF-8 로 다시 열기')),
    'tidy-table': W(sheet([['날짜', '품목', '수량'], ['3/1', '사과', '3'], ['3/1', '배', '5']], {1: 'wk-y'}), cap('한 줄 = 한 건 · 한 열 = 한 가지')),
    'header-row': W(sheet([['이름', '품목', '금액'], ['김○○', '사과', '12,000']], cls='wk-dk'), cap('↑ 맨 윗줄 = 열 이름')),
    'data-type': W(sheet([['칸에 든 값', '형식'], ['12,000', '숫자'], ['"12,000원"', '글자'], ['2026-03-01', '날짜']],
                         {(1, 1): 'wk-g', (2, 1): 'wk-y', (3, 1): 'wk-st'})),
    'key-column': W(sheet([['번호', '이름'], ['C001', '김○○'], ['C002', '김○○'], ['C003', '이○○']], col(0, (1, 2, 3), 'wk-y'))),
    'lookup-table': W(sheet([['코드', '품목', '단가'], ['A01', '사과', '1,200'], ['B02', '배', '900']], cls='wk-dk'),
                      cap('자주 찾는 값은 따로 한 표에')),
    'raw-vs-report': W(R(C(cap('입력용 원본'), sheet([['품목', '금액'], ['사과', '12,000'], ['사과', '8,000']])), ar(),
                         C(cap('보고용'), sheet([['품목', '합계'], ['사과', '20,000']], cls='wk-dk')))),
    'data-cleaning': W(R(sheet([['지역'], ['서울 '], ['서울시'], ['seoul']], col(0, (1, 2, 3), 'wk-rd')), ar(),
                         sheet([['지역'], ['서울'], ['서울'], ['서울']], col(0, (1, 2, 3), 'wk-g')))),
    'dashboard': W(R('<span class="wk-tile"><small>매출</small><b>1,200</b></span><span class="wk-tile"><small>신규</small><b>38</b></span>',
                     bars((16, 28, 22, 40)))),
    'kpi': W('<span class="wk-tile" style="width:170px"><small>재구매율 · 목표 50%</small><b>42%</b><i class="wk-pr"><i></i></i></span>'),
    'sample-data': W(R(sheet([['이름', '전화'], ['██', '████']], {1: 'wk-rd'}), ar(),
                       sheet([['이름', '전화'], ['김○○', '010-0000']], {1: 'wk-g'})), cap('진짜 값은 가리고 가짜로')),

    # ── 업무 문서 종류 ──
    'minutes': W('<b class="wk-cap">회의록 · 결정 1건</b>', sheet([['할 일', '담당', '기한'], ['견적 받기', '김○○', '3/5']], cls='wk-dk')),
    'agenda': W(doc('<b class="wk-h1">회의 안건 (30분)</b>1. 일정 확정 · 10분<br>2. 예산 검토 · 20분')),
    'approval-doc': W(R(doc('<b class="wk-h1">품의서</b>노트북 구입', 'max-width:100px'),
                        sheet([['담당', '팀장', '대표'], ['✓', '✓', '　']], {(1, 0): 'wk-g', (1, 1): 'wk-g'}))),
    'bullet-report': W(doc('<b>□ 현황</b><br><span style="margin-left:12px">○ 매출 12% 증가</span><br><span style="margin-left:24px">- 신규 고객 38명</span>')),
    'one-page': W(page('<b class="wk-nv wk-bar">결론: 3월 행사 진행</b><span class="wk-two"><i class="wk-st">근거 1</i><i class="wk-st">근거 2</i></span>'
                       '<i class="wk-y wk-bar">다음 행동</i>', 'width:176px')),
    'official-letter': W(doc('<b>수신</b> ○○기관장<br><b>제목</b> 협조 요청<span class="wk-fn" style="text-align:center"><b>가상상사 대표 (직인)</b></span>')),
    'weekly-report': W(sheet([['이번 주 한 일', '다음 주 할 일'], ['견적 발송', '계약 검토'], ['행사 준비', '행사 진행']], cls='wk-dk')),
    'work-log': W(sheet([['시간', '한 일'], ['09:00', '메일 답장'], ['10:30', '견적서 작성'], ['14:00', '거래처 회의']], rn=True)),
    'checklist-doc': W(doc('<span class="wk-ok2">☑ 장소 예약</span><span class="wk-ok2">☑ 안내 문자</span><span class="wk-in">☐ 명찰 인쇄</span>',
                           'max-width:150px')),
    'sop': W(R(chip('① 접수', 'wk-nv'), ar(), chip('② 확인', 'wk-nv'), ar(), chip('③ 발송', 'wk-nv')), cap('누가 해도 같은 순서')),
    'handover': W(mail(('맡은 일', '월말 정산'), ('파일 위치', '공유 폴더/정산'), ('연락처', '거래처 김○○'), bar='인수인계서')),
    'quotation': W(sheet([['항목', '수량', '금액'], ['강의', '2', '400,000'], ['교재', '20', '100,000'], ['<b>합계</b>', '', '<b>500,000</b>']],
                         {3: 'wk-y'})),
    'proposal': W(doc('<b>1. 문제</b> 준비 시간 부족<br><b>2. 제안</b> 틀 만들어 쓰기<br><b>3. 효과</b> 준비 시간 줄이기')),
}

EXTRA_CSS = r'''
<style>
.dm .wk{display:flex;flex-direction:column;gap:5px;align-items:center;width:100%;font-size:12.5px;line-height:1.35;color:#061b3a}
.dm .wk-r{display:flex;gap:6px;align-items:center;justify-content:center;max-width:100%}
.dm .wk-c{display:flex;flex-direction:column;gap:3px;align-items:center}
.dm .wk-cp{font-size:12.5px;font-weight:800;color:#344054;text-align:center;line-height:1.3}
.dm .wk-ar{color:#b77c1e;font-weight:900;font-size:16px;line-height:1;flex:none}
.dm .wk-sheet{border-collapse:collapse;background:#fff;font-size:12.5px;line-height:1.3}
.dm .wk-sheet th,.dm .wk-sheet td{border:1px solid #cfd6e4;padding:2px 6px;text-align:left;white-space:nowrap;color:#061b3a;font-weight:400}
.dm .wk-sheet th{background:#eef2f8;color:#0b376d;font-weight:800}
.dm .wk-sheet.wk-dk th{background:#0b376d;color:#fff;border-color:#0b376d}
.dm .wk-sheet .wk-n{text-align:right}
.dm .wk-sheet .wk-ct{text-align:center}
.dm .wk-sheet .wk-rn,.dm .wk-sheet.wk-dk .wk-rn{background:#eef2f8;color:#344054;font-weight:700;text-align:center;border-color:#cfd6e4}
.dm .wk-sheet.wk-dk th.wk-rn{background:#0b376d;border-color:#0b376d}
.dm .wk .wk-y{background:#fdf3dc;color:#061b3a}
.dm .wk .wk-g{background:#e3f4ea;color:#14613f}
.dm .wk .wk-rd{background:#fbe9e5;color:#a02a15}
.dm .wk .wk-st{background:#eef2f8;color:#061b3a}
.dm .wk .wk-nv{background:#0b376d;color:#fff;border-color:#0b376d}
.dm .wk .wk-sel{outline:2px solid #c9922e;outline-offset:-2px}
.dm .wk .wk-x{text-decoration:line-through}
.dm .wk-ch{display:inline-block;border-radius:999px;padding:1px 9px;font-weight:800;font-size:12.5px;background:#fff;color:#0b376d;border:1px solid #9fb0cc;white-space:nowrap}
.dm .wk-fx{font-family:Consolas,Menlo,monospace;background:#fff;border:1px solid #9fb0cc;border-radius:5px;padding:2px 8px;font-size:12.5px;font-weight:700;white-space:nowrap}
.dm .wk-fx i{color:#8a5f12;font-style:italic;font-weight:900}
.dm .wk-f{display:inline-block;background:#fff;border:1px solid #9fb0cc;border-radius:5px;padding:1px 7px;font-weight:700;white-space:nowrap}
.dm .wk-nt{display:block;border:1px solid #cfd6e4;border-radius:6px;padding:2px 9px;font-weight:700;text-align:left;background:#fff}
.dm .wk-dd{background:#fff;border:1px solid #9fb0cc;border-radius:6px;box-shadow:0 4px 10px rgba(6,27,58,.15);padding:2px 0;text-align:left;overflow:hidden}
.dm .wk-dd span{display:block;padding:1px 10px;white-space:nowrap}
.dm .wk-doc{background:#fff;border:1px solid #cfd6e4;border-radius:4px;box-shadow:0 2px 5px rgba(6,27,58,.1);padding:6px 10px;text-align:left;width:100%;max-width:226px;box-sizing:border-box}
.dm .wk-doc b{color:#0b376d}
.dm .wk-h1{display:block;font-size:14.5px;font-weight:900;color:#0b376d}
.dm .wk-ln{display:block;height:4px;border-radius:2px;background:#cfd6e4;margin:5px 0}
.dm .wk-pg{background:#fff;border:1px solid #9fb0cc;border-radius:3px;padding:5px 7px;display:flex;flex-direction:column;gap:3px;text-align:center;flex:none;box-sizing:border-box;font-weight:700}
.dm .wk-pg .wk-ln{margin:2px 0}
.dm .wk-brk{border-top:2px dashed #c7381f;color:#a02a15;padding-top:2px}
.dm .wk-bar{display:block;border-radius:3px;padding:1px 6px}
.dm .wk-pa{border:2px dashed #0b376d;padding:6px;background:#fff}
.dm .wk-cap{font-weight:800;color:#0b376d}
.dm .wk-tc{display:flex;align-items:baseline;gap:5px}
.dm .wk-tc i{flex:1;border-bottom:2px dotted #667085}
.dm .wk-del{color:#c7381f;text-decoration:line-through}
.dm .wk-ins{color:#0b4fb3;text-decoration:underline;font-weight:800}
.dm .wk-hf{display:block;background:#fdf3dc;border-radius:3px;padding:0 6px;text-align:center;font-weight:700}
.dm .wk-sup{font-size:12.5px;color:#a02a15;font-weight:800;vertical-align:baseline}
.dm .wk-fn{display:block;border-top:1px solid #9fb0cc;margin-top:4px;padding-top:3px}
.dm .wk-in{display:block;border-left:3px solid #c9922e;padding-left:6px;margin-top:2px}
.dm .wk-ok2{display:block;color:#14613f;font-weight:800}
.dm .wk-ok2+.wk-in{border-left:0;padding-left:0}
.dm .wk-mail{background:#fff;border:1px solid #cfd6e4;border-radius:8px;overflow:hidden;width:100%;max-width:230px;text-align:left}
.dm .wk-mail>span{display:flex;gap:7px;align-items:center;padding:2px 9px;border-bottom:1px solid #eef2f8}
.dm .wk-mail>span:last-child{border-bottom:0}
.dm .wk-mail>span>b{flex:none;color:#0b376d;min-width:58px}
.dm .wk-mb{display:block;background:#0b376d;color:#fff;font-weight:800;padding:2px 9px}
.dm .wk-bub{display:block;align-self:flex-start;background:#fff;border:1px solid #cfd6e4;border-radius:10px 10px 10px 2px;padding:2px 9px;max-width:190px;text-align:left}
.dm .wk-bub.wk-me{align-self:flex-end;background:#fdf3dc;border-color:#e3c98e;border-radius:10px 10px 2px 10px}
.dm .wk-cur{display:inline-block;font-size:12.5px;font-weight:800;color:#fff;border-radius:3px 3px 3px 0;padding:0 3px;margin:0 2px;line-height:1.25}
.dm .wk-cg{background:#228b5e;box-shadow:-2px 0 0 #228b5e}
.dm .wk-cr{background:#c7381f;box-shadow:-2px 0 0 #c7381f}
.dm .wk-sl{background:#fff;border:1.5px solid #9fb0cc;border-radius:4px;aspect-ratio:16/9;display:flex;flex-direction:column;gap:3px;padding:5px;position:relative;flex:none;box-sizing:border-box;overflow:hidden}
.dm .wk-flat{aspect-ratio:auto;height:78px}
.dm .wk-bt{display:block;height:5px;width:60%;background:#0b376d;border-radius:2px;flex:none}
.dm .wk-bb{display:block;height:3px;width:100%;background:#cfd6e4;border-radius:2px;flex:none}
.dm .wk-bk{display:block;flex:1;background:#dfe5ee;border-radius:2px}
.dm .wk-lg{position:absolute;right:4px;top:4px;width:7px;height:7px;border-radius:50%;background:#c9922e}
.dm .wk-two{display:flex;gap:4px;flex:1}
.dm .wk-two i{flex:1;border-radius:3px;text-align:center}
.dm .wk-ph{display:grid;place-items:center;border:1.5px dashed #9fb0cc;border-radius:3px;color:#344054;font-weight:700;flex:1}
.dm .wk-th{display:flex;align-items:center;gap:3px;background:#fff;border:1px solid #cfd6e4;border-radius:6px;padding:4px 7px}
.dm .wk-th i{width:13px;height:22px;border-radius:3px;border:1px solid #cfd6e4}
.dm .wk-th b{margin-left:3px;font-size:14px}
.dm .wk-tr{position:relative;width:104px;overflow:hidden;border-radius:4px}
.dm .wk-tr .wk-sl{align-items:center;justify-content:center;font-size:18px;color:#0b376d}
.dm .wk-tr .wk-push{position:absolute;inset:0;background:#fdf3dc;animation:wkpush 3.6s infinite ease-in-out}
.dm .wk-tx{justify-content:center;padding:6px 14px;font-weight:800;gap:1px;text-align:left}
.dm .wk-s1{animation:wkshow1 4.5s infinite}.dm .wk-s2{animation:wkshow2 4.5s infinite}.dm .wk-s3{animation:wkshow3 4.5s infinite}
.dm .wk-al{display:flex;gap:4px;width:74px;height:40px;background:#fff;border:1px solid #cfd6e4;border-radius:4px;padding:5px;box-sizing:border-box}
.dm .wk-al i{width:15px;height:15px;background:#0b376d;border-radius:3px;flex:none}
.dm .wk-al.wk-ok{justify-content:space-between;align-items:center}
.dm .wk-al.wk-ok i{background:#228b5e}
.dm .wk-gp{display:flex;gap:8px;border:2px dashed #0b376d;padding:8px 10px;background:#fff}
.dm .wk-gp i{width:24px;height:24px;background:#0b376d}
.dm .wk-fr{display:grid;place-items:center;background:#fff;border:2px solid #0b376d;border-radius:3px;font-weight:800;color:#0b376d;flex:none;box-sizing:border-box}
.dm .wk-g6{display:grid;grid-template-columns:1fr 1fr;gap:4px}
.dm .wk-g6 i{aspect-ratio:16/10;background:#dfe5ee;border:1px solid #9fb0cc;border-radius:2px}
.dm .wk-ph2{display:inline-block;background:#d9d2c3;border:1px solid #9a927f;padding:5px 7px;font-style:italic;font-weight:700;color:#3a3427;transform:rotate(-4deg);white-space:nowrap}
.dm .wk-bars{display:flex;align-items:flex-end;gap:5px;height:40px;border-bottom:2px solid #0b376d;padding:0 3px}
.dm .wk-bars i{width:12px;background:#0b376d;border-radius:2px 2px 0 0}
.dm .wk-pie{display:block;width:40px;height:40px;border-radius:50%;background:conic-gradient(#0b376d 0 55%,#c9922e 55% 82%,#cfd6e4 82% 100%)}
.dm .wk-tile{display:flex;flex-direction:column;background:#fff;border:1px solid #cfd6e4;border-radius:8px;padding:4px 10px;text-align:left;box-sizing:border-box}
.dm .wk-tile small{font-size:12.5px;font-weight:700;color:#344054}
.dm .wk-tile b{font-size:19px;line-height:1.2;color:#0b376d}
.dm .wk-pr{display:block;height:7px;background:#eef2f8;border-radius:4px;margin:3px 0 2px;overflow:hidden}
.dm .wk-pr i{display:block;height:100%;width:84%;background:#228b5e}
@keyframes wkpush{0%,30%{transform:translateX(100%)}50%,100%{transform:none}}
@keyframes wkshow1{0%,8%{opacity:0}16%,100%{opacity:1}}
@keyframes wkshow2{0%,33%{opacity:0}41%,100%{opacity:1}}
@keyframes wkshow3{0%,58%{opacity:0}66%,100%{opacity:1}}
@media(prefers-reduced-motion:reduce){.dm .wk *{animation:none!important}}
</style>
'''
