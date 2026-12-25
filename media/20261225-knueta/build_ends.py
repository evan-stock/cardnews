"""표지 배경(제미나이 AI 이미지 이어붙이기 + 별 지우기 + 과잠 글자)과 마지막 장(총회 일시·장소)을 만든다. 저장소 맨 위에서 실행."""
import subprocess, sys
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
# 과잠 등판 '경북대학교' (주름 명암을 따라가게)
X, Y, W, H = 530, 800, 350, 130
src = np.asarray(im.crop((X, Y, X + W, Y + H)), float)
t = Image.new("L", (W, H), 0)
ImageDraw.Draw(t).text((W / 2 - 4, H / 2), "경북대학교", font=F("Black", 66), fill=255, anchor="mm")
t = t.rotate(1.5, Image.BICUBIC)
lum = np.asarray(im.crop((X, Y, X + W, Y + H)).convert("L").filter(ImageFilter.GaussianBlur(4)), float)
sh = np.clip((lum / np.percentile(lum, 70)) ** 0.7, 0.55, 1.1)[..., None]
al = np.asarray(t.filter(ImageFilter.GaussianBlur(0.8)), float)[..., None] / 255 * 0.94
ink = np.clip(np.array([236, 230, 226]) * sh, 0, 245)
im.paste(Image.fromarray((src * (1 - al) + ink * al).astype("uint8")), (X, Y))
im.resize((1080, 1350), Image.LANCZOS).save(M + "cand/cover_bg.png")
subprocess.run([sys.executable, "scripts/cover_lay_one.py", M + "cand/cover_bg.png", M + "01.jpg", "전국 에타 '접수'한", "'경북대' 총회 드립 모음"], check=True)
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
c.save(M + "09.jpg", quality=93)
