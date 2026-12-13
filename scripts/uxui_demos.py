# UX/UI 디자인 용어 사전의 미니 견본(HTML 조각) — slug 로 uxui_data 의 용어와 짝을 짓는다
"""견본은 그림이 아니라 진짜 HTML 이다. 눌러지는 것은 실제로 눌러진다.

    · 모양은 build-glossary.py 의 DEMO_CSS(.dm …)가 맡는다. 여기에는 구조만 둔다.
    · data-pick  — 자식 가운데 누른 것 하나만 켠다(탭·세그먼트·칩·쪽 번호·하단 탭바).
    · data-flip  — 누를 때마다 켜짐/꺼짐(하트).
    · data-say   — 누르면 그 글을 토스트로 보여 준다.
"""

B = '<i class="bx" style="%s"></i>'


def bx(style):
    return B % style


PHONE = '<div class="ph">%s</div>'

DEMOS = {
    'wireframe': '<div class="col w">' + bx('height:12px;width:55%') + bx('height:34px') +
                 '<div class="row">' + bx('height:26px;flex:1') * 3 + '</div>' + bx('height:12px;width:36%;background:#8fa0bd') + '</div>',
    'hierarchy': '<div class="col w"><b style="font-size:21px;line-height:1.2;color:var(--navy)">가장 큰 제목</b>'
                 '<span style="font-size:15px">그다음 설명 글</span><small style="font-size:12.5px;color:#667085">덧붙이는 작은 글</small></div>',
    'typography': '<div class="row" style="align-items:baseline"><b style="font-size:30px;color:var(--navy)">가</b>'
                  '<b style="font-size:21px">가</b><span style="font-size:16px">가</span><small style="font-size:12.5px">가</small>'
                  '<span style="font-size:12.5px;color:#667085;margin-left:6px">제목 → 본문 → 주석</span></div>',
    'whitespace': '<div class="row w" style="gap:22px"><div class="col" style="flex:1;gap:4px">' + bx('height:10px') * 3 + '</div>'
                  '<div class="col" style="flex:1;gap:4px">' + bx('height:10px') * 3 + '</div></div>',
    'contrast': '<div class="row"><span class="sw" style="background:#fff;color:#061b3a;border:1px solid #e5e8ef">잘 읽힘</span>'
                '<span class="sw" style="background:#fff;color:#b9c2d0;border:1px solid #e5e8ef">안 읽힘</span></div>',
    'palette': '<div class="row" style="gap:0;border-radius:10px;overflow:hidden">' +
               ''.join('<i style="width:38px;height:44px;background:%s"></i>' % c
                       for c in ('#061b3a', '#0b376d', '#c9922e', '#f6f8fb', '#172033')) + '</div>',
    'radius': '<div class="row">' + ''.join('<i style="width:50px;height:38px;background:#0b376d;border-radius:%s"></i>' % r
                                            for r in ('0', '10px', '999px')) + '</div>',
    'shadow': '<div class="row" style="gap:16px">' + ''.join(
        '<i style="width:50px;height:38px;background:#fff;border-radius:10px;box-shadow:%s"></i>' % s
        for s in ('0 1px 2px rgba(6,27,58,.12)', '0 6px 14px rgba(6,27,58,.16)', '0 16px 30px rgba(6,27,58,.26)')) + '</div>',
    'grid-system': '<div class="row w" style="gap:4px;height:54px">' + '<i style="flex:1;background:#dfe6f3;border-radius:3px"></i>' * 12 + '</div>',
    'responsive': '<div class="row" style="align-items:flex-end;gap:14px"><div class="col" style="width:34px;gap:3px">' + bx('height:12px') * 3 +
                  '</div><div class="row" style="width:120px;gap:3px">' + bx('height:42px;flex:1') * 3 + '</div></div>',
    'dark-mode': '<div class="row" style="gap:0;border-radius:10px;overflow:hidden;font-weight:800;font-size:14px">'
                 '<span style="background:#fff;color:#061b3a;padding:12px 16px">밝게</span>'
                 '<span style="background:#0d1730;color:#e9eef8;padding:12px 16px">어둡게</span></div>',
    'hero': '<div class="row w" style="align-items:center"><div class="col" style="flex:1.2">' + bx('height:14px;background:#0b376d') +
            bx('height:8px;width:80%') + '<i class="pill">신청</i></div>' + bx('height:58px;flex:1;border-radius:10px') + '</div>',
    'landing': '<div class="col w" style="gap:4px">' + bx('height:20px;background:#0b376d') + bx('height:10px') + bx('height:10px') +
               bx('height:10px') + '<i class="pill" style="align-self:center">신청</i></div>',
    'sidebar': '<div class="row w" style="height:62px">' + bx('width:26%;height:100%;background:#0b376d') +
               '<div class="col" style="flex:1">' + bx('height:12px;width:60%') + bx('flex:1') + '</div></div>',
    'card-grid': '<div class="g3 w">' + bx('height:26px') * 6 + '</div>',
    'bento': '<div class="g3 w">' + bx('height:56px;grid-column:span 2;grid-row:span 2;background:#0b376d') + bx('height:26px') * 2 + '</div>',
    'master-detail': '<div class="row w" style="height:62px"><div class="col" style="width:32%;gap:4px">' + bx('height:12px') +
                     bx('height:12px;background:#c9922e') + bx('height:12px') + bx('height:12px') + '</div>' + bx('flex:1;height:100%') + '</div>',
    'split': '<div class="row w" style="gap:0;height:56px;border-radius:10px;overflow:hidden">'
             '<i style="flex:1;background:#0b376d"></i><i style="flex:1;background:#dfe6f3"></i></div>',
    'dashboard': '<div class="col w" style="gap:5px"><div class="row" style="gap:5px">' + bx('height:20px;flex:1') * 3 + '</div>' +
                 bx('height:34px') + '</div>',
    'footer': '<div class="col w" style="gap:4px">' + bx('height:34px;background:#eef2f8') +
              '<div class="row" style="background:#061b3a;border-radius:6px;padding:7px;gap:6px">' +
              '<i style="flex:1;height:8px;background:#5d7396;border-radius:3px"></i>' * 3 + '</div></div>',
    'gnb': '<div class="row w bar"><b style="font-size:13px;color:var(--navy)">로고</b><span class="sp"></span>'
           '<span class="mi">소개</span><span class="mi">강의</span><span class="mi">자료</span><i class="pill">문의</i></div>',
    'sticky-header': '<div class="col w" style="gap:4px"><div class="row bar" style="box-shadow:0 4px 10px rgba(6,27,58,.14)">'
                     '<b style="font-size:13px">로고</b><span class="sp"></span><span class="mi">메뉴</span></div>' + bx('height:9px') * 3 + '</div>',
    'hamburger': '<button type="button" class="ib" aria-label="메뉴 견본" data-say="옆에서 메뉴가 나옵니다">☰</button>',
    'drawer': '<div class="row w" style="gap:0;height:62px;border-radius:10px;overflow:hidden;background:rgba(6,27,58,.45)">'
              '<div class="col" style="width:44%;background:#fff;padding:8px;gap:5px">' + bx('height:9px') * 4 + '</div></div>',
    'tabs': '<div class="tabs" data-pick><button type="button" aria-pressed="true">소개</button>'
            '<button type="button" aria-pressed="false">커리큘럼</button><button type="button" aria-pressed="false">후기</button></div>',
    'breadcrumb': '<span style="font-size:14.5px">홈 › 자료실 › <b style="color:var(--navy)">용어</b></span>',
    'pagination': '<div class="pg" data-pick><button type="button" aria-pressed="false">1</button>'
                  '<button type="button" aria-pressed="true">2</button><button type="button" aria-pressed="false">3</button>'
                  '<button type="button" aria-pressed="false">4</button></div>',
    'dropdown-menu': '<details class="dd"><summary>자료실 ▾</summary><div><span>프롬프트</span><span>가이드</span><span>용어</span></div></details>',
    'stepper': '<div class="row" style="gap:4px;font-size:13.5px;font-weight:800"><i class="st on">✓</i><i class="ln on"></i>'
               '<i class="st now">2</i><i class="ln"></i><i class="st">3</i></div>',
    'cta': '<button type="button" class="pb gold" data-say="가장 눌러 줬으면 하는 버튼">무료 상담 신청하기</button>',
    'primary-secondary': '<div class="row"><button type="button" class="pb line">취소</button><button type="button" class="pb">저장</button></div>',
    'ghost': '<button type="button" class="pb line">자세히 보기</button>',
    'icon-button': '<div class="row"><button type="button" class="ib" aria-label="검색 견본">⌕</button>'
                   '<button type="button" class="ib" aria-label="더 보기 견본">⋯</button><button type="button" class="ib" aria-label="닫기 견본">✕</button></div>',
    'fab': '<div class="w" style="position:relative;height:64px;background:#eef2f8;border-radius:10px">'
           '<i style="position:absolute;right:8px;bottom:8px;width:38px;height:38px;border-radius:50%;background:#c9922e;color:#fff;'
           'display:grid;place-items:center;font-style:normal;font-weight:900;font-size:22px;box-shadow:0 6px 14px rgba(6,27,58,.3)">+</i></div>',
    'split-button': '<div class="row" style="gap:1px"><button type="button" class="pb" style="border-radius:999px 0 0 999px" data-say="바로 저장">저장</button>'
                    '<button type="button" class="pb" style="border-radius:0 999px 999px 0;padding-inline:12px" aria-label="다른 저장 방법" '
                    'data-say="다른 저장 방법이 열립니다">▾</button></div>',
    'toggle': '<label class="row" style="font-weight:800;font-size:15px;cursor:pointer"><input type="checkbox" class="tg" checked />알림 받기</label>',
    'segmented': '<div class="seg" data-pick><button type="button" aria-pressed="true">월간</button><button type="button" aria-pressed="false">연간</button></div>',
    'chip': '<div class="row" data-pick style="flex-wrap:wrap;justify-content:center"><button type="button" class="ch" aria-pressed="true">전체</button>'
            '<button type="button" class="ch" aria-pressed="false">마케팅</button><button type="button" class="ch" aria-pressed="false">문서</button></div>',
    'link-text': '<span style="font-size:15px">자세한 내용은 <u style="color:#0b376d;font-weight:800;text-underline-offset:3px">수강 신청 안내</u>에서</span>',
    'disabled': '<button type="button" class="pb" disabled>신청하기</button>',
    'text-field': '<label class="fld">이름<input type="text" autocomplete="off" /></label>',
    'placeholder': '<label class="fld">휴대전화<input type="tel" placeholder="예: 010-1234-5678" autocomplete="off" /></label>',
    'label': '<label class="fld">이메일 <em>(필수)</em><input type="email" autocomplete="off" /></label>',
    'helper-error': '<label class="fld">이메일<input type="text" value="name@" class="err" autocomplete="off" />'
                    '<small class="errt">⚠ @ 뒤 주소를 마저 써 주세요 (예: name@example.com)</small></label>',
    'checkbox': '<div class="col" style="font-size:15px"><label><input type="checkbox" checked /> 마케팅</label>'
                '<label><input type="checkbox" /> 문서 작성</label></div>',
    'radio': '<div class="col" style="font-size:15px"><label><input type="radio" name="dm-r" checked /> 온라인</label>'
             '<label><input type="radio" name="dm-r" /> 오프라인</label></div>',
    'select': '<label class="fld">지역<select><option>선택하세요</option><option>서울</option><option>경기</option><option>강원</option></select></label>',
    'date-picker': '<label class="fld">예약 날짜<input type="date" /></label>',
    'slider': '<label class="fld">예산<input type="range" min="0" max="100" value="40" /></label>',
    'file-upload': '<div class="w" style="border:2px dashed #9fb0cc;border-radius:12px;padding:14px;text-align:center;font-size:14px;'
                   'font-weight:700;color:#344054">파일을 끌어다 놓거나 눌러서 선택</div>',
    'autocomplete': '<div class="col w" style="gap:0"><span class="inp">프롬</span><div class="menu"><span><b>프롬</b>프트 173장</span>'
                    '<span><b>프롬</b>프트 3단</span></div></div>',
    'multi-step-form': '<div class="col w"><div class="row" style="gap:4px">' + bx('height:6px;flex:1;background:#0b376d') * 2 + bx('height:6px;flex:1') +
                       '</div><span style="font-size:13px;font-weight:800">3단계 중 2단계</span>' + bx('height:22px') + '</div>',
    'modal': '<div class="dim w"><div class="dlg"><b>문의하기</b>' + bx('height:9px') + '<i class="pill">보내기</i></div></div>',
    'popover': '<div class="col" style="align-items:center;gap:0"><span class="pb line" style="padding:8px 14px">공유</span>'
               '<div class="pop">링크 복사 · 메일</div></div>',
    'tooltip': '<button type="button" class="ib tip" data-tip="검색" aria-label="검색 견본(마우스를 올려 보세요)">⌕</button>',
    'toast': '<button type="button" class="pb line" data-say="복사했습니다">눌러 보기</button>',
    'snackbar': '<div class="snk">삭제했습니다 <b>실행 취소</b></div>',
    'banner': '<div class="w" style="background:#fdf3dc;border:1px solid #e9c986;border-radius:10px;padding:9px 12px;font-size:14px;'
              'font-weight:800;color:#5c4208;display:flex;justify-content:space-between">12월 20일 모집 마감 <span>✕</span></div>',
    'confirm': '<div class="dim w"><div class="dlg"><b>정말 삭제할까요?</b><div class="row" style="justify-content:flex-end">'
               '<i class="pill" style="background:#fff;color:#061b3a;border:1px solid #cfd6e4">취소</i><i class="pill" style="background:#c7381f">삭제</i></div></div></div>',
    'lightbox': '<div class="dim w" style="justify-content:space-between;padding:0 10px;color:#fff;font-weight:900">‹' +
                bx('width:60%;height:46px;background:#fff') + '›</div>',
    'card': '<div class="crd">' + bx('height:38px;border-radius:8px 8px 0 0;background:#dfe6f3') +
            '<div class="col" style="padding:8px 10px;gap:3px"><b style="font-size:14px;color:var(--navy)">강의 제목</b>'
            '<small style="font-size:12.5px;color:#667085">설명 한 줄</small></div></div>',
    'accordion': '<div class="col w" style="gap:5px"><details class="acc" open><summary>수강료는 얼마인가요?</summary><p>답이 펼쳐집니다.</p></details>'
                 '<details class="acc"><summary>환불이 되나요?</summary><p>눌러서 열었습니다.</p></details></div>',
    'carousel': '<div class="car w" tabindex="0" aria-label="옆으로 넘겨 보는 견본">' +
                ''.join('<i>%d</i>' % n for n in (1, 2, 3, 4)) + '</div>',
    'badge': '<div class="row"><span class="bdg" style="background:#e3f4ea;color:#17603f">모집 중</span>'
             '<span class="bdg" style="background:#fdebd3;color:#8a4b08">마감 임박</span><span class="bdg" style="background:#eceff4;color:#475467">마감</span></div>',
    'avatar': '<div class="row" style="gap:0">' + ''.join(
        '<i class="av" style="background:%s">%s</i>' % (c, t) for c, t in (('#0b376d', '김'), ('#c9922e', '이'), ('#228b5e', '박'))) + '</div>',
    'thumbnail': '<div class="row">' + bx('width:64px;height:36px;border-radius:8px;background:#dfe6f3') * 3 + '</div>',
    'timeline': '<div class="tl"><span><b>2024</b> 시작</span><span><b>2025</b> 확장</span><span><b>2026</b> 지금</span></div>',
    'faq': '<details class="acc w" open><summary>준비물이 있나요?</summary><p>노트북만 가져오시면 됩니다.</p></details>',
    'testimonial': '<div class="col w" style="gap:4px;font-size:14px"><span>“바로 써먹을 수 있었어요.”</span>'
                   '<small style="color:#667085;font-size:12.5px">— 수강생 (예시)</small></div>',
    'pricing-table': '<div class="row w" style="align-items:flex-end">' + bx('height:38px;flex:1') +
                     '<i style="flex:1;height:54px;background:#0b376d;border-radius:8px;color:#fff;font-style:normal;font-weight:900;font-size:12.5px;'
                     'display:grid;place-items:center">추천</i>' + bx('height:38px;flex:1') + '</div>',
    'data-table': '<table class="tb"><tr><th>고객</th><th>금액</th></tr><tr><td>김○○</td><td>32,000</td></tr><tr><td>이○○</td><td>8,500</td></tr></table>',
    'sticky-table-header': '<div class="w" style="height:74px;overflow:auto;border-radius:8px"><table class="tb sth"><tr><th>날짜</th><th>상태</th></tr>' +
                           ''.join('<tr><td>12-%02d</td><td>완료</td></tr>' % d for d in range(1, 9)) + '</table></div>',
    'sort-filter': '<div class="row"><span class="ch" style="background:#0b376d;color:#fff;border-color:#0b376d">금액 ▲</span><span class="ch">상태: 완료 ✕</span></div>',
    'search-bar': '<label class="fld" style="position:relative"><span class="sr">검색 견본</span><input type="search" placeholder="⌕  찾는 말을 써 보세요" autocomplete="off" /></label>',
    'kanban': '<div class="row w" style="align-items:flex-start;gap:5px">' + ''.join(
        '<div class="col" style="flex:1;background:#eef2f8;border-radius:8px;padding:5px;gap:4px"><small style="font-size:11.5px;font-weight:900">%s</small>%s</div>'
        % (t, bx('height:14px;background:#fff') * n) for t, n in (('할 일', 2), ('하는 중', 1), ('끝', 2))) + '</div>',
    'line-chart': '<svg viewBox="0 0 160 60" class="w" style="height:60px" aria-hidden="true"><path d="M4 56H156" stroke="#cfd6e4"/>'
                  '<polyline points="6,46 32,38 58,42 84,26 110,30 136,10" fill="none" stroke="#0b376d" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
                  '<circle cx="136" cy="10" r="5" fill="#c9922e"/></svg>',
    'bar-chart': '<div class="col w" style="gap:5px">' + ''.join(
        '<i style="height:11px;width:%d%%;background:%s;border-radius:0 4px 4px 0"></i>' % (w, c)
        for w, c in ((92, '#c9922e'), (66, '#0b376d'), (48, '#0b376d'), (25, '#0b376d'))) + '</div>',
    'donut-chart': '<i style="width:62px;height:62px;border-radius:50%;background:conic-gradient(#0b376d 0 48%,#c9922e 0 76%,#228b5e 0 91%,#cfd6e4 0);'
                   '-webkit-mask:radial-gradient(circle,transparent 15px,#000 16px);mask:radial-gradient(circle,transparent 15px,#000 16px)"></i>',
    'kpi-card': '<div class="col" style="gap:0;align-items:flex-start"><small style="font-size:12.5px;color:#667085;font-weight:800">이번 달 신청</small>'
                '<b style="font-size:28px;line-height:1.2;color:var(--navy)">128</b><small style="font-size:12.5px;color:#17603f;font-weight:900">▲ 12%</small></div>',
    'view-switch': '<div class="seg" data-pick><button type="button" aria-pressed="true">☰ 목록</button><button type="button" aria-pressed="false">▦ 카드</button></div>',
    'skeleton': '<div class="col w">' + '<i class="sk" style="height:12px;width:50%"></i><i class="sk" style="height:10px"></i><i class="sk" style="height:10px;width:80%"></i></div>',
    'spinner': '<i class="spn" role="img" aria-label="불러오는 중 견본"></i>',
    'progress-bar': '<label class="fld">올리는 중 60%<progress value="60" max="100"></progress></label>',
    'empty-state': '<div class="col" style="align-items:center;gap:4px"><i style="font-style:normal;font-size:24px;color:#9fb0cc">▢</i>'
                   '<span style="font-size:14px;font-weight:800">아직 저장한 것이 없습니다</span><i class="pill">둘러보기</i></div>',
    'error-state': '<div class="col" style="align-items:center;gap:2px"><b style="font-size:26px;color:var(--navy);line-height:1.2">404</b>'
                   '<span style="font-size:13.5px">페이지를 찾을 수 없습니다</span><i class="pill">홈으로</i></div>',
    'success-state': '<div class="col" style="align-items:center;gap:4px"><i class="st on" style="width:34px;height:34px;font-size:17px">✓</i>'
                     '<span style="font-size:14px;font-weight:800">신청이 접수됐습니다</span></div>',
    'hover-focus': '<button type="button" class="pb hv">마우스를 올려 보세요</button>',
    'loading-button': '<button type="button" class="pb" disabled style="opacity:1"><i class="spn s"></i>처리 중…</button>',
    'transition': '<button type="button" class="pb tr">올리면 부드럽게 커집니다</button>',
    'micro-interaction': '<button type="button" class="hrt" data-flip aria-pressed="false" aria-label="찜하기 견본">♥</button>',
    'scroll-reveal': '<div class="col w rv">' + bx('height:12px;width:60%') + bx('height:12px') + '</div>',
    'drag-drop': '<div class="col w" style="gap:4px;font-size:13.5px;font-weight:700"><span class="dg">⠿ 첫째 항목</span>'
                 '<span class="dg" style="box-shadow:0 8px 16px rgba(6,27,58,.2);transform:translateX(8px) rotate(-1deg)">⠿ 끌려가는 항목</span></div>',
    'sticky-cta': PHONE % ('<div class="col" style="padding:8px;gap:4px;flex:1">' + bx('height:8px') * 3 + '</div>'
                           '<i class="pill" style="border-radius:0;text-align:center;padding:7px">신청하기</i>'),
    'bottom-nav': PHONE % ('<div style="flex:1"></div><div class="bn" data-pick><button type="button" aria-pressed="true">홈</button>'
                           '<button type="button" aria-pressed="false">자료</button><button type="button" aria-pressed="false">검색</button></div>'),
    'bottom-sheet': PHONE % ('<div style="flex:1;background:rgba(6,27,58,.4)"></div><div class="col" style="background:#fff;border-radius:12px 12px 0 0;'
                             'padding:6px 8px 8px;gap:4px;margin-top:-10px;align-items:center">' + bx('height:4px;width:28px;background:#9fb0cc') +
                             bx('height:9px;align-self:stretch') * 2 + '</div>'),
    'touch-target': '<div class="row" style="align-items:flex-end;gap:18px;font-size:12.5px;font-weight:800;text-align:center">'
                    '<span><i style="display:block;width:22px;height:22px;background:#c7381f;border-radius:5px;margin:0 auto 4px"></i>작아요</span>'
                    '<span><i style="display:block;width:46px;height:46px;background:#228b5e;border-radius:10px;margin:0 auto 4px"></i>44px 이상</span></div>',
    'safe-area': PHONE % ('<i style="height:9px;width:36px;background:#061b3a;border-radius:0 0 8px 8px;align-self:center"></i>'
                          '<div style="flex:1;margin:5px;border:2px dashed #228b5e;border-radius:6px"></div>'
                          '<i style="height:4px;width:34px;background:#061b3a;border-radius:4px;align-self:center;margin-bottom:4px"></i>'),
    'thumb-zone': PHONE % ('<div style="flex:1;background:linear-gradient(#f6d5cf,#fdf0cf 45%,#d4efdf 75%)"></div>'),
    'ux': '<div class="col" style="align-items:center;gap:6px"><div class="row" style="gap:5px;font-weight:800"><span class="ch">찾기</span>›'
          '<span class="ch">이해</span>›<span class="ch">끝내기</span></div>'
          '<small style="font-size:12.5px;font-weight:800;color:#17603f">☺ 처음부터 끝까지 편했나</small></div>',
    'ui': '<div class="col" style="align-items:center;gap:6px"><div class="row" style="gap:10px">'
          '<button type="button" class="pb" style="padding:7px 14px" data-say="버튼도 화면 요소입니다">버튼</button>'
          '<input type="checkbox" class="tg" checked aria-label="켜고 끄기 견본" />'
          '<button type="button" class="ib" aria-label="메뉴 견본" data-say="메뉴도 화면 요소입니다">☰</button></div>'
          '<small style="font-size:12.5px;font-weight:800;color:#475467">눈에 보이고 손으로 누르는 것 전부</small></div>',
    'usability': '<div class="col" style="gap:7px;font-size:13px;font-weight:800"><div class="row" style="gap:4px"><i class="st on">1</i><i class="ln on"></i>'
                 '<i class="st on">✓</i><span style="margin-left:6px;color:#17603f">바로 끝냄</span></div><div class="row" style="gap:4px">' +
                 '<i class="st" style="width:20px;height:20px;font-size:12.5px;color:#475467">?</i>' * 5 +
                 '<span style="margin-left:6px;color:#b02a14">헤맴</span></div></div>',
    'accessibility': '<div class="row" style="gap:10px"><span class="sw" style="background:#061b3a;color:#fff">가 큰 글자</span>'
                     '<div class="col" style="gap:4px;font-size:12.5px;font-weight:800;align-items:flex-start"><span>◐ 뚜렷한 대비</span>'
                     '<span>⌨ 키보드로 조작</span><span>▣ 그림에 대체 글</span></div></div>',
    'affordance': '<div class="row" style="gap:18px;align-items:flex-end;text-align:center"><div class="col" style="gap:5px;align-items:center">'
                  '<span style="font-size:15px;padding:9px 0">신청하기</span><small style="font-size:12.5px;font-weight:800;color:#b02a14">글자인가?</small></div>'
                  '<div class="col" style="gap:5px;align-items:center"><button type="button" class="pb" style="padding:8px 16px;box-shadow:0 4px 0 #061b3a" '
                  'data-say="생김새가 누르는 것임을 알려 줍니다">신청하기</button>'
                  '<small style="font-size:12.5px;font-weight:800;color:#17603f">누르는 거구나</small></div></div>',
    'ia': '<div class="col" style="align-items:center;gap:0"><span class="ch" style="background:#0b376d;color:#fff;border-color:#0b376d">홈</span>'
          '<i style="width:2px;height:8px;background:#9fb0cc"></i><i style="width:128px;height:2px;background:#9fb0cc"></i>'
          '<div class="row" style="gap:0;width:128px;justify-content:space-between">' + '<i style="width:2px;height:8px;background:#9fb0cc"></i>' * 3 +
          '</div><div class="row" style="gap:6px"><span class="ch">소개</span><span class="ch">강의</span><span class="ch">자료</span></div></div>',
    'user-flow': '<div class="row" style="gap:4px;font-size:13px;font-weight:800"><span class="dg">홈</span>→<span class="dg">상품</span>→'
                 '<span class="dg">결제</span>→<span class="dg" style="background:#e3f4ea;border-color:#8fc9ac;color:#17603f">완료</span></div>',
    'journey': '<svg viewBox="0 0 204 74" width="204" height="74" aria-hidden="true">'
               '<polyline points="25,20 78,40 128,30 178,10" fill="none" stroke="#9fb0cc" stroke-width="3" stroke-linecap="round" stroke-linejoin="round"/>'
               '<circle cx="25" cy="20" r="6" fill="#0b376d"/><circle cx="78" cy="40" r="6" fill="#c7381f"/><circle cx="128" cy="30" r="6" fill="#0b376d"/>'
               '<circle cx="178" cy="10" r="6" fill="#228b5e"/>'
               '<text x="25" y="68" font-size="12.5" font-weight="800" fill="#172033" text-anchor="middle">알게 됨</text>'
               '<text x="78" y="68" font-size="12.5" font-weight="800" fill="#b02a14" text-anchor="middle">비교 ☹</text>'
               '<text x="128" y="68" font-size="12.5" font-weight="800" fill="#172033" text-anchor="middle">주문</text>'
               '<text x="178" y="68" font-size="12.5" font-weight="800" fill="#17603f" text-anchor="middle">재방문 ☺</text></svg>',
    'persona': '<div class="row" style="gap:10px"><i class="av" style="background:#0b376d;width:46px;height:46px;font-size:22px;flex:none">☺</i>'
               '<div class="col" style="gap:1px;font-size:13px;align-items:flex-start"><b style="color:var(--navy);font-size:14px">김영희 (가상) · 58세</b>'
               '<span>목표: 가게 홍보글 쓰기</span><span>걱정: 어려운 용어</span></div></div>',
    'prototype': '<div class="row" style="gap:6px;font-weight:900"><div class="col" style="width:72px;border:2px solid #061b3a;border-radius:8px;padding:5px;gap:4px;'
                 'background:#fff;align-items:center">' + bx('height:8px;align-self:stretch') + bx('height:8px;align-self:stretch') +
                 '<button type="button" class="pb" style="padding:3px 10px;font-size:12.5px" data-say="다음 화면으로 넘어갑니다">예약</button></div>→'
                 '<div class="col" style="width:72px;border:2px solid #061b3a;border-radius:8px;padding:5px;gap:4px;background:#fff;align-items:center">'
                 '<i class="st on" style="width:24px;height:24px;font-size:13px">✓</i><small style="font-size:12.5px;font-weight:800">예약 완료</small></div></div>',
    'onboarding': '<div class="col" style="width:160px;background:#fff;border:1px solid #cfd6e4;border-radius:10px;padding:8px;gap:5px">' +
                  bx('height:24px;background:#dfe6f3') + '<b style="font-size:13px;color:var(--navy);text-align:center">1. 사진을 올리세요</b>'
                  '<div class="row" style="gap:5px"><i style="width:8px;height:8px;border-radius:50%;background:#0b376d"></i>' +
                  '<i style="width:8px;height:8px;border-radius:50%;background:#cfd6e4"></i>' * 2 +
                  '<span class="sp"></span><small style="font-size:12.5px;font-weight:800;color:#475467">건너뛰기</small></div></div>',
    'microcopy': '<div class="row" style="gap:6px;font-weight:900"><span class="pb line" style="padding:7px 12px;color:#475467"><s>확인</s></span>→'
                 '<button type="button" class="pb" style="padding:7px 12px" data-say="누르면 일어날 일을 그대로 썼습니다">예약 확정하기</button></div>',
    'cognitive-load': '<div class="row w" style="gap:14px;align-items:flex-end"><div class="col" style="flex:1;gap:5px;align-items:center">'
                      '<div class="g3 w" style="gap:3px">' + bx('height:9px;background:#e0a79c') * 12 + '</div>'
                      '<small style="font-size:12.5px;font-weight:800;color:#b02a14">많으면 힘듦</small></div>'
                      '<div class="col" style="flex:1;gap:5px;align-items:center">' + bx('height:12px;align-self:stretch;background:#8fc9ac') * 3 +
                      '<small style="font-size:12.5px;font-weight:800;color:#17603f">묶으면 쉬움</small></div></div>',
    'design-system': '<div class="col" style="align-items:center;gap:7px"><div class="row" style="gap:10px"><div class="row" style="gap:3px">' +
                     ''.join('<i style="width:20px;height:20px;border-radius:6px;background:%s"></i>' % c for c in ('#061b3a', '#0b376d', '#c9922e')) +
                     '</div><b style="font-size:21px;color:var(--navy);line-height:1">가<span style="font-size:14px">가</span></b>'
                     '<span class="pb" style="padding:5px 12px;font-size:13px">버튼</span></div>'
                     '<small style="font-size:12.5px;font-weight:800;color:#475467">색 · 글자 · 부품 규칙 한 벌</small></div>',
    'ab-test': '<div class="col w" style="gap:6px;font-size:13px;font-weight:800"><div class="row"><span class="pb line" style="padding:4px 0;font-size:13px;'
               'width:88px;justify-content:center;flex:none">A 신청</span><i style="height:10px;width:20%;background:#9fb0cc;border-radius:5px"></i>3%</div>'
               '<div class="row"><span class="pb" style="padding:4px 0;font-size:13px;width:88px;justify-content:center;flex:none">B 무료 신청</span>'
               '<i style="height:10px;width:34%;background:#228b5e;border-radius:5px"></i><span style="color:#17603f">5% ✓</span></div></div>',
    'conversion': '<div class="col w" style="gap:3px;align-items:center;font-size:12.5px;font-weight:800;text-align:center">'
                  '<i style="width:100%;padding:3px 0;border-radius:5px;background:#0b376d;color:#fff">방문 100명</i>'
                  '<i style="width:64%;padding:3px 0;border-radius:5px;background:#33507f;color:#fff">살펴봄 30명</i>'
                  '<i style="width:36%;padding:3px 0;border-radius:5px;background:#f3cf7d;color:#061b3a">신청 3명</i></div>',
    'heuristic': '<div class="col" style="gap:5px;font-size:13.5px;font-weight:700;align-items:flex-start">'
                 '<span><b class="bdg" style="background:#e3f4ea;color:#17603f">통과</b> 상태 보여 주기</span>'
                 '<span><b class="bdg" style="background:#fdebd3;color:#8a4b08">주의</b> 일관성</span>'
                 '<span><b class="bdg" style="background:#fbe1dc;color:#b02a14">문제</b> 실수 막기</span></div>',
    'token': '<div class="col" style="gap:6px;font-size:13px;align-items:flex-start">' + ''.join(
        '<span class="row" style="gap:6px"><i style="width:18px;height:18px;border-radius:5px;background:%s;flex:none"></i>'
        '<code style="font-size:13px;font-weight:700;color:#061b3a">%s</code><small style="font-size:12.5px;color:#475467">= %s</small></span>' % (c, n, c.upper())
        for c, n in (('#0b376d', '--color-primary'), ('#c9922e', '--color-accent'))) + '</div>',
    'icon': '<div class="row" style="gap:18px;text-align:center">' + ''.join(
        '<span class="col" style="gap:0;align-items:center"><i style="font-size:24px;line-height:1.2;color:#0b376d">%s</i>'
        '<small style="font-size:12.5px;font-weight:800">%s</small></span>' % p for p in (('⌂', '홈'), ('⌕', '검색'), ('☰', '메뉴'))) + '</div>',
    'breakpoint': '<div class="col" style="align-items:center;gap:5px"><div class="row" style="align-items:flex-end;gap:8px">' +
                  '<i style="align-self:stretch;border-left:2px dashed #c7381f"></i>'.join(
                      '<div class="col" style="gap:3px;align-items:center"><div class="row" style="width:%dpx;height:34px;gap:2px;border:2px solid #061b3a;'
                      'border-radius:5px;padding:3px;background:#fff">%s</div><small style="font-size:12.5px;font-weight:800">%s</small></div>'
                      % (w, bx('flex:1;height:100%') * n, t) for w, n, t in ((24, 1, '폰'), (46, 2, '태블릿'), (70, 3, 'PC'))) +
                  '</div><small style="font-size:12.5px;font-weight:800;color:#b02a14">┆ 경계선 640px · 1024px</small></div>',
    'above-fold': '<div class="row" style="gap:8px"><div class="col" style="width:80px;height:86px;border:3px solid #061b3a;border-radius:10px;padding:5px;gap:3px;'
                  'background:#fff;overflow:hidden">' + bx('height:9px;background:#0b376d') + bx('height:6px;width:70%') +
                  '<i class="pill" style="padding:1px 8px">신청</i><i style="border-top:2px dashed #c7381f;margin:2px -5px"></i>' + bx('height:6px') * 2 +
                  '</div><small style="font-size:12.5px;font-weight:800;color:#b02a14;text-align:left;align-self:flex-end;margin-bottom:4px">← 여기까지<br />첫 화면</small></div>',
    'mega-menu': '<div class="col w" style="gap:0"><div class="row bar" style="border-radius:10px 10px 0 0;padding:5px 10px;gap:12px">'
                 '<span class="mi" style="color:#0b376d;border-bottom:2px solid #c9922e">강의 ▾</span><span class="mi">자료</span><span class="mi">소개</span></div>'
                 '<div class="g3" style="background:#fff;border:1px solid #cfd6e4;border-top:0;border-radius:0 0 10px 10px;padding:7px 10px;font-size:12.5px;'
                 'box-shadow:0 8px 16px rgba(6,27,58,.12)">' + ''.join(
                     '<div class="col" style="gap:1px"><b style="color:var(--navy)">%s</b><span>%s</span></div>' % p
                     for p in (('입문', '기초·실습'), ('업종', '가게·사무'), ('도구', '문서·영상'))) + '</div></div>',
    'anchor': '<div class="row w" style="align-items:flex-start;gap:12px"><div class="col" style="gap:3px;font-size:13px;font-weight:800;color:#0b376d;flex:none">'
              '<u>1. 소개</u><u style="background:#fdf3dc">2. 일정 ↓</u><u>3. 신청</u></div><div class="col" style="flex:1;gap:5px">' + bx('height:8px') +
              '<b style="font-size:13px;color:var(--navy);border-left:3px solid #c9922e;padding-left:6px">2. 일정</b>' + bx('height:8px') + bx('height:8px;width:70%') +
              '</div></div>',
    'back-to-top': '<div class="w col" style="position:relative;height:66px;background:#eef2f8;border-radius:10px;padding:9px;gap:6px">' +
                   bx('height:8px;width:70%') + bx('height:8px;width:60%') + bx('height:8px;width:66%') +
                   '<button type="button" aria-label="맨 위로 견본" data-say="페이지 맨 위로 올라갑니다" style="position:absolute;right:8px;bottom:8px;width:40px;'
                   'height:40px;border-radius:50%;border:0;background:#0b376d;color:#fff;font-weight:900;font-size:18px;box-shadow:0 6px 14px rgba(6,27,58,.3)">↑</button></div>',
    'parallax': '<div class="w" style="position:relative;height:72px;border-radius:10px;overflow:hidden;background:linear-gradient(#b9d3f0,#e6edf7)">'
                '<span style="position:absolute;left:9px;top:7px;font-size:12.5px;font-weight:800;color:#0b376d">배경 ↑ 천천히</span>'
                '<div style="position:absolute;left:30%;right:8px;bottom:7px;background:#fff;border-radius:8px;padding:5px 9px;font-size:12.5px;font-weight:800;'
                'box-shadow:0 6px 14px rgba(6,27,58,.2)">앞 내용 ⇈ 빨리</div></div>',
    'infinite-scroll': '<div class="w col" tabindex="0" aria-label="아래로 내려 보는 견본" style="height:78px;overflow:auto;gap:4px;font-size:12.5px;font-weight:800">' +
                       ''.join('<span class="dg" style="flex:none">글 %d</span>' % n for n in range(1, 7)) +
                       '<span style="flex:none;text-align:center;color:#475467">⟳ 다음 글 불러오는 중…</span></div>',
    'lazy-load': '<div class="col" style="align-items:center;gap:6px"><div class="row">' +
                 '<i style="width:60px;height:40px;border-radius:8px;background:linear-gradient(135deg,#5f86c9,#7fd1ae)"></i>' * 2 +
                 '<i style="width:60px;height:40px;border-radius:8px;border:2px dashed #9fb0cc;display:grid;place-items:center;font-size:12.5px;font-weight:800;'
                 'color:#475467">자리만</i></div><small style="font-size:12.5px;font-weight:800;color:#475467">보일 때가 되면 불러옵니다</small></div>',
    'reduced-motion': '<div class="col" style="align-items:center;gap:6px"><label class="row" style="font-weight:800;font-size:15px;cursor:pointer">'
                      '<input type="checkbox" class="tg" checked />동작 줄이기</label>'
                      '<small style="font-size:12.5px;font-weight:800;color:#475467">켜면 움직이는 효과를 멈춥니다</small></div>',
    'pull-refresh': '<div class="col" style="width:150px;height:86px;border:3px solid #061b3a;border-radius:12px;background:#fff;overflow:hidden;gap:5px;padding:0 6px">'
                    '<span style="text-align:center;font-size:12.5px;font-weight:800;color:#0b376d;background:#eef2f8;margin:0 -6px;padding:6px 0">↓ 놓으면 새로고침</span>' +
                    bx('height:10px') * 3 + '</div>',
    'swipe': '<div class="w" style="position:relative;height:42px;max-width:220px;border-radius:8px;overflow:hidden;background:#c7381f">'
             '<span style="position:absolute;right:11px;top:11px;color:#fff;font-size:13px;font-weight:900">삭제</span>'
             '<span class="dg" style="position:absolute;inset:0 54px 0 0;display:flex;align-items:center;font-size:13.5px;font-weight:700;border-radius:8px 0 0 8px">'
             '← 밀어서 지우기</span></div>',
    'pwa': '<div class="row" style="gap:12px"><div style="display:grid;grid-template-columns:repeat(2,30px);gap:6px">' + bx('height:30px;border-radius:8px') * 3 +
           '<i style="height:30px;border-radius:8px;background:#0b376d;color:#fff;display:grid;place-items:center;font-size:12.5px;font-weight:900">앱</i></div>'
           '<span class="pb" style="padding:7px 12px;font-size:13px">＋ 홈 화면에 추가</span></div>',
}
