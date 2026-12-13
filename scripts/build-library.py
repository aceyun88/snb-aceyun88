#!/usr/bin/env python3
# AI 자료실 첫 화면(/library/) — 용어 사전·프롬프트 조립기·기존 자료를 한 쪽에 모아 보여 주는 목록 페이지 생성기
"""AI 자료실 첫 화면. 사전 목록·용어 수는 build-glossary.py 의 PAGES 와 데이터 파일에서 읽는다.

    python scripts/build-library.py      (build-glossary.py 를 먼저 돌린 뒤)
"""
import importlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sp = importlib.import_module('build-static-pages')
gl = importlib.import_module('build-glossary')
pb = importlib.import_module('build-prompt-builder')
esc, BASE = sp.esc, sp.BASE
PATH = '/library/'

# 사전마다 한 줄 소개와 묶음 — (경로: (묶음, 누구에게))
GROUPS = [('screen', '화면·디자인', '웹페이지·앱·홍보물을 만들 때'),
          ('video', '영상', '쇼츠·홍보 영상·강의 영상을 만들 때'),
          ('work', '업무·자동화', '문서·표·반복 일을 AI에 맡길 때'),
          ('build', '만들기(바이브 코딩)', 'AI와 대화로 사이트·앱을 만들 때')]
WHERE = {'/ux-ui/': ('screen', '버튼·창·메뉴 같은 화면 부품의 이름'), '/design-styles/': ('screen', '"이런 느낌"을 말하는 스타일 이름'),
         '/web-animation/': ('screen', '스크롤·마우스에 반응하는 움직임과 3D'),
         '/motion/': ('video', '글자·도형이 움직이는 영상 그래픽'), '/video-edit/': ('video', '자르고 붙이고 색을 맞추는 편집의 말'),
         '/work-tools/': ('work', '엑셀·문서·메일·협업 기능의 이름'), '/automation/': ('work', '반복 일을 줄이는 자동화 패턴'),
         '/vibe-coding/': ('build', '코딩을 몰라도 알아야 할 개발 현장의 말'), '/app-features/': ('build', '로그인·결제·예약 같은 기능의 이름')}
TONES = {'screen': ('#e8f0fd', '#12408a'), 'video': ('#fbe9e5', '#8c2a17'), 'work': ('#e3f4ea', '#17603f'), 'build': ('#fdf3dc', '#6b4a05')}

CSS = r'''
<style>
/* ── AI 자료실 첫 화면(build-library.py) ── */
.lb-wrap{padding:26px 0 10px}
.lb-sum{display:flex;flex-wrap:wrap;gap:8px 10px;margin:18px 0 0;padding:0;list-style:none;font-weight:800;font-size:15.5px;color:var(--navy)}
.lb-sum li{background:#fff;border:1px solid var(--line);border-radius:999px;padding:7px 14px}
.lb-sum li b{color:var(--gold-ink)}
.lb-sec{margin:0 0 34px}
.lb-sec>h2{font-size:24px;color:var(--navy);letter-spacing:-.04em;margin:0 0 2px}
.lb-sec>p{margin:0 0 14px;color:var(--gray);font-size:16px}
.lb-grid{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px}
.lb-card{display:flex;flex-direction:column;gap:8px;background:#fff;border:1.5px solid var(--line);border-radius:18px;padding:18px;text-decoration:none;color:var(--text);transition:border-color .15s,box-shadow .15s}
.lb-card:hover,.lb-card:focus-visible{border-color:var(--gold);box-shadow:0 8px 20px rgba(6,27,58,.1);outline:0}
.lb-card .tag{align-self:flex-start;font-size:12.5px;font-weight:900;border-radius:999px;padding:3px 10px}
.lb-card h3{margin:0;font-size:20px;color:var(--navy);letter-spacing:-.03em}
.lb-card p{margin:0;font-size:16px;line-height:1.6;word-break:keep-all}
.lb-card .n{margin-top:auto;font-size:14.5px;font-weight:800;color:var(--gray)}
.lb-card .go{font-weight:900;color:var(--navy);font-size:15.5px}
.lb-card.big{border-top:4px solid var(--gold);grid-column:span 3;flex-direction:row;align-items:center;gap:18px;flex-wrap:wrap}
.lb-card.big>div:first-child{flex:1;min-width:240px;display:flex;flex-direction:column;gap:6px}
.lb-card.big .lb-chips{flex:1;min-width:240px}
.lb-chips{display:flex;flex-wrap:wrap;gap:6px}
.lb-chips span{font-size:13.5px;font-weight:800;background:var(--light);border:1px solid var(--line);border-radius:999px;padding:4px 10px;color:var(--navy)}
@media(max-width:1023px){.lb-grid{grid-template-columns:repeat(2,minmax(0,1fr))}.lb-card.big{grid-column:span 2}}
@media(max-width:640px){.lb-grid{grid-template-columns:1fr}.lb-card.big{grid-column:span 1}}
</style>
'''


def stats(pg):
    data = importlib.import_module(pg['data'])
    try:
        demos = len(importlib.import_module(pg['demos']).DEMOS)
    except ModuleNotFoundError:
        demos = 0
    return len(data.terms()), demos


def build():
    url = BASE + PATH
    pages = {pg['path']: pg for pg in gl.PAGES}
    total = sum(stats(pg)[0] for pg in pages.values())
    ld = {'@context': 'https://schema.org', '@graph': [
        {'@type': 'CollectionPage', '@id': url + '#page', 'name': 'AI 자료실 — 용어 사전·프롬프트 조립기', 'url': url, 'inLanguage': 'ko',
         'publisher': {'@id': BASE + '/#org'},
         'hasPart': [{'@type': 'DefinedTermSet', 'name': pg['crumb'], 'url': BASE + p} for p, pg in pages.items()]},
        {'@type': 'BreadcrumbList', 'itemListElement': [
            {'@type': 'ListItem', 'position': 1, 'name': '홈', 'item': BASE + '/'},
            {'@type': 'ListItem', 'position': 2, 'name': 'AI 자료실', 'item': url}]}]}
    summ = ('<ul class="lb-sum"><li>용어 사전 <b>%d종</b></li><li>용어 <b>%s개</b></li><li>프롬프트 조립기 <b>%d종</b></li><li>무료 · 로그인 없음</li></ul>'
            % (len(pages), format(total, ','), len(pb.TOOLS)))
    body = sp.phead('AI 자료실', 'AI 자료실 — 이름을 알면 AI가 알아듣습니다',
                    'AI에게 일을 시키려면 <b>무엇을 뭐라고 부르는지</b>부터 알아야 합니다. 쉬운 말로 용어를 찾고, 견본으로 뜻을 확인하고, '
                    '요청 문장을 복사해 내 AI에 붙여 넣으세요.', [('AI 자료실', PATH)], extra=summ)
    body += '    <div class="lb-wrap"><div class="container">\n'
    chips = ''.join('<span>%s</span>' % esc(t['name']) for t in pb.TOOLS)
    body += f'''      <section class="lb-sec"><h2>무엇을 물어야 할지 막막하다면</h2><p>칸만 채우면 요청문이 만들어집니다.</p>
        <div class="lb-grid"><a class="lb-card big" href="{pb.PATH}"><div><span class="tag" style="background:#061b3a;color:#fff">도구</span>
          <h3>프롬프트 조립기 {len(pb.TOOLS)}종</h3><p>내 상황을 적으면 A(쉽게 말하기)·B(구조화해서 요청하기) 요청문이 바로 완성됩니다. AI 호출 없이 내 화면에서만 조립합니다.</p>
          <span class="go">조립기 열기 →</span></div><div class="lb-chips">{chips}</div></a></div></section>
'''
    for key, name, sub in GROUPS:
        tone = TONES[key]
        cards = ''
        for p, (g, one) in WHERE.items():
            if g != key or p not in pages:
                continue
            n, d = stats(pages[p])
            cards += ('<a class="lb-card" href="%s"><span class="tag" style="background:%s;color:%s">%s</span><h3>%s</h3><p>%s</p>'
                      '<span class="n">용어 %d개 · 견본 %d개</span><span class="go">사전 열기 →</span></a>\n'
                      % (p, tone[0], tone[1], esc(name), esc(pages[p]['crumb']), esc(one), n, d))
        body += '      <section class="lb-sec"><h2>%s</h2><p>%s</p><div class="lb-grid">\n%s      </div></section>\n' % (esc(name), esc(sub), cards)
    body += f'''      <section class="lb-sec"><h2>함께 쓰면 좋은 자료</h2><p>프롬프트와 가이드는 아래에서 이어집니다.</p>
        <div class="lb-grid">
          <a class="lb-card" href="https://prompt.socialnbiz.com/" target="_blank" rel="noopener"><h3>AI 프롬프트 173장</h3><p>업무별로 바로 복사해 쓰는 프롬프트 모음</p><span class="go">새 창으로 열기 ↗</span></a>
          <a class="lb-card" href="https://bridge.socialnbiz.com/resources" target="_blank" rel="noopener"><h3>가이드·워크북</h3><p>문제 정의부터 자산화까지 PK-PDCA로 익히는 자료</p><span class="go">새 창으로 열기 ↗</span></a>
          <a class="lb-card" href="/#free"><h3>무료 자료 받기</h3><p>이메일 한 칸으로 받는 치트시트와 뉴스레터</p><span class="go">받으러 가기 →</span></a>
        </div></section>
      <p style="color:var(--gray);font-size:14px;margin:0 0 30px">용어 풀이·견본·요청 문장은 모두 새로 썼습니다. 구성을 참고한 자료와 공식 출처는 각 사전 아래 「출처와 기준 시점」에 적었습니다. ⓒ 소셜앤비즈 윤성임 박사 · {pb.ASOF}</p>
    </div></div>
    <div class="endcap">
      <h2>우리 조직에 맞춘 AI 교육이 필요하다면</h2>
      <p>용어부터 실습, 업무 적용까지 대상과 시간에 맞춰 설계합니다.</p>
      <p class="alt"><a class="btn btn-gold" href="/institutions/">기관 교육 의뢰</a> &nbsp; <a href="/#courses">강의 주제 보기</a></p>
    </div>
'''
    html = sp.head('AI 자료실 — 용어 사전 %d종·프롬프트 조립기 | 소셜앤비즈' % len(pages),
                   'UX/UI·디자인 스타일·모션 그래픽·영상 편집·업무 도구·자동화·바이브 코딩·프로그램 기능까지, AI에게 정확히 시키기 위한 용어 사전 %d종(용어 %s개)과 '
                   '칸만 채우면 요청문이 완성되는 프롬프트 조립기. 로그인 없이 무료.' % (len(pages), format(total, ',')),
                   PATH, ld, keywords='AI 자료실, AI 용어 사전, 프롬프트 조립기, 바이브 코딩 용어, 디자인 용어, 영상 편집 용어, 업무 자동화')
    html = html.replace('</head>', CSS + '</head>', 1)
    html += body + sp.FOOT
    return sp.write(PATH, html), len(pages), total


if __name__ == '__main__':
    (path, size), n, total = build()
    print(f'{path:32s} {size/1024:7.1f} KB  사전 {n} · 용어 {total}')
