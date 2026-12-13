# 웹 애니메이션·3D 용어 사전의 움직이는 견본(HTML+CSS) — slug 로 web3d_data 의 용어와 짝을 짓는다
"""견본은 CSS 애니메이션·CSS 3D·인라인 SVG 로만 만든다. 스크립트·외부 파일은 쓰지 않는다.

    · 무대는 .w3-stage(짙은 남색) 또는 .w3-stage.w3-lt(밝은 화면). 이름은 모두 w3 로 시작한다.
    · 스크롤 계열은 자동 반복으로 흉내 내고, 호버 계열은 실제로 올리면(:hover, :focus-visible) 반응한다.
    · '움직임 줄이기' 설정에서는 EXTRA_CSS 맨 끝 규칙으로 모두 멈춘다.
"""


def st(inner, cls=''):
    return '<div class="w3-stage' + (' ' + cls if cls else '') + '">' + inner + '</div>'


def tip(t):
    return '<span class="w3-tip">' + t + '</span>'


def cap(t):
    return '<span class="w3-cap">' + t + '</span>'


def cube(cls='', f='앞', r='옆', t='위'):
    return ('<div class="w3-scene"><div class="w3-cube' + (' ' + cls if cls else '') + '">'
            '<i class="w3-f w3-ff1">' + f + '</i><i class="w3-f w3-ff2"></i><i class="w3-f w3-ff3">' + r + '</i>'
            '<i class="w3-f w3-ff4">' + r + '</i><i class="w3-f w3-ff5">' + t + '</i><i class="w3-f w3-ff6"></i></div></div>')


def cur(cls):
    return ('<svg class="w3-cur ' + cls + '" viewBox="0 0 20 20" width="20" height="20" aria-hidden="true">'
            '<path d="M3 2 16 10 10 11 8 17Z" fill="#fff" stroke="#061b3a" stroke-width="1.5"/></svg>')


def strip(cls, labels):
    return '<div class="w3-strip ' + cls + '">' + ''.join('<i class="w3-sc">' + x + '</i>' for x in labels) + '</div>'


def iso(cx, cy, s, h, c):
    def pts(p):
        return ' '.join('%d,%d' % xy for xy in p)
    top = [(cx, cy), (cx + s, cy + s // 2), (cx, cy + s), (cx - s, cy + s // 2)]
    left = [(cx - s, cy + s // 2), (cx, cy + s), (cx, cy + s + h), (cx - s, cy + s // 2 + h)]
    right = [(cx + s, cy + s // 2), (cx, cy + s), (cx, cy + s + h), (cx + s, cy + s // 2 + h)]
    return ('<g class="w3-iso" tabindex="0"><polygon points="' + pts(left) + '" fill="' + c[1] + '"/>'
            '<polygon points="' + pts(right) + '" fill="' + c[2] + '"/><polygon points="' + pts(top) + '" fill="' + c[0] + '"/></g>')


ZONES = '<button type="button" class="w3-z w3-zl" aria-label="왼쪽"></button><button type="button" class="w3-z w3-zr" aria-label="오른쪽"></button>'
LINES = ''.join('<i class="w3-l" style="width:' + w + '"></i>' for w in ('100%', '86%', '94%', '70%', '100%', '82%', '96%', '64%', '90%'))
SBAR_A = '<i class="w3-sbar"><i class="w3-thumb w3-tha"></i></i>'
SBAR_D = '<i class="w3-sbar"><i class="w3-thumb w3-thd"></i></i>'
DOTS3 = ('<span class="w3-dots"><i class="w3-dot"></i><i class="w3-dot" style="animation-delay:-4.2s"></i>'
         '<i class="w3-dot" style="animation-delay:-2.4s"></i></span>')
PARTS = ''.join('<i class="w3-pt" style="left:%d%%;top:%d%%;animation-delay:-%.1fs"></i>' % (x, y, d) for x, y, d in (
    (6, 70, .2), (14, 30, 2.1), (22, 85, 4.0), (30, 50, 1.2), (38, 20, 3.3), (46, 75, 5.1), (54, 40, .8), (62, 88, 2.7),
    (70, 28, 4.5), (78, 62, 1.7), (86, 45, 3.8), (93, 80, .5), (10, 55, 5.5), (50, 60, 2.4), (66, 55, 3.0), (82, 22, 1.0)))
WAVE = ''.join('<i class="w3-cvd" style="animation-delay:-%.2fs"></i>' % (c * .15 + r * .25) for r in range(3) for c in range(12))
TICKS = ''.join('<i class="w3-tk" style="animation-delay:-%.1fs"></i>' % (1.6 - i * .2) for i in range(8))

DEMOS = {
    # ── 스크롤 움직임 ──
    'scroll-reveal': st('<div class="w3-row"><i class="w3-cd"></i><i class="w3-cd" style="animation-delay:.18s"></i>'
                        '<i class="w3-cd" style="animation-delay:.36s"></i></div>' + tip('화면에 들어오면 아래에서 올라와요')),
    'in-view': st('<div class="w3-vp"><i class="w3-ivb"></i></div>' + tip('보이기 시작하면 신호가 켜져요')),
    'scroll-linked': st(SBAR_A + '<i class="w3-ball"></i>' + cap('스크롤한 만큼 움직이고 되감겨요')),
    'parallax-scroll': st('<i class="w3-px1"></i><i class="w3-px2"></i><b class="w3-px3">제목은 빠르게</b>' + cap('배경은 천천히')),
    'scroll-snap': st('<i class="w3-guide"></i>' + strip('w3-snap', ('카드 1', '카드 2', '카드 3')) + cap('놓으면 경계에 딱 멈춰요')),
    'pin-section': st(SBAR_D + '<div class="w3-row"><span class="w3-chip">고정</span><span class="w3-stack">'
                      '<b class="w3-s3">기능 1 설명</b><b class="w3-s3" style="animation-delay:2s">기능 2 설명</b>'
                      '<b class="w3-s3" style="animation-delay:4s">기능 3 설명</b></span></div>' + tip('구역은 붙어 있고 내용만 바뀌어요')),
    'sticky-header': st('<span class="w3-hd"><b>로고</b><span>메뉴 · 계속 붙어 있어요</span></span><div class="w3-doc w3-scr">' + LINES + '</div>', 'w3-lt'),
    'read-progress': st('<i class="w3-rpb"></i><div class="w3-doc w3-d0 w3-scr">' + LINES + '</div>' + cap('읽은 만큼 차올라요'), 'w3-lt'),
    'count-on-view': st('<b class="w3-cnt"></b>' + tip('보이는 순간 0부터 올라가요')),
    'horizontal-scroll': st(SBAR_A + strip('w3-hs', ('1단계', '2단계', '3단계', '4단계')) + cap('세로로 내리는데 옆으로 흘러요')),
    'smooth-scroll': st('<div class="w3-secs"><span class="w3-sec"><b>1 구역 · 소개</b></span><span class="w3-sec w3-sec2"><b>2 구역 · 과정</b></span>'
                        '<span class="w3-sec w3-sec3"><b>3 구역 · 문의</b></span></div>' + cap('미끄러지듯 이동해요')),
    # ── 마우스·터치 반응 ──
    'hover': st('<button type="button" class="w3-btn w3-hv">마우스를 올려 보세요</button>', 'w3-lt'),
    'press-feedback': st('<button type="button" class="w3-btn w3-pr">꾹 눌러 보세요</button>' + tip('누르는 동안 살짝 작아져요'), 'w3-lt'),
    'focus-ring': st('<div class="w3-fr"><button type="button" class="w3-fcb">홈</button><button type="button" class="w3-fcb">소개</button>'
                     '<button type="button" class="w3-fcb">문의</button><i class="w3-ring"></i></div>' + tip('탭(Tab) 키로 직접 옮겨 보세요'), 'w3-lt'),
    'cursor-follow': st('<i class="w3-fol w3-cf" style="animation-delay:.22s"></i>' + cur('w3-cf') + cap('동그라미가 뒤따라와요')),
    'spotlight': st(ZONES + '<div class="w3-spc"><i class="w3-spot w3-tgt"></i><b class="w3-rel">요금 카드</b></div>' + cap('좌우에 마우스를 올려 보세요')),
    'tilt': st(ZONES + '<div class="w3-tw"><div class="w3-tc w3-tgt">상품 카드</div></div>' + cap('좌우에 마우스를 올려 보세요')),
    'magnetic': st('<span class="w3-mg">신청하기</span>' + cur('w3-mgc') + cap('가까이 오면 끌려와요')),
    'ripple': st('<button type="button" class="w3-btn w3-rp"><i class="w3-rpl"></i><span class="w3-rel">눌러 보세요</span></button>'
                 + tip('누른 자리에서 물결이 퍼져요'), 'w3-lt'),
    'drag': st('<div class="w3-dl"><span class="w3-di w3-dia">≡ 장보기</span><span class="w3-di w3-dib">≡ 청소하기</span></div>'
               + tip('끌어서 순서를 바꿔요'), 'w3-lt'),
    'swipe': st(strip('w3-snap', ('후기 1', '후기 2', '후기 3')) + '<i class="w3-fg"></i>' + cap('손가락으로 쓸어 넘겨요')),
    # ── 글자·배경 효과 ──
    'line-reveal': st('<span class="w3-lw"><b class="w3-lr">작은 가게에도</b></span>'
                      '<span class="w3-lw"><b class="w3-lr" style="animation-delay:.25s">든든한 도우미가 생깁니다</b></span>'),
    'typewriter-web': st('<b class="w3-ty"><span class="w3-tyt">무엇을 도와드릴까요?</span><i class="w3-tyc">▏</i></b>'),
    'word-rotate': st('<b class="w3-wr"><span class="w3-wslot"><span class="w3-wcol"><span>소상공인</span><span>직장인</span>'
                      '<span>강사</span><span>소상공인</span></span></span><span>맞춤 AI 교육</span></b>'),
    'marquee': st('<div class="w3-mq"><div class="w3-mqt"><span>묻고 고치고 남긴다 ◆ 오늘도 한 걸음 ◆ </span>'
                  '<span aria-hidden="true">묻고 고치고 남긴다 ◆ 오늘도 한 걸음 ◆ </span></div></div>' + cap('올리면 멈춰요')),
    'gradient-flow': st('<b>색 번짐이 천천히 흘러요</b>', 'w3-gf'),
    'blob-bg': st('<i class="w3-blob" style="left:4%;top:6%;background:#c9922e"></i>'
                  '<i class="w3-blob" style="right:8%;top:20%;background:#5f86c9;animation-duration:10s;animation-direction:alternate-reverse"></i>'
                  '<i class="w3-blob" style="left:36%;bottom:-20%;background:#7fd1ae;animation-duration:12s"></i>'
                  '<b class="w3-rel">색 덩어리가 떠다녀요</b>'),
    'particles': st(PARTS + '<b class="w3-rel">작은 점이 떠다녀요</b>'),
    'noise': st('<div class="w3-nz"><span class="w3-nzh"><b class="w3-chip">매끈한 면</b></span>'
                '<span class="w3-nzh w3-nzn"><b class="w3-chip">노이즈 질감</b></span></div>'),
    'backdrop-blur': st('<i class="w3-orb" style="left:8%;top:14px;background:#f3cf7d"></i>'
                        '<i class="w3-orb" style="left:30%;top:60px;background:#7fd1ae;animation-direction:alternate-reverse"></i>'
                        '<i class="w3-orb" style="left:2%;top:42px;background:#ff8a73;animation-duration:7s"></i>'
                        '<span class="w3-glass">유리 뒤가 뿌옇게 비쳐요</span>'),
    'glow': st('<button type="button" class="w3-glow">신청하기</button>' + tip('올리면 더 밝아져요')),
    # ── 화면 사이 전환 ──
    'page-transition': st('<div class="w3-pg w3-pga"><b>1쪽 · 목록</b></div><div class="w3-pg w3-pgb"><b>2쪽 · 상세</b></div>'
                          + cap('옅어지고 새 화면이 올라와요')),
    'shared-element': st('<span class="w3-shl w3-pga"><i class="w3-l"></i><i class="w3-l" style="width:70%"></i></span>'
                         '<i class="w3-she">사진</i>' + cap('작은 사진이 그대로 커져요')),
    'skeleton': st('<div class="w3-skw"><div class="w3-skl w3-ska"><i class="w3-skb" style="width:44px;height:44px;flex:none"></i>'
                   '<span class="w3-skc"><i class="w3-skb" style="height:11px"></i><i class="w3-skb" style="height:11px;width:68%"></i></span></div>'
                   '<div class="w3-skl w3-skr"><i class="w3-skp">★</i><span class="w3-skc"><b>오늘의 공지</b>'
                   '<span class="w3-tip">내용이 도착했어요</span></span></div></div>', 'w3-lt'),
    'spinner': st('<span class="w3-sbtn"><i class="w3-spin"></i>저장 중…</span>' + tip('진행 중임을 알려요'), 'w3-lt'),
    'micro-interaction': st('<button type="button" class="w3-heart" aria-label="좋아요">♥</button>' + tip('작은 행동에 짧게 답해요'), 'w3-lt'),
    'modal-open': st('<div class="w3-doc w3-d0">' + LINES + '</div><i class="w3-dim"></i>'
                     '<div class="w3-dlg"><b>문의하기</b><span class="w3-tip">살짝 커지며 떠요</span></div>', 'w3-lt'),
    'accordion': st('<div class="w3-acc"><b class="w3-acq">배송은 얼마나 걸리나요?<i class="w3-aca">▾</i></b>'
                    '<span class="w3-acp">보통 이틀 안에 도착합니다.</span></div>', 'w3-lt'),
    'toast': st(tip('저장이 끝나면 아래에서 올라와요') + '<span class="w3-toast">✓ 저장했습니다</span>'),
    'tab-indicator': st('<div class="w3-tabs"><span>소개</span><span>과정</span><span>후기</span><i class="w3-tul"></i></div>'
                        + tip('밑줄이 미끄러져 옮겨 가요'), 'w3-lt'),
    'carousel': st(strip('w3-snap', ('후기 1', '후기 2', '후기 3')) + '<i class="w3-ar w3-arl">‹</i><i class="w3-ar w3-arr">›</i>' + DOTS3),
    # ── 만드는 방식과 성능 ──
    'css-transition': st('<div class="w3-row"><button type="button" class="w3-tb">전환 없음</button>'
                         '<button type="button" class="w3-tb w3-t1">전환 0.5초</button></div>' + tip('둘 다 올려 보세요'), 'w3-lt'),
    'css-animation': st('<b class="w3-arrow">↓</b>' + tip('정해 둔 움직임을 스스로 되풀이해요')),
    'js-anim-lib': st('<div class="w3-row"><i class="w3-sq"></i><i class="w3-sq" style="animation-delay:.2s"></i>'
                      '<i class="w3-sq" style="animation-delay:.4s"></i><i class="w3-sq" style="animation-delay:.6s"></i></div>'
                      + tip('여러 요소를 차례로 지휘해요')),
    'svg-anim': st('<svg viewBox="0 0 120 56" width="130" height="60" aria-hidden="true"><path class="w3-drw" d="M10 44 34 14 56 40 78 10 110 44" '
                   'fill="none" stroke="#f3cf7d" stroke-width="5" stroke-linecap="round" stroke-linejoin="round" pathLength="100"/></svg>'
                   + tip('선이 처음부터 끝까지 그려져요')),
    'lottie': st('<svg viewBox="0 0 60 60" width="56" height="56" aria-hidden="true"><circle class="w3-drw" cx="30" cy="30" r="24" fill="none" '
                 'stroke="#7fd1ae" stroke-width="5" pathLength="100"/><path class="w3-drw" d="M19 31 27 39 42 22" fill="none" stroke="#fff" '
                 'stroke-width="5" stroke-linecap="round" stroke-linejoin="round" pathLength="100" style="animation-delay:.45s"/></svg>'
                 + tip('움직임을 파일째 재생 · success.json')),
    'canvas': st('<div class="w3-cv">' + WAVE + '</div>' + tip('코드가 점을 직접 그리는 도화지')),
    'webgl': st(cube('w3-spin3 w3-gl', '', '', '') + tip('그래픽 장치로 입체를 그려요')),
    'perf-60fps': st('<span class="w3-trk"><i class="w3-td"></i></span>' + tip('매끄러움 · 박자를 지킴')
                     + '<span class="w3-trk"><i class="w3-td w3-tds"></i></span>' + tip('끊김 · 박자를 놓침')),
    'gpu-props': st('<div class="w3-gp"><i class="w3-gw"></i><i class="w3-gn"></i><span>너비 변경 · 옆을 밀어요</span></div>'
                    '<div class="w3-gp"><i class="w3-gw w3-gs"></i><i class="w3-gn"></i><span>확대만 · 밀지 않아요</span></div>', 'w3-lt'),
    'reduced-motion': st('<div class="w3-two"><span class="w3-pn"><i class="w3-rb w3-rbig"></i><span class="w3-tip">보통</span></span>'
                         '<span class="w3-pn"><i class="w3-rb w3-rsoft"></i><span class="w3-tip">줄이기 켬</span></span></div>'),
    # ── 3D 기본 ──
    'model-3d': st(cube('w3-spin3') + tip('어느 쪽에서든 볼 수 있어요')),
    'mesh': st('<svg class="w3-sway" viewBox="0 0 120 80" width="108" height="72" aria-hidden="true">'
               '<polygon points="60,6 92,22 92,58 60,74 28,58 28,22" fill="#14244a" stroke="#f3cf7d" stroke-width="1.5"/>'
               '<path d="M60 40 60 6M60 40 92 22M60 40 92 58M60 40 60 74M60 40 28 58M60 40 28 22" stroke="#f3cf7d" stroke-width="1.5"/>'
               '<circle cx="60" cy="40" r="3" fill="#fff"/><circle cx="60" cy="6" r="3" fill="#fff"/><circle cx="92" cy="22" r="3" fill="#fff"/>'
               '<circle cx="92" cy="58" r="3" fill="#fff"/><circle cx="60" cy="74" r="3" fill="#fff"/><circle cx="28" cy="58" r="3" fill="#fff"/>'
               '<circle cx="28" cy="22" r="3" fill="#fff"/></svg>' + tip('점을 이은 삼각형 면의 그물')),
    'texture': st('<div class="w3-row w3-g14"><span class="w3-cell"><i class="w3-tx"></i>무늬 없음</span>'
                  '<span class="w3-cell"><i class="w3-tx w3-tx2"></i>나뭇결</span><span class="w3-cell"><i class="w3-tx w3-tx3"></i>천 무늬</span></div>'),
    'material': st('<div class="w3-row w3-g14"><span class="w3-cell"><i class="w3-sp"></i>무광</span>'
                   '<span class="w3-cell"><i class="w3-sp w3-sp2"></i>금속</span><span class="w3-cell"><i class="w3-sp w3-sp3"></i>유리</span></div>'),
    'lighting': st('<div class="w3-lgw"><i class="w3-sun"></i><i class="w3-ball3"></i></div>' + tip('빛의 방향이 형태를 드러내요')),
    'env-light': st('<i class="w3-envb"></i>' + tip('주변 풍경이 물체에 비쳐요')),
    'camera-3d': st(cube('w3-camv') + '<span class="w3-stack"><span class="w3-tip w3-s3 w3-s75">앞에서 본 모습</span>'
                    '<span class="w3-tip w3-s3 w3-s75" style="animation-delay:2.5s">옆에서 본 모습</span>'
                    '<span class="w3-tip w3-s3 w3-s75" style="animation-delay:5s">위에서 본 모습</span></span>'),
    'realtime-render': st('<div class="w3-row w3-g14">' + cube('w3-spin3') + '<span class="w3-tks">' + TICKS + '</span></div>'
                          + tip('보는 순간마다 다시 그려요')),
    'low-poly': st('<svg class="w3-lp" viewBox="0 0 200 90" preserveAspectRatio="xMidYMid slice" aria-hidden="true">'
                   '<rect width="200" height="90" fill="#bfe3f5"/><circle class="w3-lps" cx="160" cy="20" r="10" fill="#f3cf7d"/>'
                   '<polygon points="0,90 40,30 70,90" fill="#7fb7a3"/><polygon points="40,30 70,90 95,90" fill="#5d9c86"/>'
                   '<polygon points="60,90 110,16 135,90" fill="#9cc9b0"/><polygon points="110,16 135,90 178,90" fill="#6aa58f"/>'
                   '<polygon points="110,16 99,32 110,38 121,32" fill="#fff"/>'
                   '<polygon points="150,90 165,54 172,90" fill="#3c8f6c"/><polygon points="165,54 172,90 182,90" fill="#2f7d5d"/>'
                   '<polygon points="0,90 0,82 200,78 200,90" fill="#e6c98f"/></svg>' + cap('면이 적어 각진 종이접기 느낌')),
    'product-viewer': st(ZONES + cube('w3-pv w3-tgt', '제품', '옆면', '') + cap('좌우에 올려 돌려 보세요')),
    'gltf': st('<div class="w3-row"><span class="w3-gch">모양</span><span class="w3-gch" style="animation-delay:.6s">재질</span>'
               '<span class="w3-gch" style="animation-delay:1.2s">움직임</span><b>→</b><span class="w3-file">.glb</span></div>'
               + tip('모양·재질·움직임을 파일 하나에')),
    'isometric': st('<svg viewBox="0 0 220 80" width="220" height="80" aria-hidden="true">'
                    + iso(50, 14, 26, 22, ('#f3cf7d', '#c9922e', '#a8741c')) + iso(110, 20, 26, 16, ('#9fc0ee', '#0b376d', '#24406e'))
                    + iso(170, 6, 26, 32, ('#f3cf7d', '#c9922e', '#a8741c')) + '</svg>' + tip('건물에 마우스를 올려 보세요'), 'w3-lt'),
    'perspective': st('<div class="w3-row w3-g14"><span class="w3-cell"><span class="w3-pw"><i class="w3-pc"></i></span>원근 없음</span>'
                      '<span class="w3-cell"><span class="w3-pw w3-pw2"><i class="w3-pc"></i></span>원근 있음</span></div>'),
    'depth-card': st(ZONES + '<div class="w3-tw"><div class="w3-dc w3-tgt"><i class="w3-d1"></i><b class="w3-d2">제목</b>'
                     '<span class="w3-d3">NEW</span></div></div>' + cap('층마다 다르게 움직여요')),
    'card-flip': st('<button type="button" class="w3-flip"><span class="w3-fin"><span class="w3-fc">질문 카드'
                    '<small>올리면 뒤집혀요</small></span><span class="w3-fc w3-fc2">뒷면 · 설명</span></span></button>'),
}

EXTRA_CSS = r'''
<style>
/* ── 웹 애니메이션·3D 견본 ── */
.dm:has(.w3-stage){padding:0;border:0;background:none}
.dm .w3-stage{position:relative;width:100%;height:118px;border-radius:14px;overflow:hidden;display:grid;place-items:center;align-content:center;gap:5px;background:#0d1730;color:#fff;font-size:15px;font-weight:800;text-align:center;padding:8px 12px}
.dm .w3-stage.w3-lt{background:#f4f6fa;color:#061b3a;border:1px solid #cfd6e4}
.dm .w3-stage b{font-weight:900}
.dm .w3-tip{font-size:12.5px;font-weight:700;color:#cfd6e4;line-height:1.35}
.dm .w3-lt .w3-tip{color:#344054}
.dm .w3-cap{position:absolute;left:50%;bottom:6px;transform:translateX(-50%);white-space:nowrap;background:#061b3a;color:#fff;border:1px solid #3c5a8c;font-size:12.5px;font-weight:800;border-radius:999px;padding:2px 10px;z-index:4;line-height:1.4}
.dm .w3-chip{display:inline-block;background:#061b3a;color:#f3cf7d;border:1px solid #c9922e;font-size:12.5px;font-weight:900;border-radius:999px;padding:2px 9px}
.dm .w3-row{display:flex;gap:10px;align-items:center;justify-content:center}.dm .w3-g14{gap:16px}
.dm .w3-rel{position:relative;z-index:2}
.dm .w3-stack{display:grid;place-items:center}.dm .w3-stack>*{grid-area:1/1}
.dm .w3-cell{display:grid;gap:4px;justify-items:center;font-size:12.5px;font-weight:800}
.dm .w3-btn{background:#0b376d;color:#fff;border:0;border-radius:12px;padding:11px 18px;font-size:14.5px;font-weight:900}
.dm .w3-stage button:focus-visible{outline:3px solid #c9922e;outline-offset:3px}
/* 좌우 호버 영역 */
.dm .w3-z{position:absolute;top:0;bottom:0;width:50%;z-index:3;background:none;border:0;padding:0}
.dm .w3-zl{left:0}.dm .w3-zr{right:0}
.dm .w3-stage .w3-z:focus-visible{outline:2px dashed #f3cf7d;outline-offset:-5px}
.dm .w3-zl:hover~.w3-tgt,.dm .w3-zl:hover~* .w3-tgt,.dm .w3-zl:focus-visible~.w3-tgt,.dm .w3-zl:focus-visible~* .w3-tgt{animation:none;transform:var(--w3l)}
.dm .w3-zr:hover~.w3-tgt,.dm .w3-zr:hover~* .w3-tgt,.dm .w3-zr:focus-visible~.w3-tgt,.dm .w3-zr:focus-visible~* .w3-tgt{animation:none;transform:var(--w3r)}
/* 스크롤 계열 */
.dm .w3-cd{display:block;width:54px;height:44px;border-radius:9px;background:#fff;animation:w3rise 3.6s ease infinite both}
.dm .w3-vp{position:relative;width:150px;height:58px;border:2px dashed #f3cf7d;border-radius:8px}
.dm .w3-ivb{position:absolute;left:50%;top:15px;margin-left:-30px;width:60px;height:26px;border-radius:6px;background:#f3cf7d;animation:w3inview 4s ease-in-out infinite}
.dm .w3-sbar{position:absolute;right:6px;top:8px;bottom:8px;width:6px;border-radius:3px;background:#24406e;z-index:2}
.dm .w3-thumb{position:absolute;left:0;top:0;width:100%;height:30%;border-radius:3px;background:#f3cf7d}
.dm .w3-tha{animation:w3thumb 3s ease-in-out infinite alternate}.dm .w3-thd{animation:w3thumb 6s linear infinite}
.dm .w3-ball{display:block;width:34px;height:34px;border-radius:10px;background:#f3cf7d;animation:w3link 3s ease-in-out infinite alternate}
.dm .w3-px1{position:absolute;inset:-10px 0;background:radial-gradient(#fff 1px,transparent 1.5px) 0 0/38px 30px,radial-gradient(#f3cf7d 1.2px,transparent 1.7px) 14px 12px/52px 44px;animation:w3par1 3s ease-in-out infinite alternate}
.dm .w3-px2{position:absolute;left:0;right:0;bottom:-30px;height:96px;background:#24406e;clip-path:polygon(0 100%,0 55%,18% 30%,34% 58%,52% 18%,70% 52%,86% 32%,100% 56%,100% 100%);animation:w3par2 3s ease-in-out infinite alternate}
.dm .w3-px3{position:relative;font-size:18px;animation:w3par3 3s ease-in-out infinite alternate}
.dm .w3-strip{position:absolute;left:50%;top:50%;margin:-37px 0 0 -55px;display:flex;gap:10px}
.dm .w3-sc{flex:none;width:110px;height:54px;border-radius:10px;background:#fff;color:#061b3a;display:grid;place-items:center;font-size:13.5px;font-weight:900}
.dm .w3-sc:nth-child(even){background:#f3cf7d}
.dm .w3-snap{animation:w3snap 6s cubic-bezier(.3,0,.2,1) infinite}.dm .w3-hs{animation:w3hs 3s ease-in-out infinite alternate}
.dm .w3-guide{position:absolute;left:50%;top:14px;bottom:36px;width:118px;margin-left:-59px;border-left:2px dashed #c9922e;border-right:2px dashed #c9922e}
.dm .w3-s3{animation:w3show3 6s ease infinite both}.dm .w3-s75{animation-duration:7.5s}
.dm .w3-hd{position:absolute;left:0;right:0;top:0;height:34px;background:#0b376d;color:#fff;font-size:12.5px;display:flex;align-items:center;justify-content:space-between;padding:0 12px;z-index:2;animation:w3hd 4s ease-in-out infinite alternate}
.dm .w3-doc{position:absolute;left:14px;right:14px;top:42px;display:grid;gap:7px}.dm .w3-doc.w3-d0{top:14px}
.dm .w3-scr{animation:w3scroll 4s ease-in-out infinite alternate}
.dm .w3-l{display:block;height:8px;border-radius:4px;background:#cfd6e4}
.dm .w3-rpb{position:absolute;left:0;top:0;width:100%;height:5px;background:#c9922e;transform-origin:left;z-index:2;animation:w3rp 4s ease-in-out infinite alternate}
.dm .w3-cnt{font-size:34px;line-height:1.1;color:#f3cf7d;counter-reset:w3c var(--w3n);animation:w3count 4s ease-out infinite}
.dm .w3-cnt::after{content:counter(w3c) "%"}
.dm .w3-secs{position:absolute;left:0;right:0;top:0;animation:w3smooth 7s ease-in-out infinite}
.dm .w3-sec{display:grid;place-items:center;height:118px;padding-bottom:22px;background:#0b376d;font-size:16px}
.dm .w3-sec2{background:#0d1730}.dm .w3-sec3{background:#24406e}
/* 마우스·터치 */
.dm .w3-hv{transition:transform .2s ease,box-shadow .2s ease}
.dm .w3-hv:hover,.dm .w3-hv:focus-visible{transform:translateY(-5px);box-shadow:0 12px 20px rgba(6,27,58,.3)}
.dm .w3-pr{transition:transform .1s ease,background .1s ease}.dm .w3-pr:active{transform:scale(.94);background:#061b3a}
.dm .w3-fr{position:relative;display:flex;gap:10px}
.dm .w3-fcb{width:62px;padding:8px 0;border-radius:10px;border:1.5px solid #9fb0cc;background:#fff;color:#0b376d;font-size:13.5px;font-weight:900}
.dm .w3-ring{position:absolute;left:-5px;top:-5px;bottom:-5px;width:72px;border:3px solid #c9922e;border-radius:14px;pointer-events:none;animation:w3ring 4.5s ease-in-out infinite}
.dm .w3-cur{position:absolute;left:50%;top:50%;z-index:3}
.dm .w3-cf{animation:w3path 5s ease-in-out infinite}
.dm .w3-fol{position:absolute;left:50%;top:50%;width:26px;height:26px;margin:-8px 0 0 -8px;border-radius:50%;background:rgba(243,207,125,.4);border:1.5px solid #f3cf7d}
.dm .w3-spc{position:absolute;inset:10px 14px 34px;border-radius:12px;background:#14244a;border:1px solid #2e4576;overflow:hidden;display:grid;place-items:center}
.dm .w3-spot{position:absolute;left:50%;top:50%;width:130px;height:130px;margin:-65px 0 0 -65px;border-radius:50%;background:radial-gradient(circle,rgba(243,207,125,.5),transparent 65%);animation:w3sweep 4s ease-in-out infinite alternate;transition:transform .3s;--w3l:translateX(-70px);--w3r:translateX(70px)}
.dm .w3-tw{perspective:500px;margin-bottom:22px}
.dm .w3-tc{width:124px;height:62px;border-radius:12px;background:linear-gradient(135deg,#fff,#cfd6e4);color:#061b3a;display:grid;place-items:center;font-size:13.5px;box-shadow:0 10px 18px rgba(0,0,0,.35);animation:w3tilt 4s ease-in-out infinite alternate;transition:transform .4s;--w3l:rotateY(-24deg) rotateX(4deg);--w3r:rotateY(24deg) rotateX(4deg)}
.dm .w3-mg{display:inline-block;background:#f3cf7d;color:#061b3a;border-radius:999px;padding:9px 20px;font-size:14.5px;font-weight:900;margin-bottom:20px;animation:w3mgb 4s ease-in-out infinite}
.dm .w3-mgc{animation:w3mgc 4s ease-in-out infinite}
.dm .w3-rp{position:relative;overflow:hidden}
.dm .w3-rpl{position:absolute;left:50%;top:50%;width:20px;height:20px;margin:-10px 0 0 -10px;border-radius:50%;background:rgba(255,255,255,.5);animation:w3ripple 2.6s ease-out infinite}
.dm .w3-rp:active .w3-rpl{background:rgba(243,207,125,.7)}
.dm .w3-dl{display:grid;gap:8px;width:160px}
.dm .w3-di{position:relative;height:26px;border-radius:8px;background:#fff;border:1px solid #cfd6e4;font-size:13px;display:flex;align-items:center;padding:0 10px;color:#061b3a}
.dm .w3-dia{z-index:2;animation:w3draga 3s ease-in-out infinite alternate}.dm .w3-dib{animation:w3dragb 3s ease-in-out infinite alternate}
.dm .w3-fg{position:absolute;left:50%;top:50%;width:22px;height:22px;margin:-16px 0 0 -11px;border-radius:50%;background:rgba(243,207,125,.6);border:2px solid #c9922e;z-index:3;animation:w3finger 6s ease-in-out infinite}
/* 글자·배경 */
.dm .w3-lw{display:block;overflow:hidden;line-height:1.45}
.dm .w3-lr{display:block;font-size:18px;animation:w3mask 4s ease infinite both}
.dm .w3-ty{display:flex;align-items:center;font-size:18px}
.dm .w3-tyt{display:inline-block;overflow:hidden;white-space:nowrap;animation:w3type 5s steps(11) infinite}
.dm .w3-tyc{color:#f3cf7d;animation:w3blink 1.1s steps(1) infinite}
.dm .w3-wr{display:flex;align-items:center;gap:6px;font-size:17px}
.dm .w3-wslot{display:inline-block;height:1.5em;line-height:1.5em;overflow:hidden;width:4.2em;text-align:right;color:#f3cf7d}
.dm .w3-wcol{display:block;animation:w3words 7.5s ease-in-out infinite}.dm .w3-wcol span{display:block}
.dm .w3-mq{position:absolute;left:0;right:0;top:28px;overflow:hidden;background:#0b376d;padding:8px 0;white-space:nowrap;text-align:left}
.dm .w3-mqt{display:inline-flex;font-size:15px;color:#f3cf7d;animation:w3marq 12s linear infinite}
.dm .w3-mqt span{padding-right:.4em}
.dm .w3-mq:hover .w3-mqt{animation-play-state:paused}
.dm .w3-stage.w3-gf{background:linear-gradient(120deg,#0b376d,#5a3ea6,#0f6a78,#0b376d);background-size:300% 300%;animation:w3grad 9s ease-in-out infinite alternate}
.dm .w3-blob{position:absolute;width:92px;height:92px;border-radius:50%;filter:blur(16px);opacity:.7;animation:w3float 8s ease-in-out infinite alternate}
.dm .w3-pt{position:absolute;width:4px;height:4px;border-radius:50%;background:#f3cf7d;animation:w3drift 6s linear infinite}
.dm .w3-nz{position:absolute;inset:0;display:grid;grid-template-columns:1fr 1fr}
.dm .w3-nzh{display:grid;place-items:center;background:linear-gradient(160deg,#2b5ea8,#14244a)}
.dm .w3-nzn{background-image:radial-gradient(rgba(255,255,255,.3) .7px,transparent .8px),radial-gradient(rgba(0,0,0,.5) .7px,transparent .8px),linear-gradient(160deg,#2b5ea8,#14244a);background-size:3px 3px,5px 4px,100% 100%;background-position:0 0,1px 2px,0 0;border-left:1px solid #5f86c9}
.dm .w3-orb{position:absolute;width:44px;height:44px;border-radius:50%;animation:w3orb 5s ease-in-out infinite alternate}
.dm .w3-glass{position:relative;z-index:2;padding:11px 16px;border-radius:12px;background:rgba(255,255,255,.74);-webkit-backdrop-filter:blur(8px);backdrop-filter:blur(8px);color:#061b3a;font-size:13.5px;border:1px solid rgba(255,255,255,.85)}
.dm .w3-glow{background:#f3cf7d;color:#061b3a;border:0;border-radius:999px;padding:10px 22px;font-size:14.5px;font-weight:900;margin:6px 0 8px;box-shadow:0 0 20px 2px rgba(243,207,125,.5);transition:box-shadow .25s ease}
.dm .w3-glow:hover,.dm .w3-glow:focus-visible{box-shadow:0 0 30px 9px rgba(243,207,125,.85)}
/* 화면 전환 */
.dm .w3-pg{position:absolute;inset:10px 14px 34px;border-radius:10px;display:grid;place-items:center;font-size:14px;color:#061b3a;background:#fff}
.dm .w3-pgb{background:#f3cf7d}
.dm .w3-pga{animation:w3pga 5s ease infinite}.dm .w3-pgb,.dm .w3-skr{animation:w3pgb 5s ease infinite}
.dm .w3-shl{position:absolute;left:92px;top:20px;width:110px;display:grid;gap:7px}
.dm .w3-she{display:grid;place-items:center;width:150px;height:66px;margin-bottom:22px;border-radius:10px;background:linear-gradient(135deg,#f3cf7d,#c9922e);color:#061b3a;font-size:15px;font-weight:900;animation:w3shared 5s ease-in-out infinite}
.dm .w3-skw{display:grid;width:210px}
.dm .w3-skl{grid-area:1/1;display:flex;gap:10px;align-items:center;text-align:left}
.dm .w3-skc{display:grid;gap:6px;flex:1}
.dm .w3-skb{display:block;border-radius:6px;background:linear-gradient(90deg,#d5dcea 25%,#eef2f8 50%,#d5dcea 75%);background-size:200% 100%;animation:w3shim 1.4s linear infinite}
.dm .w3-skp{width:44px;height:44px;border-radius:10px;background:#0b376d;color:#f3cf7d;display:grid;place-items:center;font-size:20px;flex:none}
.dm .w3-sbtn{display:inline-flex;gap:9px;align-items:center;background:#0b376d;color:#fff;border-radius:12px;padding:10px 16px;font-size:14.5px}
.dm .w3-spin{width:18px;height:18px;border-radius:50%;border:3px solid rgba(255,255,255,.35);border-top-color:#fff;animation:w3rot 1s linear infinite}
.dm .w3-heart{width:52px;height:52px;border-radius:50%;border:1.5px solid #9fb0cc;background:#fff;font-size:26px;line-height:1;color:#b9c2d0;animation:w3heart 3s ease infinite}
.dm .w3-heart:active{transform:scale(.9)}
.dm .w3-dim{position:absolute;inset:0;background:rgba(6,27,58,.55);animation:w3dim 4s ease infinite}
.dm .w3-dlg{position:relative;z-index:2;display:grid;gap:2px;background:#fff;color:#061b3a;border-radius:12px;padding:9px 18px;box-shadow:0 12px 24px rgba(0,0,0,.3);animation:w3modal 4s ease infinite}
.dm .w3-acc{width:224px;background:#fff;border:1px solid #cfd6e4;border-radius:10px;padding:0 10px;text-align:left;font-size:13.5px}
.dm .w3-acq{display:flex;justify-content:space-between;padding:7px 0}
.dm .w3-aca{display:inline-block;animation:w3acr 4s ease-in-out infinite}
.dm .w3-acp{display:block;overflow:hidden;font-size:13px;font-weight:600;color:#344054;animation:w3acc 4s ease-in-out infinite}
.dm .w3-toast{position:absolute;left:50%;bottom:12px;width:150px;margin-left:-75px;background:#fff;color:#061b3a;border-radius:10px;padding:7px 0;font-size:13.5px;animation:w3toast 4.5s ease infinite}
.dm .w3-tabs{position:relative;display:grid;grid-template-columns:repeat(3,1fr);width:216px;border-bottom:2px solid #cfd6e4;font-size:14px;padding-bottom:7px;margin-bottom:6px}
.dm .w3-tul{position:absolute;left:0;bottom:-2px;width:33.333%;height:3px;background:#c9922e;animation:w3tab 4.5s ease-in-out infinite}
.dm .w3-ar{position:absolute;top:50%;margin-top:-24px;width:26px;height:26px;border-radius:50%;background:#061b3a;border:1px solid #f3cf7d;color:#f3cf7d;display:grid;place-items:center;font-size:17px;line-height:1;z-index:3}
.dm .w3-arl{left:8px}.dm .w3-arr{right:8px}
.dm .w3-dots{position:absolute;left:0;right:0;bottom:10px;display:flex;gap:6px;justify-content:center}
.dm .w3-dot{width:8px;height:8px;border-radius:50%;background:#5b6b88;animation:w3dot 6s ease infinite}
/* 만드는 방식 */
.dm .w3-tb{border:0;border-radius:10px;padding:9px 12px;font-size:13px;font-weight:900;background:#0b376d;color:#fff}
.dm .w3-tb:hover,.dm .w3-tb:focus-visible{background:#f3cf7d;color:#061b3a;border-radius:22px}
.dm .w3-t1{transition:background .5s ease,color .5s ease,border-radius .5s ease}
.dm .w3-arrow{font-size:30px;line-height:1.1;color:#f3cf7d;animation:w3bob 1.5s ease-in-out infinite}
.dm .w3-sq{display:block;width:26px;height:26px;border-radius:7px;background:#f3cf7d;margin-top:14px;animation:w3seq 3.2s ease-in-out infinite both}
.dm .w3-sq:nth-child(even){background:#7fd1ae}
.dm .w3-drw{stroke-dasharray:100;animation:w3draw 3.6s ease-in-out infinite both}
.dm .w3-cv{display:grid;grid-template-columns:repeat(12,8px);gap:7px;padding:10px 12px;border:2px dashed #5f86c9;border-radius:8px}
.dm .w3-cvd{width:8px;height:8px;border-radius:50%;background:#f3cf7d;animation:w3wave 1.8s ease-in-out infinite alternate}
.dm .w3-trk{position:relative;display:block;width:78%;height:14px;border-bottom:2px solid #33507f}
.dm .w3-td{position:absolute;left:0;top:0;width:12px;height:12px;border-radius:50%;background:#f3cf7d;animation:w3run 2s linear infinite alternate}
.dm .w3-tds{background:#ff8a73;animation-timing-function:steps(6)}
.dm .w3-gp{display:flex;align-items:center;gap:6px;width:236px;font-size:12.5px;text-align:left;margin:3px 0}
.dm .w3-gw{flex:none;width:30px;height:18px;border-radius:4px;background:#c7381f;animation:w3wid 2s ease-in-out infinite alternate}
.dm .w3-gs{position:relative;z-index:2;background:#228b5e;transform-origin:left;animation-name:w3sx}
.dm .w3-gn{flex:none;width:18px;height:18px;border-radius:4px;background:#9fb0cc}
.dm .w3-two{display:grid;grid-template-columns:1fr 1fr;gap:8px;width:100%}
.dm .w3-pn{display:grid;place-items:center;align-content:center;gap:6px;height:84px;border:1px solid #33507f;border-radius:10px;overflow:hidden}
.dm .w3-rb{display:block;width:22px;height:22px;border-radius:50%;background:#f3cf7d}
.dm .w3-rbig{animation:w3big 1.8s ease-in-out infinite alternate}.dm .w3-rsoft{animation:w3soft 2.4s ease-in-out infinite alternate}
/* 3D */
.dm .w3-scene{perspective:520px;width:56px;height:56px;margin:8px 0 10px}
.dm .w3-cube{position:relative;width:56px;height:56px;transform-style:preserve-3d;transform:rotateX(-22deg) rotateY(-32deg)}
.dm .w3-f{position:absolute;inset:0;display:grid;place-items:center;font-size:12.5px;font-weight:900;color:#061b3a;border:1px solid rgba(6,27,58,.45)}
.dm .w3-ff1{background:#f3cf7d;transform:translateZ(28px)}
.dm .w3-ff2{background:#a8741c;transform:rotateY(180deg) translateZ(28px)}
.dm .w3-ff3{background:#d9a94a;transform:rotateY(90deg) translateZ(28px)}
.dm .w3-ff4{background:#c9922e;transform:rotateY(-90deg) translateZ(28px)}
.dm .w3-ff5{background:#fff3d1;transform:rotateX(90deg) translateZ(28px)}
.dm .w3-ff6{background:#7a5412;transform:rotateX(-90deg) translateZ(28px)}
.dm .w3-spin3{animation:w3spin 8s linear infinite}
.dm .w3-gl .w3-f{background-image:linear-gradient(135deg,rgba(255,255,255,.55),rgba(11,55,109,.55))}
.dm .w3-camv{animation:w3cam 7.5s ease-in-out infinite}
.dm .w3-pv{transition:transform .5s ease;--w3l:rotateX(-18deg) rotateY(-80deg);--w3r:rotateX(-18deg) rotateY(50deg)}
.dm .w3-stage:has(.w3-pv) .w3-scene{margin-bottom:30px}
.dm .w3-sway{animation:w3sway 5s ease-in-out infinite alternate}
.dm .w3-tx{display:block;width:46px;height:46px;border-radius:8px;background:#cfd6e4}
.dm .w3-tx2{background:repeating-linear-gradient(95deg,#a8741c 0 5px,#c9922e 5px 9px,#8a5d14 9px 11px)}
.dm .w3-tx3{background:conic-gradient(#5f86c9 25%,#fff 0 50%,#5f86c9 0 75%,#fff 0) 0 0/14px 14px}
.dm .w3-sp{display:block;width:46px;height:46px;border-radius:50%;background:radial-gradient(circle at 35% 30%,#8fa3c4,#5b6b88 60%,#3a4660)}
.dm .w3-sp2{background:radial-gradient(circle at 32% 26%,#fff 0 7%,transparent 9%),linear-gradient(160deg,#f1f4f9 0%,#7c8798 38%,#eef1f6 52%,#4d5665 78%,#aab3c2 100%)}
.dm .w3-sp3{background:radial-gradient(circle at 32% 26%,rgba(255,255,255,.9) 0 7%,transparent 9%),rgba(255,255,255,.12);border:1.5px solid rgba(255,255,255,.6)}
.dm .w3-lgw{position:relative;width:170px;height:68px}
.dm .w3-ball3{position:absolute;left:55px;top:8px;width:60px;height:60px;border-radius:50%;background:radial-gradient(circle,#fff3d1 0,#c9922e 28%,#2a1d06 72%);background-size:200% 200%;background-position:90% 85%;animation:w3lit 4s ease-in-out infinite alternate}
.dm .w3-sun{position:absolute;left:0;top:-2px;width:14px;height:14px;border-radius:50%;background:#f3cf7d;box-shadow:0 0 12px 4px rgba(243,207,125,.6);animation:w3sunx 4s ease-in-out infinite alternate}
.dm .w3-envb{display:block;width:62px;height:62px;border-radius:50%;background:linear-gradient(180deg,rgba(255,255,255,0),rgba(0,0,0,.45)),repeating-linear-gradient(100deg,#9fd0ff 0 18px,#fff 18px 24px,#5f86c9 24px 40px,#f3cf7d 40px 48px);background-size:100% 100%,96px 100%;box-shadow:inset -8px -10px 18px rgba(0,0,0,.5),inset 6px 6px 10px rgba(255,255,255,.5);animation:w3env 6s linear infinite}
.dm .w3-tks{display:grid;grid-template-columns:repeat(4,12px);gap:5px}
.dm .w3-tk{width:12px;height:9px;border-radius:2px;background:#7fd1ae;animation:w3tick 1.6s linear infinite}
.dm .w3-lp{position:absolute;inset:0;width:100%;height:100%}
.dm .w3-lps{animation:w3bob 5s ease-in-out infinite}
.dm .w3-gch{background:#24406e;color:#fff;border-radius:8px;padding:4px 8px;font-size:12.5px;animation:w3hl 3.6s ease infinite both}
.dm .w3-file{background:#fff;color:#061b3a;border-radius:4px 12px 4px 4px;padding:9px 8px;font-size:13.5px;font-weight:900;border-bottom:4px solid #c9922e;animation:w3pop2 3.6s ease infinite}
.dm .w3-iso{transition:transform .2s ease;cursor:pointer}
.dm .w3-iso:hover,.dm .w3-iso:focus-visible{transform:translateY(-6px);outline:none}
.dm .w3-pw{display:grid;place-items:center;width:84px;height:50px}.dm .w3-pw2{perspective:150px}
.dm .w3-pc{display:block;width:64px;height:40px;border-radius:8px;background:linear-gradient(90deg,#f3cf7d,#c9922e);animation:w3persp 3.5s ease-in-out infinite alternate}
.dm .w3-dc{position:relative;width:128px;height:66px;border-radius:12px;transform-style:preserve-3d;animation:w3tilt 4s ease-in-out infinite alternate;transition:transform .4s;--w3l:rotateY(-28deg) rotateX(6deg);--w3r:rotateY(28deg) rotateX(6deg)}
.dm .w3-d1{position:absolute;inset:0;border-radius:12px;background:linear-gradient(135deg,#2b5ea8,#0b376d);border:1px solid #5f86c9}
.dm .w3-d2{position:absolute;left:12px;bottom:10px;font-size:15px;color:#fff;transform:translateZ(26px)}
.dm .w3-d3{position:absolute;right:8px;top:8px;background:#f3cf7d;color:#061b3a;font-size:12.5px;font-weight:900;border-radius:999px;padding:1px 8px;transform:translateZ(50px)}
.dm .w3-flip{perspective:500px;width:176px;height:86px;background:none;border:0;padding:0;color:inherit}
.dm .w3-fin{position:relative;display:block;width:100%;height:100%;transform-style:preserve-3d;transition:transform .5s ease}
.dm .w3-flip:hover .w3-fin,.dm .w3-flip:focus-visible .w3-fin{transform:rotateY(180deg)}
.dm .w3-fc{position:absolute;inset:0;display:grid;place-items:center;align-content:center;gap:3px;border-radius:12px;background:#fff;color:#061b3a;font-size:15px;font-weight:900;-webkit-backface-visibility:hidden;backface-visibility:hidden}
.dm .w3-fc small{font-size:12.5px;font-weight:700;color:#344054}
.dm .w3-fc2{background:#f3cf7d;transform:rotateY(180deg)}
@property --w3n{syntax:'<integer>';initial-value:0;inherits:false}
@keyframes w3rise{0%{opacity:0;transform:translateY(22px)}25%,85%{opacity:1;transform:none}100%{opacity:0;transform:none}}
@keyframes w3inview{0%,100%{transform:translateY(52px);background:#5b6b88}40%{transform:translateY(34px);background:#5b6b88}55%,88%{transform:none;background:#f3cf7d}}
@keyframes w3thumb{to{top:70%}}
@keyframes w3link{from{transform:translateX(-84px) scale(.6)}to{transform:translateX(16px) scale(1.3)}}
@keyframes w3par1{from{transform:translateY(4px)}to{transform:translateY(-4px)}}
@keyframes w3par2{from{transform:translateY(10px)}to{transform:translateY(-10px)}}
@keyframes w3par3{from{transform:translateY(24px)}to{transform:translateY(-30px)}}
@keyframes w3snap{0%,22%{transform:none}30%,52%{transform:translateX(-120px)}60%,82%{transform:translateX(-240px)}92%,100%{transform:none}}
@keyframes w3hs{from{transform:none}to{transform:translateX(-360px)}}
@keyframes w3show3{0%{opacity:0;transform:translateY(8px)}5%,28%{opacity:1;transform:none}33%,100%{opacity:0;transform:translateY(-8px)}}
@keyframes w3hd{from{height:34px;box-shadow:none}to{height:24px;box-shadow:0 6px 12px rgba(6,27,58,.3)}}
@keyframes w3scroll{from{transform:none}to{transform:translateY(-62px)}}
@keyframes w3rp{from{transform:scaleX(.04)}to{transform:scaleX(1)}}
@keyframes w3count{0%,12%{--w3n:0}62%,100%{--w3n:98}}
@keyframes w3smooth{0%,20%{transform:none}33%,53%{transform:translateY(-33.333%)}66%,86%{transform:translateY(-66.666%)}100%{transform:none}}
@keyframes w3ring{0%,25%{transform:none}33%,58%{transform:translateX(72px)}66%,92%{transform:translateX(144px)}100%{transform:none}}
@keyframes w3path{0%,100%{transform:translate(-90px,-34px)}25%{transform:translate(40px,-38px)}50%{transform:translate(70px,2px)}75%{transform:translate(-40px,6px)}}
@keyframes w3sweep{from{transform:translateX(-80px)}to{transform:translateX(80px)}}
@keyframes w3tilt{from{transform:rotateY(-18deg) rotateX(6deg)}to{transform:rotateY(18deg) rotateX(-6deg)}}
@keyframes w3mgb{0%,20%,85%,100%{transform:none}38%,65%{transform:translate(8px,-5px)}}
@keyframes w3mgc{0%,100%{transform:translate(100px,-56px)}38%,65%{transform:translate(58px,-34px)}}
@keyframes w3ripple{0%,30%{transform:scale(0);opacity:.6}72%,100%{transform:scale(9);opacity:0}}
@keyframes w3draga{0%,20%{transform:none;box-shadow:none}35%{transform:scale(1.06);box-shadow:0 8px 14px rgba(6,27,58,.3)}65%{transform:translateY(34px) scale(1.06);box-shadow:0 8px 14px rgba(6,27,58,.3)}80%,100%{transform:translateY(34px);box-shadow:none}}
@keyframes w3dragb{0%,45%{transform:none}65%,100%{transform:translateY(-34px)}}
@keyframes w3finger{0%,18%{opacity:0;transform:translateX(50px)}22%{opacity:1;transform:translateX(50px)}30%{opacity:1;transform:translateX(-50px)}34%,48%{opacity:0;transform:translateX(-50px)}49%{opacity:0;transform:translateX(50px)}52%{opacity:1;transform:translateX(50px)}60%{opacity:1;transform:translateX(-50px)}64%,100%{opacity:0;transform:translateX(-50px)}}
@keyframes w3mask{0%{transform:translateY(110%)}22%,85%{transform:none}100%{transform:translateY(-110%)}}
@keyframes w3type{0%{max-width:0}55%,92%{max-width:10.2em}100%{max-width:0}}
@keyframes w3blink{50%{opacity:0}}
@keyframes w3words{0%,26%{transform:none}33%,59%{transform:translateY(-1.5em)}66%,92%{transform:translateY(-3em)}100%{transform:translateY(-4.5em)}}
@keyframes w3marq{to{transform:translateX(-50%)}}
@keyframes w3grad{from{background-position:0% 50%}to{background-position:100% 50%}}
@keyframes w3float{from{transform:none}to{transform:translate(40px,18px)}}
@keyframes w3drift{0%{transform:translateY(20px);opacity:0}20%,80%{opacity:.9}100%{transform:translate(10px,-40px);opacity:0}}
@keyframes w3orb{from{transform:none}to{transform:translateX(130px)}}
@keyframes w3pga{0%,38%{opacity:1}46%,88%{opacity:0}96%,100%{opacity:1}}
@keyframes w3pgb{0%,40%{opacity:0;transform:translateY(14px)}50%,86%{opacity:1;transform:none}94%,100%{opacity:0;transform:none}}
@keyframes w3shared{0%,22%{transform:translate(-74px,-18px) scale(.3)}48%,84%{transform:none}100%{transform:translate(-74px,-18px) scale(.3)}}
@keyframes w3shim{from{background-position:200% 0}to{background-position:-200% 0}}
@keyframes w3rot{to{transform:rotate(360deg)}}
@keyframes w3heart{0%,30%{color:#b9c2d0;transform:scale(1)}38%{color:#c7381f;transform:scale(1.3)}46%,90%{color:#c7381f;transform:scale(1)}100%{color:#b9c2d0;transform:scale(1)}}
@keyframes w3dim{0%,10%{opacity:0}22%,80%{opacity:1}90%,100%{opacity:0}}
@keyframes w3modal{0%,10%{opacity:0;transform:scale(.9)}22%,80%{opacity:1;transform:none}88%,100%{opacity:0;transform:scale(.96)}}
@keyframes w3acc{0%,15%{max-height:0;padding-bottom:0}35%,80%{max-height:30px;padding-bottom:8px}95%,100%{max-height:0;padding-bottom:0}}
@keyframes w3acr{0%,15%{transform:none}35%,80%{transform:rotate(180deg)}95%,100%{transform:none}}
@keyframes w3toast{0%,10%{transform:translateY(60px);opacity:0}22%,78%{transform:none;opacity:1}90%,100%{transform:translateY(60px);opacity:0}}
@keyframes w3tab{0%,22%{transform:none}33%,55%{transform:translateX(100%)}66%,88%{transform:translateX(200%)}100%{transform:none}}
@keyframes w3dot{0%,26%{background:#f3cf7d}30%,100%{background:#5b6b88}}
@keyframes w3bob{0%,100%{transform:none}50%{transform:translateY(8px)}}
@keyframes w3seq{0%,30%,100%{transform:none}12%{transform:translateY(-20px) rotate(90deg)}24%{transform:rotate(180deg)}}
@keyframes w3draw{0%{stroke-dashoffset:100}45%,85%{stroke-dashoffset:0}100%{stroke-dashoffset:100}}
@keyframes w3wave{from{transform:translateY(-5px);opacity:.5}to{transform:translateY(5px);opacity:1}}
@keyframes w3run{from{left:0}to{left:calc(100% - 12px)}}
@keyframes w3wid{from{width:30px}to{width:78px}}
@keyframes w3sx{from{transform:scaleX(1)}to{transform:scaleX(2.6)}}
@keyframes w3big{from{transform:translateX(-34px) scale(.6)}to{transform:translateX(34px) scale(1.4)}}
@keyframes w3soft{from{opacity:.45}to{opacity:1}}
@keyframes w3spin{from{transform:rotateX(-22deg) rotateY(0)}to{transform:rotateX(-22deg) rotateY(360deg)}}
@keyframes w3cam{0%,26%{transform:rotateX(-10deg) rotateY(-20deg)}33%,59%{transform:rotateX(-10deg) rotateY(-80deg)}66%,92%{transform:rotateX(-70deg) rotateY(-20deg)}100%{transform:rotateX(-10deg) rotateY(-20deg)}}
@keyframes w3sway{from{transform:rotate(-8deg)}to{transform:rotate(8deg)}}
@keyframes w3lit{from{background-position:90% 85%}to{background-position:10% 85%}}
@keyframes w3sunx{from{transform:translateX(30px)}to{transform:translateX(126px)}}
@keyframes w3env{from{background-position:0 0,0 0}to{background-position:0 0,96px 0}}
@keyframes w3tick{0%{opacity:1}45%,100%{opacity:.25}}
@keyframes w3hl{0%,25%{background:#f3cf7d;color:#061b3a}32%,100%{background:#24406e;color:#fff}}
@keyframes w3pop2{0%,55%{transform:none}65%{transform:scale(1.18)}75%,100%{transform:none}}
@keyframes w3persp{from{transform:rotateY(-55deg)}to{transform:rotateY(55deg)}}
@media(prefers-reduced-motion:reduce){
.dm [class^="w3"],.dm [class*=" w3"]{animation:none!important;transition:none!important}
.dm [class^="w3"]::before,.dm [class^="w3"]::after,.dm [class*=" w3"]::before,.dm [class*=" w3"]::after{animation:none!important;transition:none!important}
.dm .w3-cnt{--w3n:98}.dm .w3-s3+.w3-s3,.dm .w3-ska,.dm .w3-fg,.dm .w3-rpl,.dm .w3-dim{display:none}
}
</style>
'''
