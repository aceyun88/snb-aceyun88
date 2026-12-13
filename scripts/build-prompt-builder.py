#!/usr/bin/env python3
# 칸을 채우면 AI 요청문이 조립되는 「프롬프트 조립기」 페이지(/prompt-builder/)를 만드는 생성기
"""프롬프트 조립기 — 서버도 AI 호출도 없다. 칸에 쓴 말을 틀에 끼워 요청문(A·B)을 만들고 복사한다.

    python scripts/build-prompt-builder.py

원칙
    · 방문자가 쓴 내용은 어디로도 보내지 않는다(브라우저 안에서만 조립).
    · 스크립트가 꺼져 있어도 틀(빈칸 포함)이 그대로 보인다.
    · 표기 — 칸 이름은 [대괄호], 바꿀 값은 {중괄호}. B는 [R·참조]부터.
"""
import importlib
import json
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sp = importlib.import_module('build-static-pages')
esc, BASE = sp.esc, sp.BASE

PATH = '/prompt-builder/'
CRUMB = '프롬프트 조립기'
ASOF = '2026-12'

# (id, 이름, 한 줄 소개, 언제 쓰나, [(키, 칸 이름, 예시)], A 틀, B 틀 여섯 칸)
TOOLS = [
    dict(id='brief', name='작업 지시서', one='AI에게 일을 맡길 때 빠뜨리기 쉬운 것을 한 장에',
         when='결과가 자꾸 엉뚱하게 나올 때. 목적·완성 기준·하지 말 것을 먼저 적습니다.',
         fields=[('task', '맡길 일', '10월 가을 신메뉴 안내 문자 3종 쓰기'), ('why', '왜 필요한가', '단골 재방문을 늘리려고'),
                 ('who', '받는 사람', '40~60대 단골 손님'), ('done', '완성 기준', '한 통 80자 이내, 가격·기간 포함'),
                 ('dont', '하지 말 것', '과장 표현, 이모지 3개 이상')],
         a='이 일을 해 줘 → {task}. 목적: {why}. 받는 사람: {who}. 완성 기준: {done}. 하지 말 것: {dont}. 시작하기 전에 모르는 게 있으면 먼저 물어봐.',
         b=[('R·참조', '참고 자료: {첨부한 파일 또는 이전 결과물}'), ('R·역할', '이 일을 여러 번 해 본 실무 담당자'),
            ('T·지시', '{task}. 시작 전에 부족한 정보를 질문 3개 이내로 먼저 물어봐.'), ('C·맥락', '목적: {why} / 받는 사람: {who}'),
            ('F·형식', '완성 기준: {done}. 결과 뒤에 「확인이 필요한 점」을 따로 적기'), ('E·예외', '{dont}. 모르는 사실은 지어내지 말고 [확인 필요]로 표시')]),
    dict(id='rules', name='규칙 파일', one='AI가 매번 지켜야 할 내 작업 규칙을 문서로',
         when='같은 당부를 대화마다 되풀이할 때. 프로젝트 지침 파일이나 맞춤 설정에 넣을 초안을 받습니다.',
         fields=[('project', '프로젝트·업무', '동네 반찬가게 홍보물 만들기'), ('tone', '말투·문체', '친근한 존댓말, 짧은 문장'),
                 ('must', '꼭 지킬 것', '가격은 내가 준 표에서만, 원산지 표기'), ('never', '절대 하지 말 것', '없는 할인 지어내기, 경쟁 가게 언급'),
                 ('check', '끝나기 전 점검', '맞춤법, 날짜·가격 다시 확인')],
         a='AI가 매번 지켜야 할 규칙 파일을 만들어 줘. 업무: {project}. 말투: {tone}. 꼭 지킬 것: {must}. 절대 하지 말 것: {never}. 끝나기 전 점검: {check}.',
         b=[('R·참조', '지금까지 내가 자주 한 당부: {대화나 메모 붙여 넣기}'), ('R·역할', 'AI 작업 규칙을 정리하는 편집자'),
            ('T·지시', '{project}용 규칙 파일 초안을 써 줘. 규칙마다 「왜」를 한 줄씩 붙여.'), ('C·맥락', '말투: {tone} / 꼭 지킬 것: {must}'),
            ('F·형식', '제목 → 목적 한 줄 → 지킬 것 → 하지 말 것 → 끝나기 전 점검({check}) 순서, 한 화면 분량'), ('E·예외', '{never}. 규칙끼리 부딪히면 어느 쪽이 먼저인지 물어봐')]),
    dict(id='oppose', name='반대부터 듣기', one='내 계획의 약점과 반론을 먼저 듣기',
         when='결정을 앞두고 듣기 좋은 말만 돌아올 때. AI가 동조하지 않게 역할을 줍니다.',
         fields=[('plan', '내 계획·생각', '점심 도시락 정기 배달을 시작하려 한다'), ('goal', '이루려는 것', '평일 낮 매출 30% 늘리기'),
                 ('limit', '내 조건', '혼자 운영, 초기 비용 100만 원 이내')],
         a='내 계획 → {plan}. 목표: {goal}. 조건: {limit}. 칭찬하지 말고 이 계획이 실패할 이유 5가지와 내가 놓친 점부터 말해 줘. 그다음에 더 나은 대안을 2개 제안해 줘.',
         b=[('R·참조', '관련 자료: {견적·경쟁 가게 정보·지난 실적}'), ('R·역할', '내 편이지만 듣기 싫은 말을 하는 검토자'),
            ('T·지시', '{plan}의 약점을 먼저 찾아 줘. 동의부터 하지 마.'), ('C·맥락', '목표: {goal} / 조건: {limit}'),
            ('F·형식', '실패할 이유 5개(가능성 높은 순) → 각 이유의 확인 방법 → 대안 2개 → 그래도 한다면 첫 주에 할 일 3개'), ('E·예외', '근거 없는 숫자는 쓰지 말고, 추정이면 「추정」이라고 표시')]),
    dict(id='split', name='내 일 쪼개기', one='막막한 큰일을 오늘 할 수 있는 조각으로',
         when='무엇부터 할지 모를 때. 순서·시간·AI에 맡길 조각까지 나눕니다.',
         fields=[('big', '큰일', '강의 소개 홈페이지 만들기'), ('due', '기한', '2주 뒤'), ('time', '하루에 쓸 수 있는 시간', '1시간'),
                 ('have', '이미 가진 것', '강의 소개 글, 사진 5장')],
         a='이 큰일을 쪼개 줘 → {big}. 기한: {due}. 하루에 쓸 수 있는 시간: {time}. 이미 가진 것: {have}. 30분~1시간짜리 작은 일로 나눠 순서대로 표로 보여 주고, AI에게 맡기면 좋은 조각에는 표시해 줘.',
         b=[('R·참조', '이미 가진 것: {have}'), ('R·역할', '일을 잘게 나눠 주는 일정 코치'),
            ('T·지시', '{big}을 작은 일로 쪼개 줘.'), ('C·맥락', '기한: {due} / 하루 가용 시간: {time}'),
            ('F·형식', '표 — 순서, 할 일, 예상 시간, 누가(나/AI), 끝났다는 기준. 맨 위에 「오늘 할 첫 조각」 한 줄'), ('E·예외', '한 조각은 1시간을 넘기지 말 것. 기한에 못 맞추면 줄일 것부터 제안')]),
    dict(id='problem', name='내 문제 정의', one='"뭐가 문제인지"부터 한 문장으로',
         when='AI에게 뭘 물어야 할지 모를 때. PK-PDCA의 첫 단계(문제 정의)를 AI가 묻고 정리해 줍니다.',
         fields=[('situ', '지금 상황', '블로그를 석 달 썼는데 방문자가 하루 10명'), ('want', '바라는 모습', '하루 100명, 문의 주 2건'),
                 ('tried', '해 본 것', '매일 글 쓰기, 키워드 넣기')],
         a='지금 상황 → {situ}. 바라는 모습: {want}. 해 본 것: {tried}. 바로 답을 주지 말고, 진짜 문제가 뭔지 찾게 질문을 한 번에 하나씩 5개까지 해 줘. 다 듣고 나서 문제를 한 문장으로 정리해 줘.',
         b=[('R·참조', '내 자료: {통계 화면·글 목록 등}'), ('R·역할', '문제 정의를 돕는 코치'),
            ('T·지시', '목표와 현재의 차이를 찾아 문제를 한 문장으로 정의해 줘. 질문은 한 번에 하나씩, 예시 답과 함께.'), ('C·맥락', '현재: {situ} / 목표: {want} / 해 본 것: {tried}'),
            ('F·형식', '「제가 이해한 문제는 …입니다. 맞나요?」로 되돌려 말한 뒤, 내가 고치면 확정본 + 필요한 지식 3가지'), ('E·예외', '해결책은 문제를 확정한 뒤에만. 내가 「모르겠다」고 하면 고를 수 있는 보기 3개를 줘')]),
    dict(id='app', name='앱 주문서', one='만들고 싶은 앱·웹페이지를 주문서 한 장으로',
         when='AI 코딩 도구에 "앱 만들어 줘"라고만 했다가 엉뚱한 결과가 나올 때.',
         fields=[('what', '무엇을 만드나', '미용실 예약 접수 페이지'), ('user', '누가 쓰나', '휴대폰으로 예약하는 손님'),
                 ('feat', '꼭 있어야 할 기능 3가지', '날짜·시간 선택, 이름·연락처 입력, 예약 확인 화면'), ('look', '화면 느낌', '밝고 깔끔하게, 큰 글씨'),
                 ('out', '빼도 되는 것', '회원 가입, 결제')],
         a='이걸 만들어 줘 → {what}. 쓰는 사람: {user}. 꼭 있어야 할 기능: {feat}. 화면 느낌: {look}. 이번에 뺄 것: {out}. 만들기 전에 화면 구성안부터 보여 주고 내 확인을 받아.',
         b=[('R·참조', '참고 화면: {마음에 드는 사이트 주소나 캡처}'), ('R·역할', '기획도 함께 해 주는 웹 개발자'),
            ('T·지시', '{what}을 만들어 줘. 먼저 화면 구성안을 보여 주고 확인받은 뒤 만들어.'), ('C·맥락', '쓰는 사람: {user} / 화면 느낌: {look}'),
            ('F·형식', '필수 기능: {feat}. 휴대폰 화면 우선, 완성 뒤 「써 보는 순서」 3줄'), ('E·예외', '{out}은 넣지 말 것. 실제 개인정보·결제는 다루지 말고 예시 데이터로만')]),
    dict(id='shift', name='AI 전환 단계', one='내 업무 중 AI에 맡길 일과 순서를 찾기',
         when='"AI를 어디에 써야 하지?" 싶을 때. 업무 목록을 주면 맡길 일·남길 일·순서를 나눕니다.',
         fields=[('job', '내 일(직무·업종)', '학원 원장'), ('tasks', '자주 하는 일 5가지', '상담 일지, 안내문, 시간표, 출결 정리, SNS 홍보'),
                 ('level', '지금 AI 사용 수준', '가끔 질문만 해 봄'), ('tool', '쓸 수 있는 도구', '무료 챗봇, 엑셀')],
         a='내 일: {job}. 자주 하는 일: {tasks}. 지금 AI 사용 수준: {level}. 쓸 수 있는 도구: {tool}. 이 일들을 「바로 맡길 일 / 같이 할 일 / 내가 할 일」로 나누고, 이번 주에 시작할 한 가지와 방법을 알려 줘.',
         b=[('R·참조', '내 하루 일과 메모: {붙여 넣기}'), ('R·역할', '업무에 AI를 붙여 주는 컨설턴트'),
            ('T·지시', '내 업무를 AI에 맡길 수 있는 정도에 따라 나누고 순서를 정해 줘.'), ('C·맥락', '직무: {job} / 업무: {tasks} / 수준: {level} / 도구: {tool}'),
            ('F·형식', '표 — 업무, 구분(바로 맡김·같이 함·내가 함), 이유, 절약 예상 시간(추정 표시). 아래에 4주 순서'), ('E·예외', '개인정보·돈·최종 판단이 걸린 일은 「내가 함」으로. 유료 도구는 권하기 전에 물어봐')]),
    dict(id='drill', name='지시 고쳐 쓰기 연습', one='모호한 지시를 좋은 지시로 바꾸는 훈련',
         when='프롬프트 실력을 놀이처럼 키우고 싶을 때. AI가 문제를 내고 채점합니다.',
         fields=[('field', '연습할 분야', '홍보 글쓰기'), ('lv', '난이도', '초보'), ('n', '문제 수', '5')],
         a='프롬프트 연습을 하고 싶어. 분야: {field}. 난이도: {lv}. 문제 수: {n}. 모호한 지시문을 하나씩 내 주고, 내가 고쳐 쓰면 10점 만점으로 채점한 뒤 빠진 요소와 모범 답안을 보여 줘.',
         b=[('R·참조', '채점 기준: 역할·지시·맥락·형식·예외가 들어갔는지'), ('R·역할', '프롬프트 작성 코치이자 채점자'),
            ('T·지시', '모호한 지시문을 한 번에 하나씩 내고, 내가 고쳐 쓴 것을 채점해 줘.'), ('C·맥락', '분야: {field} / 난이도: {lv} / 문제 수: {n}'),
            ('F·형식', '문제 → (내 답) → 점수(10점) · 잘한 점 1 · 빠진 것 1 · 모범 답안. 끝나면 총점과 다음 연습 추천'), ('E·예외', '한 번에 한 문제만. 내 답을 기다리고, 정답을 먼저 보여 주지 마')]),
    dict(id='custom', name='맞춤 지침', one='AI가 나를 알고 답하게 하는 자기소개 지침',
         when='매번 "나는 누구고…"를 설명하기 번거로울 때. 챗봇의 맞춤 설정 칸에 넣을 글을 받습니다.',
         fields=[('me', '나는 누구', '50대 꽃집 사장, 컴퓨터는 서툼'), ('use', '주로 시키는 일', '안내 문자, 인스타 글, 견적 계산'),
                 ('style', '원하는 답 방식', '쉬운 말, 단계별, 예시 포함'), ('avoid', '싫은 것', '영어 전문 용어, 긴 서론')],
         a='AI 챗봇의 맞춤 설정에 넣을 지침을 써 줘. 나는 누구: {me}. 주로 시키는 일: {use}. 원하는 답 방식: {style}. 싫은 것: {avoid}. 500자 안쪽으로 정리해 줘.',
         b=[('R·참조', '내가 좋았던 답변 예: {붙여 넣기}'), ('R·역할', '맞춤 지침을 다듬는 편집자'),
            ('T·지시', '챗봇 맞춤 설정에 넣을 지침을 써 줘.'), ('C·맥락', '나: {me} / 주로 시키는 일: {use}'),
            ('F·형식', '「나에 대해」와 「이렇게 답해 줘」 두 묶음, 합쳐 500자 이내. 답 방식: {style}'), ('E·예외', '{avoid}. 주민번호·계좌 같은 민감한 정보는 지침에 넣지 말 것')]),
    dict(id='folder', name='폴더 설명서', one='폴더에 무엇이 어디 있는지 알려 주는 안내문',
         when='AI 작업 도구에 폴더를 맡길 때. 폴더 맨 위에 둘 설명서(README) 초안을 받습니다.',
         fields=[('fname', '폴더 이름·용도', '2026 가을 강의 자료'), ('inside', '안에 든 것', '강의안 PPT, 실습지, 사진, 수강생 명단'),
                 ('rule', '파일 이름 규칙', '날짜_주제_버전'), ('care', '건드리면 안 되는 것', '수강생 명단, 원본 폴더')],
         a='이 폴더에 둘 설명서를 써 줘 → {fname}. 안에 든 것: {inside}. 파일 이름 규칙: {rule}. 건드리면 안 되는 것: {care}. 처음 보는 사람이나 AI가 읽고 바로 일할 수 있게 써 줘.',
         b=[('R·참조', '폴더 목록: {폴더 구조 붙여 넣기}'), ('R·역할', '자료 정리를 맡은 사서'),
            ('T·지시', '{fname} 폴더의 설명서(README)를 써 줘.'), ('C·맥락', '안에 든 것: {inside} / 이름 규칙: {rule}'),
            ('F·형식', '이 폴더는 무엇인가 → 하위 폴더별 한 줄 설명 → 파일 이름 규칙과 예 → 작업 순서 → 주의'), ('E·예외', '{care}은 읽기만 하고 고치거나 지우지 말 것이라고 맨 위에 적기')]),
]

CSS = r'''
<style>
/* ── 프롬프트 조립기(build-prompt-builder.py) ── */
.pb-nav{display:flex;flex-wrap:wrap;gap:8px;margin:18px 0 0;padding:0;list-style:none}
.pb-nav a{display:inline-block;background:#fff;border:1.5px solid var(--line);border-radius:999px;padding:8px 14px;font-weight:800;font-size:15.5px;color:var(--navy);text-decoration:none}
.pb-nav a:hover{border-color:var(--gold)}
.pb-wrap{padding:26px 0 10px}
.pb-note{background:#fdf3dc;border:1px solid #e9c986;border-radius:14px;padding:12px 16px;font-size:16px;color:#4a3606;margin:0 0 22px}
.pb{background:#fff;border:1.5px solid var(--line);border-top:4px solid var(--gold);border-radius:20px;padding:22px 24px;margin:0 0 26px;scroll-margin-top:calc(var(--sitebar-h,64px) + 16px)}
.pb h2{font-size:23px;color:var(--navy);margin:0 0 4px;letter-spacing:-.03em}
.pb h2 small{font-size:14px;font-weight:900;color:var(--gold-ink);margin-right:8px}
.pb .one{font-size:17px;font-weight:800;margin:0 0 4px}
.pb .when{font-size:16px;color:var(--gray);margin:0 0 14px}
.pb .cols{display:grid;grid-template-columns:minmax(0,5fr) minmax(0,7fr);gap:18px;align-items:start}
.pb .fs{display:flex;flex-direction:column;gap:10px}
.pb label{display:flex;flex-direction:column;gap:4px;font-size:15px;font-weight:800;color:var(--navy)}
.pb input{font:inherit;font-size:17px;font-weight:500;border:1.5px solid #9fb0cc;border-radius:12px;padding:10px 12px;min-height:46px;color:var(--text);background:#fff;width:100%}
.pb input:focus{outline:3px solid rgba(11,55,109,.25);border-color:var(--navy)}
.pb .btns{display:flex;flex-wrap:wrap;gap:8px;margin-top:4px}
.pb button{font:inherit;font-size:15px;font-weight:900;border-radius:999px;padding:9px 15px;cursor:pointer;border:1.5px solid var(--navy);background:var(--navy);color:#fff;line-height:1.3}
.pb button.sub{background:#fff;color:var(--navy);border-color:#9fb0cc}
.pb button:focus-visible{outline:3px solid #8a6414;outline-offset:2px}
.pb .out{display:flex;flex-direction:column;gap:12px;min-width:0}
.pb .out h3{font-size:16px;margin:0 0 6px;color:var(--navy)}
.pb pre{margin:0 0 8px;background:#0d1730;color:#e9eef8;border-radius:14px;padding:14px 16px;font:500 16px/1.75 'Pretendard','Noto Sans KR',sans-serif;white-space:pre-wrap;word-break:keep-all}
.pb pre b{color:#f3cf7d}.pb pre i{font-style:normal;color:#9fd8c0}.pb pre u{text-decoration:none;color:#ffd9a8;border-bottom:1px dashed #ffd9a8}
.pb-src{font-size:15px;line-height:1.75}
.pb-src a{color:var(--blue);font-weight:800;text-decoration:underline;text-underline-offset:3px}
.pb-toast{position:fixed;left:50%;bottom:calc(var(--tabbar-h,0px) + 26px);transform:translate(-50%,20px);background:#061b3a;color:#fff;font-weight:800;font-size:15.5px;padding:11px 18px;border-radius:16px;opacity:0;pointer-events:none;transition:opacity .2s,transform .2s;z-index:90;width:max-content;max-width:90vw;text-align:center;word-break:keep-all;line-height:1.5}
.pb-toast.on{opacity:1;transform:translate(-50%,0)}
@media(max-width:860px){.pb .cols{grid-template-columns:1fr}.pb{padding:18px 16px}}
@media print{.pb .btns,.pb .fs,.pb-toast{display:none}.pb .cols{grid-template-columns:1fr}}
</style>
'''

JS = r'''
<script>
/* 프롬프트 조립기 — 칸의 값을 틀에 끼운다. 입력은 어디로도 보내지 않는다 */
(function(){
  var data = JSON.parse(document.getElementById('pbdata').textContent), toast = document.getElementById('pbtoast'), tmr;
  function say(t){ toast.textContent = t; toast.classList.add('on'); clearTimeout(tmr); tmr = setTimeout(function(){ toast.classList.remove('on'); }, 2200); }
  function h(s){ return s.replace(/&/g,'&amp;').replace(/</g,'&lt;').replace(/>/g,'&gt;'); }
  function fill(tpl, sec, labels){
    return h(tpl).replace(/\{([^{}]+)\}/g, function(m, k){
      if(!(k in labels)) return '<u>' + m + '</u>';
      var v = sec.querySelector('[data-k="' + k + '"]').value.trim();
      return v ? '<i>' + h(v) + '</i>' : '<u>{' + h(labels[k]) + '}</u>';
    });
  }
  data.forEach(function(t){
    var sec = document.getElementById('pb-' + t.id), labels = {};
    t.fields.forEach(function(f){ labels[f[0]] = f[1]; });
    function draw(){
      sec.querySelector('.oa').innerHTML = fill(t.a, sec, labels);
      sec.querySelector('.ob').innerHTML = t.b.map(function(x){ return '<b>[' + x[0] + ']</b> ' + fill(x[1], sec, labels); }).join('\n');
    }
    sec.addEventListener('input', draw);
    sec.addEventListener('click', function(e){
      var b = e.target.closest('button'); if(!b) return;
      if(b.dataset.act === 'ex'){ t.fields.forEach(function(f){ sec.querySelector('[data-k="' + f[0] + '"]').value = f[2]; }); draw(); say('예시를 채웠습니다. 내 상황으로 바꿔 보세요'); }
      else if(b.dataset.act === 'clr'){ t.fields.forEach(function(f){ sec.querySelector('[data-k="' + f[0] + '"]').value = ''; }); draw(); }
      else if(b.dataset.copy){
        var txt = sec.querySelector(b.dataset.copy).textContent, left = (txt.match(/\{[^{}]+\}/g) || []).length;
        var ok = left ? '복사했습니다. 남은 빈칸 ' + left + '개는 { } 안을 바꿔 쓰세요' : '복사했습니다. AI 대화창에 붙여 넣으세요';
        if(navigator.clipboard && window.isSecureContext) navigator.clipboard.writeText(txt).then(function(){ say(ok); }, fb); else fb();
        function fb(){ var a = document.createElement('textarea'); a.value = txt; a.style.position = 'fixed'; a.style.opacity = '0'; document.body.appendChild(a); a.select();
          try{ document.execCommand('copy'); say(ok); }catch(err){ say('복사하지 못했습니다. 문장을 길게 눌러 복사해 주세요'); } a.remove(); }
      }
    });
    draw();
  });
})();
</script>
'''


def static_fill(tpl, labels):
    out = esc(tpl)
    for k, lab in labels.items():
        out = out.replace('{%s}' % k, '<u>{%s}</u>' % esc(lab))
    return out


def build():
    url = BASE + PATH
    title = '프롬프트 조립기 10종 — 칸만 채우면 AI 요청문 완성 | 소셜앤비즈'
    desc = ('작업 지시서·규칙 파일·반대부터 듣기·내 일 쪼개기·문제 정의·앱 주문서·맞춤 지침·폴더 설명서까지, 칸만 채우면 '
            'AI에게 붙여 넣을 요청문(쉽게 말하기·구조화해서 요청하기)이 만들어집니다. 로그인 없이 무료, 입력 내용은 전송되지 않습니다.')
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'WebApplication', '@id': url + '#app', 'name': '프롬프트 조립기', 'url': url, 'inLanguage': 'ko',
         'applicationCategory': 'UtilitiesApplication', 'operatingSystem': 'Any', 'offers': {'@type': 'Offer', 'price': '0', 'priceCurrency': 'KRW'},
         'publisher': {'@id': BASE + '/#org'}, 'featureList': [t['name'] for t in TOOLS]},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': '홈', 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': CRUMB, 'item': url}]}]}
    nav = '<ul class="pb-nav">' + ''.join('<li><a href="#pb-%s">%s</a></li>' % (t['id'], esc(t['name'])) for t in TOOLS) + '</ul>'
    body = sp.phead('AI 자료실 · 도구', '프롬프트 조립기 — 칸만 채우면 AI 요청문이 완성됩니다',
                    '무엇을 어떻게 물어야 할지 막막할 때, 칸에 내 상황을 적으면 <b>바로 붙여 넣을 요청문</b>이 만들어집니다. '
                    '챗GPT·클로드·제미나이 어디에나 쓸 수 있고, 적은 내용은 내 화면 밖으로 나가지 않습니다.',
                    [(CRUMB, PATH)], extra=nav)
    body += '    <div class="pb-wrap"><div class="container">\n'
    body += ('      <p class="pb-note"><b>쓰는 법</b> — ① 칸을 채우거나 「예시로 채우기」를 누릅니다 ② A(쉽게 말하기)나 B(구조화해서 요청하기)를 복사합니다 '
             '③ 내 AI 대화창에 붙여 넣습니다. 비워 둔 칸은 { } 빈칸으로 남으니 붙여 넣은 뒤 바꿔도 됩니다. 무료 · 로그인 없음 · AI 호출 없음.</p>\n')
    for n, t in enumerate(TOOLS, 1):
        labels = {k: lab for k, lab, _ in t['fields']}
        fs = ''.join('<label>%s<input type="text" data-k="%s" placeholder="예: %s" autocomplete="off" /></label>' % (esc(lab), k, esc(ex))
                     for k, lab, ex in t['fields'])
        b_static = '\n'.join('<b>[%s]</b> %s' % (esc(slot), static_fill(text, labels)) for slot, text in t['b'])
        body += f'''      <section class="pb" id="pb-{t['id']}">
        <h2><small>{n:02d}</small>{esc(t['name'])}</h2>
        <p class="one">{esc(t['one'])}</p>
        <p class="when">{esc(t['when'])}</p>
        <div class="cols">
          <div class="fs">{fs}
            <div class="btns"><button type="button" data-act="ex">예시로 채우기</button><button type="button" class="sub" data-act="clr">지우기</button></div>
          </div>
          <div class="out">
            <div><h3>A. 쉽게 말하기</h3><pre class="oa">{static_fill(t['a'], labels)}</pre><div class="btns"><button type="button" data-copy=".oa">A 복사</button></div></div>
            <div><h3>B. 구조화해서 요청하기</h3><pre class="ob">{b_static}</pre><div class="btns"><button type="button" data-copy=".ob">B 복사</button></div></div>
          </div>
        </div>
      </section>
'''
    body += f'''      <section class="pb pb-src" id="about">
        <h2>이 도구에 대해</h2>
        <p>요청문의 여섯 칸(참조·역할·지시·맥락·형식·예외)은 주요 AI 회사의 공개 프롬프트 가이드가 공통으로 권하는 요소를 한국어 실무에 맞게 정리한 것입니다. 기준 시점 {ASOF}.</p>
        <ul>
          <li><a href="https://docs.claude.com/en/docs/build-with-claude/prompt-engineering/overview" target="_blank" rel="noopener">Anthropic 프롬프트 가이드 ↗</a> — 역할·맥락·예시·형식을 분명히 주기</li>
          <li><a href="https://platform.openai.com/docs/guides/prompt-engineering" target="_blank" rel="noopener">OpenAI 프롬프트 가이드 ↗</a> — 명확한 지시와 참고 자료 제공</li>
          <li><a href="https://ai.google.dev/gemini-api/docs/prompting-strategies" target="_blank" rel="noopener">Google 프롬프트 설계 전략 ↗</a> — 지시·맥락·형식 구성</li>
        </ul>
        <p style="margin-top:12px"><b>참고한 자료</b> — <a href="https://modu-api.web.app/" target="_blank" rel="noopener">모두의 AI 교실 도구 모음 ↗</a>. 「입력하면 지시문이 나오는 도구」라는 구성을 참고했습니다. 이 페이지는 AI를 호출하지 않고 틀에 끼워 조립하는 방식이며, 틀과 예시는 새로 썼습니다.</p>
        <p style="margin:10px 0 0;color:var(--gray);font-size:14px">ⓒ 소셜앤비즈 윤성임 박사 · 프롬프트 조립기 · {ASOF}</p>
      </section>
    </div></div>
    <div class="endcap">
      <h2>조립한 요청문, 더 많은 예시로 넓혀 보세요</h2>
      <p>업무별로 바로 복사해 쓰는 AI 프롬프트 173장과 용어 사전이 준비돼 있습니다.</p>
      <p class="alt"><a class="btn btn-gold" href="https://prompt.socialnbiz.com/" target="_blank" rel="noopener">AI 프롬프트 173장 보기</a> &nbsp; <a href="/library/">용어 사전 모음</a> &nbsp; <a href="/institutions/">기관 교육 의뢰</a></p>
    </div>
    <div class="pb-toast" id="pbtoast" role="status" aria-live="polite"></div>
    <script type="application/json" id="pbdata">{json.dumps([dict(id=t['id'], fields=t['fields'], a=t['a'], b=t['b']) for t in TOOLS], ensure_ascii=False).replace('</', '<\\/')}</script>
'''
    html = sp.head(title, desc, PATH, ld, keywords='프롬프트 조립기, 프롬프트 만들기, AI 지시서, 맞춤 지침, 프롬프트 템플릿, 문제 정의, 역질문')
    html = html.replace('</head>', CSS + '</head>', 1)
    html += body + sp.FOOT.replace('</body>', JS + '</body>', 1)
    return sp.write(PATH, html)


if __name__ == '__main__':
    path, size = build()
    print(f'{path:32s} {size/1024:7.1f} KB  조립기 {len(TOOLS)}')
