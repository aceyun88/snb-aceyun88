#!/usr/bin/env python3
"""무료 자료(리드 마그넷) 파일을 만든다 — /library/files/ 아래 세 가지.

    python3 scripts/build-leadmagnet.py

만드는 파일
    library/files/ai-prompts-173.txt     AI 프롬프트 173장 — 복사용 텍스트
    library/files/ai-prompts-173.pdf     AI 프롬프트 173장 — 표지 + 3분 사용법 + 도구 4종 요약 + 173장
    library/files/cheatsheet-4tools.pdf  도구별 치트시트 4장(클로드·챗GPT·제미나이·힉스필드)

자료의 원천
    프롬프트 팩 사이트(prompt.socialnbiz.com/prompts.js)의 데이터를 그대로 읽는다.
    값을 새로 만들지 않는다 — 사이트에 있는 제목·설명·본문만 옮긴다.
    (인터넷이 필요하다. 만든 파일은 저장소에 함께 커밋하므로 사이트는 이 스크립트 없이도 돈다.)
"""
import html
import os
import re
import sys
import textwrap
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, 'library/files')
SRC = 'https://prompt.socialnbiz.com/prompts.js'
FONT = '/workspace/.local/share/fonts/NotoSansKR.ttf'
CHECKED = '2026-12-11'

PACK_ORDER = ['공통', '업무혁신·AX/DX', 'AI 콘텐츠·마케팅', '데이터 분석·시각화', 'AI 에이전트·자동화',
              '미디어', '창업·소상공인', '농업·농협', '교사·강사', '중장년·시니어']

TOOLS = [
    {
        'name': '클로드 (Claude)',
        'tag': 'CLAUDE',
        'strong': '긴 문서를 읽고 줄이는 일. 계약서·보고서·회의록처럼 글이 긴 자료에서 강합니다.',
        'who': '문서가 많은 공공·기업 실무자, 강의안을 만드는 교사·강사',
        'start': ['claude.ai 에 접속해 구글 계정으로 로그인합니다.',
                  '새 대화에서 파일을 끌어다 놓거나 글을 붙여 넣습니다.',
                  '"아래 문서를 읽고 …" 로 시작해 무엇을 뽑을지 먼저 말합니다.'],
        'prompts': [
            ('문서 요약 3단',
             '아래 문서를 읽고 ① 한 줄 결론 ② 핵심 5개 ③ 내가 해야 할 일 3개로 정리해 주세요.\n'
             '문서에 없는 내용은 쓰지 말고, 확실하지 않으면 "문서에 없음"이라고 적어 주세요.\n\n[문서]\n'),
            ('회의록을 결정과 할 일로',
             '아래 회의 내용을 ① 결정된 것(근거 한 줄) ② 해야 할 일(담당·기한·완료 기준 표) '
             '③ 남은 쟁점 ④ 놓친 리스크 1가지로 나눠 주세요. 발언 인용은 요지만 씁니다.\n\n[회의 내용]\n'),
            ('문체만 고치기',
             '아래 글의 뜻·숫자·이름은 한 글자도 바꾸지 말고, 번역투와 상투어만 지워 주세요. '
             '바꾼 곳은 "원문 → 고친 문장" 표로 함께 알려 주세요.\n\n[글]\n'),
        ],
        'mistakes': ['긴 문서를 통째로 넣고 "정확히 요약"을 기대합니다 — 먼저 목차만 읽히고, 필요한 장만 넣으십시오.',
                     '지침을 스무 줄 쌓습니다 — 세 문장이면 충분합니다. 길면 모델이 뒤쪽을 잊습니다.',
                     '표의 숫자를 그대로 믿습니다 — 원문과 대조하는 한 줄을 꼭 넣으십시오.'],
    },
    {
        'name': '챗GPT (ChatGPT)',
        'tag': 'CHATGPT',
        'strong': '메일·공문·기획안의 초안. 처음부터 끝까지 한 번에 쓰는 일에 강합니다.',
        'who': '안내문·공문을 자주 쓰는 담당자, 홍보 문구가 필요한 소상공인',
        'start': ['chatgpt.com 에 접속해 로그인합니다.',
                  '새 채팅에서 "당신은 ○○ 담당자입니다"로 역할을 먼저 정합니다.',
                  '사실(날짜·이름·금액)을 먼저 붙이고, 형식을 마지막에 지정합니다.'],
        'prompts': [
            ('안내 공문 초안',
             '당신은 공공기관 총무 담당입니다. 아래 사실만 써서 안내 공문 초안을 써 주세요. '
             '없는 내용은 만들지 말고, 필요한 정보는 [확인 필요]로 표시해 주세요.\n'
             '형식: 제목 / 본문 3문단 / 문의처 / 붙임\n\n[사실]\n'),
            ('기획안 뼈대',
             '대상·목적·예산·기간을 드립니다. ① 목표 ② 대상 ③ 프로그램 ④ 일정 ⑤ 예산 ⑥ 기대효과 순으로 '
             '표로 정리하고, 빠진 것이 있으면 먼저 질문해 주세요.\n\n[조건]\n'),
            ('점검표 만들기',
             '아래 계획에서 빠진 것을 체크리스트 10개로 만들어 주세요. 각 항목에 "왜 필요한가"를 한 줄로 붙여 주세요.\n\n[계획]\n'),
        ],
        'mistakes': ['출처 없는 인용을 그대로 씁니다 — 인용은 원문 링크가 있을 때만 쓰십시오.',
                     '표의 숫자를 만들어 냅니다 — 합계·비율은 계산 과정을 함께 출력하게 하십시오.',
                     '최신 정보를 기대합니다 — 검색을 켜지 않으면 학습 시점까지만 압니다.'],
    },
    {
        'name': '제미나이 · 노트북LM (Gemini · NotebookLM)',
        'tag': 'GEMINI',
        'strong': '내 자료 묶음에서 근거를 찾는 일. PDF 여러 개를 한꺼번에 다룰 때 강합니다.',
        'who': '자료가 많은 교사·강사·연구자, 회의 녹음을 정리하는 실무자',
        'start': ['gemini.google.com 또는 notebooklm.google.com 에 접속합니다.',
                  '노트북LM에서는 새 노트북을 만들고 PDF·문서를 올립니다.',
                  '"올린 자료에만 근거해 답해 주세요"를 첫 문장에 넣습니다.'],
        'prompts': [
            ('자료 근거로만 답하기',
             '아래 자료에만 근거해 답해 주세요. 자료에 없는 내용은 "자료에 없음"이라고 적고, '
             '답마다 근거가 된 문장을 그대로 인용해 주세요.\n\n질문: \n[자료]\n'),
            ('회의 음성 정리',
             '아래 회의 녹취를 ① 안건 ② 결정 ③ 할 일(담당·기한) ④ 보류 ⑤ 다음 회의 안건으로 정리해 주세요. '
             '말이 겹친 부분은 [겹침]으로 표시해 주세요.\n\n[녹취]\n'),
            ('슬라이드 구성',
             '아래 자료를 10장짜리 발표로 바꿔 주세요. 장마다 제목·핵심 3줄·넣을 그림 설명을 적고, '
             '자료에 없는 수치는 쓰지 마세요.\n\n[자료]\n'),
        ],
        'mistakes': ['권한이 없는 자료를 올립니다 — 개인정보·내부 문서는 올리기 전에 기관 규정을 확인하십시오.',
                     '스캔 상태가 나쁜 PDF를 올립니다 — 글자가 흐리면 요약도 흐려집니다.',
                     '인용 위치를 확인하지 않습니다 — 답마다 근거 문장을 함께 받으십시오.'],
    },
    {
        'name': '힉스필드 (Higgsfield)',
        'tag': 'HIGGSFIELD',
        'strong': '이미지 한 장에서 짧은 영상 클립. 카메라 움직임을 지시하는 데 강합니다.',
        'who': '숏폼을 직접 만드는 소상공인·강사, 제품 컷이 필요한 판매자',
        'start': ['higgsfield.ai 에 접속해 계정을 만듭니다.',
                  '이미지를 먼저 만들고(스틸), 그 이미지를 클립으로 움직입니다.',
                  '카메라 무브는 한 번에 하나만 고릅니다(줌·패닝을 같이 넣으면 흔들립니다).'],
        'prompts': [
            ('스틸 1장 만들기',
             '다음 장면을 한 장의 사진으로 만들어 주세요. 대상: [ ], 배경: [ ], 빛: 자연광, '
             '구도: 인물은 화면 오른쪽 1/3, 여백은 왼쪽에 남겨 주세요. 글자는 넣지 마세요.'),
            ('카메라 무브 한 가지',
             '이 이미지에서 카메라를 왼쪽에서 오른쪽으로 천천히 이동해 5초 클립을 만들어 주세요. '
             '얼굴은 고정하고 배경만 움직이게 해 주세요.'),
            ('제품 컷 유지',
             '같은 제품 사진에서 배경만 바꿔 주세요. 제품의 색·로고·글자는 바꾸지 마세요. \n'
             '배경: [ ], 조명: [ ]'),
        ],
        'mistakes': ['무료 플랜은 월 크레딧이 없고 일부 모델만 1개씩 만들 수 있으며 워터마크가 붙을 수 있습니다'
                     '(2026-12-10 공식 가격표 기준, 요금은 바뀔 수 있습니다).',
                     '얼굴이 매번 달라집니다 — 같은 인물은 참조 이미지를 고정해 쓰십시오.',
                     '영상 속 글자가 깨집니다 — 글자는 나중에 편집기에서 얹으십시오.'],
    },
]


# ── 프롬프트 데이터 읽기 ─────────────────────────────────────────────────────
def read_value(s, i):
    """JS 리터럴 하나를 읽는다(문자열·템플릿·배열·true/false)."""
    n = len(s)
    while i < n and s[i] in ' \t\r\n':
        i += 1
    if i >= n:
        return None, i
    c = s[i]
    if c in '"\'`':
        q = c
        i += 1
        buf = []
        while i < n:
            ch = s[i]
            if ch == '\\':
                nxt = s[i + 1]
                buf.append({'n': '\n', 't': '\t', 'r': '\r'}.get(nxt, nxt))
                i += 2
                continue
            if ch == q:
                i += 1
                break
            buf.append(ch)
            i += 1
        return ''.join(buf), i
    if c == '[':
        depth, start, i, out = 0, i, i, []
        in_q = None
        while i < n:
            ch = s[i]
            if in_q:
                if ch == '\\':
                    i += 2
                    continue
                if ch == in_q:
                    in_q = None
            elif ch in '"\'`':
                in_q = ch
            elif ch == '[':
                depth += 1
            elif ch == ']':
                depth -= 1
                if depth == 0:
                    raw = s[start:i + 1]
                    out = [read_value(raw, k)[0] for k in [0]] if False else None
                    i += 1
                    break
            i += 1
        return _parse_array(s[start:i]), i
    for word, val in (('true', True), ('false', False), ('null', None)):
        if s.startswith(word, i):
            return val, i + len(word)
    j = i
    while j < n and s[j] not in ',}\n':
        j += 1
    return s[i:j].strip(), j


def _parse_array(raw):
    inner = raw.strip()[1:-1]
    i, out = 0, []
    while i < len(inner):
        while i < len(inner) and inner[i] in ' \t\r\n,':
            i += 1
        if i >= len(inner):
            break
        v, i = read_value(inner, i)
        out.append(v)
    return out


def parse_prompts(js):
    """id:"SNB-…" 자리마다 그 앞의 '{' 부터 다음 id 앞까지를 한 개체로 읽는다.

    파일에는 주석(/* ===== 분야 ===== */)이 섞여 있어 괄호만 세면 어긋난다.
    개체 순서는 파일에 적힌 그대로다.
    """
    marks = [m.start() for m in re.finditer(r'id\s*:\s*["\']SNB-', js)]
    items = []
    for n, pos in enumerate(marks):
        start = js.rfind('{', 0, pos)
        end = marks[n + 1] if n + 1 < len(marks) else len(js)
        obj = js[start:end]
        rec = {}
        for m in re.finditer(r'(?<![\w.])(\w+)\s*:', obj):
            key = m.group(1)
            if key in rec:
                continue
            rec[key], _ = read_value(obj, m.end())
        items.append(rec)
    return items


def clean(t, width=0):
    """본문에 섞인 <b> 같은 태그를 지운다."""
    t = re.sub(r'<br\s*/?>', '\n', str(t or ''))
    t = re.sub(r'<[^>]+>', '', t)
    t = html.unescape(t).strip()
    return t


def load_prompts():
    cache = os.path.join(ROOT, 'scripts', '.prompts-cache.js')
    js = None
    if os.path.exists(cache):
        js = open(cache, encoding='utf-8').read()
    if not js:
        with urllib.request.urlopen(SRC, timeout=30) as r:
            js = r.read().decode('utf-8')
        open(cache, 'w', encoding='utf-8').write(js)
    items = [p for p in parse_prompts(js) if p.get('title') and p.get('body')]
    if len(items) < 100:
        raise SystemExit('프롬프트 데이터를 읽지 못했습니다(읽은 수 %d)' % len(items))
    return items


def ordered(items):
    rank = {p: i for i, p in enumerate(PACK_ORDER)}
    return sorted(items, key=lambda p: (rank.get(p.get('pack'), 99), p.get('id', '')))


# ── TXT ──────────────────────────────────────────────────────────────────
def build_txt(items):
    lines = []
    lines.append('AI 프롬프트 173장 — 복사해서 붙이면 끝')
    lines.append('소셜앤비즈 · AI융합교육전문가 윤성임  |  확인 %s  |  웹에서 바로: https://prompt.socialnbiz.com/' % CHECKED)
    lines.append('')
    lines.append('쓰는 법')
    lines.append('  1. 필요한 프롬프트를 찾습니다(분야 → 상황).')
    lines.append('  2. [ ] 안을 내 상황으로 바꿉니다.')
    lines.append('  3. 통째로 복사해 AI에게 붙여 넣습니다.')
    lines.append('  ※ AI가 만든 숫자·인용은 원문과 한 번 대조하십시오.')
    lines.append('')
    cur = None
    for i, p in enumerate(items, 1):
        pack = p.get('pack', '')
        if pack != cur:
            cur = pack
            lines.append('')
            lines.append('=' * 60)
            lines.append('[%s]' % pack)
            lines.append('=' * 60)
            lines.append('')
        lines.append('%03d. %s' % (i, clean(p.get('title'))))
        if p.get('cat'):
            lines.append('     분류: %s' % clean(p.get('cat')))
        if p.get('desc'):
            lines.append('     %s' % textwrap.shorten(clean(p.get('desc')), 200, placeholder='…'))
        if p.get('need'):
            lines.append('     준비: %s' % clean(p.get('need')))
        lines.append('')
        for ln in clean(p.get('body')).split('\n'):
            lines.append('     ' + ln if ln.strip() else '')
        note = clean(p.get('note'))
        if note:
            lines.append('')
            for ln in textwrap.wrap(note, 52):
                lines.append('     ※ ' + ln)
        lines.append('')
        lines.append('-' * 60)
        lines.append('')
    lines.append('ⓒ 2026 소셜앤비즈 · 윤성임 · 강의에서 쓰는 그대로입니다. 이 파일은 자유롭게 쓰시되, 출처를 밝혀 주십시오.')
    return '\n'.join(lines)


# ── PDF ──────────────────────────────────────────────────────────────────
def pdf_styles():
    from reportlab.lib.styles import ParagraphStyle
    from reportlab.pdfbase import pdfmetrics
    from reportlab.pdfbase.ttfonts import TTFont
    reg, bold = ensure_fonts()
    pdfmetrics.registerFont(TTFont('SNB', reg))
    pdfmetrics.registerFont(TTFont('SNBB', bold))
    pdfmetrics.registerFontFamily('SNB', normal='SNB', bold='SNBB')
    base = dict(fontName='SNB', wordWrap='CJK', textColor='#172033')
    return {
        'title': ParagraphStyle('t', fontSize=32, leading=41, fontName='SNBB', textColor='#061b3a', spaceAfter=10),
        'h1': ParagraphStyle('h1', fontSize=18, leading=25, fontName='SNBB', textColor='#061b3a', spaceBefore=12, spaceAfter=7),
        'h2': ParagraphStyle('h2', fontSize=12.5, leading=18, fontName='SNBB', textColor='#061b3a', spaceBefore=10, spaceAfter=3),
        'body': ParagraphStyle('b', fontSize=9.8, leading=15.2, **base),
        'small': ParagraphStyle('s', fontSize=8.6, leading=13, fontName='SNB', textColor='#667085'),
        'bodybox': ParagraphStyle('bb', fontSize=9.4, leading=14.6, **base),
        'kick': ParagraphStyle('k', fontSize=9.5, leading=13, fontName='SNBB', textColor='#8a6414'),
    }


def ensure_fonts():
    """NotoSansKR.ttf 는 굵기 축이 있는 가변 글꼴이다(기본값 Thin). 읽기 좋은 400·700 을 꺼내 쓴다."""
    d = os.path.join(ROOT, 'scripts', '.fonts')
    os.makedirs(d, exist_ok=True)
    out = []
    for weight, name in ((400, 'Regular'), (700, 'Bold')):
        p = os.path.join(d, 'NotoSansKR-%s.ttf' % name)
        if not os.path.exists(p):
            from fontTools.ttLib import TTFont as FTFont
            from fontTools.varLib.instancer import instantiateVariableFont
            f = FTFont(FONT)
            instantiateVariableFont(f, {'wght': weight}, inplace=True, updateFontNames=True)
            f.save(p)
        out.append(p)
    return out[0], out[1]


def build_pdf(items, path):
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import mm
    from reportlab.lib import colors
    from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer,
                                    Table, TableStyle, PageBreak, KeepTogether)
    S = pdf_styles()

    def on_page(canv, doc):
        canv.saveState()
        canv.setFont('SNB', 8)
        canv.setFillColor(colors.HexColor('#667085'))
        canv.drawString(18 * mm, 12 * mm, 'AI 프롬프트 173장 · 소셜앤비즈 윤성임')
        canv.drawRightString(A4[0] - 18 * mm, 12 * mm, '%d' % doc.page)
        canv.setStrokeColor(colors.HexColor('#c9922e'))
        canv.setLineWidth(0.6)
        canv.line(18 * mm, 14.5 * mm, A4[0] - 18 * mm, 14.5 * mm)
        canv.restoreState()

    doc = BaseDocTemplate(path, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                          topMargin=20 * mm, bottomMargin=20 * mm,
                          title='AI 프롬프트 173장 — 소셜앤비즈 윤성임', author='윤성임')
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id='f')
    doc.addPageTemplates([PageTemplate(id='p', frames=[frame], onPage=on_page)])

    F = []
    # 표지
    F.append(Spacer(1, 42 * mm))
    F.append(Paragraph('AI 프롬프트 173장', S['title']))
    F.append(Paragraph('복사해서 붙이면 끝나는 업무 프롬프트 모음', S['h1']))
    F.append(Spacer(1, 8 * mm))
    F.append(Paragraph('강의에서 쓰는 그대로입니다. 빈칸만 내 상황으로 바꿔 붙여 넣으십시오.', S['body']))
    F.append(Spacer(1, 4 * mm))
    F.append(Paragraph('AI융합교육전문가 윤성임 · 소셜앤비즈', S['body']))
    F.append(Paragraph('확인 %s · 웹에서 바로 쓰기 prompt.socialnbiz.com' % CHECKED, S['small']))
    F.append(PageBreak())

    # 3분 사용법
    F.append(Paragraph('3분 사용법', S['h1']))
    for i, (h, b) in enumerate([
        ('1. 찾는다', '분야(공통·업무혁신·마케팅·데이터·미디어·소상공인·농업·교사·시니어)에서 '
                    '오늘 할 일과 같은 것을 고릅니다. §1 목차를 보십시오.'),
        ('2. 바꾼다', '[ ] 안을 내 상황으로 바꿉니다. 회사명·대상·기간·금액처럼 사실만 넣습니다.'),
        ('3. 붙여 넣는다', '통째로 복사해 AI에게 붙여 넣습니다. 결과가 마음에 안 들면 '
                       '"③번을 더 짧게"처럼 한 가지만 다시 시킵니다.'),
    ], 1):
        F.append(Paragraph('%s — %s' % (h, b), S['body']))
        F.append(Spacer(1, 2.5 * mm))
    F.append(Paragraph('한 가지 약속', S['h2']))
    F.append(Paragraph('AI가 만든 숫자·인용·날짜는 원문과 한 번 대조하십시오. '
                       '이 파일의 프롬프트에는 "문서에 없으면 쓰지 마세요" 같은 확인 문장이 들어 있습니다. '
                       '그 문장을 지우지 마십시오.', S['body']))
    F.append(PageBreak())

    # 도구 4종 요약
    F.append(Paragraph('AI 도구 4종 30초 요약', S['h1']))
    F.append(Paragraph('같은 프롬프트도 도구에 따라 결과가 다릅니다. 오늘 할 일에 맞는 도구를 고르십시오. '
                       '(%s 확인 · 기능과 요금은 바뀔 수 있습니다)' % CHECKED, S['small']))
    F.append(Spacer(1, 4 * mm))
    rows = [[Paragraph('<b>도구</b>', S['body']), Paragraph('<b>무엇에 강한가</b>', S['body']),
             Paragraph('<b>먼저 할 일</b>', S['body'])]]
    for t in TOOLS:
        rows.append([Paragraph(t['name'], S['body']), Paragraph(t['strong'], S['body']),
                     Paragraph(t['start'][0], S['body'])])
    tb = Table(rows, colWidths=[42 * mm, 76 * mm, 56 * mm])
    tb.setStyle(TableStyle([
        ('GRID', (0, 0), (-1, -1), 0.5, colors.HexColor('#e5e8ef')),
        ('BACKGROUND', (0, 0), (-1, 0), colors.HexColor('#f6f8fb')),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('LEFTPADDING', (0, 0), (-1, -1), 6), ('RIGHTPADDING', (0, 0), (-1, -1), 6),
        ('TOPPADDING', (0, 0), (-1, -1), 6), ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
    ]))
    F.append(tb)
    F.append(PageBreak())

    # 목차(분야별 개수)
    F.append(Paragraph('분야별 목차', S['h1']))
    counts = {}
    for p in items:
        counts[p.get('pack', '')] = counts.get(p.get('pack', ''), 0) + 1
    for pack in PACK_ORDER:
        if pack in counts:
            F.append(Paragraph('· %s — %d장' % (pack, counts[pack]), S['body']))
    F.append(Spacer(1, 4 * mm))
    F.append(Paragraph('모두 %d장. 웹(prompt.socialnbiz.com)에서는 검색과 복사 단추로 바로 쓸 수 있습니다.' % len(items), S['small']))
    F.append(PageBreak())

    cur = None
    for i, p in enumerate(items, 1):
        pack = p.get('pack', '')
        if pack != cur:
            if cur is not None:
                F.append(PageBreak())
            cur = pack
            F.append(Paragraph(pack, S['h1']))
            F.append(Paragraph('이 분야 %d장' % counts.get(pack, 0), S['small']))
        head = Paragraph('%03d. %s' % (i, clean(p.get('title'))), S['h2'])
        bits = [head]
        meta = ' · '.join(x for x in [clean(p.get('cat')), ('준비: ' + clean(p.get('need'))) if p.get('need') else ''] if x)
        if meta:
            bits.append(Paragraph(meta, S['small']))
        if p.get('desc'):
            bits.append(Paragraph(clean(p.get('desc')), S['body']))
        body = clean(p.get('body'))
        box = Table([[Paragraph(body.replace('\n', '<br/>'), S['bodybox'])]], colWidths=[doc.width])
        box.setStyle(TableStyle([
            ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor('#dfe4ec')),
            ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f8fafc')),
            ('LEFTPADDING', (0, 0), (-1, -1), 8), ('RIGHTPADDING', (0, 0), (-1, -1), 8),
            ('TOPPADDING', (0, 0), (-1, -1), 6), ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
        ]))
        bits.append(Spacer(1, 1.5 * mm))
        bits.append(box)
        note = clean(p.get('note'))
        if note:
            bits.append(Spacer(1, 1.5 * mm))
            bits.append(Paragraph('※ ' + note, S['small']))
        bits.append(Spacer(1, 4 * mm))
        F.append(KeepTogether(bits))
    doc.build(F)


def build_cheatsheet(path):
    from reportlab.lib.pagesizes import A4
    from reportlab.lib.units import mm
    from reportlab.lib import colors
    from reportlab.platypus import (BaseDocTemplate, Frame, PageTemplate, Paragraph, Spacer,
                                    Table, TableStyle, PageBreak)
    S = pdf_styles()

    def on_page(canv, doc):
        canv.saveState()
        canv.setFont('SNB', 8)
        canv.setFillColor(colors.HexColor('#667085'))
        canv.drawString(18 * mm, 12 * mm, '도구별 치트시트 · 소셜앤비즈 윤성임 · %s 확인' % CHECKED)
        canv.drawRightString(A4[0] - 18 * mm, 12 * mm, '%d / 4' % doc.page)
        canv.setStrokeColor(colors.HexColor('#c9922e'))
        canv.setLineWidth(0.6)
        canv.line(18 * mm, 14.5 * mm, A4[0] - 18 * mm, 14.5 * mm)
        canv.restoreState()

    doc = BaseDocTemplate(path, pagesize=A4, leftMargin=18 * mm, rightMargin=18 * mm,
                          topMargin=20 * mm, bottomMargin=20 * mm,
                          title='도구별 치트시트 4장 — 클로드·챗GPT·제미나이·힉스필드', author='윤성임')
    frame = Frame(doc.leftMargin, doc.bottomMargin, doc.width, doc.height, id='f')
    doc.addPageTemplates([PageTemplate(id='p', frames=[frame], onPage=on_page)])

    F = []
    for idx, t in enumerate(TOOLS):
        if idx:
            F.append(PageBreak())
        F.append(Paragraph(t['tag'], S['kick']))
        F.append(Paragraph(t['name'], S['title']))
        F.append(Paragraph(t['strong'], S['body']))
        F.append(Paragraph('누구에게 맞나 — %s' % t['who'], S['small']))
        F.append(Paragraph('무료로 시작하는 3단계', S['h1']))
        for k, step in enumerate(t['start'], 1):
            F.append(Paragraph('%d. %s' % (k, step), S['body']))
        F.append(Paragraph('복사해서 쓰는 프롬프트 3개', S['h1']))
        for name, body in t['prompts']:
            F.append(Paragraph(name, S['h2']))
            box = Table([[Paragraph(body.replace('\n', '<br/>').replace('[', '<b>[').replace(']', ']</b>'), S['bodybox'])]],
                        colWidths=[doc.width])
            box.setStyle(TableStyle([
                ('BOX', (0, 0), (-1, -1), 0.5, colors.HexColor('#dfe4ec')),
                ('BACKGROUND', (0, 0), (-1, -1), colors.HexColor('#f8fafc')),
                ('LEFTPADDING', (0, 0), (-1, -1), 8), ('RIGHTPADDING', (0, 0), (-1, -1), 8),
                ('TOPPADDING', (0, 0), (-1, -1), 6), ('BOTTOMPADDING', (0, 0), (-1, -1), 6),
            ]))
            F.append(box)
            F.append(Spacer(1, 3 * mm))
        F.append(Paragraph('자주 하는 실수 3가지', S['h1']))
        for m in t['mistakes']:
            F.append(Paragraph('· ' + m, S['body']))
        F.append(Spacer(1, 4 * mm))
        F.append(Paragraph('확인 %s · 기능과 화면은 바뀔 수 있습니다. 강의 현장에서 다시 확인해 드립니다.' % CHECKED, S['small']))
    doc.build(F)


def main():
    os.makedirs(OUT, exist_ok=True)
    items = ordered(load_prompts())
    txt = os.path.join(OUT, 'ai-prompts-173.txt')
    pdf = os.path.join(OUT, 'ai-prompts-173.pdf')
    cheat = os.path.join(OUT, 'cheatsheet-4tools.pdf')
    open(txt, 'w', encoding='utf-8').write(build_txt(items))
    build_pdf(items, pdf)
    build_cheatsheet(cheat)
    for p in (txt, pdf, cheat):
        print('%-46s %7.1f KB' % (os.path.relpath(p, ROOT), os.path.getsize(p) / 1024))
    print('프롬프트 %d장' % len(items))


if __name__ == '__main__':
    main()
