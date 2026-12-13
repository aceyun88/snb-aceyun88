# 디자인 스타일 용어 사전의 미니 견본(HTML 조각) — slug 로 style_data 의 용어와 짝을 짓는다
"""견본은 그림 파일이 아니라 인라인 style 만 쓴 HTML 조각이다.

    · 클래스·외부 이미지·외부 글꼴을 쓰지 않는다. 그림은 CSS 와 인라인 SVG 로만 그린다.
    · 바깥 상자는 box() 가 만든다(너비 100%, 높이 112px, 둥근 모서리 12px).
    · 글자는 13px 이상, 배경과 명도 대비를 확보한다.
"""

W = 'width:100%;height:112px;border-radius:12px;overflow:hidden;display:grid;place-items:center;'
SANS = 'font-family:sans-serif;'
SERIF = 'font-family:serif;'


def box(style, inner):
    return '<div style="' + W + style + '">' + inner + '</div>'


DEMOS = {
    # ── 화면 스타일
    'minimal': box(
        'background:#ffffff;border:1px solid #e5e7eb;' + SANS,
        '<div style="text-align:center"><b style="display:block;font-size:18px;color:#111111;letter-spacing:1px">제목</b>'
        '<span style="display:inline-block;margin-top:12px;font-size:13px;color:#111111;border-bottom:1px solid #111111;padding-bottom:2px">버튼</span></div>'),
    'flat': box(
        'background:#2ec4b6;' + SANS,
        '<div style="display:flex;gap:10px;align-items:center"><span style="width:34px;height:34px;background:#ffd166;border-radius:50%"></span>'
        '<b style="font-size:17px;color:#0b3b36">제목</b>'
        '<span style="background:#ef476f;color:#ffffff;font-size:14px;font-weight:700;padding:8px 14px;border-radius:4px">버튼</span></div>'),
    'material': box(
        'background:#eceff1;' + SANS,
        '<div style="background:#ffffff;border-radius:8px;box-shadow:0 2px 6px rgba(0,0,0,.28);padding:12px 16px;display:flex;gap:14px;align-items:center">'
        '<b style="font-size:16px;color:#212121">제목</b>'
        '<span style="background:#1565c0;color:#ffffff;font-size:13px;font-weight:700;padding:7px 14px;border-radius:4px;box-shadow:0 2px 4px rgba(0,0,0,.3)">버튼</span></div>'),
    'glassmorphism': box(
        'background:linear-gradient(135deg,#6d28d9,#2563eb 60%,#be185d);' + SANS,
        '<div style="background:rgba(255,255,255,.2);backdrop-filter:blur(8px);border:1px solid rgba(255,255,255,.65);border-radius:16px;padding:12px 18px;display:flex;gap:14px;align-items:center">'
        '<b style="font-size:16px;color:#ffffff">제목</b>'
        '<span style="background:rgba(255,255,255,.28);border:1px solid rgba(255,255,255,.7);color:#ffffff;font-size:13px;font-weight:700;padding:6px 14px;border-radius:999px">버튼</span></div>'),
    'neumorphism': box(
        'background:#e0e5ec;' + SANS,
        '<div style="display:flex;gap:18px;align-items:center">'
        '<span style="background:#e0e5ec;color:#334155;font-size:15px;font-weight:700;padding:12px 20px;border-radius:14px;box-shadow:6px 6px 12px #a3b1c6,-6px -6px 12px #ffffff">제목</span>'
        '<span style="background:#e0e5ec;color:#334155;font-size:14px;font-weight:700;padding:12px 18px;border-radius:14px;box-shadow:inset 5px 5px 10px #a3b1c6,inset -5px -5px 10px #ffffff">버튼</span></div>'),
    'neo-brutalism': box(
        'background:#ffe14d;' + SANS,
        '<div style="display:flex;gap:14px;align-items:center">'
        '<b style="background:#ffffff;color:#111111;font-size:16px;padding:10px 14px;border:3px solid #111111;box-shadow:5px 5px 0 #111111">제목</b>'
        '<b style="background:#ff7ac0;color:#111111;font-size:14px;padding:10px 14px;border:3px solid #111111;box-shadow:5px 5px 0 #111111">버튼</b></div>'),
    'skeuomorphism': box(
        'background:linear-gradient(90deg,#8a5a33,#a8733f 30%,#8a5a33 60%,#9c6a3a);' + SERIF,
        '<div style="display:flex;gap:14px;align-items:center">'
        '<span style="background:repeating-linear-gradient(#fffbea 0 17px,#c9d6e8 17px 18px);color:#3b2a1a;font-size:15px;font-weight:700;padding:10px 16px;border-radius:3px;box-shadow:2px 4px 8px rgba(0,0,0,.45)">제목</span>'
        '<span style="background:linear-gradient(#ffffff,#d9d9d9 48%,#b9b9b9 52%,#e6e6e6);color:#222222;font-size:14px;font-weight:700;padding:9px 18px;border-radius:999px;border:1px solid #6b6b6b;box-shadow:0 3px 5px rgba(0,0,0,.5),inset 0 1px 0 #ffffff">버튼</span></div>'),
    'claymorphism': box(
        'background:#e0e7ff;' + SANS,
        '<div style="display:flex;gap:16px;align-items:center">'
        '<b style="background:#a5b4fc;color:#1e1b4b;font-size:16px;padding:14px 20px;border-radius:26px;box-shadow:inset 4px 4px 8px rgba(255,255,255,.75),inset -5px -5px 9px rgba(49,46,129,.22),0 10px 16px rgba(99,102,241,.35)">제목</b>'
        '<b style="background:#fda4af;color:#4c0519;font-size:14px;padding:12px 18px;border-radius:24px;box-shadow:inset 4px 4px 8px rgba(255,255,255,.75),inset -5px -5px 9px rgba(136,19,55,.2),0 10px 16px rgba(244,63,94,.3)">버튼</b></div>'),
    'bento': box(
        'background:#f1f5f9;' + SANS,
        '<div style="display:grid;grid-template-columns:96px 54px 54px;grid-template-rows:40px 40px;gap:6px">'
        '<b style="grid-row:1 / 3;background:#1e293b;color:#ffffff;border-radius:12px;display:grid;place-items:center;font-size:16px">제목</b>'
        '<span style="grid-column:2 / 4;background:#bfdbfe;color:#1e3a8a;border-radius:12px;display:grid;place-items:center;font-size:13px;font-weight:700">기능</span>'
        '<span style="background:#fde68a;color:#713f12;border-radius:12px;display:grid;place-items:center;font-size:13px;font-weight:700">12</span>'
        '<span style="background:#bbf7d0;color:#14532d;border-radius:12px;display:grid;place-items:center;font-size:13px;font-weight:700">칸</span></div>'),
    'dark-mode': box(
        'background:#0f172a;' + SANS,
        '<div style="background:#1e293b;border:1px solid #334155;border-radius:12px;padding:12px 16px;display:flex;gap:14px;align-items:center">'
        '<b style="font-size:16px;color:#e2e8f0">제목</b>'
        '<span style="background:#5eead4;color:#0f172a;font-size:13px;font-weight:700;padding:7px 14px;border-radius:8px">버튼</span></div>'),
    'mesh-gradient': box(
        'background:radial-gradient(circle at 15% 20%,#f472b6 0,transparent 45%),radial-gradient(circle at 85% 15%,#fb923c 0,transparent 45%),radial-gradient(circle at 60% 95%,#38bdf8 0,transparent 50%),#6d28d9;' + SANS,
        '<b style="font-size:20px;color:#ffffff;background:rgba(30,10,60,.45);padding:8px 18px;border-radius:10px">제목</b>'),
    # ── 시대·문화 느낌
    'retro': box(
        'background:repeating-linear-gradient(180deg,#e9a23b 0 16px,#d9642b 16px 32px,#8c3b1c 32px 48px,#f3d9a4 48px 64px);' + SANS,
        '<b style="background:#f8ecd0;color:#5a2d0c;font-size:20px;padding:8px 24px;border-radius:999px;border:3px solid #5a2d0c;letter-spacing:2px">제목</b>'),
    'newtro': box(
        'background:#f7ecd0;' + SANS,
        '<div style="display:flex;gap:12px;align-items:center">'
        '<b style="color:#c1121f;font-size:24px;font-weight:900;border:3px double #c1121f;padding:4px 12px;background:#fffdf5">제목</b>'
        '<b style="background:#1b6b3a;color:#fffdf5;font-size:14px;padding:12px 10px;border-radius:50%;transform:rotate(-12deg)">버튼</b></div>'),
    'y2k': box(
        'background:linear-gradient(135deg,#ff9bd5,#b8a4ff 50%,#8ee3ff);' + SANS,
        '<div style="display:flex;gap:10px;align-items:center">'
        '<svg width="26" height="26" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 0l3 9 9 3-9 3-3 9-3-9-9-3 9-3z" fill="#ffffff"/></svg>'
        '<b style="background:linear-gradient(#ffffff,#c3cad6 55%,#eef1f6);color:#3b1d6e;font-size:19px;padding:8px 22px;border-radius:999px;border:2px solid #ffffff;box-shadow:0 4px 10px rgba(80,40,160,.35)">제목</b>'
        '<svg width="18" height="18" viewBox="0 0 24 24" aria-hidden="true"><path d="M12 0l3 9 9 3-9 3-3 9-3-9-9-3 9-3z" fill="#ffffff"/></svg></div>'),
    'swiss': box(
        'background:#ffffff;border:1px solid #e5e7eb;' + SANS,
        '<div style="width:84%;display:grid;grid-template-columns:10px 1fr;gap:12px;align-items:stretch">'
        '<span style="background:#e10600"></span>'
        '<div><b style="display:block;font-size:26px;line-height:1.1;color:#111111">제목</b>'
        '<span style="display:block;margin-top:6px;font-size:13px;color:#111111">격자에 맞춘 왼쪽 정렬</span></div></div>'),
    'art-deco': box(
        'background:#14213d;' + SERIF,
        '<div style="border:1px solid #d4af37;outline:1px solid #d4af37;outline-offset:4px;padding:8px 22px;text-align:center">'
        '<svg width="56" height="16" viewBox="0 0 56 16" aria-hidden="true"><path d="M28 16L4 2M28 16L16 0M28 16L28 0M28 16L40 0M28 16L52 2" stroke="#d4af37" stroke-width="1.5" fill="none"/></svg>'
        '<b style="display:block;font-size:18px;color:#f1d98a;letter-spacing:6px">제 목</b></div>'),
    'bauhaus': box(
        'background:#f4f0e6;' + SANS,
        '<div style="display:flex;gap:12px;align-items:center">'
        '<span style="width:42px;height:42px;border-radius:50%;background:#d62828"></span>'
        '<span style="width:42px;height:42px;background:#1d3fa3"></span>'
        '<svg width="46" height="42" viewBox="0 0 46 42" aria-hidden="true"><polygon points="23,0 46,42 0,42" fill="#f6bd16"/></svg>'
        '<b style="font-size:18px;color:#111111;border-left:4px solid #111111;padding-left:10px">제목</b></div>'),
    'memphis': box(
        'background:#ffd6e0;' + SANS,
        '<div style="position:relative;width:100%;height:100%;display:grid;place-items:center">'
        '<svg width="240" height="112" viewBox="0 0 240 112" aria-hidden="true" style="position:absolute;left:50%;top:0;margin-left:-120px">'
        '<path d="M8 22q8 -12 16 0t16 0t16 0" stroke="#111111" stroke-width="3" fill="none"/>'
        '<polygon points="200,14 222,44 178,44" fill="#3dd6c4"/>'
        '<circle cx="30" cy="84" r="12" fill="#ffd60a"/>'
        '<circle cx="186" cy="80" r="3" fill="#111111"/><circle cx="198" cy="80" r="3" fill="#111111"/><circle cx="210" cy="80" r="3" fill="#111111"/>'
        '<circle cx="186" cy="92" r="3" fill="#111111"/><circle cx="198" cy="92" r="3" fill="#111111"/><circle cx="210" cy="92" r="3" fill="#111111"/>'
        '<path d="M70 96l10 -10l10 10l10 -10l10 10" stroke="#5b5bd6" stroke-width="3" fill="none"/></svg>'
        '<b style="position:relative;background:#ffffff;color:#111111;font-size:18px;padding:8px 18px;border:2px solid #111111">제목</b></div>'),
    'vintage': box(
        'background:radial-gradient(circle at 50% 40%,#f1e3bf,#d9c08f);' + SERIF,
        '<div style="border:3px double #6b4423;padding:8px 22px;text-align:center">'
        '<span style="display:block;font-size:13px;color:#4a2f18;letter-spacing:3px">SINCE 1975</span>'
        '<b style="display:block;font-size:19px;color:#4a2f18">제목</b></div>'),
    'cyberpunk': box(
        'background:linear-gradient(180deg,#0a0a14,#1a0b2e);font-family:monospace;',
        '<div style="display:flex;gap:14px;align-items:center">'
        '<b style="font-size:22px;color:#ff4fd8;text-shadow:0 0 8px #ff2bd6,2px 0 0 #00e5ff;letter-spacing:2px">제목</b>'
        '<span style="font-size:14px;font-weight:700;color:#7df9ff;border:1px solid #00e5ff;padding:6px 14px;box-shadow:0 0 10px #00e5ff;transform:skewX(-12deg)">버튼</span></div>'),
    'kitsch': box(
        'background:radial-gradient(#ff4d6d 3px,transparent 4px) 0 0 / 18px 18px,#ffe600;' + SANS,
        '<div style="display:flex;gap:6px;align-items:center">'
        '<b style="background:#ff2d95;color:#ffffff;font-size:20px;padding:6px 14px;border:3px solid #ffffff;border-radius:14px;transform:rotate(-6deg);box-shadow:3px 3px 0 #1d4ed8">제목</b>'
        '<b style="background:#00c2a8;color:#111111;font-size:14px;padding:12px 8px;border-radius:50%;border:3px dashed #111111;transform:rotate(10deg);font-family:serif">버튼</b></div>'),
    'korean-traditional': box(
        'background:#f3ead7;' + SERIF,
        '<div style="display:flex;gap:14px;align-items:center">'
        '<span style="display:grid;grid-template-rows:repeat(5,9px);width:12px">'
        '<i style="background:#1f4e9c"></i><i style="background:#c1272d"></i><i style="background:#e5b800"></i><i style="background:#ffffff"></i><i style="background:#1a1a1a"></i></span>'
        '<b style="font-size:24px;color:#1a1a1a;letter-spacing:4px">제목</b>'
        '<b style="background:#b3261e;color:#fff8ec;font-size:13px;padding:4px 5px;border-radius:3px;line-height:1.15">인<br/>장</b></div>'),
    # ── 분위기
    'luxury': box(
        'background:#111111;' + SERIF,
        '<div style="border:1px solid #c9a961;padding:10px 30px;text-align:center">'
        '<b style="display:block;font-size:18px;font-weight:400;color:#e8d9a8;letter-spacing:8px">제 목</b>'
        '<span style="display:block;margin-top:4px;font-size:13px;color:#e8d9a8;letter-spacing:3px">PREMIUM</span></div>'),
    'friendly': box(
        'background:#ffe8d6;' + SANS,
        '<div style="display:flex;gap:12px;align-items:center;background:#ffffff;border-radius:22px;padding:10px 18px">'
        '<svg width="34" height="34" viewBox="0 0 34 34" aria-hidden="true"><circle cx="17" cy="17" r="16" fill="#ffc93c"/><circle cx="11.5" cy="14" r="2" fill="#5a3410"/><circle cx="22.5" cy="14" r="2" fill="#5a3410"/><path d="M10 20q7 7 14 0" stroke="#5a3410" stroke-width="2" fill="none" stroke-linecap="round"/></svg>'
        '<b style="font-size:16px;color:#7a3e12">어서 오세요!</b></div>'),
    'trust': box(
        'background:#ffffff;border:1px solid #cbd5e1;' + SANS,
        '<div style="width:86%"><b style="display:block;background:#0b2a5b;color:#ffffff;font-size:15px;padding:6px 12px">제목</b>'
        '<div style="display:flex;gap:18px;padding:8px 12px;border:1px solid #cbd5e1;border-top:0">'
        '<b style="font-size:19px;color:#0b2a5b">98%</b><b style="font-size:19px;color:#0b2a5b">1,280</b>'
        '<span style="font-size:13px;color:#334155;align-self:center">근거 수치</span></div></div>'),
    'energetic': box(
        'background:linear-gradient(115deg,#ff5a00 0 55%,#ffcc00 55% 100%);' + SANS,
        '<div style="display:flex;gap:12px;align-items:center;transform:skewX(-10deg)">'
        '<b style="font-size:26px;font-weight:900;font-style:italic;color:#111111">제목!</b>'
        '<b style="background:#111111;color:#ffcc00;font-size:14px;padding:8px 14px">버튼</b></div>'),
    'calm': box(
        'background:#e7edf0;' + SANS,
        '<div style="text-align:center"><span style="display:block;font-size:17px;color:#3f5563;letter-spacing:2px">제목</span>'
        '<i style="display:block;width:60px;height:1px;background:#3f5563;margin:9px auto"></i>'
        '<span style="display:inline-block;background:#4a6572;color:#ffffff;font-size:13px;padding:6px 16px;border-radius:999px">버튼</span></div>'),
    'tech': box(
        'background:linear-gradient(rgba(99,102,241,.22) 1px,transparent 1px) 0 0 / 100% 16px,linear-gradient(90deg,rgba(99,102,241,.22) 1px,transparent 1px) 0 0 / 16px 100%,#0b1026;' + SANS,
        '<div style="display:flex;gap:14px;align-items:center">'
        '<b style="font-size:20px;color:#e0e7ff;letter-spacing:1px">제목</b>'
        '<span style="background:linear-gradient(90deg,#2563eb,#7c3aed);color:#ffffff;font-size:13px;font-weight:700;padding:7px 14px;border-radius:6px;box-shadow:0 0 12px rgba(99,102,241,.8)">버튼</span></div>'),
    'eco': box(
        'background:#eef3e2;' + SANS,
        '<div style="display:flex;gap:10px;align-items:center">'
        '<svg width="36" height="36" viewBox="0 0 36 36" aria-hidden="true"><path d="M6 30C6 12 18 4 32 4C32 20 22 30 6 30Z" fill="#5a8f3c"/><path d="M6 30L24 12" stroke="#eef3e2" stroke-width="2" fill="none"/></svg>'
        '<b style="font-size:18px;color:#2f4a1f">제목</b>'
        '<span style="background:#8b5e34;color:#ffffff;font-size:13px;font-weight:700;padding:6px 14px;border-radius:999px">버튼</span></div>'),
    'cute': box(
        'background:#ffe3ef;' + SANS,
        '<div style="display:flex;gap:10px;align-items:center">'
        '<svg width="44" height="40" viewBox="0 0 44 40" aria-hidden="true"><circle cx="9" cy="8" r="7" fill="#ffffff"/><circle cx="35" cy="8" r="7" fill="#ffffff"/><circle cx="22" cy="22" r="17" fill="#ffffff"/>'
        '<circle cx="16" cy="20" r="2" fill="#3b2a2a"/><circle cx="28" cy="20" r="2" fill="#3b2a2a"/><circle cx="11" cy="26" r="3" fill="#ffb3c7"/><circle cx="33" cy="26" r="3" fill="#ffb3c7"/>'
        '<path d="M19 26q3 3 6 0" stroke="#3b2a2a" stroke-width="1.5" fill="none" stroke-linecap="round"/></svg>'
        '<b style="font-size:18px;color:#a3245e">제목 ♥</b></div>'),
    # ── 그림·사진 스타일
    'flat-illust': box(
        'background:#e0f2fe;' + SANS,
        '<div style="display:flex;gap:12px;align-items:center">'
        '<svg width="96" height="84" viewBox="0 0 96 84" aria-hidden="true"><circle cx="78" cy="16" r="10" fill="#fbbf24"/><rect x="6" y="54" width="84" height="8" fill="#0f766e"/>'
        '<circle cx="34" cy="20" r="10" fill="#f4a988"/><path d="M18 54C18 38 24 32 34 32C44 32 50 38 50 54Z" fill="#2563eb"/><rect x="52" y="38" width="26" height="16" fill="#1e293b"/><rect x="60" y="62" width="6" height="18" fill="#0f766e"/><rect x="22" y="62" width="6" height="18" fill="#0f766e"/></svg>'
        '<b style="font-size:14px;color:#0c4a6e">단색 면</b></div>'),
    'isometric': box(
        'background:#eef2ff;' + SANS,
        '<div style="display:flex;gap:12px;align-items:center">'
        '<svg width="110" height="84" viewBox="0 0 110 84" aria-hidden="true"><polygon points="34,12 62,28 34,44 6,28" fill="#a5b4fc"/><polygon points="6,28 34,44 34,76 6,60" fill="#6366f1"/><polygon points="62,28 34,44 34,76 62,60" fill="#4338ca"/>'
        '<polygon points="84,38 104,49 84,60 64,49" fill="#fde68a"/><polygon points="64,49 84,60 84,78 64,67" fill="#f59e0b"/><polygon points="104,49 84,60 84,78 104,67" fill="#d97706"/></svg>'
        '<b style="font-size:14px;color:#312e81">비스듬한 입체</b></div>'),
    'hand-drawn': box(
        'background:#fffdf5;border:1px solid #e7e0c8;font-family:cursive;',
        '<div style="display:flex;gap:12px;align-items:center">'
        '<svg width="76" height="70" viewBox="0 0 76 70" aria-hidden="true"><path d="M14 26C13 40 15 54 22 60C32 63 44 62 50 59C56 50 57 38 56 25C42 23 28 24 14 26Z" fill="#fde2b8" stroke="#222222" stroke-width="2.2" stroke-linejoin="round"/>'
        '<path d="M56 32C68 30 70 46 55 48" stroke="#222222" stroke-width="2.2" fill="none" stroke-linecap="round"/><path d="M26 16C22 10 30 8 27 2M38 17C34 11 42 9 39 3" stroke="#222222" stroke-width="2" fill="none" stroke-linecap="round"/></svg>'
        '<b style="font-size:19px;color:#222222;transform:rotate(-3deg)">제목</b></div>'),
    'line-art': box(
        'background:#f8fafc;border:1px solid #e2e8f0;' + SANS,
        '<div style="display:flex;gap:14px;align-items:center">'
        '<svg width="84" height="70" viewBox="0 0 84 70" aria-hidden="true" fill="none" stroke="#0f172a" stroke-width="2" stroke-linecap="round" stroke-linejoin="round">'
        '<circle cx="22" cy="18" r="9"/><path d="M6 62C6 44 12 34 22 34C32 34 38 44 38 62"/><rect x="50" y="26" width="28" height="36" rx="3"/><line x1="56" y1="36" x2="72" y2="36"/><line x1="56" y1="44" x2="72" y2="44"/><line x1="56" y1="52" x2="66" y2="52"/></svg>'
        '<b style="font-size:14px;font-weight:400;color:#0f172a;border-bottom:2px solid #0f172a">선으로만</b></div>'),
    '3d-character': box(
        'background:#dbeafe;' + SANS,
        '<div style="display:flex;gap:14px;align-items:center">'
        '<div style="position:relative;width:70px;height:78px">'
        '<span style="position:absolute;left:8px;bottom:0;width:54px;height:10px;border-radius:50%;background:rgba(30,64,175,.25);filter:blur(3px)"></span>'
        '<span style="position:absolute;left:17px;top:44px;width:36px;height:30px;border-radius:14px 14px 12px 12px;background:radial-gradient(circle at 35% 25%,#93c5fd,#2563eb 70%)"></span>'
        '<span style="position:absolute;left:10px;top:0;width:50px;height:50px;border-radius:50%;background:radial-gradient(circle at 35% 28%,#fff1e0,#f6c29a 55%,#d99468)"></span>'
        '<span style="position:absolute;left:25px;top:22px;width:6px;height:8px;border-radius:50%;background:#2b1b12"></span>'
        '<span style="position:absolute;left:40px;top:22px;width:6px;height:8px;border-radius:50%;background:#2b1b12"></span></div>'
        '<b style="font-size:14px;color:#1e3a8a">통통한 입체</b></div>'),
    'watercolor': box(
        'background:#fffaf5;border:1px solid #f0e6da;' + SERIF,
        '<div style="position:relative;width:100%;height:100%;display:grid;place-items:center">'
        '<span style="position:absolute;left:14%;top:14px;width:90px;height:70px;border-radius:50%;background:#f9a8d4;opacity:.7;filter:blur(10px)"></span>'
        '<span style="position:absolute;left:38%;top:34px;width:90px;height:60px;border-radius:50%;background:#86efac;opacity:.65;filter:blur(10px)"></span>'
        '<span style="position:absolute;left:58%;top:10px;width:70px;height:60px;border-radius:50%;background:#93c5fd;opacity:.65;filter:blur(10px)"></span>'
        '<b style="position:relative;font-size:19px;color:#3b2f2f;background:rgba(255,250,245,.8);padding:4px 14px;border-radius:8px">제목</b></div>'),
    'pictogram': box(
        'background:#1d4ed8;' + SANS,
        '<div style="display:flex;gap:16px;align-items:center">'
        '<svg width="120" height="64" viewBox="0 0 120 64" aria-hidden="true" fill="#ffffff"><circle cx="18" cy="9" r="8"/><rect x="8" y="20" width="20" height="24" rx="5"/><rect x="9" y="42" width="8" height="20" rx="3"/><rect x="19" y="42" width="8" height="20" rx="3"/>'
        '<rect x="46" y="6" width="4" height="52" rx="2"/><circle cx="78" cy="9" r="8"/><polygon points="78,20 94,46 62,46"/><rect x="70" y="44" width="7" height="18" rx="3"/><rect x="79" y="44" width="7" height="18" rx="3"/>'
        '<path d="M104 32h12l-5 -6v12z"/></svg>'
        '<b style="font-size:14px;color:#ffffff">안내 기호</b></div>'),
    'collage': box(
        'background:#efe9dd;' + SERIF,
        '<div style="position:relative;width:220px;height:100px">'
        '<span style="position:absolute;left:8px;top:14px;width:86px;height:68px;background:linear-gradient(135deg,#555555,#bbbbbb 60%,#333333);border:4px solid #ffffff;transform:rotate(-7deg);box-shadow:2px 3px 6px rgba(0,0,0,.3)"></span>'
        '<span style="position:absolute;left:78px;top:40px;width:74px;height:46px;background:#e4572e;transform:rotate(5deg);clip-path:polygon(0 8%,12% 0,30% 9%,52% 2%,74% 10%,100% 3%,97% 96%,70% 100%,40% 92%,14% 100%,2% 90%)"></span>'
        '<span style="position:absolute;left:30px;top:6px;width:44px;height:14px;background:rgba(255,222,89,.85);transform:rotate(-12deg)"></span>'
        '<b style="position:absolute;left:112px;top:10px;background:#111111;color:#ffffff;font-size:17px;padding:4px 10px;transform:rotate(3deg)">제목</b>'
        '<b style="position:absolute;left:164px;top:56px;color:#111111;font-size:15px;font-family:cursive;transform:rotate(-8deg)">오려 붙임</b></div>'),
    'duotone': box(
        'background:linear-gradient(160deg,#f97316 0 30%,#1e3a8a 100%);' + SANS,
        '<div style="display:flex;gap:12px;align-items:flex-end;height:100%">'
        '<svg width="90" height="100" viewBox="0 0 90 100" aria-hidden="true"><circle cx="45" cy="38" r="20" fill="#172554"/><path d="M6 100C6 74 22 62 45 62C68 62 84 74 84 100Z" fill="#172554"/><circle cx="39" cy="32" r="12" fill="#fb923c" opacity=".55"/></svg>'
        '<b style="align-self:center;font-size:20px;color:#ffffff">제목</b></div>'),
    'photo-real': box(
        'background:radial-gradient(circle at 20% 20%,rgba(255,236,200,.9) 0,transparent 30%),radial-gradient(circle at 82% 28%,rgba(255,214,150,.7) 0,transparent 26%),linear-gradient(180deg,#b98a5a 0 58%,#6b4426 58% 100%);' + SANS,
        '<div style="position:relative;width:200px;height:100px">'
        '<span style="position:absolute;left:36px;top:64px;width:128px;height:24px;border-radius:50%;background:radial-gradient(ellipse at 50% 40%,#fdfdfb,#d8d2c6 70%,#a9a294);box-shadow:0 6px 10px rgba(0,0,0,.45)"></span>'
        '<span style="position:absolute;left:58px;top:30px;width:84px;height:48px;border-radius:50% 50% 42% 42%;background:radial-gradient(ellipse at 38% 25%,#f8d49a,#d2893c 55%,#8a4a16);box-shadow:inset -6px -8px 12px rgba(80,35,5,.45)"></span>'
        '<span style="position:absolute;left:150px;top:6px;background:rgba(0,0,0,.6);color:#ffffff;font-size:13px;padding:2px 8px;border-radius:6px">사진</span></div>'),
    # ── 글자·색 스타일
    'serif-style': box(
        'background:#faf7f0;border:1px solid #e8e0cf;' + SERIF,
        '<div style="text-align:center"><b style="display:block;font-size:28px;color:#1f1b16">제목</b>'
        '<span style="display:block;font-size:14px;color:#1f1b16;font-style:italic">Serif · 명조</span></div>'),
    'sans-style': box(
        'background:#ffffff;border:1px solid #e5e7eb;' + SANS,
        '<div style="text-align:center"><b style="display:block;font-size:28px;font-weight:900;color:#111827">제목</b>'
        '<span style="display:block;font-size:14px;color:#111827">Sans-serif · 고딕</span></div>'),
    'handwriting': box(
        'background:#fffbea;border:1px solid #efe3b0;font-family:cursive;',
        '<div style="text-align:center"><b style="display:block;font-size:26px;color:#1e3a8a;transform:rotate(-3deg)">고맙습니다</b>'
        '<svg width="130" height="12" viewBox="0 0 130 12" aria-hidden="true"><path d="M4 7C30 2 52 10 78 5S112 4 126 7" stroke="#e4572e" stroke-width="3" fill="none" stroke-linecap="round"/></svg></div>'),
    'big-type': box(
        'background:#111111;' + SANS,
        '<b style="font-size:46px;font-weight:900;line-height:1;color:#ffe600;letter-spacing:-2px">3분 끝!</b>'),
    'monotone': box(
        'background:#f1f5f9;' + SANS,
        '<div style="display:grid;grid-template-columns:repeat(4,52px);height:64px;border-radius:10px;overflow:hidden">'
        '<b style="background:#0b2a5b;color:#ffffff;font-size:14px;display:grid;place-items:center">제목</b>'
        '<span style="background:#33558c"></span><span style="background:#7f9cc6"></span>'
        '<span style="background:#cfdcef;color:#0b2a5b;font-size:13px;font-weight:700;display:grid;place-items:center">연하게</span></div>'),
    'pastel': box(
        'background:#fff7fb;' + SANS,
        '<div style="display:flex;gap:8px">'
        '<b style="background:#ffd6e7;color:#1e2a5a;font-size:15px;padding:16px 16px;border-radius:16px">제목</b>'
        '<b style="background:#cfe8ff;color:#1e2a5a;font-size:15px;padding:16px 16px;border-radius:16px">버튼</b>'
        '<b style="background:#fff3b0;color:#1e2a5a;font-size:15px;padding:16px 16px;border-radius:16px">연한 색</b></div>'),
    'high-contrast': box(
        'background:#000000;' + SANS,
        '<div style="display:flex;gap:14px;align-items:center">'
        '<b style="font-size:26px;font-weight:900;color:#ffe600">제목</b>'
        '<b style="background:#ffffff;color:#000000;font-size:16px;padding:8px 16px;border:3px solid #ffe600">버튼</b></div>'),
    'neon': box(
        'background:#0b0b12;' + SANS,
        '<div style="display:flex;gap:16px;align-items:center">'
        '<b style="font-size:24px;color:#ffd1f3;text-shadow:0 0 6px #ff3ecf,0 0 16px #ff3ecf">제목</b>'
        '<b style="font-size:15px;color:#d4fbff;border:2px solid #5ff2ff;border-radius:999px;padding:6px 16px;box-shadow:0 0 10px #22e3ff,inset 0 0 8px #22e3ff;text-shadow:0 0 6px #22e3ff">버튼</b></div>'),
    'earth-tone': box(
        'background:#f4ecdc;' + SANS,
        '<div style="display:flex;gap:10px;align-items:center">'
        '<span style="display:flex;border-radius:10px;overflow:hidden">'
        '<i style="width:26px;height:56px;background:#6b4a2b"></i><i style="width:26px;height:56px;background:#b9772f"></i><i style="width:26px;height:56px;background:#6f7340"></i><i style="width:26px;height:56px;background:#d8c3a0"></i></span>'
        '<b style="font-size:18px;color:#3e2a17">제목</b></div>'),
}
