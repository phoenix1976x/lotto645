# -*- coding: utf-8 -*-
"""1200x630 OpenGraph card (v4): claw machine + fortune + lotto.

Uses a real 390x844 screenshot of the claw tab for the right-hand art.
Run from /workspace: python3 work/lotto645/make_og_v4.py
"""
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
BG = (13, 10, 24)
FG = "#f4f0ff"
MUT = "#a49dc0"
FONT = "/usr/share/fonts/pickle-hwp/NotoSansCJKkr-Regular.otf"
ACC = "#ffb03a"
ACC2 = "#ff5a6e"


def f(size):
    return ImageFont.truetype(FONT, size)


img = Image.new("RGB", (W, H), BG)
d = ImageDraw.Draw(img)

# soft glow
glow = Image.new("RGB", (W, H), BG)
gd = ImageDraw.Draw(glow)
for i in range(80, 0, -1):
    a = i / 80
    gd.ellipse([820 - 380 * a, 300 - 330 * a, 820 + 420 * a, 300 + 380 * a],
               fill=(int(16 + 46 * (1 - a)), int(12 + 20 * (1 - a)), int(30 + 34 * (1 - a))))
img = Image.blend(img, glow, 0.55)
d = ImageDraw.Draw(img)


def text(xy, s, size, fill, bold=0, anchor="la"):
    d.text(xy, s, font=f(size), fill=fill, anchor=anchor,
           stroke_width=bold, stroke_fill=fill)


LX = 66
text((LX, 62), "무료 웹 도구 · Phoenix Academy", 22, MUT)
d.rectangle([LX, 100, LX + 58, 106], fill=ACC2)

text((LX, 124), "인형뽑기", 62, FG, bold=2)
text((LX, 200), "운세 · 로또 · 연금복권까지 한 화면", 30, FG, bold=1)
text((LX, 248), "집게로 인형을 뽑고, 오늘 운세와 번호도 바로", 21, MUT)

feats = [
    ("인형뽑기", "불사조 인형 · 황금 불꽃 · 피클 미니", ACC),
    ("운세", "오늘·내일 일진 · 토정비결 · 사주", "#c3a6ff"),
    ("로또 · 연금복권 720+", "반자동 · 세트/낱장 · 마감 카운트다운", "#7ee0a0"),
    ("고래슬롯", "같은 메뉴에서 슬롯 게임으로", "#7ec8ff"),
]
fy = 306
for name, sub, color in feats:
    d.ellipse([LX + 2, fy + 11, LX + 15, fy + 24], fill=color)
    text((LX + 28, fy), name, 25, FG, bold=1)
    text((LX + 28, fy + 32), sub, 18, MUT)
    fy += 66

text((LX, 566), "phoenix1976x.github.io/lotto645", 21, "#8f88ad")
text((LX, 594), "설치 없이 · 서버 전송 없이 · 무료 놀이용", 18, "#6f6a8a")

# ---- machine art from the real screenshot ----
shot = Image.open("browser/claw_preview.png").convert("RGB")
crop = shot.crop((32, 404, 748, 1250))  # stage area of the 390x844 capture
target_h = 520
scale = target_h / crop.height
art = crop.resize((int(crop.width * scale), target_h), Image.LANCZOS)
AX, AY = 1136 - art.width, 55
# frame
pad = 10
d.rounded_rectangle([AX - pad, AY - pad, AX + art.width + pad, AY + art.height + pad],
                    radius=20, fill="#1a1230", outline="#4a3a78", width=2)
mask = Image.new("L", art.size, 0)
ImageDraw.Draw(mask).rounded_rectangle([0, 0, art.width - 1, art.height - 1], radius=14, fill=255)
img.paste(art, (AX, AY), mask)
d = ImageDraw.Draw(img)


img.save("work/lotto645/og-preview-v4.png", optimize=True)
print("saved", img.size)
