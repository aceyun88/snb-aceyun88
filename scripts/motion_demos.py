# 모션 그래픽 용어 사전의 움직이는 견본(HTML+CSS 애니메이션) — slug 로 motion_data 의 용어와 짝을 짓는다
"""견본은 영상 파일이 아니라 CSS 애니메이션이다. 되풀이 재생되고, '움직임 줄이기' 설정에서는 멈춘다.

    · 무대는 .sg(짙은 남색 화면). 움직임 이름(@keyframes mv…)은 아래 EXTRA_CSS 에 모았다.
    · 한 견본에 움직임 하나만 보여 준다 — 용어 하나에 눈이 가게.
"""


def sg(inner, extra=''):
    return '<div class="sg" %s>%s</div>' % (extra, inner)


def an(name, dur='3s', more=''):
    return 'animation:%s %s infinite %s' % (name, dur, more)


def dot(style=''):
    return '<i class="dt" style="%s"></i>' % style


BARS = ''.join('<i style="height:%dpx;%s"></i>' % (h, an('mvbeat', '.8s', 'ease-in-out %.2fs alternate' % (i * .12)))
               for i, h in enumerate((22, 40, 30, 46, 26, 38)))

DEMOS = {
    'motion-graphics': sg('<b style="%s">큰 글자 한 줄</b>%s' % (an('mvup'), '<i class="ic" style="%s">★</i>' % an('mvpop', '3s', '.3s both'))),
    'keyframe': sg('<div class="trk"><i class="kf" style="left:0"></i><i class="kf" style="right:0"></i>%s</div>'
                   '<small>시작 ◆ ——— ◆ 끝</small>' % dot(an('mvrun', '2.4s', 'ease-in-out alternate'))),
    'easing': sg('<div class="trk">%s</div><small>일정한 속도</small><div class="trk">%s</div><small>이즈 인·아웃</small>'
                 % (dot(an('mvrun', '2s', 'linear alternate')), dot(an('mvrun', '2s', 'cubic-bezier(.7,0,.3,1) alternate') + ';background:#f3cf7d'))),
    'fps': sg('<div class="trk">%s</div><small>1초에 5장</small><div class="trk">%s</div><small>1초에 30장</small>'
              % (dot(an('mvrun', '2s', 'steps(5) alternate')), dot(an('mvrun', '2s', 'linear alternate') + ';background:#f3cf7d'))),
    'timeline': sg('<div class="tml"><i style="width:34%"></i><i style="width:46%;margin-left:22%;background:#f3cf7d"></i>'
                   '<i style="width:30%;margin-left:60%;background:#7fd1ae"></i><b style="' + an('mvrun', '4s', 'linear') + '"></b></div>'),
    'aspect': sg('<div class="rw"><i class="fr" style="width:64px;height:36px">16:9</i><i class="fr" style="width:27px;height:48px">9:16</i>'
                 '<i class="fr" style="width:40px;height:40px">1:1</i></div>'),
    'layer': sg('<div style="position:relative;width:90px;height:60px"><i class="ly" style="left:0;top:14px;background:#33507f"></i>'
                '<i class="ly" style="left:12px;top:7px;background:#c9922e"></i><i class="ly" style="left:24px;top:0;background:#fff;color:#061b3a">글자</i></div>'),
    'anticipation': sg('<i class="ic" style="%s">●</i>' % an('mvanti', '2.4s')),
    'overshoot': sg('<i class="ic" style="%s">★</i>' % an('mvpop', '2.6s')),
    'stagger': sg('<div class="cl">' + ''.join('<i class="ln2" style="%s"></i>' % an('mvup', '3s', '%.2fs both' % (i * .18)) for i in range(4)) + '</div>'),
    'loop': sg('<div class="lp" style="%s">%s</div>' % (an('mvloop', '4s', 'linear'), '◆ ◇ ' * 14)),
    'title-safe': sg('<div style="position:absolute;inset:12px 16px;border:2px dashed #7fd1ae;border-radius:6px;display:grid;place-items:center">'
                     '<b>글자는 이 안에</b></div>'),
    'kinetic-type': sg('<b style="font-size:21px">오늘부터 <span style="display:inline-block;color:#f3cf7d;%s">달라집니다</span></b>' % an('mvanti', '2s')),
    'typewriter': sg('<b class="tw"><span style="%s">무엇을 물어볼까?</span><i style="%s">▏</i></b>'
                     % (an('mvtype', '4s', 'steps(9)'), an('mvblink', '.7s', 'steps(1)'))),
    'char-reveal': sg('<b style="font-size:22px;letter-spacing:.06em">' + ''.join(
        '<span style="display:inline-block;%s">%s</span>' % (an('mvup', '3.2s', '%.2fs both' % (i * .09)), c) for i, c in enumerate('소셜앤비즈')) + '</b>'),
    'lower-third': sg('<div class="lt" style="%s"><b>홍길동</b><small>대표 · 가상 인물</small></div>' % an('mvslidel', '4s'), 'style="place-items:end start"'),
    'caption': sg('<span class="cap">말하는 내용을 그대로 자막으로</span>', 'style="place-items:end center"'),
    'karaoke': sg('<b class="kr">' + ''.join('<span style="%s">%s</span>' % (an('mvkar', '3s', '%ds' % i), w)
                                              for i, w in enumerate(('지금', '말하는', '단어'))) + '</b>'),
    'highlight': sg('<b>여기가 <span class="hl" style="%s">핵심 단어</span>입니다</b>' % an('mvhl', '3.2s')),
    'count-up': sg('<b class="cu" style="%s"></b><small>누적 수강생(예시)</small>' % an('mvcount', '3.2s', 'ease-out')),
    'title-card': sg('<b style="font-size:30px;color:#f3cf7d;line-height:1">1</b><b style="%s">준비하기</b>' % an('mvup', '3s')),
    'callout': sg('<svg viewBox="0 0 150 70" width="150" height="70" aria-hidden="true"><rect x="96" y="10" width="34" height="16" rx="4" fill="#33507f"/>'
                  '<circle cx="113" cy="18" r="16" fill="none" stroke="#f3cf7d" stroke-width="3" pathLength="100" stroke-dasharray="100" style="%s"/>'
                  '<path d="M100 30 60 52" stroke="#f3cf7d" stroke-width="2"/><text x="6" y="60" fill="#fff" font-size="12" font-weight="700">여기를 누르세요</text></svg>'
                  % an('mvdraw', '3s')),
    'speech-bubble': sg('<div class="cl" style="width:80%%"><span class="bb" style="%s">이건 뭐라고 시켜요?</span>'
                        '<span class="bb r" style="%s">이름만 알면 됩니다</span></div>' % (an('mvpop', '3.4s', 'both'), an('mvpop', '3.4s', '.5s both'))),
    'fade': sg('<b style="%s">서서히 나타나고 사라져요</b>' % an('mvfade')),
    'slide-in': sg('<i class="cd" style="%s"></i>' % an('mvslide')),
    'scale-pop': sg('<i class="ic" style="background:#228b5e;%s">✓</i>' % an('mvpop', '2.6s')),
    'bounce': sg('<i class="bg2" style="%s">할인</i>' % an('mvbounce', '2.6s')),
    'rotate': sg('<i style="font-size:40px;line-height:1;display:inline-block;%s">⚙</i>' % an('mvrot', '4s', 'linear')),
    'mask-reveal': sg('<span style="display:block;overflow:hidden;line-height:1.5"><b style="display:block;font-size:20px;%s">가림선 뒤에서 등장</b></span>' % an('mvmask', '3.2s')),
    'wipe': sg('<i class="ph2" style="%s">사진</i>' % an('mvwipe', '3.2s')),
    'morph': sg('<i style="display:block;width:44px;height:44px;background:#f3cf7d;%s"></i>' % an('mvmorph', '1.8s', 'ease-in-out alternate')),
    'parallax-m': sg('<i class="px" style="top:10px;width:160%%;height:22px;background:#24406e;%s"></i>'
                     '<i class="px" style="top:38px;width:160%%;height:22px;background:#3c6fb8;%s"></i>'
                     '<i class="px" style="top:64px;width:170%%;height:26px;background:#c9922e;%s"></i>'
                     % (an('mvpar1', '2.6s', 'ease-in-out alternate'), an('mvpar2', '2.6s', 'ease-in-out alternate'), an('mvpar3', '2.6s', 'ease-in-out alternate'))),
    'ken-burns': sg('<i class="kb" style="%s"></i>' % an('mvken', '5s', 'ease-in-out alternate'), 'style="padding:0"'),
    'camera-move': sg('<div class="cam" style="%s"><i></i><i></i><i></i><i style="background:#f3cf7d"></i></div>' % an('mvcam', '3.6s', 'ease-in-out alternate'), 'style="padding:0"'),
    'shake': sg('<b style="font-size:22px;color:#ffb4a6;display:inline-block;%s">주의!</b>' % an('mvshake', '2.2s')),
    'stroke-draw': sg('<svg viewBox="0 0 150 50" width="150" height="50" aria-hidden="true"><text x="75" y="26" fill="#fff" font-size="17" font-weight="800" text-anchor="middle">강조할 단어</text>'
                      '<path d="M22 38 Q75 46 128 37" fill="none" stroke="#f3cf7d" stroke-width="4" stroke-linecap="round" pathLength="100" stroke-dasharray="100" style="%s"/></svg>'
                      % an('mvdraw', '2.8s')),
    'cut': sg('<b>컷!</b>', 'style="%s"' % an('mvcut', '2s', 'steps(1)')),
    'dissolve': sg('<i class="fl" style="background:#0b376d"></i><i class="fl" style="background:#c9922e;%s"></i><b style="position:relative">디졸브</b>'
                   % an('mvdis', '2.4s', 'ease-in-out alternate'), 'style="padding:0"'),
    'wipe-trans': sg('<i class="fl" style="background:#0b376d"></i><i class="fl" style="background:#c9922e;%s"></i><b style="position:relative">다음 장면</b>'
                     % an('mvwipe', '3s'), 'style="padding:0"'),
    'zoom-trans': sg('<b style="display:inline-block;font-size:20px;%s">줌!</b>' % an('mvzoom', '2.4s')),
    'match-cut': sg('<i style="display:block;width:46px;height:46px;border-radius:50%;background:#fff"></i>', 'style="%s"' % an('mvcut', '2.4s', 'steps(1)')),
    'whip-pan': sg('<b style="display:inline-block;%s">다음 장면으로</b>' % an('mvwhip', '2.4s')),
    'glitch': sg('<b style="font-size:22px;display:inline-block;%s">GLITCH</b>' % an('mvglitch', '2.4s')),
    'shape-trans': sg('<i class="fl" style="background:#c9922e;%s"></i><b style="position:relative">도형이 열어 줘요</b>' % an('mvcircle', '3.2s'), 'style="padding:0"'),
    'bar-grow': sg('<div class="brs">' + ''.join('<i style="height:%dpx;%s%s"></i>' % (
        h, an('mvgrow', '3.2s', '%.2fs both' % (i * .15)), ';background:#f3cf7d' if h == 62 else '') for i, h in enumerate((24, 38, 30, 62, 46))) + '</div>'),
    'line-draw': sg('<svg viewBox="0 0 160 70" width="160" height="70" aria-hidden="true"><path d="M6 64H154" stroke="#3c5a8c"/>'
                    '<polyline points="8,54 36,46 64,50 92,30 120,34 148,12" fill="none" stroke="#f3cf7d" stroke-width="4" stroke-linecap="round" '
                    'stroke-linejoin="round" pathLength="100" stroke-dasharray="100" style="%s"/></svg>' % an('mvdraw', '3.2s')),
    'donut-fill': sg('<svg viewBox="0 0 80 80" width="76" height="76" aria-hidden="true"><circle cx="40" cy="40" r="30" fill="none" stroke="#33507f" stroke-width="12"/>'
                     '<circle cx="40" cy="40" r="30" fill="none" stroke="#f3cf7d" stroke-width="12" pathLength="100" stroke-dasharray="100" transform="rotate(-90 40 40)" style="%s"/>'
                     '<text x="40" y="45" fill="#fff" font-size="15" font-weight="800" text-anchor="middle">72%%</text></svg>' % an('mvdonut', '3.2s')),
    'map-pin': sg('<div style="position:relative;width:60px;height:60px"><i class="rp" style="%s"></i><i class="pn" style="%s">●</i></div>'
                  % (an('mvripple', '2.4s'), an('mvbounce', '2.4s'))),
    'process-flow': sg('<div class="rw kr">' + ' → '.join('<span style="%s">%s</span>' % (an('mvkar', '3s', '%ds' % i), w)
                                                           for i, w in enumerate(('접수', '상담', '완료'))) + '</div>'),
    'compare-split': sg('<i class="fl" style="background:#33507f"></i><b style="position:absolute;left:14px">전</b>'
                        '<i class="fl" style="background:#c9922e;%s"></i><b style="position:absolute;right:14px">후</b>' % an('mvwipe', '3.4s'), 'style="padding:0"'),
    'checklist': sg('<div class="cl" style="align-items:flex-start">' + ''.join(
        '<span class="ck"><i style="%s">✓</i>항목 %d</span>' % (an('mvpop', '3.4s', '%.1fs both' % (i * .4)), i + 1) for i in range(3)) + '</div>'),
    'icon-in': sg('<div class="rw"><i class="ic" style="%s">★</i><b>글자 옆 아이콘</b></div>' % an('mvpop', '2.8s')),
    'progress-m': sg('<b>영상 내용</b><i class="pgb"><i style="%s"></i></i>' % an('mvprog', '4s', 'linear')),
    'logo-sting': sg('<svg viewBox="0 0 60 60" width="52" height="52" aria-hidden="true"><circle cx="30" cy="30" r="24" fill="none" stroke="#f3cf7d" stroke-width="5" '
                     'pathLength="100" stroke-dasharray="100" style="%s"/></svg><b style="%s">내 로고</b>' % (an('mvdraw', '3.2s'), an('mvup', '3.2s', '.5s both'))),
    'intro': sg('<b style="font-size:20px;%s">채널 이름</b><small style="%s">한 줄 소개</small>' % (an('mvup', '3s'), an('mvup', '3s', '.25s both'))),
    'outro': sg('<div class="rw"><i class="fr" style="width:66px;height:38px">다음 영상</i><i class="bg2" style="border-radius:8px;%s">구독</i></div>' % an('mvanti', '2.4s')),
    'subscribe': sg('<i class="bg2" style="border-radius:8px;%s">구독</i>' % an('mvsub', '3s', 'steps(1)')),
    'watermark': sg('<small style="position:absolute;right:10px;top:8px;opacity:.5;font-weight:900">LOGO</small><b>영상 내용</b>'),
    'bgm': sg('<div class="brs wv">%s</div>' % BARS),
    'beat-sync': sg('<div class="brs wv">%s</div><b style="display:inline-block;%s">쿵</b>' % (BARS, an('mvbeat2', '.8s', 'ease-out'))),
    'ducking': sg('<div class="rw" style="gap:12px"><div class="cl"><small>음악</small><div class="brs wv" style="%s">%s</div></div>'
                  '<div class="cl"><small>말소리</small><b style="%s">“안녕하세요”</b></div></div>' % (an('mvduckm', '4s') + ';transform-origin:bottom', BARS, an('mvduckv', '4s'))),
    'storyboard': sg('<div class="rw">' + ''.join('<i class="fr" style="width:44px;height:30px">%d</i>' % n for n in (1, 2, 3)) + '</div><small>장면을 먼저 그려 합의</small>'),
    'point-fix': sg('<div class="tml" style="height:16px"><i style="width:100%;height:12px;background:#33507f"></i>'
                    '<i style="position:absolute;left:22%;width:18%;height:12px;background:#f3cf7d;top:0"></i></div><small>3~5초 구간만 고치기</small>'),
    'html-video': sg('<div class="rw" style="gap:3px">' + ''.join('<i class="fr" style="width:24px;height:18px;%s"></i>' % an('mvkar', '2.5s', '%.1fs' % (i * .5)) for i in range(5)) +
                     '</div><small>한 장씩 찍어 이어 붙이기</small>'),
    'preview': sg('<i class="ic" style="border-radius:50%;background:#fff;color:#061b3a">▶</i><small>굽기 전에 먼저 재생</small>'),
    'alpha': sg('<div style="width:136px;height:60px;border-radius:8px;display:grid;place-items:center;'
                'background:repeating-conic-gradient(#fff 0 25%,#b9c7dd 0 50%) 0 0/16px 16px">'
                '<b style="background:#f3cf7d;color:#061b3a;border-radius:8px;padding:4px 12px;' + an('mvpop', '3s') + '">LOGO</b></div>'
                '<small>배경이 뚫려 있어 영상 위에 얹음</small>'),
    'brief': sg('<div class="cl" style="background:#fff;color:#061b3a;border-radius:8px;padding:7px 16px;gap:1px;align-items:flex-start;font-size:13.5px;'
                'font-weight:700;text-align:left">' + ''.join(
                    '<span style="' + an('mvup', '3.6s', '%.1fs both' % (i * .3)) + '"><b>' + k + '</b> ' + v + '</span>'
                    for i, (k, v) in enumerate((('목적', '강의 홍보'), ('대상', '소상공인'), ('길이', '15초 · 9:16')))) + '</div>'),
    'composition': sg('<div class="rw" style="gap:0">' + ''.join(
        '<i class="fr" style="width:58px;height:38px;font-size:12.5px;' + an('mvkar', '3s', '%ds' % i) + '">장면 ' + str(i + 1) + '</i>' for i in range(3)) +
                      '</div><small>장면별로 만들어 이어 붙이기</small>'),
    'duration': sg('<span class="cap">한 줄 자막</span><div class="trk">' + dot(an('mvrun', '2s', 'linear')) + '</div><small>0초 ——— 2초 · 읽을 시간 주기</small>'),
    'render': sg('<div class="rw"><i style="display:block;width:116px;height:10px;border-radius:5px;background:#33507f;overflow:hidden">'
                 '<i style="display:block;height:100%;width:0;background:#f3cf7d;' + an('mvprog', '3s', 'linear') + '"></i></i><b>→</b>'
                 '<i class="fr" style="width:42px;height:48px;font-size:12.5px;border-radius:4px 12px 4px 4px;background:#fff;color:#061b3a;border-color:#fff">MP4</i></div>'
                 '<small>한 장씩 그려 파일로 굽기</small>'),
    'resolution': sg('<div class="rw" style="align-items:flex-end"><i class="fr" style="width:100px;height:56px;font-size:12.5px">1920×1080</i>'
                     '<i class="fr" style="width:72px;height:40px;font-size:12.5px">1280×720</i></div><small>점이 많을수록 선명</small>'),
    'reformat': sg('<div class="rw"><i class="fr" style="width:76px;height:43px;font-size:12.5px">16:9</i><b>→</b>'
                   '<i class="fr" style="width:36px;height:64px;font-size:12.5px;border-color:#f3cf7d;color:#f3cf7d;' + an('mvpop', '3s') + '">9:16</i></div>'
                   '<small>자르지 말고 다시 배치</small>'),
    'rights': sg('<div class="rw" style="gap:14px">' + ''.join(
        '<span class="cl" style="gap:2px"><i class="ic" style="width:36px;height:36px;font-size:18px;background:#33507f">' + s +
        '</i><small style="color:' + c + '">' + t + '</small></span>'
        for s, c, t in (('♪', '#7fd1ae', '✓ 음악'), ('Aa', '#7fd1ae', '✓ 글꼴'), ('▣', '#f3cf7d', '? 사진'))) + '</div><small>써도 되는지 출처 확인</small>'),
    'script': sg('<div class="cl" style="background:#fff;color:#061b3a;border-radius:8px;padding:5px 12px;gap:0;align-items:flex-start;font-size:13px;'
                 'font-weight:700;text-align:left"><small style="color:#475467">내레이션 대본</small><span>“홍보글, 아직도 어렵나요?”</span>'
                 '<span>“세 줄이면 됩니다.”</span></div><small>15초 = 65자 안팎</small>'),
    'voiceover': sg('<b>“안녕하세요”</b><div class="brs wv">' + BARS + '</div><small>글을 목소리로 · 화면 밖 설명</small>'),
    'sfx': sg('<div class="rw" style="gap:12px"><b style="display:inline-block;font-size:26px;color:#f3cf7d;' + an('mvpop', '1.6s') + '">뿅!</b>'
              '<div class="brs wv" style="height:30px">' + ''.join(
                  '<i style="height:' + str(h) + 'px;' + an('mvbeat', '.4s', 'ease-in-out alternate') + '"></i>' for h in (10, 26, 16, 8)) +
              '</div></div><small>움직임에 맞춘 짧은 소리</small>'),
    'style-guide': sg('<div class="rw" style="gap:6px">' + ''.join(
        '<i style="display:block;width:28px;height:28px;border-radius:8px;border:2px solid #fff;background:' + c + '"></i>' for c in ('#0b376d', '#c9922e', '#7fd1ae')) +
                      '<b style="font-size:26px;line-height:1;margin-left:8px">Aa</b><b style="font-size:18px">가</b></div><small>색 3 · 글꼴 2 · 움직임 규칙 한 벌</small>'),
    'hyperframes': sg('<div class="rw"><code style="background:#1b2b4d;border-radius:6px;padding:5px 8px;font-size:13.5px;color:#7fd1ae">&lt;div&gt;</code><b>→</b>'
                      '<i class="fr" style="width:64px;height:40px;font-size:16px;' + an('mvanti', '2.4s') + '">▶</i></div><small>HTML로 쓰고 MP4로 뽑기</small>'),
    'remotion': sg('<div class="rw"><code style="background:#1b2b4d;border-radius:6px;padding:5px 8px;font-size:13.5px;color:#f3cf7d">&lt;Scene /&gt;</code><b>→</b>'
                   '<i class="fr" style="width:64px;height:40px;font-size:16px;' + an('mvanti', '2.4s') + '">▶</i></div><small>리액트 코드로 장면 짜기</small>'),
    'orchestration': sg('<div class="rw" style="gap:6px"><span class="bb" style="align-self:center;border-radius:10px">계획 담당</span>'
                        '<b style="display:inline-block;' + an('mvanti', '2.4s') + '">⇄</b>'
                        '<span class="bb r" style="align-self:center;border-radius:10px">실행 담당</span></div><small>계획·검수 ↔ 장면 제작</small>'),
    'plan-first': sg('<div class="rw" style="gap:12px"><div class="cl" style="align-items:flex-start;gap:4px">' + ''.join(
        '<span class="ck"><i style="' + an('mvpop', '3.6s', '%.1fs both' % (i * .4)) + '">✓</i>' + t + '</span>' for i, t in enumerate(('장면 구성', '쓸 효과'))) +
                     '</div><b>→</b><i class="ic" style="border-radius:50%;background:#fff;color:#061b3a;' + an('mvpop', '3.6s', '1s both') + '">▶</i></div>'
                     '<small>계획을 승인한 뒤 실행</small>'),
}

EXTRA_CSS = r'''
<style>
/* ── 모션 견본 ── */
.dm:has(.sg){padding:0;border:0;background:none}
.dm .sg{position:relative;width:100%;height:118px;background:#0d1730;border-radius:14px;color:#fff;overflow:hidden;padding:10px 14px;display:grid;place-items:center;align-content:center;gap:4px;font-size:15.5px;text-align:center}
.dm .sg b{font-weight:800}.dm .sg small{font-size:12.5px;color:#b9c7dd;font-weight:700}
.dm .sg .rw{display:flex;gap:8px;align-items:center;justify-content:center}.dm .sg .cl{display:flex;flex-direction:column;gap:5px;align-items:center}
.dm .sg .trk{position:relative;width:78%;height:14px;border-bottom:2px solid #33507f}
.dm .sg .dt{position:absolute;left:0;top:0;width:12px;height:12px;border-radius:50%;background:#fff}
.dm .sg .kf{position:absolute;top:1px;width:10px;height:10px;background:#f3cf7d;transform:rotate(45deg)}
.dm .sg .tml{position:relative;width:80%;display:flex;flex-direction:column;gap:5px}
.dm .sg .tml i{display:block;height:9px;border-radius:4px;background:#5f86c9}
.dm .sg .tml b{position:absolute;top:-4px;bottom:-4px;left:0;width:2px;background:#ff8a73}
.dm .sg .fr{display:grid;place-items:center;border:2px solid #b9c7dd;border-radius:5px;font-size:11.5px;font-weight:800;color:#dbe5f4}
.dm .sg .ly{position:absolute;width:62px;height:42px;border-radius:6px;display:grid;place-items:center;font-size:12.5px;font-weight:900;box-shadow:0 4px 10px rgba(0,0,0,.35)}
.dm .sg .ic{display:inline-grid;place-items:center;width:42px;height:42px;border-radius:12px;background:#c9922e;color:#fff;font-size:22px;font-weight:900}
.dm .sg .ln2{display:block;width:120px;height:9px;border-radius:5px;background:#b9c7dd}
.dm .sg .lp{white-space:nowrap;font-size:20px;color:#5f86c9;letter-spacing:.2em;width:max-content;justify-self:start}
.dm .sg .tw{display:flex;align-items:center;font-size:18px}.dm .sg .tw span{display:inline-block;overflow:hidden;white-space:nowrap}.dm .sg .tw i{color:#f3cf7d}
.dm .sg .lt{background:#fff;color:#061b3a;border-left:6px solid #c9922e;border-radius:0 8px 8px 0;padding:5px 12px;text-align:left;display:flex;flex-direction:column;line-height:1.3}
.dm .sg .lt small{color:#475467}
.dm .sg .cap{background:rgba(0,0,0,.6);border-radius:6px;padding:3px 10px;font-weight:800;font-size:14.5px}
.dm .sg .kr span{display:inline-block;border-radius:6px;padding:1px 6px;margin:0 1px}
.dm .sg .hl{background:linear-gradient(#f3cf7d,#f3cf7d) no-repeat left 85%/0 45%;padding:0 2px}
.dm .sg .cu{font-size:30px;line-height:1.1;color:#f3cf7d;counter-reset:n var(--n)}.dm .sg .cu::after{content:counter(n) "명"}
.dm .sg .bb{background:#fff;color:#061b3a;border-radius:12px 12px 12px 2px;padding:4px 10px;font-size:13.5px;font-weight:800;align-self:flex-start}
.dm .sg .bb.r{align-self:flex-end;background:#f3cf7d;border-radius:12px 12px 2px 12px}
.dm .sg .cd{display:block;width:92px;height:56px;border-radius:10px;background:#fff}
.dm .sg .bg2{display:inline-block;background:#c7381f;color:#fff;font-weight:900;border-radius:999px;padding:5px 14px}
.dm .sg .ph2{display:grid;place-items:center;width:120px;height:66px;border-radius:8px;background:linear-gradient(135deg,#5f86c9,#7fd1ae);font-weight:900}
.dm .sg .px{position:absolute;left:-10%;border-radius:40% 60% 0 0}
.dm .sg .kb{position:absolute;inset:0;background:radial-gradient(circle at 30% 35%,#f3cf7d 0 9%,transparent 10%),linear-gradient(160deg,#5f86c9 0 48%,#2f7d5d 49% 100%)}
.dm .sg .cam{position:absolute;inset:0;display:grid;grid-template-columns:1fr 1fr;gap:6px;padding:10px;transform-origin:100% 100%}
.dm .sg .cam i{background:#33507f;border-radius:6px}
.dm .sg .fl{position:absolute;inset:0}
.dm .sg .brs{display:flex;gap:6px;align-items:flex-end;height:66px}.dm .sg .brs i{display:block;width:16px;background:#5f86c9;border-radius:4px 4px 0 0;transform-origin:bottom}
.dm .sg .wv{height:46px;gap:4px}.dm .sg .wv i{width:7px;border-radius:4px;background:#7fd1ae;transform-origin:center}
.dm .sg .rp{position:absolute;left:14px;bottom:2px;width:32px;height:12px;border-radius:50%;border:2px solid #f3cf7d}
.dm .sg .pn{position:absolute;left:19px;bottom:6px;font-size:26px;line-height:1;color:#ff8a73}
.dm .sg .ck{display:flex;align-items:center;gap:7px;font-weight:800;font-size:14px}
.dm .sg .ck i{display:inline-grid;place-items:center;width:20px;height:20px;border-radius:5px;background:#228b5e;font-size:13px}
.dm .sg .pgb{position:absolute;left:0;right:0;bottom:0;height:6px;background:#33507f}.dm .sg .pgb i{display:block;height:100%;background:#f3cf7d;width:0}
@property --n{syntax:'<integer>';initial-value:0;inherits:false}
@keyframes mvfade{0%,100%{opacity:0}25%,75%{opacity:1}}
@keyframes mvup{0%{opacity:0;transform:translateY(18px)}22%,82%{opacity:1;transform:none}100%{opacity:0;transform:none}}
@keyframes mvslide{0%{opacity:0;transform:translateX(70px)}25%,80%{opacity:1;transform:none}100%{opacity:0;transform:none}}
@keyframes mvslidel{0%,100%{opacity:0;transform:translateX(-110%)}18%,82%{opacity:1;transform:none}}
@keyframes mvpop{0%,100%{transform:scale(0)}16%{transform:scale(1.2)}26%,86%{transform:scale(1)}}
@keyframes mvanti{0%,12%,60%,100%{transform:scale(1)}26%{transform:scale(.82)}42%{transform:scale(1.28)}}
@keyframes mvbounce{0%{transform:translateY(-80px)}20%,40%,55%,100%{transform:none}30%{transform:translateY(-24px)}48%{transform:translateY(-8px)}}
@keyframes mvrot{to{transform:rotate(360deg)}}
@keyframes mvmask{0%{transform:translateY(110%)}25%,82%{transform:none}100%{transform:translateY(-110%)}}
@keyframes mvwipe{0%{clip-path:inset(0 100% 0 0)}32%,84%{clip-path:inset(0)}100%{clip-path:inset(0 0 0 100%)}}
@keyframes mvcircle{0%,100%{clip-path:circle(0%)}40%,84%{clip-path:circle(80%)}}
@keyframes mvmorph{from{border-radius:50%;transform:rotate(0)}to{border-radius:8px;transform:rotate(90deg)}}
@keyframes mvpar1{to{transform:translateX(-8px)}}@keyframes mvpar2{to{transform:translateX(-26px)}}@keyframes mvpar3{to{transform:translateX(-54px)}}
@keyframes mvken{from{transform:scale(1)}to{transform:scale(1.3) translate(6%,4%)}}
@keyframes mvcam{0%,20%{transform:scale(1)}70%,100%{transform:scale(1.9)}}
@keyframes mvshake{0%,22%,100%{transform:none}4%,12%{transform:translateX(-6px)}8%,16%{transform:translateX(6px)}}
@keyframes mvdraw{0%{stroke-dashoffset:100}42%,88%{stroke-dashoffset:0}100%{stroke-dashoffset:100}}
@keyframes mvdonut{0%,100%{stroke-dashoffset:100}45%,88%{stroke-dashoffset:28}}
@keyframes mvgrow{0%,100%{transform:scaleY(0)}32%,88%{transform:scaleY(1)}}
@keyframes mvtype{0%{max-width:0}55%,90%{max-width:9em}100%{max-width:0}}
@keyframes mvblink{50%{opacity:0}}
@keyframes mvhl{0%,18%{background-size:0 45%}48%,90%{background-size:100% 45%}100%{background-size:0 45%}}
@keyframes mvrun{from{left:0}to{left:calc(100% - 12px)}}
@keyframes mvdis{from{opacity:0}to{opacity:1}}
@keyframes mvcut{0%{background-color:#0b376d}50%{background-color:#a8741c}}
@keyframes mvzoom{0%{transform:scale(.3);opacity:0;filter:blur(4px)}28%,78%{transform:scale(1);opacity:1;filter:none}100%{transform:scale(2.8);opacity:0;filter:blur(4px)}}
@keyframes mvwhip{0%{transform:translateX(130%);filter:blur(6px)}16%,82%{transform:none;filter:none}100%{transform:translateX(-130%);filter:blur(6px)}}
@keyframes mvglitch{0%,14%,100%{text-shadow:none;transform:none}3%,9%{text-shadow:-3px 0 #ff4fd8,3px 0 #3fe0ff;transform:translateX(2px) skewX(-8deg)}6%,12%{text-shadow:3px 0 #ff4fd8,-3px 0 #3fe0ff;transform:translateX(-2px)}}
@keyframes mvcount{0%{--n:0}55%,100%{--n:1280}}
@keyframes mvkar{0%,30%{background:#f3cf7d;color:#061b3a;border-color:#f3cf7d}34%,100%{background:transparent;color:inherit}}
@keyframes mvripple{0%,38%{transform:scale(.2);opacity:0}45%{opacity:1}90%,100%{transform:scale(1.6);opacity:0}}
@keyframes mvprog{to{width:100%}}
@keyframes mvloop{to{transform:translateX(-50%)}}
@keyframes mvbeat{from{transform:scaleY(.35)}to{transform:scaleY(1)}}
@keyframes mvbeat2{0%{transform:scale(1.5)}60%,100%{transform:scale(1)}}
@keyframes mvduckm{0%,18%,86%,100%{transform:scaleY(1)}34%,70%{transform:scaleY(.3)}}
@keyframes mvduckv{0%,18%,86%,100%{opacity:.15}34%,70%{opacity:1}}
@keyframes mvsub{0%{background:#c7381f}50%{background:#667085}}
@media(prefers-reduced-motion:reduce){.dm .sg *,.dm .sg{animation:none!important}}
.gl-how{display:grid;grid-template-columns:repeat(3,1fr);gap:10px;margin:0 0 14px;padding:0;list-style:none;counter-reset:s}
.gl-how li{counter-increment:s;background:var(--light);border:1px solid var(--line);border-radius:14px;padding:12px 14px;font-size:15.5px;line-height:1.6}
.gl-how li::before{content:counter(s);display:inline-grid;place-items:center;width:26px;height:26px;border-radius:50%;background:var(--navy);color:#fff;font-weight:900;font-size:14px;margin-right:8px}
.gl-how li b{color:var(--navy)}
@media(max-width:860px){.gl-how{grid-template-columns:1fr}}
</style>
'''
