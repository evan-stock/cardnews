"""3장(같은 심사위원 3점→10점)·6장(반응 둘로 갈림)을 소재에 맞춰 직접 짠 그래픽 장. 5번 양식 색·글꼴·로고 그대로. 저장소 루트에서 실행."""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageOps
sys.path.insert(0, "scripts")
from xpost_cards import W, H, YE, F
from video_cap_card import draw_rich_center, logo
D = Path("media/20261215-missgrand"); C = D / "cand"
WHITE = (255, 255, 255); GRAY = (150, 154, 162); CX = W // 2

def bgimg(path, centering=(0.5, 0.3), dark=0.84, blur=4):
    im = ImageOps.fit(Image.open(path).convert("RGB"), (W, H), centering=centering)
    im = ImageOps.grayscale(im).convert("RGB").filter(ImageFilter.GaussianBlur(blur))
    return Image.blend(im, Image.new("RGB", (W, H), (0, 0, 0)), dark)

def tagc(d, y, text, fill=YE, fg=(12, 12, 14), size=30, cx=CX):
    f = F("Black", size); w = d.textlength(text, font=f)
    d.rounded_rectangle((cx - w / 2 - 20, y, cx + w / 2 + 20, y + size + 22), 6, fill=fill)
    d.text((cx - w / 2, y + 7), text, font=f, fill=fg)

def rounded(im, r):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, im.width - 1, im.height - 1), r, fill=255); return m

def paste_card(base, im, x, y, r=22, border=None):
    sh = Image.new("L", base.size, 0); ImageDraw.Draw(sh).rounded_rectangle((x + 8, y + 14, x + im.width + 8, y + im.height + 14), r, fill=160)
    base.paste(Image.new("RGB", base.size), (0, 0), sh.filter(ImageFilter.GaussianBlur(16)))
    base.paste(im, (x, y), rounded(im, r))
    if border: ImageDraw.Draw(base).rounded_rectangle((x - 2, y - 2, x + im.width + 1, y + im.height + 1), r + 2, outline=border, width=5)

def big_num(d, x, y, num, unit, col):
    f = F("Black", 150); fu = F("Black", 56)
    d.text((x, y), num, font=f, fill=col, stroke_width=6, stroke_fill=(0, 0, 0))
    w = d.textlength(num, font=f)
    d.text((x + w + 8, y + 76), unit, font=fu, fill=col, stroke_width=4, stroke_fill=(0, 0, 0))

# ---------- 03: 같은 심사위원 3점 → 10점 ----------
im = bgimg(C / "cover_bg.jpg"); d = ImageDraw.Draw(im)
fT = F("Black", 58)
draw_rich_center(d, CX, 62, "3점 주던 심사위원이", fT)
draw_rich_center(d, CX, 138, "민낯 무대엔 '만점' 줬다", fT)
g = Image.open(C / "gown_score_src.png").convert("RGB").crop((64, 525, 850, 1062))   # 드레스 심사 방송(로고·QR 뺌)
b = Image.open(C / "score_src.png").convert("RGB").crop((40, 200, 1080, 1070))        # 민낯 심사 방송(얼굴+점수판)
g = g.resize((600, round(g.height * 600 / g.width)), Image.LANCZOS)
b = b.resize((600, round(b.height * 600 / b.width)), Image.LANCZOS)
x1, y1 = 56, 240
paste_card(im, g, x1, y1)
y2 = y1 + g.height + 36; x2 = W - 56 - b.width
paste_card(im, b, x2, y2, border=YE)
d = ImageDraw.Draw(im)
big_num(d, x1 + g.width + 50, y1 + g.height // 2 - 120, "3", "점", WHITE)
fS = F("SemiBold", 30); d.text((x1 + g.width + 56, y1 + g.height // 2 - 160), "드레스 심사", font=fS, fill=GRAY)
big_num(d, 60, y2 + b.height // 2 - 110, "10", "점", YE)
d.text((66, y2 + b.height // 2 - 150), "민낯 심사", font=fS, fill=GRAY)
ax = x1 + g.width + 120; ay0 = y1 + g.height // 2 + 64
d.line((ax, ay0, ax, y2 - 22), fill=YE, width=7); d.polygon([(ax - 17, y2 - 36), (ax + 17, y2 - 36), (ax, y2 - 12)], fill=YE)
fN = F("Medium", 22)
n = "GrandTV(MGI 공식) 12.08 예선 방송 · 오마르 하르푸시 점수"
d.text((x2 + b.width - d.textlength(n, font=fN), y2 + b.height + 12), n, font=fN, fill=GRAY)
logo(im, 0, H - 78, 40, center=True)
im.save(D / "03.jpg", quality=94)

# ---------- 06: 반응 둘로 갈림 (마지막 장) ----------
im = bgimg(C / "face_src.png", centering=(0.5, 0.25), dark=0.80, blur=6); d = ImageDraw.Draw(im)
fH = F("Black", 64)
draw_rich_center(d, CX, 130, "'세계미인대회 3등'에", fH)
draw_rich_center(d, CX, 214, "국내 반응은 둘로 갈렸다", fH)
fL = F("Black", 34)
def bubble(x, y, w, text, fill, fg, tail):
    lines = text.split("\n"); lh = 52; h = 34 * 2 + lh * len(lines) - 10
    d.rounded_rectangle((x, y, x + w, y + h), 26, fill=fill)
    if tail == "l": d.polygon([(x + 40, y + h - 2), (x + 80, y + h - 2), (x + 34, y + h + 26)], fill=fill)
    else: d.polygon([(x + w - 80, y + h - 2), (x + w - 40, y + h - 2), (x + w - 34, y + h + 26)], fill=fill)
    for i, l in enumerate(lines): d.text((x + 34, y + 30 + i * lh), l, font=fC, fill=fg)
    return y + h + 44
# 두 갈래: 왼쪽 회색 말풍선, 오른쪽 노란 말풍선
fC = F("ExtraBold", 34)
def bubble(x, y, text, fill, fg, tail):
    lines = text.split("\n"); lh = 48
    w = max(d.textlength(l, font=fC) for l in lines) + 60; h = 56 + lh * len(lines) - 6
    if tail == "r": x = x - w
    d.rounded_rectangle((x, y, x + w, y + h), 24, fill=fill)
    if tail == "l": d.polygon([(x + 36, y + h - 2), (x + 72, y + h - 2), (x + 30, y + h + 22)], fill=fill)
    else: d.polygon([(x + w - 72, y + h - 2), (x + w - 36, y + h - 2), (x + w - 30, y + h + 22)], fill=fill)
    for i, l in enumerate(lines): d.text((x + 30, y + 26 + i * lh), l, font=fC, fill=fg)
    return y + h + 40
top = 400
d.text((70, top), "\"이건 아니지\"", font=fL, fill=GRAY)
lab = "\"문제없다\""; d.text((W - 70 - d.textlength(lab, font=fL), top), lab, font=fL, fill=YE)
d.line((CX, top + 10, CX, top + 560), fill=(70, 72, 78), width=2)
y = top + 70
for t in ["아무래도 이건\n좀 아니지...", "적당히 해라 적당히", "나도 해볼만\n하겠는데"]:
    y = bubble(64, y, t, (236, 236, 238), (20, 20, 22), "l")
yr = bubble(W - 64, top + 70, "이 대회에서\n미인의 기준은\n외모만을 보는 것이\n아니라고 생각", YE, (12, 12, 14), "r")
y = max(y, yr) + 10
fT = F("Black", 50)
draw_rich_center(d, CX, y + 20, "드레스 3점, 민낯 10점", fT)
draw_rich_center(d, CX, y + 88, "점수를 바꾼 건 '자신감'", fT)
n = "출처: 이토랜드 댓글(12.15)"
d.text((CX - d.textlength(n, font=fN) / 2, y + 162), n, font=fN, fill=GRAY)
logo(im, 0, H - 78, 40, center=True)
im.save(D / "06.jpg", quality=94)
