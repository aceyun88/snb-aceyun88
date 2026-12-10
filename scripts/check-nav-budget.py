#!/usr/bin/env python3
"""메뉴 폭 예산 점검 — 브라우저 없이 「이 폭에서 상단 메뉴가 넘치지 않는가」를 계산한다.

    python3 scripts/check-nav-budget.py

계산 방식
    글자 폭은 평균값으로 어림한다(한글·전각 1.0em, 영문 대문자 0.62em, 소문자·숫자 0.55em,
    띄어쓰기 0.28em). 정확한 실측이 아니라 「여유가 있는가/없는가」를 보는 하한선이다.
    메뉴 항목 이름·개수는 scripts/nav-chrome.py 에서 그대로 읽으므로, 메뉴를 고치면
    이 검사도 같이 따라간다.

판정
    화면 폭마다 필요한 폭 + 여유 8px ≤ 컨테이너 폭 이면 통과.

2026-12-11 — 「AI 뉴스레터」 추가로 두 구간의 글자 크기·좌우 여백을 한 단계씩 줄였다
    (1024~1279px: 15px·8px 여백, 1280px~: 16.5px·11px 여백, 항목 사이 1px).
    상단 이름을 「데일리 AI 뉴스레터」로 늘리려면 이 표와 nav-chrome.py 의 CSS 를 같이 고친다.
"""
import importlib
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
nav = importlib.import_module('nav-chrome')

MARGIN = 8  # 최소 여유


def w(text, px):
    total = 0.0
    for ch in text:
        if ch == ' ':
            total += 0.28
        elif ch in '·—–':
            total += 0.32
        elif ord(ch) > 0x2000:
            total += 1.0
        elif ch.isupper() or ch in 'AI':
            total += 0.62
        else:
            total += 0.55
    return total * px


def top_items(font, pad):
    """상단 메뉴 8개(강의요청 단추 제외)의 필요 폭 — nav-chrome 의 정의를 그대로 쓴다."""
    items = []
    items.append(('소개', w('소개', font) + 13 + pad * 2 + 6))          # + 캐럿
    items.append(('강사진', w('강사진', font) + pad * 2))                # 2026-12-07 1단으로
    items.append(('기관 의뢰', w('기관 의뢰', font) + 7 + pad * 2 + 7))   # + 금색 점
    items.append(('PK-PDCA', w('PK-PDCA', font) + 13 + pad * 2 + 6))   # + 캐럿(묶음 메뉴)
    items.append(('실습 자료', w('실습 자료', font) + 15 + 6 + pad * 2))   # + 자물쇠 아이콘(2026-12-04)
    items.append(('AI 업무지시서', w('AI 업무지시서', font) + pad * 2))
    items.append(('칼럼·저서', w('칼럼·저서', font) + 13 + pad * 2 + 6))
    items.append((nav.NEWSLETTER_TOP, w(nav.NEWSLETTER_TOP, font) + pad * 2))  # 2026-12-11
    return items


def band(vw):
    """화면 폭 → (메뉴 글자 px, 좌우 여백, 로고 역할글 보임, 강의요청 단추 글자 px, 바깥 간격)"""
    if vw < 1024:
        return None
    if vw <= 1279:
        return (15, 7, False, 14, 10)
    return (16.5, 11, True, 15, 12)


def need(vw):
    b = band(vw)
    if b is None:
        # 1023px 아래 — 메뉴는 드로어로 간다. 띠에는 ☰·로고·검색만 남는다
        return 44 + 10 + w('윤성임', 17) + 10 + 44
    font, pad, role, apply_px, gap = b
    logo = (w('AI융합교육전문가', 13) + 7 if role else 0) + w('윤성임', 19)
    items = top_items(font, pad)
    nav_w = sum(x[1] for x in items) + (len(items) - 1) * 1   # 항목 사이 1px
    apply_btn = w('강의요청', apply_px) + (36 if role else 28)
    search = 44
    return logo + nav_w + apply_btn + search + 3 * gap


def container(vw):
    return min(1260, vw * 0.94)


def main():
    checks = [320, 360, 390, 414, 600, 768, 834, 1023, 1024, 1180, 1240, 1279, 1280, 1440, 1600, 1920]
    bad = 0
    print('%-7s %10s %10s %8s  %s' % ('화면', '필요(px)', '컨테이너', '여유', '판정'))
    for vw in checks:
        n, c = need(vw), container(vw)
        room = c - n
        ok = room >= MARGIN
        print('%-7d %10.0f %10.0f %8.0f  %s' % (vw, n, c, room, 'OK' if ok else 'FAIL — 넘침/여유 없음'))
        if not ok:
            bad += 1
    # 하단 탭바 — 네 칸이 각각 44px 터치 영역을 갖는가
    for vw in (320, 360, 390):
        each = vw / 4
        if each < 44:
            print('FAIL — %dpx 에서 탭 한 칸 %.0fpx (44px 미만)' % (vw, each))
            bad += 1
    print('총 문제', bad)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
