# 영상 편집 용어 사전의 작은 견본(화면 틀·타임라인 그림 + CSS 애니메이션) — slug 로 video_data 의 용어와 짝을 짓는다
"""견본은 영상 파일이 아니라 HTML 도형과 CSS 애니메이션이다. 되풀이 재생되고, '움직임 줄이기' 설정에서는 멈춘다.

    · 공통 부품: 화면 틀(.vd-scr) · 사람(.vd-p = 머리 동그라미 + 둥근 몸통) · 타임라인(.vd-tl + 클립 .vd-c) · 파형(.vd-wv).
    · 클래스·키프레임 이름은 모두 vd 로 시작한다. 움직임(@keyframes vd…)은 아래 EXTRA_CSS 에 모았다.
"""


def an(name, dur='4s', more='ease-in-out'):
    return 'animation:%s %s %s infinite' % (name, dur, more)


def vd(*a):
    return '<div class="vd">' + ''.join(a) + '</div>'


def row(*a, s=''):
    return '<span class="vd-row" style="%s">%s</span>' % (s, ''.join(a))


def col(*a, s=''):
    return '<span class="vd-col" style="%s">%s</span>' % (s, ''.join(a))


def lb(t, s='', c=''):
    return '<small class="vd-lb %s" style="%s">%s</small>' % (c, s, t)


def scr(inner='', c='', s=''):
    return '<span class="vd-scr %s" style="%s">%s</span>' % (c, s, inner)


def man(s='', c=''):
    return '<span class="vd-p %s" style="%s"><i class="vd-hd"></i><i class="vd-bd"></i></span>' % (c, s)


def fig(s=''):
    return '<span class="vd-p vd-fg" style="%s"><i class="vd-hd"></i><i class="vd-bd"></i><i class="vd-lg"></i></span>' % s


def cap(t, s='', c=''):
    return '<b class="vd-cap %s" style="%s">%s</b>' % (c, s, t)


def ov(inner='', s='', c=''):
    return '<i class="vd-ov %s" style="%s">%s</i>' % (c, s, inner)


def clip(w, t='', c='', s=''):
    return '<i class="vd-c %s" style="width:%s;%s">%s</i>' % (c, w, s, t)


def tl(*a, s=''):
    return '<span class="vd-tl" style="%s">%s</span>' % (s, ''.join(a))


def lr(label, *inner):
    return '<span class="vd-lr"><small class="vd-lb vd-w">%s</small>%s</span>' % (label, ''.join(inner))


def trk(ds, s=''):
    return '<span class="vd-trk" style="%s"><i class="vd-dt" style="%s"></i></span>' % (s, ds)


def wave(hs, f=None, s=''):
    out = []
    for i, h in enumerate(hs):
        c, st = f(i, h) if f else ('', '')
        out.append('<i class="vd-b %s" style="height:%dpx;%s"></i>' % (c, h, st))
    return '<span class="vd-wv" style="%s">%s</span>' % (s, ''.join(out))


def talk(hs=(10, 20, 14, 26, 12, 22, 16, 24, 12)):
    return wave(hs, lambda i, h: ('', an('vdbeat', '.9s', 'ease-in-out %.2fs alternate' % (i * .11))))


def box(s):
    return '<i class="vd-bx" style="' + s + '"></i>'


def chip(t, s=''):
    return '<b class="vd-ch" style="%s">%s</b>' % (s, t)


def three(items):
    return row(*[col(a, lb(n)) for n, a in items], s='gap:8px')


BIG = 'width:120px;height:60px'
SUN = '<i class="vd-sun"></i>'
M8 = 'font-size:8px'
B_END = '<i class="vd-c vd-g" style="flex:1">B</i>'
WARM = 'background:rgba(201,146,46,.5)'
COOL = 'background:rgba(11,55,109,.5)'
GRAY = 'background:rgba(120,125,135,.82)'
LV = (.3, .9, .5, 1, .35, .8, .45, 1, .6)
CP = (1.7, .4, 1.5, .5, 1.6, .45, 1.4, .5)


def scene(extra='', c='', s=''):
    return scr(SUN + man() + extra, 'vd-sky ' + c, s)


DEMOS = {
    # ── 컷 편집 기본 ──
    'cut-edit': vd(tl(clip('38%'), clip('22%', '✂', 'vd-r', an('vdcol')), clip('34%')), lb('잘라 내고 → 쓸 부분만 잇기')),
    'clip': vd(tl(clip('31%', '클립 1'), clip('31%', '클립 2', 'vd-g', '--vdy:-4px;' + an('vdgo')), clip('31%', '클립 3')),
               lb('조각 하나하나가 클립')),
    'trim': vd(tl(clip('100%', '', '', an('vdtrim')), s='background:#cfd6e4;border-radius:4px'), lb('양 끝만 당겨 줄이기')),
    'split': vd(tl(clip('48%'), clip('44%', '', '', '--vdx:7px;' + an('vdgo')), '<i class="vd-ph" style="left:48%"></i>', s='gap:0'),
                lb('가운데를 둘로 나누기')),
    'ripple-delete': vd(lr('일반 삭제', tl(clip('36%'), clip('24%', '', 'vd-r', an('vdoff')), clip('34%'))),
                        lr('리플 삭제', tl(clip('36%'), clip('24%', '', 'vd-r', an('vdcol')), clip('34%'))),
                        lb('빈틈까지 함께 사라짐')),
    'silence-cut': vd(wave((14, 22, 10, 18, 3, 3, 3, 3, 20, 12, 24, 16, 3, 3, 3, 18, 22, 12),
                           lambda i, h: ('vd-r', an('vdcol')) if h <= 3 else ('', '')), lb('납작한 무음 구간만 삭제')),
    'jump-cut': vd(scr(man(an('vdjump', '3s', 'linear')), 'vd-lt', 'width:110px;height:58px'), lb('같은 화면에서 툭 튀는 컷')),
    'a-roll': vd(row(scr(man(), 'vd-lt'), talk()), lb('말하는 사람이 나오는 본 영상')),
    'b-roll': vd(row(scr(man() + ov('자료 화면', an('vdon'), 'vd-pic'), 'vd-lt'), talk()), lb('목소리는 그대로, 화면만 덮기')),
    'insert-cut': vd(tl(clip('39%', '말'), clip('18%', '손', 'vd-g', an('vdcol')), clip('37%', '말')), lb('짧은 확대 장면을 끼워 넣기')),
    'track': vd(lr('자료 화면', tl(clip('30%', '', 'vd-g', 'margin-left:30%'))), lr('본 영상', tl(clip('96%'))),
                lr('목소리', tl(clip('96%', '', 'vd-gn'))), lb('줄 하나가 트랙 하나')),
    'sequence': vd(row(col(scr(man(), 'vd-lt', 'width:84px;height:47px'), lb('가로 본편')),
                       col(scr(man(M8), 'vd-lt', 'width:30px;height:53px'), lb('세로 쇼츠')))),
    'playhead': vd(tl(clip('30%'), clip('40%', '', 'vd-g'), clip('26%'), '<i class="vd-ph" style="%s"></i>' % an('vdrun', '4s', 'linear')),
                   lb('지금 보고 있는 위치')),
    'marker': vd(tl(clip('100%'), *['<i class="vd-pin" style="left:%s;%s"></i>' % (x, an('vdon', '4s', 'ease-in-out %.1fs' % d))
                                    for x, d in (('22%', 0), ('55%', .4), ('80%', .8))], s='margin-top:9px'), lb('손볼 곳에 꽂아 두는 표시')),
    'rough-cut': vd(tl(*[clip('23%', t, 'vd-gy') for t in ('문제', '해결', '사례', '끝')]), lb('순서만 먼저 맞춘 초안')),
    'jl-cut': vd(lr('화면', tl(clip('50%', 'A'), B_END, s='gap:0')), lr('소리', tl(clip('50%', 'A', '', an('vdjl')), B_END, s='gap:0')),
                 lb('소리가 먼저 넘어감 (J컷)')),
    'montage': vd(tl(*[clip('17%', '', '', an('vdlit', '3s', 'linear %.1fs' % (i * .6))) for i in range(5)]), lb('♪ 짧은 장면을 음악에 맞춰')),

    # ── 자막·글자 ──
    'auto-caption': vd(row(talk(), lb('→'), scr(man() + cap('안녕하세요', an('vdon')), 'vd-lt'), s='gap:6px'), lb('말소리를 글자로 자동 변환')),
    'srt': vd('<span class="vd-doc"><b>1</b>　00:01 → 00:03<br>안녕하세요, 반갑습니다</span>', lb('글자와 시각만 적은 문서')),
    'burn-in': vd(scr(man() + cap('새겨진 자막') + '<i class="vd-bdg vd-r">고정</i>', 'vd-lt', BIG), lb('영상에 새겨져 끌 수 없음')),
    'closed-caption': vd(scr(man() + cap('켜고 끄는 자막', an('vdon')) + '<i class="vd-bdg vd-gn">CC</i>', 'vd-lt', BIG), lb('시청자가 단추로 켜고 끔')),
    'caption-sync': vd(lr('말', tl(clip('40%', '', '', 'margin-left:20%'))),
                       lr('자막', tl(clip('40%', '', 'vd-g', 'margin-left:20%;--vdx:24px;' + an('vdback')))), lb('자막을 말 시작에 딱 맞춤')),
    'caption-break': vd(row(col('<b class="vd-cb">오늘은 맛있는<br>빵을</b>', lb('✕ 어색함', '', 'vd-no')),
                            col('<b class="vd-cb">오늘은<br>맛있는 빵을</b>', lb('✓ 뜻 단위', '', 'vd-ok')))),
    'variety-caption': vd(scr(man() + '<b class="vd-var" style="%s">대박!</b>' % an('vdpop') + cap('맛있어요'), 'vd-lt', BIG),
                          lb('상황·속마음을 얹는 자막')),
    'caption-box': vd(row(col(scr(ov('<b>자막</b>'), 'vd-s', 'background:#f3cf7d'), lb('상자 없음')),
                          col(scr(ov('<b class="vd-cb">자막</b>'), 'vd-s', 'background:#f3cf7d'), lb('상자 있음'))), lb('글자 뒤에 까는 반투명 판')),
    'caption-stroke': vd(row(col(scr(ov('<b style="font-size:16px">자막</b>'), 'vd-s', 'background:#cfd6e4'), lb('테두리 없음')),
                             col(scr(ov('<b class="vd-stk">자막</b>'), 'vd-s', 'background:#cfd6e4'), lb('테두리 있음'))), lb('글자 둘레에 선·그림자')),
    'translate-caption': vd(scr(man() + cap('안녕하세요', an('vdoff')) + cap('Hello!', an('vdon')), 'vd-lt', BIG), lb('우리말 → 다른 나라 말')),
    'caption-style': vd(row(*[scr(man(M8) + cap('자막', '', 'vd-gcap'), 'vd-s vd-lt', 'width:62px') for _ in range(3)], s='gap:8px'),
                        lb('같은 모양을 모든 자막에')),

    # ── 색·화질 ──
    'color-correction': vd(scene('<i class="vd-half" style="background:rgba(70,55,10,.62)"></i><i class="vd-div"></i>', '', 'width:130px;height:58px'),
                           row(lb('전 · 칙칙함'), lb('후 · 또렷함'), s='gap:16px')),
    'color-grading': vd(scene(ov('', WARM + ';' + an('vdon')), '', BIG), lb('따뜻한 분위기 색 입히기')),
    'lut': vd(three([(n, scene(ov('', t), 'vd-s', 'width:62px')) for n, t in (('원본', ''), ('따뜻하게', WARM), ('차분하게', COOL))]),
              lb('색 변환 파일 하나로 입힘')),
    'white-balance': vd(three([(n, scr(ov('<i class="vd-pp" style="background:%s"></i>' % p), 'vd-s vd-lt', 'width:62px'))
                               for n, p in (('푸르게', '#b9cdf0'), ('누렇게', '#f3cf7d'), ('맞음 ✓', '#fff'))]), lb('흰 종이가 흰색으로 보이게')),
    'exposure': vd(three([(n, scr(man(M8) + ov('', t), 'vd-s vd-lt', 'width:62px'))
                          for n, t in (('어둡게', 'background:rgba(0,0,0,.72)'), ('알맞게', ''), ('밝게', 'background:rgba(255,255,255,.78)'))]),
                   lb('화면 전체의 밝기')),
    'contrast': vd(row(col('<span class="vd-ct"><i style="background:#8d96a8"></i><i style="background:#b3bac8"></i></span>', lb('대비 낮음')),
                       col('<span class="vd-ct"><i style="background:#061b3a"></i><i style="background:#fff"></i></span>', lb('대비 높음'))),
                   lb('밝은 곳과 어두운 곳의 차이')),
    'saturation': vd(three([(n, '<span class="vd-sw" style="filter:saturate(%s)"><i style="background:#c7381f"></i>'
                                '<i style="background:#228b5e"></i><i style="background:#c9922e"></i></span>' % v)
                            for n, v in (('흑백', '0'), ('차분', '.45'), ('생생', '1.5'))]), lb('색의 진하기')),
    'highlight-shadow': vd(scr('<i class="vd-win"></i>' + man() + ov('', 'background:linear-gradient(90deg,rgba(255,255,255,.85) 0 40%,rgba(0,0,0,.72) 40%);'
                                                                      + an('vdoff')), 'vd-lt', BIG), lb('밝은 곳은 낮추고 어두운 곳은 올림')),
    'skin-tone': vd(three([(n, '<i class="vd-face" style="background:%s"></i>' % c)
                           for n, c in (('잿빛', '#8fa0b8'), ('주황빛', '#e2702f'), ('자연스럽게 ✓', '#ecc9a0'))]), lb('얼굴색을 기준으로 맞춤')),
    'filter': vd(scene(ov('', WARM + ';' + an('vdcyc', '6s', 'linear 2s both')) + ov('', GRAY + ';' + an('vdcyc', '6s', 'linear 4s both')),
                       '', 'width:110px;height:48px'),
                 row(*[chip(t, an('vdring', '6s', 'linear %ds' % (i * 2))) for i, t in enumerate(('원본', '따뜻', '흑백'))], s='gap:5px')),
    'video-noise': vd(row(col(scr(man(M8) + '<i class="vd-ov vd-nz"></i>', 'vd-s'), lb('자글자글')), lb('→'),
                          col(scr(man(M8), 'vd-s'), lb('깨끗하게'))), lb('어두운 곳에 낀 알갱이')),
    'sharpen': vd(row(col('<b class="vd-big" style="filter:blur(1.6px)">가나다</b>', lb('흐릿함')), lb('→'),
                      col('<b class="vd-big">가나다</b>', lb('또렷함'))), lb('윤곽을 또렷하게 세우기')),
    'hdr': vd(row(col(scr('<i class="vd-win vd-wn" style="background:#fff"></i>' + man(M8, 'vd-dk'), 'vd-s'), lb('일반')),
                  col(scr('<i class="vd-win vd-wn"><i class="vd-sun" style="left:5px;top:3px;width:10px;height:10px"></i></i>' + man(M8), 'vd-s vd-lt'),
                      lb('HDR'))), lb('밝은 곳·어두운 곳을 함께 살림')),

    # ── 화면 효과 ──
    'chroma-key': vd(scr(ov('', 'background:linear-gradient(#cfd6e4 0 62%,#c9922e 62%);' + an('vdon')) + man('', 'vd-nv'), '',
                         'background:#228b5e;' + BIG), lb('초록 배경 → 다른 배경')),
    'bg-remove': vd(scr(ov(box('left:8px;top:8px') + box('right:10px;top:14px;height:30px') + box('left:34px;top:30px;width:14px'), an('vdoff'))
                        + man('', 'vd-nv'), '', 'background:#cfd6e4;' + BIG), lb('사람만 남기고 배경 지우기')),
    'blur': vd(scr(man('font-size:15px;' + an('vdblur')), 'vd-lt', BIG), lb('뿌옇게 흐려 가리기')),
    'mosaic': vd(scr(man('font-size:15px') + '<i class="vd-mos vd-chk" style="%s"></i>' % an('vdon'), 'vd-lt', BIG), lb('네모 칸으로 가리기')),
    'tracking': vd(scr('<i class="vd-ov" style="--vdx:34px;%s">%s<b class="vd-tag">이름표</b></i>' % (an('vdgo'), man('left:24%')),
                       'vd-lt', 'width:140px;height:58px'), lb('움직이는 대상을 따라다님')),
    'speed': vd(lr('1배', trk(an('vdrun', '4s', 'linear'))), lr('3배', trk('background:#c7381f;' + an('vdrun', '1.34s', 'linear'))),
                lb('빨리 감기 · 느리게 재생')),
    'slow-motion': vd(lr('원래', trk(an('vdrun', '1.8s', 'linear'))), lr('느리게', trk('background:#228b5e;' + an('vdrun', '5.4s', 'linear'))),
                      lb('움직임을 천천히 늘여 보기')),
    'time-lapse': vd(scr('<i class="vd-sun" style="top:8px;left:0;%s"></i>' % an('vdrun', '3s', 'linear'), 'vd-sky', 'width:120px;height:54px'),
                     lb('긴 시간을 몇 초로 줄이기')),
    'speed-ramp': vd(trk(an('vdramp', '4s', 'linear')), lb('빠르게 → 느리게 → 빠르게')),
    'freeze-frame': vd(chip('Ⅱ 멈춤', an('vdfrzl', '4s', 'linear')), trk(an('vdfrz', '4s', 'linear')), lb('한 순간을 사진처럼 멈춤')),
    'reverse': vd(trk('animation:vdrun 3s linear infinite reverse'), lb('◀◀ 거꾸로 돌려 재생')),
    'stabilize': vd(row(col(scr(man(M8), 'vd-s vd-lt', an('vdshake', '1.8s')), lb('흔들림')), lb('→'),
                        col(scr(man(M8), 'vd-s vd-lt'), lb('보정 후'))), lb('흔들린 화면을 차분하게')),
    'pip': vd(scr('<i class="vd-ln" style="top:10px"></i><i class="vd-ln" style="top:21px;width:40%"></i><i class="vd-ln" style="top:32px;width:50%"></i>'
                  '<i class="vd-pipw">' + man('font-size:6px') + '</i>', '', 'width:130px;height:62px'), lb('큰 화면 위에 작은 화면')),
    'split-screen': vd(scr('<i class="vd-hf" style="left:0">' + man() + '</i><i class="vd-hf" style="right:0;background:#0b376d">' + man() + '</i>',
                           '', 'background:#fff;width:130px;height:58px'), lb('화면을 나눠 나란히 재생')),
    'crop': vd(scr(box('left:5px;bottom:6px') + man() + '<i class="vd-crp"></i>'
                   + ov('', 'right:auto;width:32px;background:rgba(6,27,58,.82);' + an('vdon')), 'vd-lt', 'width:130px;height:60px'),
               lb('가장자리를 잘라 필요한 곳만')),
    'punch-in': vd(scr(man(an('vdpunch', '4s', 'linear')), 'vd-lt', 'width:110px;height:60px'), lb('핵심 말에서 화면을 확대')),
    'overlay': vd(scr(man() + '<i class="vd-ov vd-snow" style="%s"></i>' % an('vdfall', '2.4s', 'linear'), 'vd-lt', BIG), lb('영상 위에 한 겹 더 얹기')),
    'vignette': vd(scr(man('', 'vd-nv') + ov('', 'background:radial-gradient(transparent 35%,rgba(0,0,0,.85));' + an('vdon')), '',
                       'background:#cfd6e4;' + BIG), lb('가장자리를 은은하게 어둡게')),

    # ── 소리 ──
    'noise-reduction': vd(wave((22, 8, 28, 8, 18, 8, 26, 8, 24, 8, 20, 8, 27), lambda i, h: ('vd-r', an('vdsq')) if h == 8 else ('', '')),
                          lb('잡음은 줄이고 목소리는 그대로')),
    'normalize': vd(wave((28,) * 9, lambda i, h: ('', '--vds:%s;%s' % (LV[i], an('vdsy')))), lb('들쭉날쭉한 크기 → 고르게')),
    'audio-sync': vd(lr('입 모양', '<span class="vd-trk"><i class="vd-tk" style="left:45%"></i></span>'),
                     lr('말소리', '<span class="vd-trk"><i class="vd-tk" style="left:45%;background:#c9922e;--vdx:26px;' + an('vdback') + '"></i></span>'),
                     lb('어긋난 소리를 입 모양에 맞춤')),
    'audio-fade': vd('<svg class="vd-svg" viewBox="0 0 200 40" width="200" height="40" aria-hidden="true">'
                     '<polygon points="0,20 50,3 150,3 200,20 150,37 50,37" fill="#0b376d"/></svg>',
                     row(lb('서서히 커짐'), lb('서서히 작아짐'), s='justify-content:space-between;max-width:200px')),
    'audio-detach': vd(col(tl(clip('100%', '영상', 'vd-g'), s='height:20px'), tl(clip('100%', '소리', '', '--vdy:7px;' + an('vdgo')), s='height:20px'),
                           s='width:100%;gap:1px;padding-bottom:7px'), lb('붙어 있던 소리를 떼어 냄')),
    'voice-enhance': vd(wave((26, 30, 22, 28, 24, 30, 20, 26, 28), lambda i, h: ('', '--vds:.3;' + an('vdsy'))), lb('멀고 흐린 목소리 → 또렷하게')),
    'eq': vd('<span class="vd-eq">' + ''.join(f'<i class="vd-sl"><i class="vd-kn" style="top:{t}%"></i></i>' for t in (78, 66, 22, 18, 46)) + '</span>',
             row(lb('낮은 소리 ↓'), lb('말소리 ↑'), lb('높은 소리'), s='gap:12px')),
    'compressor': vd(wave((20,) * 8, lambda i, h: ('', '--vds:%s;%s' % (CP[i], an('vdsy')))), lb('큰 소리는 누르고 작은 소리는 올림')),
    'clipping': vd('<span class="vd-mt"><i class="vd-mi" style="%s"></i></span>' % an('vdwipe', '3.6s'),
                   row(lb('알맞음'), lb('너무 큼 → 깨짐', '', 'vd-no'), s='justify-content:space-between;max-width:210px')),
    'ambience': vd(row(scr(ov('카페'), 'vd-s vd-lt'), wave((8, 12, 6, 10, 7, 12, 8, 10, 6),
                                                          lambda i, h: ('', an('vdbeat', '1.6s', 'ease-in-out %.2fs alternate' % (i * .17))))),
                   lb('그 장소에 깔린 주변 소리')),
    'dubbing': vd(lr('원래 소리', tl(clip('96%', '', 'vd-gy', 'opacity:.5'))), lr('새 목소리', tl(clip('96%', '', 'vd-gn', an('vdon')))),
                  lb('찍은 뒤 목소리를 새로 입힘')),

    # ── 촬영 용어 ──
    'framing': vd(row(col(scr(box('left:4px;top:4px') + box('right:4px;top:16px') + man(M8 + ';left:24%'), 'vd-s vd-lt'), lb('✕ 어수선', '', 'vd-no')),
                      col(scr(man('font-size:9px'), 'vd-s vd-lt'), lb('✓ 정돈됨', '', 'vd-ok'))), lb('사람과 물건을 어디에 놓을지')),
    'rule-of-thirds': vd(scr(man('font-size:16px;left:33.3%') + '<i class="vd-ov vd-grid"></i><i class="vd-pt" style="left:33.3%;top:33.3%"></i>',
                             'vd-lt', 'width:126px;height:63px'), lb('선이 만나는 곳에 주인공')),
    'full-shot': vd(scr(fig(M8), 'vd-lt', 'width:100px;height:56px'), lb('머리부터 발끝까지')),
    'bust-shot': vd(scr(man('font-size:15px'), 'vd-lt', 'width:100px;height:56px'), lb('가슴 위쪽까지')),
    'close-up': vd(scr('<i class="vd-cu"><i class="vd-ey"></i><i class="vd-ey"></i></i>', 'vd-lt', 'width:100px;height:56px'), lb('얼굴·물건 하나를 화면 가득')),
    'headroom': vd(scr(man('font-size:12px') + '<i class="vd-crp" style="left:50%;right:auto;margin-left:-16px;width:32px;top:3px;bottom:auto;height:19px"></i>',
                       'vd-lt', 'width:100px;height:62px'), lb('머리 위 빈 공간')),
    'lead-room': vd(scr(man('left:24%', 'vd-eye') + '<i class="vd-crp" style="left:46%;top:6px;bottom:6px"></i><b class="vd-ar" style="left:60%;top:18px">→</b>',
                        'vd-lt', 'width:126px;height:58px'), lb('바라보는 쪽을 넓게 비움')),
    'eye-level': vd(row('<i class="vd-cam" style="margin-top:2px"></i>', '<i class="vd-dash"></i>', man('font-size:13px', 'vd-st vd-nv'),
                        s='align-items:flex-start;gap:8px'), lb('카메라를 눈높이에 두기')),
    'high-low-angle': vd(row(col('<i class="vd-cam" style="transform:rotate(35deg)"></i>', lb('하이 ↘'), s='align-self:flex-start;gap:7px'),
                             man('font-size:13px;align-self:center', 'vd-st vd-nv'),
                             col(lb('↖ 로우'), '<i class="vd-cam" style="transform:rotate(215deg)"></i>', s='align-self:flex-end;gap:7px'),
                             s='align-items:stretch;height:58px;gap:14px'), lb('내려다보기 · 올려다보기')),
    'backlight': vd(scr('<i class="vd-win" style="left:50%;margin-left:-22px;top:5px;width:44px;height:34px;background:#fff"></i>' + man('font-size:12px', 'vd-dk'),
                        '', 'background:#f3cf7d;width:110px;height:60px'), lb('빛이 뒤에서 → 얼굴이 어두움')),
    'focus': vd(scr(ov(box('left:8px;top:8px') + box('right:8px;top:12px;height:26px;background:#228b5e'), 'filter:blur(2.5px)') + man('font-size:12px'),
                    'vd-lt', 'width:110px;height:60px'), lb('대상은 또렷하게, 뒤는 흐리게')),
    'take': vd(row(*[col(scr(man(M8), 'vd-s vd-lt', 'width:58px;' + ('outline:3px solid #c9922e' if ok else 'opacity:.55')), lb(t, '', c))
                     for t, c, ok in (('1 ✕', 'vd-no', 0), ('2 ✕', 'vd-no', 0), ('3 ✓', 'vd-ok', 1))], s='gap:10px'), lb('가장 좋은 것 하나만 고름')),
    'key-light': vd(scr('<i class="vd-beam"></i><i class="vd-lamp"></i>' + man('font-size:12px;left:66%'), '', BIG), lb('얼굴을 밝히는 중심 빛')),

    # ── 쇼츠·썸네일 ──
    'shorts': vd(row('<span class="vd-phn"><span class="vd-phi" style="--vdy:-64px;%s"><i class="vd-pn">%s</i><i class="vd-pn" style="background:#0b376d">%s</i></span></span>'
                     % (an('vdgo'), man(M8), man(M8)),
                     col(lb('세로 화면'), lb('1분 안팎'), lb('위로 넘겨 보기 ↑'), s='align-items:flex-start;gap:5px'), s='gap:14px')),
    'hook': vd(tl(clip('20%', '3초', 'vd-g', an('vdpulse', '2.6s')), clip('77%', '본 내용')), lb('첫 장면이 넘기지 않게 붙잡음')),
    'thumbnail': vd(scr('<b class="vd-tt">하루<br>10분</b><i class="vd-cu" style="left:74%;top:56%;width:48px;height:48px;margin:-24px 0 0 -24px;gap:9px">'
                        '<i class="vd-ey"></i><i class="vd-ey"></i></i>', 'vd-lt', 'width:124px;height:64px'), lb('큰 글자 몇 자 + 얼굴 하나')),
    'thumb-text': vd(row(col(scr(''.join(f'<i class="vd-ln" style="top:{t}px;height:3px;width:{w}%"></i>'
                                         for t, w in ((7, 70), (14, 60), (21, 74), (28, 50), (35, 66))), 'vd-s vd-lt', 'width:84px;height:46px'),
                             lb('✕ 글자가 많음', '', 'vd-no')),
                         col(scr(ov('<b style="font-size:17px;color:#f3cf7d">딱 3분</b>'), 'vd-s vd-lt', 'width:84px;height:46px'),
                             lb('✓ 몇 자만 크게', '', 'vd-ok')))),
    'retention': vd('<svg class="vd-svg" viewBox="0 0 200 54" width="200" height="54" aria-hidden="true"><path d="M4 50H196" stroke="#cfd6e4" stroke-width="2"/>'
                    '<polyline points="4,8 50,12 90,16 104,36 150,40 196,44" fill="none" stroke="#0b376d" stroke-width="3" stroke-linejoin="round" stroke-linecap="round"/>'
                    '<circle class="vd-o" cx="97" cy="26" r="7" fill="none" stroke="#c7381f" stroke-width="3" style="%s"/></svg>' % an('vdon', '3.4s'),
                    lb('뚝 떨어지는 곳이 고칠 곳')),
    'auto-reframe': vd(scr('<i class="vd-ov" style="--vdx:46px;%s">%s<i class="vd-rf"></i></i>' % (an('vdgo', '5s'), man('left:28%')),
                           'vd-lt', 'width:130px;height:60px'), lb('사람을 따라 세로로 자름')),
    'highlight-clip': vd(tl(clip('40%'), clip('20%', '', 'vd-g', '--vdy:-5px;' + an('vdgo')), clip('36%'), s='margin-top:5px'),
                         row(lb('긴 영상'), lb('→'), chip('좋은 대목만'), s='gap:7px')),
    'chapter': vd(tl(clip('22%', '', 'vd-g'), clip('40%'), clip('34%'), s='height:12px'),
                  '<span class="vd-doc" style="padding:2px 10px">0:00 시작 · 1:20 방법 · 3:05 끝</span>', lb('구간으로 바로 건너뛰는 목차')),
    'cover': vd(row(*['<i class="vd-tile%s">%s</i>' % (' vd-g' if i == 2 else '', '꿀팁' if i == 2 else '') for i in range(5)], s='gap:5px'),
                lb('프로필 목록에 보이는 표지')),
    'template': vd(scr('<i class="vd-slot" style="left:6px;top:5px;width:46px;height:44px;%s">사진</i>'
                       '<i class="vd-slot" style="right:6px;top:5px;width:56px;height:20px;%s">글자</i>'
                       '<i class="vd-slot" style="right:6px;top:29px;width:56px;height:20px;%s">글자</i>'
                       % (an('vdfill'), an('vdfill', '4s', 'ease-in-out .3s'), an('vdfill', '4s', 'ease-in-out .6s')),
                       '', 'background:#fff;border:2px solid #0b376d;width:124px;height:58px'), lb('사진·글자만 바꿔 넣는 틀')),
    'teaser': vd(scr(ov('<b class="vd-q" style="--vds:1.2;%s">?</b>' % an('vdgo', '3s'), 'bottom:18px') + cap('곧 공개'), 'vd-lt', 'width:110px;height:62px'),
                 lb('궁금하게 만드는 맛보기')),

    # ── 내보내기·파일 ──
    'export': vd(row(tl(clip('40%'), clip('56%', '', 'vd-g'), s='width:90px;flex:none'), lb('→'), '<b class="vd-fl" style="%s">MP4</b>' % an('vdon')),
                 lb('편집본을 파일 하나로 뽑기')),
    'export-preset': vd(col(*[chip(t, an('vdring', '6s', 'linear %ds' % (i * 2))) for i, t in enumerate(('가로 영상용', '세로 숏폼용', '메신저 전송용'))]),
                        lb('올릴 곳에 맞는 묶음 고르기')),
    'export-res': vd('<span class="vd-res"><i class="vd-rs" style="width:150px;height:70px">4K</i><i class="vd-rs" style="width:78px;height:40px">풀 HD</i>'
                     '<i class="vd-rs" style="width:40px;height:20px">HD</i></span>', lb('점이 많을수록 선명하고 큼')),
    'codec': vd(lr('원본', tl(clip('96%', '', 'vd-gy'))), lr('코덱 후', tl(clip('96%', '', 'vd-g', an('vdw')))), lb('작게 눌러 담는 방식')),
    'h264': vd(lr('H.264', tl(clip('90%'))), lr('H.265', tl(clip('52%', '', 'vd-g'))), lb('같은 화질, 파일은 더 작게')),
    'bitrate': vd(lr('낮음', tl(clip('34%')), '<i class="vd-th vd-chk"></i>'),
                  lr('높음', tl(clip('92%', '', 'vd-g')), '<i class="vd-th" style="background:linear-gradient(#cfd6e4 0 60%,#228b5e 60%)"></i>'),
                  lb('1초에 담는 데이터의 양')),
    'container': vd('<span class="vd-box"><b>MP4</b>' + row(chip('영상'), chip('소리'), chip('자막'), s='gap:5px') + '</span>', lb('영상·소리·자막을 담는 그릇')),
    'compress': vd(tl(clip('96%', '', '', an('vdw')), s='justify-content:flex-start'), row(lb('큰 파일'), lb('→'), lb('작은 파일'), s='gap:8px'),
                   lb('화질은 지키고 크기만 작게')),
    'upscale': vd(row(col(scr(man('font-size:5px'), 'vd-lt', 'width:40px;height:24px'), lb('작은 화질')), lb('→'),
                      col(scr(man('font-size:11px'), 'vd-lt', 'width:92px;height:54px'), lb('큰 화질')))),
    'proxy': vd(row(col('<b class="vd-fl" style="width:52px;height:46px">원본<br>4K</b>', lb('무거움')), lb('↔'),
                    col('<b class="vd-fl" style="width:40px;height:34px;border-color:#c9922e">사본</b>', lb('편집용'))), lb('편집할 때만 쓰는 가벼운 사본')),
    'project-file': vd(row('<b class="vd-fl">작업<br>기록</b>', lb('＋'), scr(man(M8), 'vd-s vd-lt')), lb('작업 문서와 원본을 함께 보관')),
    'media-offline': vd(scr(ov('<b>? 연결 끊김</b>'), '', 'background:#c7381f;width:120px;height:56px'), lb('원본 파일을 찾지 못함')),
}

EXTRA_CSS = r'''
<style>
/* ── 영상 편집 견본: 공통 부품 ── */
.dm:has(.vd){padding:10px 12px}
.dm .vd{width:100%;display:flex;flex-direction:column;align-items:center;justify-content:center;gap:6px;font-size:12.5px;font-weight:800;color:#061b3a;line-height:1.25;text-align:center}
.dm .vd *{box-sizing:border-box}
.dm .vd-row{display:flex;gap:10px;align-items:center;justify-content:center;width:100%}
.dm .vd-col{display:flex;flex-direction:column;gap:3px;align-items:center}
.dm .vd-lb{font-size:12.5px;font-weight:800;color:#061b3a;white-space:nowrap}
.dm .vd-ok{color:#1c7a52}.dm .vd-no{color:#b02a14}
.dm .vd-lr{display:flex;align-items:center;gap:8px;width:100%;max-width:240px}
.dm .vd-w{width:60px;text-align:right;flex:none}
/* 화면 틀 */
.dm .vd-scr{position:relative;display:block;flex:none;width:96px;height:56px;background:#0d1730;border-radius:6px;overflow:hidden;color:#fff}
.dm .vd-s{width:70px;height:42px}
.dm .vd-lt{background:#0b376d}
.dm .vd-sky{background:linear-gradient(#cfd6e4 0 62%,#228b5e 62%)}
.dm .vd-sun{position:absolute;left:8px;top:6px;width:12px;height:12px;border-radius:50%;background:#f3cf7d}
.dm .vd-ov{position:absolute;inset:0;display:grid;place-items:center}
.dm .vd-pic{background:#f3cf7d;color:#061b3a}
.dm .vd-half{position:absolute;left:0;top:0;bottom:0;width:50%}
.dm .vd-div{position:absolute;left:50%;top:0;bottom:0;width:2px;margin-left:-1px;background:#fff}
.dm .vd-bx{position:absolute;width:22px;height:18px;border-radius:3px;background:#c9922e}
.dm .vd-ln{position:absolute;left:8px;width:60%;height:5px;border-radius:3px;background:#cfd6e4}
.dm .vd-win{position:absolute;left:8px;top:8px;width:30px;height:26px;border:2px solid #fff;border-radius:2px;background:#cfd6e4}
.dm .vd-wn{left:4px;top:4px;width:24px;height:20px}
.dm .vd-crp{position:absolute;left:32px;right:6px;top:4px;bottom:4px;border:2px dashed #f3cf7d;border-radius:3px}
/* 사람: 머리 동그라미 + 둥근 몸통 */
.dm .vd-p{position:absolute;left:50%;bottom:0;margin-left:-1.5em;width:3em;font-size:10px;display:flex;flex-direction:column;align-items:center;transform-origin:50% 100%}
.dm .vd-hd{display:block;flex:none;width:1.4em;height:1.4em;border-radius:50%;background:#f3cf7d}
.dm .vd-bd{display:block;flex:none;width:3em;height:1.7em;margin-top:.15em;border-radius:1.5em 1.5em 0 0;background:#cfd6e4}
.dm .vd-fg .vd-bd{width:2em;height:1.9em;border-radius:.8em .8em 0 0}
.dm .vd-lg{display:block;flex:none;width:1.6em;height:2em;border-left:.6em solid #cfd6e4;border-right:.6em solid #cfd6e4}
.dm .vd-st{position:relative;left:auto;bottom:auto;margin:0;flex:none}
.dm .vd-st .vd-hd{background:#c9922e}
.dm .vd-nv .vd-bd{background:#0b376d}
.dm .vd-dk .vd-hd,.dm .vd-dk .vd-bd{background:#061b3a}
.dm .vd-eye .vd-hd{box-shadow:inset -4px 0 0 #061b3a}
.dm .vd-cu{position:absolute;left:50%;top:50%;width:62px;height:62px;margin:-28px 0 0 -31px;border-radius:50%;background:#f3cf7d;display:flex;gap:14px;align-items:center;justify-content:center}
.dm .vd-ey{display:block;width:6px;height:6px;border-radius:50%;background:#061b3a}
.dm .vd-face{display:block;width:34px;height:34px;border-radius:50%;border:1px solid #cfd6e4}
/* 타임라인과 클립 */
.dm .vd-tl{position:relative;display:flex;gap:3px;justify-content:center;align-items:stretch;width:100%;max-width:230px;height:22px}
.dm .vd-lr>.vd-tl{flex:1;min-width:0;height:18px;justify-content:flex-start}
.dm .vd-c{display:grid;place-items:center;flex:none;background:#0b376d;border-radius:4px;color:#fff;font-size:12.5px;font-weight:800;overflow:hidden;white-space:nowrap}
.dm .vd-g{background:#f3cf7d;color:#061b3a}
.dm .vd-r{background:#c7381f;color:#fff}
.dm .vd-gy{background:#cfd6e4;color:#061b3a}
.dm .vd-gn{background:#228b5e;color:#fff}
.dm .vd-ph{position:absolute;top:-4px;bottom:-4px;left:0;width:3px;border-radius:2px;background:#c7381f}
.dm .vd-pin{position:absolute;top:-10px;width:0;height:0;margin-left:-6px;border:6px solid transparent;border-top:9px solid #c9922e;border-bottom:0}
.dm .vd-trk{position:relative;display:block;width:100%;max-width:220px;height:14px;border-bottom:3px solid #cfd6e4}
.dm .vd-lr>.vd-trk{flex:1;min-width:0}
.dm .vd-dt{position:absolute;left:0;top:0;width:10px;height:10px;border-radius:50%;background:#0b376d}
.dm .vd-tk{position:absolute;top:-1px;width:6px;height:14px;border-radius:2px;background:#0b376d}
/* 파형 */
.dm .vd-wv{display:flex;align-items:center;justify-content:center;height:34px}
.dm .vd-b{display:block;flex:none;width:4px;margin:0 1px;border-radius:2px;background:#0b376d}
.dm .vd-b.vd-r{background:#c7381f}
/* 자막·글자 */
.dm .vd-cap{position:absolute;left:5%;right:5%;bottom:4px;background:rgba(0,0,0,.74);color:#fff;border-radius:4px;font-size:12.5px;font-weight:800;line-height:1.35;padding:0 2px;text-align:center;white-space:nowrap}
.dm .vd-gcap{background:#f3cf7d;color:#061b3a}
.dm .vd-cb{display:block;background:#0d1730;color:#fff;border-radius:5px;padding:3px 8px;line-height:1.35;font-size:12.5px}
.dm .vd-stk{font-size:16px;color:#fff;text-shadow:-1.5px 0 #061b3a,1.5px 0 #061b3a,0 -1.5px #061b3a,0 1.5px #061b3a,1px 2px 2px rgba(0,0,0,.5)}
.dm .vd-var{position:absolute;left:7px;top:3px;font-size:16px;font-weight:900;color:#f3cf7d;text-shadow:0 1px 2px #061b3a;transform:rotate(-8deg)}
.dm .vd-bdg{position:absolute;top:3px;right:3px;border-radius:999px;padding:0 6px;font-size:12.5px;font-weight:900;line-height:1.35}
.dm .vd-doc{display:block;background:#fff;border:1.5px solid #0b376d;border-radius:6px;padding:5px 10px;text-align:left;font-weight:700;font-size:12.5px;line-height:1.4;color:#061b3a}
.dm .vd-big{display:block;font-size:22px;font-weight:900;color:#061b3a;line-height:1.2}
.dm .vd-tag{position:absolute;left:24%;margin-left:17px;top:12px;background:#f3cf7d;color:#061b3a;border-radius:3px;padding:0 4px;font-size:12.5px;white-space:nowrap}
.dm .vd-tt{position:absolute;left:8px;top:8px;text-align:left;font-size:19px;line-height:1.15;font-weight:900;color:#f3cf7d}
.dm .vd-q{display:inline-block;font-size:26px;line-height:1;color:#f3cf7d}
.dm .vd-ar{position:absolute;font-size:18px;line-height:1;color:#f3cf7d}
.dm .vd-ch{display:inline-block;border:2px solid #0b376d;border-radius:999px;padding:1px 9px;background:#fff;color:#061b3a;font-size:12.5px;white-space:nowrap}
/* 색·화질 */
.dm .vd-pp{display:block;width:24px;height:30px;border-radius:2px}
.dm .vd-ct{display:flex;width:70px;height:40px;border-radius:6px;overflow:hidden;border:1px solid #cfd6e4}
.dm .vd-ct i{display:block;flex:1}
.dm .vd-sw{display:flex;gap:3px}
.dm .vd-sw i{display:block;width:16px;height:30px;border-radius:4px}
.dm .vd-nz{background-image:radial-gradient(#cfd6e4 .8px,transparent 1px);background-size:4px 4px;opacity:.7}
/* 화면 효과 */
.dm .vd-chk{background:repeating-conic-gradient(#c9922e 0 25%,#f3cf7d 0 50%) 0 0/9px 9px}
.dm .vd-mos{position:absolute;left:50%;top:8px;width:28px;height:28px;margin-left:-14px;border-radius:2px}
.dm .vd-pipw{position:absolute;right:5px;bottom:5px;width:38px;height:26px;border:2px solid #f3cf7d;border-radius:4px;background:#0b376d;overflow:hidden}
.dm .vd-hf{position:absolute;top:0;bottom:0;width:calc(50% - 1px);background:#0d1730}
.dm .vd-snow{background-image:radial-gradient(#fff 1.5px,transparent 2px);background-size:16px 16px;opacity:.75}
.dm .vd-rf{position:absolute;left:28%;top:0;bottom:0;width:34px;margin-left:-17px;border:2px solid #f3cf7d;border-radius:3px;box-shadow:0 0 0 200px rgba(6,27,58,.55)}
/* 소리 */
.dm .vd-svg{display:block;max-width:100%}
.dm .vd-eq{display:flex;gap:20px;height:44px}
.dm .vd-sl{position:relative;display:block;width:4px;height:100%;border-radius:2px;background:#cfd6e4}
.dm .vd-kn{position:absolute;left:-5px;width:14px;height:8px;margin-top:-4px;border-radius:3px;background:#0b376d}
.dm .vd-mt{display:block;width:100%;max-width:210px;height:16px;border-radius:4px;background:#cfd6e4;overflow:hidden}
.dm .vd-mi{display:block;height:100%;background:linear-gradient(90deg,#228b5e 0 65%,#c9922e 65% 85%,#c7381f 85%)}
/* 촬영 */
.dm .vd-grid{background:linear-gradient(90deg,transparent 33%,rgba(255,255,255,.65) 33% 34.2%,transparent 34.2% 66%,rgba(255,255,255,.65) 66% 67.2%,transparent 67.2%),linear-gradient(transparent 33%,rgba(255,255,255,.65) 33% 35%,transparent 35% 66%,rgba(255,255,255,.65) 66% 68%,transparent 68%)}
.dm .vd-pt{position:absolute;width:9px;height:9px;margin:-4px 0 0 -4px;border-radius:50%;background:#c7381f;border:1.5px solid #fff}
.dm .vd-cam{position:relative;display:block;flex:none;width:26px;height:16px;border-radius:3px;background:#0b376d}
.dm .vd-cam::after{content:"";position:absolute;right:-6px;top:4px;width:6px;height:8px;border-radius:0 3px 3px 0;background:#c9922e}
.dm .vd-dash{display:block;flex:none;width:64px;height:0;margin-top:9px;border-top:2px dashed #c9922e}
.dm .vd-lamp{position:absolute;left:8px;top:8px;width:14px;height:14px;border-radius:50%;background:#f3cf7d}
.dm .vd-beam{position:absolute;left:16px;top:5px;width:92px;height:52px;background:linear-gradient(90deg,rgba(243,207,125,.6),rgba(243,207,125,.05));clip-path:polygon(0 14%,100% 0,100% 100%,0 32%)}
/* 쇼츠·썸네일 */
.dm .vd-phn{position:relative;display:block;flex:none;width:40px;height:68px;border:2px solid #061b3a;border-radius:7px;overflow:hidden;background:#0d1730}
.dm .vd-phi{display:block}
.dm .vd-pn{position:relative;display:block;height:64px}
.dm .vd-tile{display:grid;place-items:center;flex:none;width:36px;height:48px;border-radius:5px;background:#cfd6e4;color:#061b3a;font-size:12.5px}
.dm .vd-tile.vd-g{background:#f3cf7d;outline:2px solid #c9922e}
.dm .vd-slot{position:absolute;display:grid;place-items:center;border:2px dashed #0b376d;border-radius:4px;color:#061b3a;font-size:12.5px;line-height:1}
/* 내보내기·파일 */
.dm .vd-fl{display:grid;place-items:center;flex:none;width:40px;height:48px;background:#fff;border:2px solid #0b376d;border-radius:4px 12px 4px 4px;font-size:12.5px;font-weight:900;line-height:1.2;color:#0b376d}
.dm .vd-res{position:relative;display:block;width:150px;height:70px}
.dm .vd-rs{position:absolute;left:0;bottom:0;border:2px solid #0b376d;border-radius:3px;background:rgba(11,55,109,.08);text-align:right;padding:0 4px;font-size:12.5px;line-height:1.25;color:#061b3a;white-space:nowrap}
.dm .vd-th{display:block;flex:none;width:24px;height:18px;border-radius:3px}
.dm .vd-box{display:flex;flex-direction:column;gap:4px;align-items:center;border:2px solid #0b376d;border-radius:8px;padding:4px 10px 6px;background:#fff}
/* ── 움직임 ── */
@keyframes vdon{0%,35%{opacity:0}52%,88%{opacity:1}100%{opacity:0}}
@keyframes vdoff{0%,35%{opacity:1}52%,88%{opacity:0}100%{opacity:1}}
@keyframes vdgo{0%,22%{transform:none}55%,86%{transform:translate(var(--vdx,0),var(--vdy,0)) scale(var(--vds,1))}100%{transform:none}}
@keyframes vdback{0%,22%{transform:translate(var(--vdx,0),var(--vdy,0))}55%,86%{transform:none}100%{transform:translate(var(--vdx,0),var(--vdy,0))}}
@keyframes vdcol{0%,30%{max-width:120px;opacity:1}55%,88%{max-width:0;opacity:0;margin-left:0;margin-right:0}100%{max-width:120px;opacity:1}}
@keyframes vdtrim{0%,25%{clip-path:inset(0 0 0 0 round 4px)}55%,88%{clip-path:inset(0 18% 0 18% round 4px)}100%{clip-path:inset(0 0 0 0 round 4px)}}
@keyframes vdrun{from{left:0}to{left:calc(100% - 10px)}}
@keyframes vdramp{0%{left:0}28%{left:44%}72%{left:56%}100%{left:calc(100% - 10px)}}
@keyframes vdfrz{0%{left:0}38%,74%{left:48%}100%{left:calc(100% - 10px)}}
@keyframes vdfrzl{0%,34%{opacity:.2}40%,72%{opacity:1}78%,100%{opacity:.2}}
@keyframes vdjump{0%,48%{transform:none}50%,98%{transform:translateX(14px) scale(1.12)}100%{transform:none}}
@keyframes vdpunch{0%,46%{transform:none}50%,94%{transform:scale(1.35)}100%{transform:none}}
@keyframes vdjl{0%,25%{width:50%}55%,88%{width:34%}100%{width:50%}}
@keyframes vdw{0%,25%{width:96%}55%,88%{width:34%}100%{width:96%}}
@keyframes vdlit{0%,18%{background-color:#f3cf7d}24%,100%{background-color:#0b376d}}
@keyframes vdcyc{0%,30%{opacity:1}34%,100%{opacity:0}}
@keyframes vdring{0%,30%{background-color:#f3cf7d}34%,100%{background-color:#fff}}
@keyframes vdfill{0%,32%{background-color:transparent}52%,88%{background-color:#f3cf7d}100%{background-color:transparent}}
@keyframes vdblur{0%,25%{filter:none}50%,88%{filter:blur(3px)}100%{filter:none}}
@keyframes vdshake{0%,100%{transform:none}25%{transform:translate(-2px,1px) rotate(-2deg)}50%{transform:translate(2px,-1px) rotate(1.5deg)}75%{transform:translate(-1px,-2px) rotate(-1deg)}}
@keyframes vdpop{0%,100%{transform:scale(0) rotate(-8deg)}18%{transform:scale(1.2) rotate(-8deg)}28%,86%{transform:scale(1) rotate(-8deg)}}
@keyframes vdpulse{0%,100%{box-shadow:0 0 0 0 rgba(201,146,46,0)}50%{box-shadow:0 0 0 4px rgba(201,146,46,.65)}}
@keyframes vdfall{to{background-position:0 16px}}
@keyframes vdbeat{from{transform:scaleY(.4)}to{transform:scaleY(1)}}
@keyframes vdsy{0%,25%{transform:scaleY(var(--vds,1))}55%,88%{transform:scaleY(1)}100%{transform:scaleY(var(--vds,1))}}
@keyframes vdsq{0%,25%{transform:scaleY(1)}55%,88%{transform:scaleY(.2)}100%{transform:scaleY(1)}}
@keyframes vdwipe{0%{clip-path:inset(0 100% 0 0)}60%,88%{clip-path:inset(0)}100%{clip-path:inset(0 100% 0 0)}}
@media(prefers-reduced-motion:reduce){.dm .vd *{animation:none!important}}
@media(prefers-reduced-motion:reduce){.dm [class^="vd"],.dm [class*=" vd"]{animation:none!important}}
</style>
'''
