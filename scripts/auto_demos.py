# 업무 자동화 패턴 사전의 작은 흐름 그림 견본(HTML+CSS) — slug 로 auto_data 의 용어와 짝을 짓는다
"""견본은 「시작 조건 → 단계 → 결과」를 작은 상자와 화살표로 보여 준다.

    · 부품: b(상자) · bi(한 줄 상자) · flow(화살표로 잇기) · col(세로로 쌓기) · t(표 줄) · cap(아래 한 줄)
    · 클래스·움직임 이름은 모두 au 로 시작한다. 화살표가 차례로 짙어지는 움직임 하나만 쓴다.
"""

GD, NV, OK, NO, DASH = 'au-gd', 'au-nv', 'au-ok', 'au-no', 'au-dash'


def b(ico, label, cls=''):
    """아이콘이 위, 낱말이 아래인 상자."""
    em = '<em>' + ico + '</em>' if ico else ''
    return '<div class="au-box ' + cls + '">' + em + '<span>' + label + '</span></div>'


def bi(label, cls=''):
    """한 줄짜리 낮은 상자(세로로 쌓을 때)."""
    return '<div class="au-box au-in ' + cls + '"><span>' + label + '</span></div>'


def flow(*parts, ar='→'):
    out = []
    for n, p in enumerate(parts):
        if n:
            out.append('<i class="au-ar au-d' + str(min(n, 3)) + '">' + ar + '</i>')
        out.append(p)
    return '<div class="au-flow">' + ''.join(out) + '</div>'


def col(*parts):
    return '<div class="au-col">' + ''.join(parts) + '</div>'


def t(*rows):
    """표 줄. 줄은 '글자' 또는 ('글자', 'hd|new|del|hi|bad')."""
    out = []
    for r in rows:
        txt, cls = (r, '') if isinstance(r, str) else r
        out.append('<div class="au-r ' + ('au-' + cls if cls else '') + '">' + txt + '</div>')
    return '<div class="au-tb">' + ''.join(out) + '</div>'


def cap(text):
    return '<div class="au-cap">' + text + '</div>'


def wrap(*parts):
    return '<div class="au-w">' + ''.join(parts) + '</div>'


def chip(text, cls=''):
    return '<i class="au-ch ' + cls + '">' + text + '</i>'


def bar(label, width, n, cls=''):
    return ('<div class="au-bar"><span>' + label + '</span><i class="au-tr"><i class="' + cls + '" style="width:' + width
            + '"></i></i><span>' + n + '</span></div>')


DOC = '<div class="au-doc">' + '<i></i>' * 6 + '</div>'
SLIDES = '<div class="au-sl">' + ''.join('<div><b>' + s + '</b><i></i><i></i></div>' for s in ('표지', '본문', '정리')) + '</div>'
CARDS = '<div class="au-cd">' + ''.join('<div>' + s + '</div>' for s in ('1', '2', '3', '4')) + '</div>'
CHART = ('<div class="au-chart">' + ''.join('<i style="height:' + str(h) + 'px"' + (' class="au-red"' if h > 50 else '') + '></i>'
                                            for h in (22, 26, 20, 58, 24, 21)) + '</div>')

DEMOS = {
    # ── 자동화 기본 개념
    'workflow': wrap(flow(b('①', '답 도착'), b('②', '표에 기록'), b('③', '알림')), cap('순서대로 이어 놓은 일')),
    'trigger': wrap(flow(b('🔔', '새 답 도착', GD), b('▶️', '자동화 시작', NV)), cap('「언제」 움직이나')),
    'action': wrap(flow(b('🔔', '신호', DASH), b('✉️', '메일 보내기', NV)), cap('「무엇을」 하나')),
    'condition': flow(b('❓', '10만 원 이상?', GD),
                      col('<div class="au-br"><i class="au-ar au-d1">예 →</i>' + bi('팀장 알림', OK) + '</div>',
                          '<div class="au-br"><i class="au-ar au-d2">아니오 →</i>' + bi('기록만') + '</div>'), ar=''),
    'loop-each': flow(t('1. 김○○ ✔', '2. 이○○ ✔', ('3. 박○○ …', 'hi')), b('🔁', '한 줄씩 같은 일', NV)),
    'schedule': flow(b('⏰', '매일 9시', GD), b('⚙️', '표 정리'), b('🔔', '알림', OK)),
    'webhook': flow(b('🛒', '주문 발생'), b('📡', '즉시 전달', NV), b('📋', '내 표')),
    'integration': flow(b('📧', '메일'), b('📊', '표'), b('💬', '메신저'), ar='⇄'),
    'human-approval': flow(b('📝', '초안'), b('✋', '확인', GD), b('📤', '발송', OK)),
    'run-log': t(('시각 · 한 일 · 결과', 'hd'), '09:00 · 표 정리 · ✔', '09:05 · 알림 · ✔', ('09:10 · 발송 · ✖', 'bad')),
    'fail-alert': flow(b('⚙️', '실행'), b('✖', '실패', NO), b('🚨', '나에게 알림', GD)),
    'retry': flow(b('✖', '1차 실패', NO), b('🔁', '5분 뒤 다시'), b('✔', '성공', OK)),
    'nocode': wrap(flow(b('🧩', '블록 고르기'), b('🔗', '선 잇기'), b('▶️', '실행', NV)), cap('코드 없이 화면에서 조립')),
    'agent': flow(b('🎯', '목표'), b('🤖', '스스로 계획·실행', NV), b('📦', '결과')),

    # ── 모으기
    'form-to-sheet': flow(b('📝', '응답'), t(('이름 · 답', 'hd'), '김○○ · 참석', ('이○○ · 참석', 'new'))),
    'mail-attach-save': flow(b('📧', '메일'), b('📎', '첨부'), b('📁', '폴더 저장', OK)),
    'web-watch': flow(b('🌐', '공고 페이지'), b('⏰', '매일 확인'), b('📋', '새 글만 표로', OK)),
    'receipt-to-sheet': flow(b('🧾', '영수증 사진'), t(('날짜 · 금액', 'hd'), '12/3 · 8,500', ('12/4 · 12,000', 'new'))),
    'survey-tally': '<div class="au-bars">' + bar('만족', '70%', '21') + bar('보통', '20%', '6', 'au-g2') + bar('불만', '10%', '3', 'au-g3') + '</div>',
    'chat-to-list': flow(b('💬', '대화'), t('☐ 견적 보내기', '☐ 장소 예약', '☐ 자료 공유')),
    'card-scan': flow(b('🪪', '명함 사진'), t(('이름 · 전화', 'hd'), '홍○○ · 010-…', '김○○ · 010-…')),

    # ── 정리·변환
    'bulk-rename': flow(t('IMG_01', 'IMG_02', 'IMG_03'), t(('행사_01', 'new'), ('행사_02', 'new'), ('행사_03', 'new'))),
    'auto-folder': flow(b('📄', '새 파일'), col(bi('📁 계약서'), bi('📁 영수증', OK), bi('📁 사진'))),
    'merge-sheets': flow(col(bi('1월 표'), bi('2월 표'), bi('3월 표')), b('📊', '합친 표 한 장', OK)),
    'dedupe': t('김○○ · 010-1234', ('김○○ · 010-1234', 'del'), '이○○ · 010-5678'),
    'format-convert': flow(b('📄', '한글 문서'), b('🔄', '변환'), b('📕', 'PDF', OK)),
    'clean-data': flow(t('2026.12.3', '26/12/04', '12월 5일'), t(('2026-12-03', 'new'), ('2026-12-04', 'new'), ('2026-12-05', 'new'))),
    'meeting-summary': flow(b('🎙️', '회의 녹음'), b('📝', '받아쓰기'), b('📌', '요약 3줄', OK)),
    'extract-fields': flow(b('📄', '계약서'), t('상대 · ○○상사', '금액 · 300만 원', '기한 · 12/31')),
    'summarize-long': flow(DOC, b('📌', '핵심 3줄', OK)),
    'archive-old': wrap(flow(b('📄', '1년 지난 파일'), b('📦', '보관함', GD)), cap('지우지 않고 옮기기')),

    # ── 알리기·보내기
    'timed-alert': '<div class="au-toast">🔔 <b>금요일 17시</b><br>주간 보고 낼 시간입니다</div>',
    'cond-alert': flow(b('📊', '값 확인'), b('❗', '기준 넘음', NO), b('🔔', '알림', GD)),
    'mail-merge': flow(t('김○○', '이○○', '박○○'), col(bi('김○○ 님께'), bi('이○○ 님께'), bi('박○○ 님께'))),
    'reply-draft': flow(b('📩', '받은 메일'), b('📝', '답장 초안', DASH), b('✋', '보고 발송', GD)),
    'auto-reply': '<div class="au-chat"><div class="au-q">영업시간이 언제예요?</div><div class="au-a">🤖 10시~20시입니다</div></div>',
    'event-remind': flow(b('📅', '내일 14시 회의'), b('🔔', '하루 전 알림', GD)),
    'daily-digest': flow(col(bi('메일 12통'), bi('일정 3건'), bi('할 일 5개')), b('🌅', '아침 요약 한 통', OK)),
    'follow-up': flow(b('📤', '견적 발송'), b('⏳', '3일 무응답'), b('📞', '다시 연락', GD)),

    # ── 만들기
    'form-fill': flow(t('이름 · 홍○○', '날짜 · 12/14'), b('📄', '신청서 빈칸 채움', OK)),
    'weekly-report': flow(b('📊', '이번 주 기록'), b('📝', '보고서 초안', DASH), b('✋', '검토', GD)),
    'quote-draft': flow(b('🛒', '품목·수량'), t(('품목 · 금액', 'hd'), '현수막 · 50,000', ('합계 · 50,000', 'hi'))),
    'contract-draft': flow(b('📑', '표준 양식'), b('✍️', '이름·금액 채움'), b('⚖️', '사람 검토', GD)),
    'scheduled-post': flow(b('📝', '글 작성'), b('⏰', '수 10시', GD), b('📢', '자동 게시', OK)),
    'card-batch': flow(b('📄', '원고 한 편'), CARDS),
    'cert-batch': flow(t('김○○', '이○○', '박○○'), b('📜', '양식'), b('🎓', '수료증 3장', OK)),
    'slide-draft': flow(b('📋', '개요'), SLIDES),
    'minutes-to-tasks': flow(b('📝', '회의록'), t(('할 일 · 담당 · 기한', 'hd'), '견적 · 김 · 12/16', '예약 · 이 · 12/18')),

    # ── 점검·판단
    'anomaly': wrap(CHART, cap('평소와 다른 값 하나')),
    'due-soon': t(('보고서 · D-1', 'bad'), ('견적 회신 · D-2', 'hi'), '자료 준비 · D-9'),
    'checklist-check': t('✔ 제목 있음', '✔ 날짜 있음', ('✖ 서명 없음', 'bad')),
    'classify-label': t('늦게 와요 ' + chip('배송'), '돈 돌려주세요 ' + chip('환불', 'au-c2'), '색이 달라요 ' + chip('교환', 'au-c3')),
    'prioritize': t(('① 오늘 마감 견적', 'hi'), '② 내일 회의 자료', '③ 다음 주 정리'),
    'review-queue': flow(b('🤖', 'AI 결과'), col(bi('대기 1'), bi('대기 2')), b('👀', '사람 검수', GD)),
    'compare-diff': t('제3조 납기', ('− 12월 20일까지', 'del'), ('+ 12월 27일까지', 'new')),
    'missing-check': t(('이름 · 전화', 'hd'), '김○○ · 010-…', ('이○○ · (빈칸)', 'bad')),

    # ── 업종별 예시 패턴
    'booking-confirm': flow(b('📅', '예약 접수'), '<div class="au-toast">💬 토 14시<br>예약 확인</div>'),
    'review-reply': flow(b('⭐', '새 리뷰'), b('📝', '답글 초안', DASH), b('✋', '사장님 확인', GD)),
    'low-stock': flow(b('📦', '우유 3개'), b('⚠️', '5개 이하', NO), b('🔔', '주문 알림', GD)),
    'daily-sales': flow(b('🧾', '오늘 주문'), t(('12/14 매출', 'hd'), '카드 · 320,000', '현금 · 85,000')),
    'attendance-tally': t(('이름 · 출석 · 판정', 'hd'), '김○○ · 8/8 · 수료', ('이○○ · 5/8 · 미달', 'bad')),
    'homework-collect': flow(col(bi('김○○ 과제'), bi('이○○ 과제')), b('📁', '과제 폴더'), b('📋', '제출 명단', OK)),
    'material-send': flow(b('📚', '강의 자료'), b('🔗', '링크'), b('👥', '수강생 전원', OK)),
    'feedback-summary': flow(b('🗳️', '설문 30건'), col(bi('😊 좋았던 점', OK), bi('🛠 고칠 점', GD))),
    'official-draft': flow(b('🗒️', '메모 3줄'), b('📄', '공문 초안', DASH), b('✋', '결재', GD)),
    'complaint-sort': flow(b('📨', '민원 글'), col(chip('도로'), chip('환경', 'au-c2'), chip('복지', 'au-c3'))),
    'schedule-gather': flow(col(bi('김 · 화·목'), bi('이 · 목·금'), bi('박 · 수·목')), b('📅', '모두 되는 날 목', OK)),
    'inquiry-faq': flow(b('❓', '문의'), b('📖', '자주 묻는 답'), b('💬', '답변 초안', DASH)),
    'tax-invoice-list': t(('거래처 · 금액 · 발행', 'hd'), '○○상사 · 33만 · ✔', ('△△기획 · 55만 · 미발행', 'hi')),
    'repurpose': flow(b('📝', '블로그 글'), col(bi('🎬 숏폼 대본'), bi('🖼 카드뉴스'), bi('뉴스레터'))),

    # ── 안전하게
    'mask-pii': flow(t('홍길동', '010-1234-5678'), t(('홍*동', 'new'), ('010-****-5678', 'new'))),
    'least-privilege': flow(b('🤖', '자동화'), t(('✔ 읽기', 'new'), ('✖ 수정', 'bad'), ('✖ 삭제', 'bad'))),
    'undoable': flow(b('💾', '백업 먼저', GD), b('⚙️', '실행'), b('↩️', '되돌리기', OK)),
    'dry-run': flow(b('🧪', '시험 실행', DASH), b('👀', '결과만 보기'), b('▶️', '진짜 실행', NV)),
    'small-start': flow(b('🌱', '3건만'), b('✔', '확인', OK), b('📈', '전체 300건', NV)),
    'confirm-before-send': ('<div class="au-dlg"><b>30명에게 보낼까요?</b><span>받는 사람·내용을 확인하세요</span>'
                            '<div><i class="au-btn">취소</i><i class="au-btn au-go">보내기</i></div></div>'),
    'cost-cap': ('<div class="au-bars"><div class="au-cap au-l">이번 달 8,000 / 10,000원</div>'
                 '<i class="au-tr au-big"><i class="au-g2" style="width:80%"></i></i>'
                 '<div class="au-cap au-l">한도에 닿으면 자동으로 멈춤</div></div>'),
    'off-switch': wrap(flow(b('⚙️', '자동화 5개 실행 중'), b('⏹', '멈춤', NO)), cap('한 번에 전체 정지')),
    'secret-keep': flow(b('🔑', '비밀번호·키'), b('🚫', 'AI에 입력 금지', NO), b('🔐', '보관함에만', OK)),
}

EXTRA_CSS = r'''
<style>
.dm .au-w{display:flex;flex-direction:column;align-items:center;gap:7px;width:100%}
.dm .au-flow{display:flex;align-items:center;justify-content:center;gap:4px;width:100%;max-width:100%}
.dm .au-col{display:flex;flex-direction:column;gap:4px;min-width:0;align-items:stretch}
.dm .au-box{flex:0 1 auto;min-width:0;background:#fff;border:1.5px solid #9fb0cc;border-radius:10px;padding:6px 6px;font-size:12.5px;font-weight:800;color:#061b3a;text-align:center;line-height:1.3;word-break:keep-all;overflow-wrap:anywhere;display:flex;flex-direction:column;align-items:center;gap:2px}
.dm .au-box em{font-style:normal;font-size:18px;line-height:1.1}
.dm .au-box.au-in{flex-direction:row;justify-content:center;padding:4px 8px;border-radius:8px;white-space:nowrap}
.dm .au-box.au-nv{background:#0b376d;border-color:#0b376d;color:#fff}
.dm .au-box.au-gd{background:#fff7e6;border-color:#c9922e}
.dm .au-box.au-ok{background:#e9f6ef;border-color:#228b5e;color:#12553a}
.dm .au-box.au-no{background:#fdecea;border-color:#c7381f;color:#8f2412}
.dm .au-box.au-dash{border-style:dashed;border-color:#0b376d;background:#eef2f8}
.dm .au-ar{flex:none;font-size:13.5px;font-weight:900;color:#0b376d;white-space:nowrap;animation:auon 3.6s ease-in-out infinite}
.dm .au-ar.au-d2{animation-delay:.6s}.dm .au-ar.au-d3{animation-delay:1.2s}
.dm .au-ar:empty{display:none}
.dm .au-br{display:flex;align-items:center;gap:4px;justify-content:flex-start}
.dm .au-tb{flex:0 1 auto;min-width:0;max-width:100%;background:#fff;border:1.5px solid #9fb0cc;border-radius:8px;overflow:hidden}
.dm .au-r{font-size:12.5px;font-weight:700;color:#061b3a;padding:3px 8px;line-height:1.35;text-align:left;white-space:nowrap;overflow:hidden;text-overflow:ellipsis;border-top:1px solid #dfe5ef}
.dm .au-r:first-child{border-top:0}
.dm .au-r.au-hd{background:#0b376d;color:#fff;font-weight:800}
.dm .au-r.au-new{background:#e9f6ef;color:#12553a}
.dm .au-r.au-hi{background:#fff3d6}
.dm .au-r.au-bad{background:#fdecea;color:#8f2412}
.dm .au-r.au-del{text-decoration:line-through;color:#8f2412;background:#fdecea}
.dm .au-cap{font-size:12.5px;font-weight:700;color:#344054;text-align:center}
.dm .au-cap.au-l{text-align:left}
.dm .au-ch{display:inline-block;font-size:12.5px;font-weight:800;border-radius:999px;padding:1px 8px;background:#0b376d;color:#fff;text-align:center}
.dm .au-ch.au-c2{background:#c7381f}.dm .au-ch.au-c3{background:#228b5e}
.dm .au-bars{display:flex;flex-direction:column;gap:6px;width:100%;max-width:230px}
.dm .au-bar{display:grid;grid-template-columns:34px 1fr 22px;gap:6px;align-items:center;font-size:12.5px;font-weight:800;color:#061b3a}
.dm .au-tr{display:block;height:12px;background:#dfe5ef;border-radius:6px;overflow:hidden}
.dm .au-tr.au-big{height:16px;border-radius:8px}
.dm .au-tr i{display:block;height:100%;background:#0b376d;border-radius:6px}
.dm .au-tr i.au-g2{background:#c9922e}.dm .au-tr i.au-g3{background:#c7381f}
.dm .au-doc{display:flex;flex-direction:column;gap:5px;width:62px;background:#fff;border:1.5px solid #9fb0cc;border-radius:8px;padding:8px 7px}
.dm .au-doc i{display:block;height:4px;border-radius:2px;background:#9fb0cc}
.dm .au-doc i:nth-child(3n){width:70%}
.dm .au-sl{display:flex;gap:4px}
.dm .au-sl div{width:46px;height:30px;background:#fff;border:1.5px solid #9fb0cc;border-radius:5px;padding:3px 4px;display:flex;flex-direction:column;gap:3px}
.dm .au-sl b{font-size:12.5px;line-height:1;color:#061b3a;transform:scale(.8);transform-origin:left top;white-space:nowrap}
.dm .au-sl i{display:block;height:3px;border-radius:2px;background:#c9922e}
.dm .au-sl i:last-child{width:60%;background:#9fb0cc}
.dm .au-cd{display:grid;grid-template-columns:repeat(2,30px);gap:4px}
.dm .au-cd div{height:30px;border-radius:6px;background:#0b376d;color:#fff;font-size:12.5px;font-weight:900;display:grid;place-items:center}
.dm .au-cd div:nth-child(even){background:#c9922e}
.dm .au-chart{display:flex;align-items:flex-end;gap:7px;height:60px;border-bottom:2px solid #9fb0cc;padding:0 6px}
.dm .au-chart i{display:block;width:16px;border-radius:4px 4px 0 0;background:#0b376d}
.dm .au-chart i.au-red{background:#c7381f}
.dm .au-toast{background:#fff;border:1.5px solid #c9922e;border-left-width:5px;border-radius:10px;padding:7px 11px;font-size:13px;font-weight:700;color:#061b3a;line-height:1.4;text-align:left;box-shadow:0 4px 10px rgba(6,27,58,.12)}
.dm .au-chat{display:flex;flex-direction:column;gap:6px;width:100%;max-width:230px}
.dm .au-q,.dm .au-a{font-size:12.5px;font-weight:700;padding:5px 10px;border-radius:12px;line-height:1.35;max-width:88%}
.dm .au-q{align-self:flex-start;background:#fff;border:1.5px solid #9fb0cc;color:#061b3a;border-bottom-left-radius:3px}
.dm .au-a{align-self:flex-end;background:#0b376d;color:#fff;border-bottom-right-radius:3px}
.dm .au-dlg{background:#fff;border:1.5px solid #9fb0cc;border-radius:12px;padding:8px 12px;display:flex;flex-direction:column;gap:4px;font-size:12.5px;color:#344054;font-weight:700;box-shadow:0 4px 10px rgba(6,27,58,.12)}
.dm .au-dlg b{font-size:14px;color:#061b3a}
.dm .au-dlg div{display:flex;gap:6px;justify-content:flex-end}
.dm .au-btn{font-size:12.5px;font-weight:800;border-radius:999px;padding:2px 11px;border:1.5px solid #9fb0cc;color:#061b3a;background:#fff}
.dm .au-btn.au-go{background:#228b5e;border-color:#228b5e;color:#fff}
@keyframes auon{0%,100%{opacity:.4}25%,55%{opacity:1}}
@media(prefers-reduced-motion:reduce){.dm .au-ar{animation:none!important}}
</style>
'''
