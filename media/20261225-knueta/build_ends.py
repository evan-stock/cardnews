"""표지 배경(제미나이 AI 이미지 이어붙이기 + 별 지우기 + 과잠 글자)과 마지막 장(총회 일시·장소)을 만든다. 저장소 맨 위에서 실행."""
import os, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
sys.path.insert(0, "scripts")
from video_cap_card import logo, draw_rich_center
M = "media/20261225-knueta/"
F = lambda w, s: ImageFont.truetype(f"assets/fonts/Pretendard-{w}.otf", s)
a, b = (Image.open(M + f"cand/gem_{k}.png").convert("RGB") for k in "ab")
im = Image.new("RGB", (1387, 1735)); im.paste(a, (0, 0)); im.paste(b, (0, 867))
im = im.crop((0, 0, 1387, 1734))
# 제미나이 별: 바로 왼쪽 바닥으로 덮기
x0, y0, x1, y1 = 1150, 867 + 630, 1255, 867 + 735
m = Image.new("L", (x1 - x0, y1 - y0), 0); ImageDraw.Draw(m).ellipse((6, 6, x1 - x0 - 7, y1 - y0 - 7), fill=255)
im.paste(im.crop((x0 - 130, y0, x1 - 130, y1)), (x0, y0), m.filter(ImageFilter.GaussianBlur(6)))
# 과잠 등판: 아치형 영문 자수 + 경북대 마크 패치. 옷 주름을 따라 휘고 명암을 받게 한다.
S = 3; X, Y, W, H = 520, 730, 360, 380
def arc(text, font, cx, cy, r, track):  # 원호를 따라 글자를 놓은 마스크
    m = Image.new("L", (W * S, H * S), 0)
    ws = [font.getlength(ch) + track for ch in text]; ang = -sum(ws) / r / 2
    for ch, w in zip(text, ws):
        th = ang + w / r / 2; ang += w / r
        g = Image.new("L", (400, 400), 0); ImageDraw.Draw(g).text((200, 200), ch, font=font, fill=255, anchor="ms", stroke_width=2)
        g = g.rotate(-np.degrees(th), Image.BICUBIC, center=(200, 200))
        q = Image.new("L", m.size, 0); q.paste(g, (round(cx + r * np.sin(th) - 200), round(cy - r * np.cos(th) - 200)))
        m = Image.fromarray(np.maximum(np.asarray(m), np.asarray(q)))
    return m
ink = Image.new("RGB", (W * S, H * S), (236, 231, 224)); mask = arc("KYUNGPOOK", ImageFont.truetype(M + "cand/Graduate.ttf", 47 * S), 180 * S, 480 * S, 378 * S, 0)
e = Image.open(M + "cand/emblem_src.png").convert("RGB"); ea = np.asarray(e).astype(int)
ys, xs = np.where((ea[..., 0] - ea[..., 1] > 90) & (np.arange(e.height)[:, None] > 380))
bx = (xs.min(), ys.min(), xs.max(), ys.max()); print("마크", bx)
D = 208 * S; e = e.crop(bx).resize((D, D), Image.LANCZOS)
em = Image.new("L", (D, D), 0); ImageDraw.Draw(em).ellipse((2, 2, D - 3, D - 3), fill=255)
R = D + 14 * S; ring = Image.new("RGB", (R, R), (236, 231, 224)); ring.paste(e, (7 * S, 7 * S), em)
rm = Image.new("L", (R, R), 0); ImageDraw.Draw(rm).ellipse((0, 0, R - 1, R - 1), fill=255)
px, py = 178 * S - R // 2, 250 * S - R // 2
ink.paste(ring, (px, py), rm); mask.paste(255, (px, py), rm)
ink, mask = ink.resize((W, H), Image.LANCZOS), mask.resize((W, H), Image.LANCZOS)
src = np.asarray(im.crop((X, Y, X + W, Y + H)), float)
lum = np.asarray(im.crop((X, Y, X + W, Y + H)).convert("L").filter(ImageFilter.GaussianBlur(5)), float)
gy, gx = np.gradient(lum); yy, xx = np.mgrid[0:H, 0:W]
sx = np.clip(xx + gx * 1.2, 0, W - 1).round().astype(int); sy = np.clip(yy + gy * 1.2, 0, H - 1).round().astype(int)
I = np.asarray(ink, float)[sy, sx]; A = np.asarray(mask)[sy, sx]
sh = np.clip((lum / np.percentile(lum, 75)) ** 0.85, 0.45, 1.12)[..., None]
rng = np.random.default_rng(3)
tex = np.asarray(Image.fromarray(rng.integers(0, 255, (H, W), dtype="uint8")).filter(ImageFilter.GaussianBlur(0.9)), float)[..., None]
I = np.clip(I * sh * np.array([0.88, 0.85, 0.86]) + (tex - 127) * 0.22, 0, 240)
am = Image.fromarray(A); al = np.asarray(am.filter(ImageFilter.GaussianBlur(0.7)), float)[..., None] / 255 * 0.97
drop = np.roll(np.asarray(am.filter(ImageFilter.GaussianBlur(3)), float), (3, 2), (0, 1))[..., None] / 255 * 0.55  # 두께 그림자
base = src * (1 - drop)
im.paste(Image.fromarray((base * (1 - al) + I * al).astype("uint8")), (X, Y))
im.resize((1080, 1350), Image.LANCZOS).save(M + "cand/cover_bg.png")
subprocess.run([sys.executable, "scripts/cover_lay_one.py", M + "cand/cover_bg.png", M + "01.jpg", "전국 에타 '접수'한", "'경북대' 총회 드립 모음", "“대진연들아 우리 로고는 원래 빨갛지 않았어”", "868"], check=True, env={**os.environ, "KX": "105"})
# 마지막 장
W, H = 1080, 1350
INK, GR = (24, 24, 28), (110, 112, 118)
c = Image.new("RGB", (W, H), (247, 246, 242)); d = ImageDraw.Draw(c)
draw_rich_center(d, W / 2, 150, "'경북대' 학생총회", F("Black", 84), base=INK, marker=True)
s = Image.new("L", (W, H), 0); ImageDraw.Draw(s).rounded_rectangle((60, 320, 1020, 1150), 18, fill=70)
c.paste(Image.new("RGB", (W, H), (120, 118, 110)), (0, 0), s.filter(ImageFilter.GaussianBlur(18)))
d = ImageDraw.Draw(c); d.rounded_rectangle((60, 310, 1020, 1140), 18, fill=(255, 255, 255), outline=(226, 225, 220), width=2)
y = 360
for i, (k, v) in enumerate([("일시", ["12월 28일(월)", "오후 6시 30분"]), ("장소", ["대구캠퍼스 대운동장"]),
             ("안건", ["1. 대법원장 탄핵소추안", "    가결 규탄 결의", "2. 학생사회의 자주적 의사표명", "    왜곡·정치적 도구화 규탄 결의", "3. 헌재의 신속한 심리 촉구"])]):
    if i: d.line((110, y, 970, y), fill=(228, 228, 224), width=2); y += 45
    f = F("Black", 60) if k != "안건" else F("ExtraBold", 46); st = 80 if k != "안건" else 66
    d.text((110, y + (12 if k != "안건" else 5)), k, font=F("SemiBold", 40), fill=GR)
    for ln in v:
        d.text((250, y), ln, font=f, fill=INK); y += st
    y += 35
print("표 끝", y)
logo(c, 0, H - 78, 40, center=True, dark=True)
c.save(M + "10.jpg", quality=93)
