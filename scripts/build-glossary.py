#!/usr/bin/env python3
# AI 자료실의 용어 사전 페이지(/ux-ui/ 등)를 데이터 파일에서 정적 HTML 로 만드는 생성기
"""용어 사전 페이지 생성 — 일상어로 찾고, 견본을 보고, AI 요청 문장을 복사한다.

    python scripts/build-glossary.py

원본
    scripts/uxui_data.py · motion_data.py    용어(쉬운 말·정식 이름·설명·요청 문장·헷갈리는 말)
    scripts/uxui_demos.py · motion_demos.py  미니 견본(HTML 조각, 모션은 CSS 애니메이션)

원칙
    · 스크립트가 꺼져 있어도 모든 용어·요청 문장이 보인다(펼침은 스크립트가 켜질 때만 접는다).
    · 외부 글꼴·라이브러리를 쓰지 않는다. 견본은 진짜 HTML 이다.
    · 요청 문장의 표기 — 칸 이름은 [대괄호], 바꿀 값은 {중괄호}.
"""
import importlib
import json
import os
import sys
from urllib.parse import quote

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sp = importlib.import_module('build-static-pages')
esc, BASE = sp.esc, sp.BASE

PAGES = [
    dict(
        data='uxui_data', demos='uxui_demos', path='/ux-ui/', crumb='UX/UI 디자인 용어',
        eyebrow='AI 자료실 · 용어 사전',
        h1='UX/UI 디자인 용어 — 이름을 몰라도 찾고, AI에게 정확히 요청하기',
        dek='"아래에서 올라오는 창", "누르면 펼쳐지는 목록"… 머릿속 화면의 <b>정식 이름</b>을 알면 AI가 한 번에 알아듣습니다. '
            '쉬운 말로 찾고, 견본을 눌러 보고, 요청 문장을 복사해 챗GPT·클로드·제미나이에 붙여 넣으세요.',
        title='UX/UI 디자인 용어 사전 — 쉬운 말로 찾고 AI 요청 문장 복사 | 소셜앤비즈',
        desc='히어로 섹션·CTA·모달·토스트·아코디언·반응형까지 UX/UI 디자인 용어를 쉬운 말로 찾고, 눌러 보는 견본과 '
             'AI에게 바로 붙여 넣는 요청 문장을 함께 제공합니다. 로그인 없이 무료.',
        keywords='UX 용어, UI 용어, 디자인 용어 사전, 바이브 코딩 용어, AI 화면 요청, 히어로 섹션, CTA, 모달, 토스트',
        examples=['아래에서 올라오는 창', '누르면 펼쳐지는', '잠깐 떴다 사라지는', '글자가 흐려요', '휴대폰에서 깨져요'],
        role='UX/UI 디자이너 겸 프런트엔드 개발자',
        ref_label='내 화면', ref_value='{지금 화면 설명 또는 캡처 첨부}',
        fmt='바꾼 화면(코드) + 바꾼 이유 3줄',
        guard='기존 색·글꼴은 그대로 두고, 접근성(명도 대비·키보드 조작)과 휴대폰 화면을 지킬 것',
        sources=[
            ('MDN Web Docs', 'https://developer.mozilla.org/ko/', '웹 표준 용어와 HTML·CSS 기능'),
            ('WAI-ARIA Authoring Practices Guide', 'https://www.w3.org/WAI/ARIA/apg/patterns/', '탭·아코디언·모달 같은 부품의 표준 이름과 동작'),
            ('WCAG 2.2', 'https://www.w3.org/TR/WCAG22/', '명도 대비·터치 영역 등 접근성 기준'),
            ('Material Design 3', 'https://m3.material.io/components', '부품 이름과 쓰임'),
            ('Apple Human Interface Guidelines', 'https://developer.apple.com/design/human-interface-guidelines', '모바일 화면 용어'),
            ('Nielsen Norman Group', 'https://www.nngroup.com/articles/ten-usability-heuristics/', '사용성 10원칙과 UX 용어'),
        ],
        inspired=('UI 디자인 주문 사전', 'https://nondev-thinking.web.app/ui/',
                  '일상어로 찾고 요청 문장을 복사하는 구성을 참고했습니다. 용어 풀이·견본·요청 문장은 이 페이지에서 새로 썼고, '
                  'UX 기본 개념·디자인 기초·헷갈리는 말 구분·접근성 기준을 더했습니다.'),
    ),
    dict(
        data='motion_data', demos='motion_demos', path='/motion/', crumb='모션 그래픽',
        eyebrow='AI 자료실 · 용어 사전',
        h1='모션 그래픽 용어 — 편집 프로그램 없이, 말로 주문하는 움직이는 영상',
        dek='"글자가 타닥타닥 찍히는 것", "숫자가 올라가는 것"… 움직임의 <b>정식 이름</b>을 알면 AI가 영상으로 만들어 줍니다. '
            '실제로 움직이는 견본을 보고, 요청 문장을 복사해 클로드 코드·코덱스 같은 AI 작업 도구에 붙여 넣으세요.',
        title='모션 그래픽 용어 사전 — 움직이는 견본과 AI 요청 문장 | 소셜앤비즈',
        desc='키프레임·이징·하단 자막 바·키네틱 타이포·카운트 업·로고 스팅까지 모션 그래픽 용어를 쉬운 말로 찾고, 실제로 움직이는 견본과 '
             'AI에게 바로 붙여 넣는 요청 문장, 말로 영상을 만드는 6단계를 함께 제공합니다. 로그인 없이 무료.',
        keywords='모션 그래픽 용어, 모션그래픽, 키프레임, 이징, 키네틱 타이포, 하이퍼프레임, 리모션, AI 영상 만들기, 클로드 코드 영상',
        examples=['글자가 타닥타닥 찍히는', '숫자가 올라가는', '이름 자막', '통통 튀는', '화면이 넘어가는'],
        step2='움직이는 견본 보기',
        role='모션 그래픽 디자이너',
        ref_label='내 자료', ref_value='{대본·로고·사진 파일 또는 참고 영상 설명}',
        ctx='만드는 도구: {하이퍼프레임 / 리모션 / 캡컷}, 화면 비율: {16:9 / 9:16}, 길이: {15초}, 보는 사람: {주 시청자}',
        fmt='장면 계획표(초·화면·움직임·소리) 먼저 → 확인받은 뒤 미리보기',
        guard='글자는 읽을 시간(한 줄 2초 이상)을 주고, 번쩍임·과한 흔들림은 넣지 말 것. 음악·글꼴·사진은 사용 허락된 것만 쓸 것',
        sources=[
            ('HyperFrames 공식 저장소 (HeyGen)', 'https://github.com/heygen-com/hyperframes', 'HTML·CSS로 쓴 화면을 영상 파일로 굽는 오픈소스 도구(Apache 2.0). 2026-12-13 확인'),
            ('Remotion 공식 문서', 'https://www.remotion.dev/docs/', '리액트 코드로 영상을 만드는 도구. 회사 규모에 따라 유료 라이선스가 필요하니 원문 확인'),
            ('MDN — CSS 애니메이션', 'https://developer.mozilla.org/ko/docs/Web/CSS/CSS_animations/Using_CSS_animations', '키프레임·반복·지연 같은 움직임의 표준 용어'),
            ('MDN — easing-function', 'https://developer.mozilla.org/en-US/docs/Web/CSS/easing-function', '이징(가속·감속) 곡선의 정의'),
            ('Material Design 3 — Motion', 'https://m3.material.io/styles/motion/overview', '움직임의 길이와 이징 권장값'),
            ('WCAG 2.2 — 2.3.3 Animation from Interactions', 'https://www.w3.org/TR/WCAG22/#animation-from-interactions', '움직임 줄이기 설정을 존중하는 기준'),
        ],
        videos=[
            ('G-CREATOR', '편집 프로그램 없이 말 한마디로 만든 모션그래픽 (클로드 코드 + 하이퍼프레임)', 'https://youtu.be/KTTFfbI5sEQ'),
            ('달비의 작업실', '2026 하이퍼프레임 올인원 무료 강의', 'https://youtu.be/PcY0oV2sx1k'),
            ('G-CREATOR', '오케스트레이션으로 모션그래픽 만들기 (계획 담당·실행 담당 나누기)', 'https://www.youtube.com/watch?v=AaowXC6bPzQ'),
        ],
        inspired=('모션그래픽 주문 사전', 'https://nondev-thinking.web.app/motion/',
                  '일상어로 찾고 요청 문장을 복사하는 구성을 참고했습니다. 용어 풀이·움직이는 견본·요청 문장은 이 페이지에서 새로 썼고, '
                  '만드는 6단계·브리프 예시·헷갈리는 말 구분·저작권과 움직임 줄이기 기준을 더했습니다.'),
        intro='''        <section class="gl-b" id="order">
          <h2>말로 영상을 만드는 순서 — 6단계</h2>
          <p>AI 작업 도구(클로드 코드·코덱스 등)에 영상 도구를 붙이면, 편집 프로그램을 몰라도 <b>글로 주문해 영상 파일</b>을 받습니다. 용어는 아래 사전에서 고르면 됩니다.</p>
          <ol class="gl-how">
            <li><b>준비</b> — 대본·로고·사진을 한 폴더에 모으고 화면 비율과 길이를 정합니다.</li>
            <li><b>브리프 쓰기</b> — 목적·보는 사람·장면 수·분위기를 한 장으로 적습니다.</li>
            <li><b>계획 확인</b> — AI가 낸 장면 계획표(초·화면·움직임)를 먼저 보고 고칩니다.</li>
            <li><b>미리보기</b> — 굽기 전에 재생해 박자와 글자 크기를 봅니다.</li>
            <li><b>짚어서 고치기</b> — “3~5초 구간의 제목만”처럼 구간과 대상을 찍어 말합니다.</li>
            <li><b>렌더링·자산화</b> — 영상 파일로 굽고, 잘된 브리프는 다음에 다시 쓰게 저장합니다.</li>
          </ol>
          <p><b>브리프 예시</b> — { } 안만 내 상황으로 바꿔 붙여 넣으세요.</p>
          <pre id="glBrief"><b>[R·참조]</b> 내 자료: {대본 파일, 로고 파일, 사진 3장}
<b>[R·역할]</b> 모션 그래픽 디자이너
<b>[T·지시]</b> {우리 강좌 모집 안내}를 {15}초 모션 그래픽 영상으로 만들어 줘. 만들기 전에 장면 계획표부터 보여 주고 내 확인을 받아.
<b>[C·맥락]</b> 만드는 도구: {하이퍼프레임}, 화면 비율: {9:16}, 보는 사람: {40~60대 소상공인}, 분위기: {밝고 또렷하게}
<b>[F·형식]</b> 장면 3개(문제 → 해결 → 신청 안내), 장면마다 큰 글자 한 줄 + 아이콘 하나. 계획표 칸은 초·화면·움직임·소리
<b>[E·예외]</b> 한 줄 자막은 2초 이상, 번쩍임·과한 흔들림 금지, 음악·글꼴·사진은 사용 허락된 것만. 모르는 정보는 지어내지 말고 [확인 필요]로 표시</pre>
          <button type="button" data-copy="glBrief">브리프 예시 복사</button>
        </section>
''',
    ),
]

REF_SITE = ('모두의 AI 교실 주문 사전', 'https://nondev-thinking.web.app/')
REF_NOTE = '일상어로 찾고 요청 문장을 복사하는 구성을 참고했습니다. 용어 선정·풀이·견본·요청 문장은 이 페이지에서 새로 썼습니다.'


def mk(data, path, crumb, h1, dek, desc, keywords, examples, role, ref_label, ref_value, ctx, fmt, guard, sources, step2='견본으로 뜻 확인하기'):
    """사전 한 쪽의 설정 묶음 — 공통 값(머리말·참고 표기)을 채워 준다."""
    return dict(data=data + '_data', demos=data + '_demos', path=path, crumb=crumb, eyebrow='AI 자료실 · 용어 사전', h1=h1, dek=dek,
                title='%s 사전 — 쉬운 말로 찾고 AI 요청 문장 복사 | 소셜앤비즈' % crumb, desc=desc + ' 로그인 없이 무료.', keywords=keywords,
                examples=examples, role=role, ref_label=ref_label, ref_value=ref_value, ctx=ctx, fmt=fmt, guard=guard, sources=sources,
                step2=step2, inspired=(REF_SITE[0], REF_SITE[1], REF_NOTE))


PAGES += [
    mk('video', '/video-edit/', '영상 편집 용어', '영상 편집 용어 — 편집 앱과 AI에게 정확히 시키는 말',
       '"말 사이 빈 곳을 잘라 줘", "뒤 배경을 지워 줘"… 편집의 <b>정식 이름</b>을 알면 앱 메뉴도, AI 지시도 쉬워집니다.',
       '컷 편집·점프 컷·B롤·색 보정·크로마키·자막·내보내기까지 영상 편집 용어를 쉬운 말로 찾고 AI 요청 문장을 복사합니다.',
       '영상 편집 용어, 컷 편집, 점프 컷, 색 보정, 크로마키, 쇼츠 편집, 캡컷 용어',
       ['말 사이 빈 곳', '배경을 지우는', '화면 안에 작은 화면', '색이 칙칙해요', '파일이 너무 커요'],
       '영상 편집자', '내 영상', '{촬영본 설명 또는 파일}', '편집 도구: {캡컷 / 브루 / 프리미어}, 올릴 곳: {유튜브 / 쇼츠 / 릴스}, 길이: {1분}',
       '편집 순서(단계별) + 각 단계에서 누를 메뉴 이름', '원본 파일은 지우지 말고 사본으로 작업할 것. 음악·글꼴·영상은 사용 허락된 것만 쓸 것',
       [('YouTube 고객센터 — 업로드 권장 인코딩 설정', 'https://support.google.com/youtube/answer/1722171?hl=ko', '해상도·프레임 레이트·코덱 권장값'),
        ('MDN — 웹 동영상 코덱 안내', 'https://developer.mozilla.org/ko/docs/Web/Media/Guides/Formats/Video_codecs', '코덱·컨테이너의 정의')]),
    mk('work', '/work-tools/', '업무 도구 용어', '업무 도구 용어 — 엑셀·문서·메일 기능의 이름을 알면 AI가 대신 합니다',
       '"첫 줄이 따라오게", "같은 이름끼리 합계"… 기능의 <b>정식 이름</b>을 알면 AI가 수식과 순서를 바로 알려 줍니다.',
       '조건부 서식·피벗 테이블·XLOOKUP·메일 머지·변경 내용 추적까지 엑셀·문서·메일·협업 도구의 기능 이름을 쉬운 말로 찾고 AI 요청 문장을 복사합니다.',
       '엑셀 용어, 구글 시트 기능, 피벗 테이블, 조건부 서식, 메일 머지, 업무 자동화 용어',
       ['첫 줄이 따라오게', '같은 이름끼리 합계', '값에 따라 색칠', '이름만 바꿔 여러 장', '누가 고쳤는지'],
       '사무 자동화에 밝은 업무 도우미', '내 파일', '{표·문서 설명 또는 첨부}', '쓰는 도구: {엑셀 / 구글 시트 / 한글 / 워드}, 내 수준: {초보}',
       '따라 할 순서(메뉴 이름 포함) + 수식이 있으면 수식과 뜻풀이', '원본은 사본을 만든 뒤 작업할 것. 개인정보가 든 열은 가리고 예시 값으로 설명할 것',
       [('Microsoft 지원 — Excel 도움말', 'https://support.microsoft.com/ko-kr/excel', '엑셀 기능과 함수의 공식 설명'),
        ('Google 문서 편집기 고객센터', 'https://support.google.com/docs/?hl=ko', '구글 시트·문서·프레젠테이션 기능'),
        ('Microsoft 지원 — Word 도움말', 'https://support.microsoft.com/ko-kr/word', '스타일·목차·메일 머지 등 문서 기능')]),
    mk('vibe', '/vibe-coding/', '바이브 코딩 용어', '바이브 코딩 용어 — 코딩을 몰라도 AI와 대화로 만들 때 만나는 말',
       '"올리다", "되돌리다", "빨간 글씨가 떴어요"… 개발 현장의 <b>정식 이름</b>을 알면 AI와 말이 통합니다.',
       '프런트엔드·백엔드·API·깃·커밋·배포·환경 변수·에이전트·MCP까지 바이브 코딩에 필요한 용어를 쉬운 말로 찾고 AI 요청 문장을 복사합니다.',
       '바이브 코딩 용어, 코딩 용어 사전, 깃 용어, 배포 뜻, API 뜻, AI 코딩 도구 용어, 클로드 코드 용어',
       ['인터넷에 올리는', '이전으로 되돌리는', '빨간 글씨 오류', '비밀번호 같은 키', 'AI가 기억하는 범위'],
       '비개발자를 돕는 시니어 개발자', '내 프로젝트', '{폴더 구조·오류 메시지·화면 캡처}', '쓰는 도구: {클로드 코드 / 코덱스 / 커서}, 내 수준: {코딩 처음}',
       '쉬운 말 설명 → 바꾼 내용 → 내가 확인할 방법 3줄', '비밀값(키·비밀번호)은 화면에 적지 말 것. 지우거나 되돌리기 어려운 작업은 먼저 물어볼 것',
       [('MDN Web Docs 용어 사전', 'https://developer.mozilla.org/ko/docs/Glossary', '웹 개발 용어의 표준 정의'),
        ('Git 공식 문서 (Pro Git)', 'https://git-scm.com/book/ko/v2', '저장소·커밋·브랜치 등 깃 개념'),
        ('GitHub Docs', 'https://docs.github.com/ko', '풀 리퀘스트·협업 용어'),
        ('Model Context Protocol 소개', 'https://modelcontextprotocol.io/introduction', 'AI 도구 연결 규격(MCP)의 정의')]),
    mk('app', '/app-features/', '프로그램 기능 용어', '프로그램 기능 용어 — "이런 기능 넣어 줘"를 정확한 이름으로',
       '"지운 걸 되살리는 것", "문자로 본인 확인"… 기능의 <b>정식 이름</b>을 알면 앱 주문이 한 번에 통합니다.',
       '회원 가입·소셜 로그인·임시 저장·검색 필터·푸시 알림·결제 연동·예약 달력·관리자 화면까지 앱·웹 서비스의 기능 이름을 쉬운 말로 찾고 AI 요청 문장을 복사합니다.',
       '앱 기능 용어, 프로그램 기능 이름, CRUD 뜻, 소셜 로그인, 푸시 알림, 관리자 화면, 앱 기획 용어',
       ['지운 걸 되살리는', '문자로 본인 확인', '쓰다 만 걸 저장', '조건으로 골라 보기', '관리자만 보는 화면'],
       '서비스 기획자 겸 개발자', '내 서비스', '{만들려는 앱 설명 또는 화면 캡처}', '만드는 것: {예약 앱}, 쓰는 사람: {주 사용자}, 만드는 도구: {AI 코딩 도구}',
       '기능 동작 순서(사용자 입장) → 필요한 화면 → 정해야 할 것 목록', '실제 결제·개인정보는 전문가 확인 전까지 테스트 데이터로만 다룰 것',
       [('MDN — 웹 애플리케이션 학습', 'https://developer.mozilla.org/ko/docs/Learn', '웹 서비스 기능의 기본 개념'),
        ('OWASP 치트 시트 — 인증', 'https://cheatsheetseries.owasp.org/cheatsheets/Authentication_Cheat_Sheet.html', '로그인·비밀번호 기능의 안전 기준'),
        ('개인정보보호위원회 개인정보 포털', 'https://www.privacy.go.kr/', '회원 정보 수집·보관 시 지킬 기준')]),
    mk('style', '/design-styles/', '디자인 스타일', '디자인 스타일 — "이런 느낌"을 정확한 스타일 이름으로',
       '"유리처럼 비치는", "옛날 잡지 같은"… 느낌의 <b>정식 이름</b>을 알면 AI가 원하는 분위기로 만들어 줍니다. 웹·PPT·카드뉴스·썸네일에 모두 씁니다.',
       '미니멀·글래스모피즘·뉴브루탈리즘·레트로·벤토 그리드·아이소메트릭·파스텔까지 디자인 스타일 이름을 견본과 함께 찾고 AI 요청 문장을 복사합니다.',
       '디자인 스타일 종류, 글래스모피즘, 뉴모피즘, 미니멀 디자인, 레트로 디자인, 벤토 그리드, 디자인 느낌 용어',
       ['유리처럼 비치는', '옛날 느낌', '깔끔하고 여백 많은', '굵은 테두리와 원색', '입체처럼 보이는 그림'],
       '아트 디렉터', '내 자료', '{로고·사진·참고 이미지}', '만드는 것: {카드뉴스 / PPT / 웹페이지}, 보는 사람: {주 독자}',
       '색 3가지(코드 포함)·글꼴·모양 규칙을 먼저 제안 → 확인 뒤 적용', '글자와 배경의 명도 대비를 지키고, 본문 글자는 작게 하지 말 것',
       [('Material Design 3', 'https://m3.material.io/', '공개 디자인 체계의 색·모양·움직임 규칙'),
        ('Nielsen Norman Group — 디자인 유행 해설', 'https://www.nngroup.com/topic/visual-design/', '스타일별 사용성 장단점'),
        ('WCAG 2.2', 'https://www.w3.org/TR/WCAG22/', '명도 대비 등 접근성 기준')], step2='견본으로 느낌 보기'),
    mk('auto', '/automation/', '업무 자동화 패턴', '업무 자동화 패턴 — 반복 일을 "이 패턴으로 바꿔 줘"라고 말하기',
       '"답이 오면 표에 쌓이게", "아침마다 알려 주게"… 자동화의 <b>패턴 이름</b>을 알면 AI가 순서와 도구를 설계해 줍니다.',
       '트리거·액션·예약 실행·폼 응답 쌓기·맞춤 메일 발송·보고서 초안·사람 승인 단계까지 업무 자동화 패턴과 업종별 예시를 쉬운 말로 찾고 AI 요청 문장을 복사합니다.',
       '업무 자동화 패턴, 자동화 용어, 트리거 액션, 노코드 자동화, 반복 업무 줄이기, 소상공인 자동화',
       ['답이 오면 표에 쌓이게', '아침마다 알려 주게', '이름만 바꿔 보내기', '사진을 표로', '보내기 전 확인'],
       '업무 자동화 설계자', '내 업무', '{지금 손으로 하는 순서 설명}', '쓰는 도구: {구글 시트 / 메일 / 메신저}, 빈도: {매일}, 내 수준: {초보}',
       '흐름 그림(시작 조건 → 단계 → 결과) + 사람이 확인할 지점 + 시험해 볼 방법', '외부 발송·삭제·결제 전에는 반드시 사람 확인을 넣고, 개인정보는 가릴 것',
       [('Google Apps Script 문서', 'https://developers.google.com/apps-script?hl=ko', '시트·메일·폼 자동화의 공식 안내'),
        ('Microsoft Power Automate 문서', 'https://learn.microsoft.com/ko-kr/power-automate/', '트리거·액션·흐름의 정의'),
        ('개인정보보호위원회 개인정보 포털', 'https://www.privacy.go.kr/', '자동 처리 시 개인정보 기준')], step2='패턴 그림으로 흐름 보기'),
    mk('web3d', '/web-animation/', '웹 애니메이션·3D 용어', '웹 애니메이션·3D 용어 — 움직이고 입체적인 웹페이지를 주문하는 말',
       '"스크롤하면 스르륵 올라오는", "마우스를 따라 기우는"… 효과의 <b>정식 이름</b>을 알면 AI가 코드로 만들어 줍니다.',
       '스크롤 등장 효과·패럴랙스·호버·틸트 카드·마키·파티클 배경·로티·3D 모델·텍스처까지 웹 애니메이션과 3D 용어를 쉬운 말로 찾고 AI 요청 문장을 복사합니다.',
       '웹 애니메이션 용어, 스크롤 애니메이션, 패럴랙스, 호버 효과, 로티, 3D 웹, WebGL 용어',
       ['스크롤하면 올라오는', '마우스를 따라 기우는', '글자가 옆으로 흐르는', '반짝이는 배경', '돌려 보는 제품'],
       '인터랙션 디자이너 겸 프런트엔드 개발자', '내 화면', '{지금 페이지 설명 또는 캡처}', '넣을 곳: {첫 화면}, 주로 쓰는 기기: {휴대폰 / PC}',
       '바꾼 코드 + 효과가 보이는 조건 설명 2줄', '움직임 줄이기 설정에서는 효과를 끄고, 휴대폰에서 느려지지 않게 할 것',
       [('MDN — CSS 애니메이션', 'https://developer.mozilla.org/ko/docs/Web/CSS/CSS_animations/Using_CSS_animations', '키프레임·전환의 표준 용어'),
        ('MDN — WebGL', 'https://developer.mozilla.org/ko/docs/Web/API/WebGL_API', '웹 3D 그래픽의 기본 개념'),
        ('web.dev — 애니메이션 성능', 'https://web.dev/articles/animations-guide?hl=ko', '부드러운 움직임을 위한 성능 기준'),
        ('WCAG 2.2 — 2.3.3 Animation from Interactions', 'https://www.w3.org/TR/WCAG22/#animation-from-interactions', '움직임 줄이기 설정을 존중하는 기준')], step2='움직이는 견본 보기'),
]

# 분류 칩 색 — 같은 분류는 같은 색(연한 바탕 + 진한 글자). 네 가지를 돌려 쓴다.
TONES = [('#e8f0fd', '#12408a'), ('#fdf3dc', '#6b4a05'), ('#e3f4ea', '#17603f'), ('#fbe9e5', '#8c2a17')]

CSS = r'''
<style>
/* ── 용어 사전(build-glossary.py) ── */
.gl-steps{display:flex;flex-wrap:wrap;gap:8px 10px;margin:18px 0 0;padding:0;list-style:none;font-weight:800;font-size:15.5px;color:var(--navy)}
.gl-steps li{display:flex;align-items:center;gap:8px;background:#fff;border:1px solid var(--line);border-radius:999px;padding:7px 14px 7px 7px}
.gl-steps b{display:grid;place-items:center;width:26px;height:26px;border-radius:50%;background:var(--navy);color:#fff;font-size:14px}
.gl-steps .free{background:#fdf3dc;border-color:#e9c986;color:#5c4208;padding-left:14px}
.gl-tools{position:sticky;top:var(--sitebar-h,64px);z-index:20;background:rgba(255,255,255,.96);backdrop-filter:blur(8px);border-bottom:1px solid var(--line);padding:12px 0}
.gl-search{display:flex;align-items:center;gap:10px;border:2px solid var(--navy);border-radius:16px;padding:0 14px;background:#fff}
.gl-search svg{flex:none;color:var(--navy)}
.gl-search input{flex:1;min-width:0;border:0;outline:0;font:inherit;font-size:18px;padding:13px 0;background:transparent;color:var(--text)}
.gl-search:focus-within{box-shadow:0 0 0 4px rgba(11,55,109,.16)}
.gl-count{flex:none;font-size:14px;font-weight:800;color:var(--gray);white-space:nowrap}
.gl-ex{display:flex;flex-wrap:wrap;align-items:center;gap:6px 8px;margin:10px 0 0;font-size:14px;color:var(--gray);font-weight:700}
.gl-ex button,.gl-cats button{font:inherit;cursor:pointer;border-radius:999px;border:1.5px solid var(--line);background:#fff;color:var(--navy);font-weight:800}
.gl-ex button{font-size:14px;padding:5px 12px}
.gl-ex button:hover,.gl-cats button:hover{border-color:var(--gold)}
.gl-cats{display:flex;gap:7px;margin:10px 0 0;overflow-x:auto;padding:2px 2px 6px;scrollbar-width:thin}
.gl-cats button{flex:none;font-size:15px;padding:8px 14px;white-space:nowrap}
.gl-cats button small{font-size:12.5px;color:var(--gray);font-weight:800;margin-left:4px}
.gl-cats button[aria-pressed="true"]{background:var(--navy);border-color:var(--navy);color:#fff}
.gl-cats button[aria-pressed="true"] small{color:#c9d6ea}
.gl-ex button:focus-visible,.gl-cats button:focus-visible,.gt button:focus-visible,.gt a:focus-visible,.gl-b button:focus-visible{outline:3px solid #8a6414;outline-offset:2px}
.gl-wrap{padding:26px 0 10px}
.gl-sec{margin:0 0 34px;scroll-margin-top:calc(var(--sitebar-h,64px) + 190px)}
.gl-sec>h2{font-size:24px;color:var(--navy);letter-spacing:-.04em;margin:0 0 2px;line-height:1.3}
.gl-sec>p{margin:0 0 14px;color:var(--gray);font-size:15.5px}
.gl-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;align-items:start}
.gt{background:#fff;border:1px solid var(--line);border-radius:18px;padding:16px;display:flex;flex-direction:column;gap:10px;scroll-margin-top:calc(var(--sitebar-h,64px) + 200px);min-width:0}
.gt:target,.gt.hit{border-color:var(--gold);box-shadow:0 0 0 3px rgba(201,146,46,.25)}
.gt h3{margin:0;font-size:18.5px;line-height:1.42;color:var(--navy);letter-spacing:-.03em;word-break:keep-all}
.gt .nm{margin:0;font-size:15.5px;font-weight:800;color:var(--text);word-break:keep-all}
.gt .nm span{color:var(--gray);font-weight:700}
.gt .tag{align-self:flex-start;font-size:12.5px;font-weight:900;border-radius:999px;padding:3px 10px}
.gt .star{background:#061b3a;color:#fff;margin-left:4px}
.gt .more{font:inherit;font-size:15px;font-weight:900;color:var(--navy);background:var(--light);border:1.5px solid var(--line);border-radius:12px;padding:10px 12px;cursor:pointer;text-align:left;display:flex;justify-content:space-between;gap:8px}
.gt .more::after{content:"▾";transition:transform .2s}
.gt .more[aria-expanded="true"]::after{transform:rotate(180deg)}
.gt .more:hover{border-color:var(--gold)}
.js .gt .body[hidden]{display:none}
.gt .body{display:flex;flex-direction:column;gap:10px}
.gt .body p{margin:0;font-size:16px;line-height:1.7;word-break:keep-all}
.gt .vs{background:#f3f6fb;border-left:4px solid var(--blue);border-radius:0 10px 10px 0;padding:9px 12px;font-size:15px!important}
.gt .vs b{color:var(--navy)}
.gt .ask{background:#fffaf0;border:1.5px dashed #e0c48c;border-radius:14px;padding:12px}
.gt .ask small{display:block;font-size:12.5px;font-weight:900;color:var(--gold-ink);margin:0 0 4px}
.gt .ask q{quotes:none;font-size:16px;line-height:1.7;word-break:keep-all;display:block}
.gt .acts{display:flex;flex-wrap:wrap;gap:7px}
.gt .acts button,.gt .acts a,.gl-b button{font:inherit;font-size:14.5px;font-weight:900;border-radius:999px;padding:9px 14px;cursor:pointer;border:1.5px solid var(--navy);background:var(--navy);color:#fff;line-height:1.3}
.gt .acts .sub,.gt .acts a{background:#fff;color:var(--navy);border-color:var(--line)}
.gt .acts a:hover,.gt .acts .sub:hover{border-color:var(--gold)}
.gl-none{display:none;background:var(--light);border:1px dashed #9fb0cc;border-radius:18px;padding:22px;text-align:center;font-size:16.5px;margin:0 0 30px}
.gl-none.on{display:block}
.gl-b{background:#fff;border:1.5px solid var(--line);border-top:4px solid var(--gold);border-radius:20px;padding:22px 24px;margin:0 0 30px}
.gl-b h2{font-size:22px;color:var(--navy);margin:0 0 6px;letter-spacing:-.03em}
.gl-b p{margin:0 0 12px;font-size:16px}
.gl-b pre{margin:0 0 12px;background:#0d1730;color:#e9eef8;border-radius:14px;padding:14px 16px;font:500 15px/1.75 'Pretendard','Noto Sans KR',sans-serif;white-space:pre-wrap;word-break:keep-all}
.gl-b pre b{color:#f3cf7d}
.gl-b .two{display:grid;grid-template-columns:1fr 1fr;gap:12px}
.gl-src{font-size:15px;line-height:1.75}
.gl-src ul{margin:6px 0 0;padding-left:20px}
.gl-src a{color:var(--blue);font-weight:800;text-decoration:underline;text-underline-offset:3px}
.gl-toast{position:fixed;left:50%;bottom:calc(var(--tabbar-h,0px) + 26px);transform:translate(-50%,20px);background:#061b3a;color:#fff;font-weight:800;font-size:15.5px;padding:11px 18px;border-radius:16px;opacity:0;pointer-events:none;transition:opacity .2s,transform .2s;z-index:90;width:max-content;max-width:90vw;text-align:center;word-break:keep-all;line-height:1.5}
.gl-toast.on{opacity:1;transform:translate(-50%,0)}
.sr{position:absolute;width:1px;height:1px;overflow:hidden;clip:rect(0 0 0 0);white-space:nowrap}
@media(max-width:1023px){.gl-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:640px){.gl-grid{grid-template-columns:1fr}.gl-b .two{grid-template-columns:1fr}.gl-search input{font-size:17px}.gl-count{display:none}.gl-b{padding:18px 16px}}
@media print{.gl-tools{position:static}.gt .more,.gt .acts,.gl-toast{display:none}.gt .body[hidden]{display:flex!important}}
/* ── 미니 견본 ── */
.dm{background:var(--light);border:1px solid var(--line);border-radius:14px;min-height:104px;padding:14px;display:grid;place-items:center;font-size:15px;color:var(--text);overflow:hidden}
.dm i{font-style:normal}
.dm .w{width:100%}.dm .row{display:flex;gap:7px;align-items:center}.dm .col{display:flex;flex-direction:column;gap:6px}
.dm .g3{display:grid;grid-template-columns:repeat(3,1fr);gap:5px}
.dm .bx{display:block;background:#cfd6e4;border-radius:5px;min-width:0}
.dm .sp{flex:1}
.dm .pill{display:inline-block;background:var(--gold);color:#fff;font-weight:900;font-size:12.5px;border-radius:999px;padding:4px 11px;align-self:flex-start}
.dm .bar{background:#fff;border:1px solid var(--line);border-radius:10px;padding:8px 10px}
.dm .mi{font-size:12.5px;font-weight:800;color:#344054}
.dm button{font:inherit;cursor:pointer}
.dm .pb{background:var(--navy);color:#fff;border:1.5px solid var(--navy);border-radius:999px;padding:10px 18px;font-weight:900;font-size:15px;display:inline-flex;align-items:center;gap:8px}
.dm .pb.gold{background:linear-gradient(135deg,#d6a042,#b77c1e);border-color:#b77c1e}
.dm .pb.line{background:#fff;color:var(--navy);border-color:#9fb0cc}
.dm .pb:disabled{opacity:.45;cursor:not-allowed}
.dm .pb.hv:hover,.dm .pb.hv:focus-visible{background:#0b376d;outline:3px solid #c9922e;outline-offset:2px}
.dm .pb.tr{transition:transform .25s ease,box-shadow .25s ease}.dm .pb.tr:hover{transform:scale(1.07);box-shadow:0 10px 20px rgba(6,27,58,.25)}
.dm .ib{width:44px;height:44px;border-radius:12px;border:1.5px solid #9fb0cc;background:#fff;color:var(--navy);font-size:20px;font-weight:900;position:relative}
.dm .tip::after{content:attr(data-tip);position:absolute;left:50%;top:-34px;transform:translateX(-50%);background:#061b3a;color:#fff;font-size:12.5px;font-weight:800;padding:4px 9px;border-radius:7px;opacity:0;transition:opacity .15s;white-space:nowrap}
.dm .tip:hover::after,.dm .tip:focus-visible::after{opacity:1}
.dm .tabs{display:flex;border-bottom:2px solid var(--line);width:100%}
.dm .tabs button{flex:1;background:none;border:0;border-bottom:3px solid transparent;margin-bottom:-2px;padding:8px 4px;font-weight:800;font-size:14.5px;color:var(--gray)}
.dm .tabs button[aria-pressed="true"]{color:var(--navy);border-bottom-color:var(--gold)}
.dm .pg{display:flex;gap:5px}.dm .pg button{width:36px;height:36px;border-radius:10px;border:1.5px solid var(--line);background:#fff;font-weight:800;color:var(--navy)}
.dm .pg button[aria-pressed="true"]{background:var(--navy);border-color:var(--navy);color:#fff}
.dm .seg{display:flex;background:#e4e9f2;border-radius:999px;padding:3px}
.dm .seg button{border:0;background:none;border-radius:999px;padding:7px 16px;font-weight:800;font-size:14.5px;color:#344054}
.dm .seg button[aria-pressed="true"]{background:#fff;color:var(--navy);box-shadow:0 2px 6px rgba(6,27,58,.16)}
.dm .ch{border:1.5px solid #9fb0cc;background:#fff;color:var(--navy);border-radius:999px;padding:5px 13px;font-weight:800;font-size:14px;display:inline-block}
.dm .ch[aria-pressed="true"]{background:var(--navy);border-color:var(--navy);color:#fff}
.dm .dd{position:relative;font-weight:800;font-size:14.5px}.dm .dd summary{cursor:pointer;list-style:none;background:#fff;border:1.5px solid #9fb0cc;border-radius:10px;padding:7px 12px}
.dm .dd summary::-webkit-details-marker{display:none}
.dm .dd div{display:flex;flex-direction:column;background:#fff;border:1px solid var(--line);border-radius:10px;margin-top:4px;box-shadow:0 8px 18px rgba(6,27,58,.14);font-size:13.5px}
.dm .dd div span{padding:5px 12px}
.dm .st{display:grid;place-items:center;width:28px;height:28px;border-radius:50%;background:#e4e9f2;color:#667085;font-weight:900}
.dm .st.on{background:#228b5e;color:#fff}.dm .st.now{background:var(--navy);color:#fff;box-shadow:0 0 0 4px rgba(11,55,109,.2)}
.dm .ln{width:26px;height:3px;background:#e4e9f2;border-radius:2px}.dm .ln.on{background:#228b5e}
.dm .tg{appearance:none;-webkit-appearance:none;width:46px;height:26px;border-radius:999px;background:#b9c2d0;position:relative;cursor:pointer;transition:background .2s;margin:0;flex:none}
.dm .tg::after{content:"";position:absolute;top:3px;left:3px;width:20px;height:20px;border-radius:50%;background:#fff;transition:transform .2s;box-shadow:0 1px 3px rgba(0,0,0,.3)}
.dm .tg:checked{background:#228b5e}.dm .tg:checked::after{transform:translateX(20px)}
.dm .fld{display:flex;flex-direction:column;gap:4px;font-size:13.5px;font-weight:800;color:var(--navy);width:100%;max-width:240px}
.dm .fld em{font-style:normal;color:#c7381f}
.dm .fld input:not([type=range]),.dm .fld select,.dm .inp{font:inherit;font-size:15px;font-weight:500;border:1.5px solid #9fb0cc;border-radius:10px;padding:8px 10px;background:#fff;color:var(--text);width:100%;min-height:42px}
.dm .fld input.err{border-color:#c7381f}.dm .errt{color:#b02a14;font-size:12.5px;font-weight:800}
.dm .fld progress,.dm .fld input[type=range]{width:100%;accent-color:#0b376d}
.dm .menu{display:flex;flex-direction:column;background:#fff;border:1px solid var(--line);border-top:0;border-radius:0 0 10px 10px;font-size:13.5px;box-shadow:0 8px 16px rgba(6,27,58,.12)}
.dm .menu span{padding:4px 10px}.dm .menu span:first-child{background:#eef2f8}
.dm .dim{background:rgba(6,27,58,.5);border-radius:10px;min-height:76px;display:flex;align-items:center;justify-content:center}
.dm .dlg{background:#fff;border-radius:10px;padding:9px 11px;display:flex;flex-direction:column;gap:6px;width:66%;font-size:13.5px;box-shadow:0 12px 24px rgba(0,0,0,.3)}
.dm .pop{background:#fff;border:1px solid var(--line);border-radius:10px;padding:6px 11px;font-size:13px;font-weight:800;margin-top:7px;position:relative;box-shadow:0 8px 16px rgba(6,27,58,.14)}
.dm .pop::before{content:"";position:absolute;top:-6px;left:50%;width:10px;height:10px;background:#fff;border-left:1px solid var(--line);border-top:1px solid var(--line);transform:translateX(-50%) rotate(45deg)}
.dm .snk{background:#061b3a;color:#fff;border-radius:10px;padding:9px 14px;font-size:14px;font-weight:700}.dm .snk b{color:#f3cf7d;margin-left:10px}
.dm .crd{background:#fff;border:1px solid var(--line);border-radius:10px;width:150px;box-shadow:0 4px 10px rgba(6,27,58,.08)}
.dm .acc{background:#fff;border:1px solid var(--line);border-radius:10px;font-size:14px;padding:0 10px}
.dm .acc summary{cursor:pointer;font-weight:800;padding:7px 0;color:var(--navy)}.dm .acc p{margin:0 0 8px;font-size:13.5px}
.dm .car{display:flex;gap:8px;overflow-x:auto;scroll-snap-type:x mandatory;padding-bottom:6px}
.dm .car i{flex:0 0 62%;height:52px;border-radius:10px;background:#0b376d;color:#fff;font-weight:900;display:grid;place-items:center;scroll-snap-align:center}
.dm .car i:nth-child(even){background:#c9922e}
.dm .bdg{font-size:12.5px;font-weight:900;border-radius:999px;padding:3px 10px}
.dm .av{width:38px;height:38px;border-radius:50%;color:#fff;font-weight:900;display:grid;place-items:center;border:2px solid #fff;margin-left:-8px}
.dm .av:first-child{margin-left:0}
.dm .tl{display:flex;flex-direction:column;gap:6px;border-left:3px solid #cfd6e4;padding-left:14px;font-size:13.5px}
.dm .tl span{position:relative}.dm .tl span::before{content:"";position:absolute;left:-21px;top:6px;width:11px;height:11px;border-radius:50%;background:var(--gold);border:2px solid #fff}
.dm .tb{border-collapse:collapse;font-size:13.5px;background:#fff;width:100%}
.dm .tb th{background:#0b376d;color:#fff;font-weight:800;padding:4px 10px;text-align:left}.dm .tb td{padding:4px 10px;border-bottom:1px solid var(--line)}
.dm .tb td:last-child,.dm .tb th:last-child{text-align:right}.dm .sth th{position:sticky;top:0}
.dm .sk{display:block;border-radius:5px;background:linear-gradient(90deg,#dfe5ef 25%,#f2f5fa 50%,#dfe5ef 75%);background-size:200% 100%;animation:glsk 1.3s linear infinite}
.dm .spn{display:inline-block;width:34px;height:34px;border-radius:50%;border:4px solid #cfd6e4;border-top-color:#0b376d;animation:glsp .8s linear infinite}
.dm .spn.s{width:16px;height:16px;border-width:3px;border-color:rgba(255,255,255,.4);border-top-color:#fff}
.dm .hrt{width:48px;height:48px;border-radius:50%;border:1.5px solid #9fb0cc;background:#fff;font-size:24px;color:#b9c2d0;transition:transform .15s}
.dm .hrt[aria-pressed="true"]{color:#c7381f;border-color:#c7381f;animation:glpop .35s ease}
.dm .rv{animation:glrv 2.4s ease infinite}
.dm .dg{background:#fff;border:1px solid var(--line);border-radius:8px;padding:5px 9px}
.dm .ph{width:86px;height:128px;border:3px solid #061b3a;border-radius:14px;background:#fff;display:flex;flex-direction:column;overflow:hidden}
.dm .bn{display:flex;border-top:1px solid var(--line)}.dm .bn button{flex:1;border:0;background:#fff;font-size:11.5px;font-weight:800;color:#667085;padding:6px 0}
.dm .bn button[aria-pressed="true"]{color:var(--navy);box-shadow:inset 0 3px 0 var(--gold)}
.dm .sw{font-weight:900;font-size:15px;border-radius:10px;padding:9px 13px}
@keyframes glsk{to{background-position:-200% 0}}
@keyframes glsp{to{transform:rotate(360deg)}}
@keyframes glpop{50%{transform:scale(1.3)}}
@keyframes glrv{0%,20%{opacity:0;transform:translateY(14px)}45%,100%{opacity:1;transform:none}}
@media(prefers-reduced-motion:reduce){.dm .sk,.dm .spn,.dm .rv,.dm .hrt{animation:none}.dm .pb.tr,.dm .tg,.dm .tg::after{transition:none}}
</style>
'''

JS = r'''
<script>
/* 용어 사전 — 찾기·분류 거르기·펼치기·복사. 스크립트가 꺼져 있으면 전부 펼쳐진 채 보인다 */
(function(){
  var root = document.getElementById('gl'); if(!root) return;
  document.documentElement.classList.add('js');
  var cards = [].slice.call(root.querySelectorAll('.gt')), secs = [].slice.call(root.querySelectorAll('.gl-sec'));
  var q = document.getElementById('glq'), cnt = document.getElementById('glcount'), none = document.getElementById('glnone');
  var cats = document.getElementById('glcats'), toast = document.getElementById('gltoast'), cat = 'all', tmr;
  function say(t){ toast.textContent = t; toast.classList.add('on'); clearTimeout(tmr); tmr = setTimeout(function(){ toast.classList.remove('on'); }, 2200); }
  function copy(t, ok){
    function done(){ say(ok || '복사했습니다. AI 대화창에 붙여 넣으세요'); }
    if(navigator.clipboard && window.isSecureContext){ navigator.clipboard.writeText(t).then(done, fb); } else fb();
    function fb(){ var a = document.createElement('textarea'); a.value = t; a.style.position = 'fixed'; a.style.opacity = '0'; document.body.appendChild(a); a.select();
      try{ document.execCommand('copy'); done(); }catch(e){ say('복사하지 못했습니다. 문장을 길게 눌러 복사해 주세요'); } a.remove(); }
  }
  function open(c, on){ var b = c.querySelector('.more'), d = c.querySelector('.body'); if(!b) return; d.hidden = !on; b.setAttribute('aria-expanded', on ? 'true' : 'false'); }
  cards.forEach(function(c){ open(c, false); });
  function apply(){
    var words = q.value.trim().toLowerCase().split(/\s+/).filter(Boolean), shown = 0;
    cards.forEach(function(c){
      var ok = (cat === 'all' || (cat === 'star' ? c.dataset.star === '1' : c.dataset.cat === cat));
      if(ok && words.length){ var hay = c.dataset.q; ok = words.every(function(w){ return hay.indexOf(w) >= 0; }); }
      c.hidden = !ok; if(ok) shown++;
    });
    secs.forEach(function(s){ s.hidden = !s.querySelector('.gt:not([hidden])'); });
    cnt.textContent = shown + '개'; none.classList.toggle('on', shown === 0);
  }
  q.addEventListener('input', apply);
  cats.addEventListener('click', function(e){
    var b = e.target.closest('button'); if(!b) return; cat = b.dataset.cat;
    [].forEach.call(cats.children, function(x){ x.setAttribute('aria-pressed', x === b ? 'true' : 'false'); });
    apply(); if(b.scrollIntoView) b.scrollIntoView({block: 'nearest', inline: 'center'}); window.scrollTo({top: root.offsetTop - 10, behavior: 'smooth'});
  });
  document.addEventListener('click', function(e){
    var t = e.target.closest ? e.target : null; if(!t) return;
    var ex = t.closest('[data-ex]'); if(ex){ q.value = ex.dataset.ex; cat = 'all';
      [].forEach.call(cats.children, function(x){ x.setAttribute('aria-pressed', x.dataset.cat === 'all' ? 'true' : 'false'); }); apply(); q.focus(); return; }
    var m = t.closest('.gt .more'); if(m){ open(m.closest('.gt'), m.getAttribute('aria-expanded') !== 'true'); return; }
    var a = t.closest('[data-copy]');
    if(a){ var c = a.closest('.gt'), ask = c ? c.querySelector('.ask q').textContent : '';
      if(a.dataset.copy === 'a') copy(ask);
      else if(a.dataset.copy === 'b') copy(root.dataset.b.replace('{{term}}', c.dataset.ko + '(' + c.dataset.en + ')').replace('{{ask}}', ask), '구조화한 요청문을 복사했습니다. { } 안을 내 상황으로 바꾸세요');
      else copy(document.getElementById(a.dataset.copy).textContent);
      return; }
    var p = t.closest('.dm [data-pick] > button'); if(p){ [].forEach.call(p.parentNode.children, function(x){ x.setAttribute('aria-pressed', x === p ? 'true' : 'false'); }); return; }
    var f = t.closest('.dm [data-flip]'); if(f){ f.setAttribute('aria-pressed', f.getAttribute('aria-pressed') === 'true' ? 'false' : 'true'); return; }
    var s = t.closest('.dm [data-say]'); if(s){ say(s.dataset.say); }
  });
  function jump(){ var id = decodeURIComponent(location.hash.slice(1)), c = id && document.getElementById(id);
    if(c && c.classList.contains('gt')){ c.hidden = false; open(c, true); c.scrollIntoView({block: 'center'}); } }
  window.addEventListener('hashchange', jump); apply(); jump();
})();
</script>
'''


def b_template(pg, term='{{term}}', ask='{{ask}}'):
    return ('[R·참조] %s: %s\n[R·역할] %s\n[T·지시] 「%s」을(를) 적용해 줘. %s\n[C·맥락] %s\n'
            '[F·형식] %s\n[E·예외] %s' % (pg['ref_label'], pg['ref_value'], pg['role'], term, ask,
                                      pg.get('ctx', '쓰는 사람: {주 사용자}, 주로 쓰는 기기: {휴대폰 / PC}'), pg['fmt'], pg['guard']))


def card(t, pg, demos, tone, cat_name, starters):
    star = t['slug'] in starters
    hay = ' '.join([t['ko'], t['en'], t['plain'], t['desc'], cat_name]).lower()
    q_g = 'https://www.google.com/search?udm=50&q=' + quote('%s(%s)이 무엇인지 쉬운 예시와 함께 알려 줘' % (t['ko'], t['en']))
    q_n = 'https://search.naver.com/search.naver?query=' + quote('%s %s' % (t['ko'].split(' (')[0], pg['crumb'].split(' ')[0]))
    out = ['<article class="gt" id="t-%s" data-cat="%s" data-star="%s" data-ko="%s" data-en="%s" data-q="%s">'
           % (t['slug'], t['cat'], '1' if star else '0', esc(t['ko']), esc(t['en']), esc(hay))]
    if t['slug'] in demos:
        out.append('<div class="dm" aria-label="미니 견본">%s</div>' % demos[t['slug']])
    out.append('<p style="margin:0"><span class="tag" style="background:%s;color:%s">%s</span>%s</p>'
               % (tone[0], tone[1], esc(cat_name), '<span class="tag star">처음이라면</span>' if star else ''))
    out.append('<h3>%s</h3>' % esc(t['plain']))
    out.append('<p class="nm">%s <span>· %s</span></p>' % (esc(t['ko']), esc(t['en'])))
    out.append('<button type="button" class="more" aria-expanded="true">풀이와 AI 요청 문장</button>')
    out.append('<div class="body">')
    out.append('<p>%s</p>' % esc(t['desc']))
    if t['vs']:
        out.append('<p class="vs"><b>헷갈리는 말</b> — %s</p>' % esc(t['vs']))
    out.append('<div class="ask"><small>A. 쉽게 말하기 — 그대로 복사해 붙여 넣기</small><q>%s</q></div>' % esc(t['ask']))
    out.append('<div class="acts"><button type="button" data-copy="a">요청 문장 복사</button>'
               '<button type="button" class="sub" data-copy="b">B. 구조화해서 복사</button>'
               '<a href="%s" target="_blank" rel="noopener">구글 AI로 더 묻기 ↗</a>'
               '<a href="%s" target="_blank" rel="noopener">네이버에서 찾기 ↗</a></div>' % (esc(q_g), esc(q_n)))
    out.append('</div></article>')
    return '\n'.join(out)


def build(pg):
    data = importlib.import_module(pg['data'])
    try:
        dmod = importlib.import_module(pg['demos']) if pg.get('demos') else None
    except ModuleNotFoundError:
        dmod = None
    demos = dmod.DEMOS if dmod else {}
    terms = data.terms()
    unknown = set(demos) - {t['slug'] for t in terms}
    if unknown:
        raise SystemExit('견본의 slug 가 용어에 없습니다: %s' % sorted(unknown))
    url = BASE + pg['path']
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'DefinedTermSet', '@id': url + '#terms', 'name': pg['crumb'], 'url': url, 'inLanguage': 'ko',
         'publisher': {'@id': BASE + '/#org'},
         'hasDefinedTerm': [{'@type': 'DefinedTerm', 'name': t['ko'], 'alternateName': t['en'],
                             'description': t['plain'] + '. ' + t['desc'], 'url': url + '#t-' + t['slug']} for t in terms]},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': '홈', 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': pg['crumb'], 'item': url}]}]}

    steps = ('<ol class="gl-steps"><li><b>1</b>쉬운 말로 찾기</li><li><b>2</b>%s</li>'
             '<li><b>3</b>요청 문장 복사해 내 AI에 붙여 넣기</li><li class="free">무료 · 로그인 없음</li></ol>' % pg.get('step2', '견본 눌러 보기'))
    body = sp.phead(pg['eyebrow'], esc(pg['h1']), pg['dek'], [('AI 자료실', '/library/'), (pg['crumb'], pg['path'])], extra=steps)

    chips = ['<button type="button" data-cat="all" aria-pressed="true">전체<small>%d</small></button>' % len(terms),
             '<button type="button" data-cat="star" aria-pressed="false">처음이라면 이것부터<small>%d</small></button>' % len(data.STARTERS)]
    for key, name, _ in data.CATS:
        n = sum(1 for t in terms if t['cat'] == key)
        chips.append('<button type="button" data-cat="%s" aria-pressed="false">%s<small>%d</small></button>' % (key, esc(name), n))
    exs = ''.join('<button type="button" data-ex="%s">%s</button>' % (esc(x), esc(x)) for x in pg['examples'])
    body += f'''    <div class="gl-tools no-print">
      <div class="container">
        <label class="gl-search"><span class="sr">용어 찾기</span>
          <svg viewBox="0 0 24 24" width="22" height="22" aria-hidden="true" fill="none" stroke="currentColor" stroke-width="2.4" stroke-linecap="round"><circle cx="11" cy="11" r="7"/><path d="M16.5 16.5 21 21"/></svg>
          <input id="glq" type="search" placeholder="예: {esc(pg['examples'][0])}" autocomplete="off" />
          <span class="gl-count" id="glcount" aria-live="polite">{len(terms)}개</span></label>
        <div class="gl-cats" id="glcats" role="group" aria-label="분류로 거르기">{''.join(chips)}</div>
      </div>
    </div>
    <div class="gl-wrap" id="gl" data-b="{esc(b_template(pg))}">
      <div class="container">
        <p class="gl-ex">이렇게 찾아보세요 {exs}</p>
        <p class="gl-none" id="glnone">찾는 말이 없습니다. <b>모양이나 움직임을 그대로</b> 써 보세요(예: “{esc(pg['examples'][1])}”). 분류 칩 “전체”를 누르면 처음으로 돌아갑니다.</p>
'''
    body += pg.get('intro', '')
    for i, (key, name, sub) in enumerate(data.CATS):
        tone = TONES[i % len(TONES)]
        items = [t for t in terms if t['cat'] == key]
        body += '        <section class="gl-sec" id="cat-%s"><h2>%s</h2><p>%s</p><div class="gl-grid">\n' % (key, esc(name), esc(sub))
        body += '\n'.join(card(t, pg, demos, tone, name, data.STARTERS) for t in items)
        body += '\n        </div></section>\n'

    sample = next(t for t in terms if t['slug'] == data.STARTERS[0])
    b_html = esc(b_template(pg, '%s(%s)' % (sample['ko'], sample['en']), sample['ask']))
    for slot in ('[R·참조]', '[R·역할]', '[T·지시]', '[C·맥락]', '[F·형식]', '[E·예외]'):
        b_html = b_html.replace(slot, '<b>%s</b>' % slot)
    src = ''.join('<li><a href="%s" target="_blank" rel="noopener">%s ↗</a> — %s</li>' % (u, esc(n), esc(d)) for n, u, d in pg['sources'])
    vids = ''
    if pg.get('videos'):
        vids = ('<p style="margin-top:12px"><b>참고한 영상</b> — 만드는 과정을 직접 보고 싶다면 원본 영상을 보세요. 아래 설명은 영상을 옮긴 것이 아니라 이 페이지에서 새로 쓴 것입니다.</p><ul>'
                + ''.join('<li><a href="%s" target="_blank" rel="noopener">%s ↗</a> — %s</li>' % (u, esc(t), esc(ch)) for ch, t, u in pg['videos']) + '</ul>')
    body += f'''        <section class="gl-b" id="how">
          <h2>요청 문장, 두 가지로 씁니다</h2>
          <p><b>A. 쉽게 말하기</b>는 카드의 문장을 그대로 붙여 넣는 방법이고, <b>B. 구조화해서 요청하기</b>는 참조·역할·지시·맥락·형식·예외 여섯 칸을 채워 한 번에 원하는 결과를 받는 방법입니다. 칸 이름은 [대괄호], 내 상황으로 바꿀 값은 {{중괄호}}입니다.</p>
          <div class="two">
            <div><p><b>A 예시</b></p><pre id="glA">{esc(sample['ask'])}</pre><button type="button" data-copy="glA">A 예시 복사</button></div>
            <div><p><b>B 예시</b></p><pre id="glB">{b_html}</pre><button type="button" data-copy="glB">B 예시 복사</button></div>
          </div>
        </section>
        <section class="gl-b gl-src" id="sources">
          <h2>출처와 기준 시점</h2>
          <p>용어의 뜻은 아래 공식 자료를 따랐습니다. 기준 시점 {data.ASOF}. 도구와 지침은 바뀔 수 있으니 중요한 결정 전에는 원문을 확인해 주세요.</p>
          <ul>{src}</ul>{vids}
          <p style="margin-top:12px"><b>참고한 자료</b> — <a href="{pg['inspired'][1]}" target="_blank" rel="noopener">{esc(pg['inspired'][0])} ↗</a>. {esc(pg['inspired'][2])}</p>
          <p style="margin:10px 0 0;color:var(--gray);font-size:14px">ⓒ 소셜앤비즈 윤성임 박사 · {esc(pg['crumb'])} · {data.ASOF}</p>
        </section>
      </div>
    </div>
    <div class="endcap">
      <h2>용어를 알았다면, 이제 프롬프트로 만들어 볼 차례입니다</h2>
      <p>업무별로 바로 복사해 쓰는 AI 프롬프트 173장과, 문제 정의부터 자산화까지 이어 주는 PK-PDCA 가이드·워크북이 준비돼 있습니다.</p>
      <p class="alt"><a class="btn btn-gold" href="https://prompt.socialnbiz.com/" target="_blank" rel="noopener">AI 프롬프트 173장 보기</a> &nbsp; <a href="/library/">다른 용어 사전 보기</a> &nbsp; <a href="/prompt-builder/">프롬프트 조립기</a> &nbsp; <a href="/institutions/">기관 교육 의뢰</a></p>
    </div>
    <div class="gl-toast" id="gltoast" role="status" aria-live="polite"></div>
'''
    html = sp.head(pg['title'], pg['desc'], pg['path'], ld, keywords=pg['keywords'])
    html = html.replace('</head>', CSS + getattr(dmod, 'EXTRA_CSS', '') + '</head>', 1)
    html += body + sp.FOOT.replace('</body>', JS + '</body>', 1)
    return sp.write(pg['path'], html), len(terms), len(demos)


if __name__ == '__main__':
    for pg in PAGES:
        try:
            (path, size), n, d = build(pg)
        except ModuleNotFoundError as e:
            print('건너뜀(데이터 없음):', pg['path'], e.name)
            continue
        print(f'{path:32s} {size/1024:7.1f} KB  용어 {n} · 견본 {d}')
