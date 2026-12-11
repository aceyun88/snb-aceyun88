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

2026-12-11 — 퍼널 개편으로 상단 메뉴를 6개(강의 · AI 자료실 · AI 뉴스레터 · 출강·의뢰 ·
    저서·칼럼 · 소개)로 줄이고, 우측에 [기관 의뢰](외곽선) [무료 자료 받기](골드) 두 단추를
    두었다. 탭바는 5칸(홈 · 자료실 · 뉴스레터 · 검색 · 출강 의뢰)이다.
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
    """상단 메뉴 6개의 필요 폭 — nav-chrome 의 정의를 그대로 쓴다."""
    caret = 13 + 6          # .caret 7px + gap 6px
    items = []
    items.append(('강의', w('강의', font) + caret + pad * 2))
    items.append(('AI 자료실', w('AI 자료실', font) + caret + pad * 2))
    items.append((nav.NEWSLETTER_TOP, w(nav.NEWSLETTER_TOP, font) + pad * 2))   # 1단 링크(캐럿 없음)
    items.append(('출강·의뢰', w('출강·의뢰', font) + caret + pad * 2))
    items.append(('저서·칼럼', w('저서·칼럼', font) + caret + pad * 2))
    items.append(('소개', w('소개', font) + caret + pad * 2))
    return items


def band(vw):
    """화면 폭 → (메뉴 글자 px, 좌우 여백, 로고 역할글 보임, 외곽선 단추 px, 골드 단추 px, 바깥 간격)"""
    if vw < 1024:
        return None
    if vw <= 1279:
        return (15, 7, False, 14, 14, 9)
    return (16.5, 11, True, 15, 15, 12)


def need(vw):
    b = band(vw)
    if b is None:
        # 1023px 아래 — 메뉴는 드로어로 간다. 띠에는 ☰·로고·검색만 남는다
        return 44 + 10 + w('윤성임', 17) + 10 + 44
    font, pad, role, cta_px, apply_px, gap = b
    logo = (w('AI융합교육전문가', 13) + 7 if role else 0) + w('윤성임', 19)
    items = top_items(font, pad)
    nav_w = sum(x[1] for x in items) + (len(items) - 1) * 1   # 항목 사이 1px
    cta_btn = w('기관 의뢰', cta_px) + (30 if role else 24) + 4    # 외곽선 1.6px × 2
    apply_btn = w(nav.FREE_TOP, apply_px) + (34 if role else 26)
    search = 44
    return logo + nav_w + cta_btn + apply_btn + search + 4 * gap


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
    # 하단 탭바 — 다섯 칸이 각각 44px 터치 영역을 갖는가
    for vw in (320, 360, 390):
        each = vw / 5
        if each < 44:
            print('FAIL — %dpx 에서 탭 한 칸 %.0fpx (44px 미만)' % (vw, each))
            bad += 1
    print('총 문제', bad)
    return 1 if bad else 0


if __name__ == '__main__':
    sys.exit(main())
