#!/usr/bin/env python3
"""일단 먹어봄 플래너 앱 아이콘 생성 (크림/오렌지 톤, 심플한 그릇 모티프)."""
from PIL import Image, ImageDraw

ACCENT = (228, 87, 46)      # #E4572E
CREAM = (252, 248, 242)     # #FCF8F2
S = 2048                     # 슈퍼샘플링 원본
SS = 4


def bowl_icon(size: int) -> Image.Image:
    W = S * SS
    img = Image.new("RGB", (W, W), ACCENT)
    d = ImageDraw.Draw(img)

    cx = cy = W // 2
    bowl_w = int(W * 0.56)
    bowl_h = int(W * 0.40)
    top = int(W * 0.46)          # 그릇 윗면 y
    left = cx - bowl_w // 2

    # 그릇 몸통 (아래 반원)
    d.pieslice([left, top - bowl_h, left + bowl_w, top + bowl_h], 0, 180, fill=CREAM)

    # 그릇 윗면 림 (둥근 사각형)
    rim_h = int(W * 0.052)
    rim_left = left - int(W * 0.045)
    rim_right = left + bowl_w + int(W * 0.045)
    d.rounded_rectangle([rim_left, top - rim_h // 2, rim_right, top + rim_h // 2],
                        radius=rim_h // 2, fill=CREAM)

    # 김 (3가닥, 둥근 선)
    steam_w = int(W * 0.036)
    for i, xoff in enumerate((-0.13, 0.0, 0.13)):
        x = cx + int(W * xoff)
        h = int(W * (0.20 if i == 1 else 0.15))
        bottom = top - int(W * 0.085)
        d.rounded_rectangle([x - steam_w // 2, bottom - h, x + steam_w // 2, bottom],
                            radius=steam_w // 2, fill=CREAM)

    return img.resize((size, size), Image.LANCZOS)


for size, name in ((180, "icon-180.png"), (192, "icon-192.png"),
                   (512, "icon-512.png"), (1024, "icon-1024.png")):
    bowl_icon(size).save(name, "PNG", optimize=True)
    print("wrote", name)
