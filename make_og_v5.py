# -*- coding: utf-8 -*-
"""1200x630 OpenGraph card (v5): 로또 6/45 · 연금복권 720+ · 운세.

Uses real 390x844 screenshots (2x) of the fortune and 720 screens for the art:
browser/lotto_clean_preview.png (fortune tab, from the top) and
browser/lotto_clean_720.png (연금복권 720+ tab). Capture both at 390x844 @2x
first if they are gone (browser/ is cleaned up after 48 hours).
Run from /workspace: python3 work/lotto645/make_og_v5.py
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
BG = (16, 13, 24)
FG = "#f6f1e6"
MUT = "#a9a1b8"
FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
ACC = "#e0b062"       # 한지 gold
ACC2 = "#a4563a"      # 붉은 인주


def f(size):
    return ImageFont.truetype(FONT, size)


img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# warm paper glow behind the art
glow = Image.new("RGB", (W, H), BG)
gd = ImageDraw.Draw(glow)
for i in range(70, 0, -1):
    a = i / 70
    gd.ellipse([880 - 340 * a, 315 - 360 * a, 880 + 380 * a, 315 + 400 * a],
               fill=(int(16 + 60 * (1 - a)), int(13 + 44 * (1 - a)), int(24 + 26 * (1 - a))))
img = Image.blend(img, glow, 0.5)
d = ImageDraw.Draw(img)


def text(xy, s, size, fill, bold=0, anchor="la"):
    d.text(xy, s, font=f(size), fill=fill, anchor=anchor,
           stroke_width=bold, stroke_fill=fill)


LX = 62
text((LX, 58), "무료 웹 도구 · Phoenix Academy", 21, MUT)
d.rectangle([LX, 96, LX + 58, 102], fill=ACC2)

text((LX, 118), "로또 · 연금복권 · 운세", 56, FG, bold=1)
text((LX, 196), "번호도, 운세도 한 화면에서 바로", 27, ACC, bold=1)

feats = [
    ("로또 6/45", "자동 뽑기 · 반자동 고정 번호", "#c8e6c9"),
    ("연금복권 720+", "낱장·세트 · 조·자리 고정", "#e4d1f7"),
    ("운세", "오늘·내일 일진 · 토정비결 · 사주", "#f0d9a8"),
    ("고래슬롯", "같은 메뉴에서 슬롯 게임으로", "#b9dcf5"),
]
fy = 262
for name, sub, color in feats:
    d.ellipse([LX + 2, fy + 12, LX + 15, fy + 25], fill=color)
    text((LX + 28, fy), name, 24, FG, bold=1)
    text((LX + 28, fy + 31), sub, 17, MUT)
    fy += 64

text((LX, 548), "phoenix1976x.github.io/lotto645", 20, "#8f88a8")
text((LX, 578), "설치 없이 · 서버 전송 없이 · 무료 놀이용", 17, "#6f6a86")

# ---- two phone cards from the real screenshots ----
CARD_W, GAP = 250, 22
AX = W - 40 - CARD_W * 2 - GAP
AY = 113

pairs = [
    ("browser/lotto_clean_preview.png", (0, 0, 780, 1140)),
    ("browser/lotto_clean_720.png", (0, 340, 780, 1480)),
]
for i, (path, box) in enumerate(pairs):
    shot = Image.open(path).convert("RGB")
    crop = shot.crop(box)
    scale = CARD_W / crop.width
    art = crop.resize((CARD_W, int(crop.height * scale)), Image.LANCZOS)
    art_h = min(art.height, 404)
    art = art.crop((0, 0, CARD_W, art_h))
    x = AX + i * (CARD_W + GAP)
    y = AY + (404 - art_h) // 2
    pad = 8
    d.rounded_rectangle([x - pad, y - pad, x + CARD_W + pad, y + art_h + pad],
                        radius=18, fill="#1d1830", outline="#4a3f63", width=2)
    mask = Image.new("L", art.size, 0)
    ImageDraw.Draw(mask).rounded_rectangle([0, 0, art.width - 1, art.height - 1], radius=12, fill=255)
    img.paste(art, (x, y), mask)

d = ImageDraw.Draw(img)

img.save("work/lotto645/og-preview-v5.png", optimize=True)
print("saved", img.size)
