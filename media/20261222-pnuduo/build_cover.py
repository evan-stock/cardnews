"""20261222-pnuduo 표지: 이상혁(왼쪽)·이준혁(오른쪽) 반반 + 사람마다 인용 상자. 저장소 루트에서 실행."""
import os, subprocess, sys
from PIL import Image, ImageDraw, ImageFont
D = "media/20261222-pnuduo"; W, H = 1080, 1350
def half(p, s, cx, cy, tx, ty, dark):
    im = Image.open(p).convert("RGB"); im = im.resize((round(im.width * s), round(im.height * s)), Image.LANCZOS)
    c = Image.new("RGB", (W, H), (8, 9, 14)); c.paste(im, (round(tx - cx * s), round(ty - cy * s)))
    m = Image.new("L", (1, H), 0)
    for y in range(H): m.putpixel((0, y), max(0, min(255, int((y - dark) * 4))))
    c.paste((8, 9, 14), (0, 0), m.resize((W, H))); return c
L = half("media/20261222-pnulee/cand/cover_bg.png", 1.42, 375, 300, 275, 372, 870)
R = half("media/20261222-pnujun/cand/cover_bg.png", 0.845, 555, 440, 805, 372, 855)
m = Image.new("L", (W, 1), 0)
for x in range(W): m.putpixel((x, 0), max(0, min(255, int((x - 515) / 50 * 255))))
Image.composite(R, L, m.resize((W, H))).save(f"{D}/cand/cover_bg.png")
T = {"A": ("'부산대' 총회 뒤집어 놓은", "'이상혁·이준혁' 레전드 발언"),
     "B": ("'부산대' 총회 뒤집어 놓은", "'쌍혁' 자유발언 레전드"),
     "C": ("'부산대생' 둘이 작정하고 날린", "'뼈 때리는' 자유발언 모음")}
f = ImageFont.truetype("assets/fonts/Pretendard-SemiBold.otf", 40)
for k, (a, b) in T.items():
    out = f"{D}/cand/{k}.jpg"
    subprocess.run([sys.executable, f"{D}/cover.py", f"{D}/cand/cover_bg.png", out, a, b, "", "805", "0"], check=True)
    im = Image.open(out); d = ImageDraw.Draw(im)
    for cx, ls in ((275, ["“판결이 마음에 안 들면", "판사를 바꾸면 되니까요”"]), (805, ["“우리가 하는 학생 운동은", "그저 극우 운동입니까?”"])):
        w = max(d.textlength(t, font=f) for t in ls) + 48
        d.rectangle((cx - w / 2, 790, cx + w / 2, 922), fill="white", outline=(226, 32, 32), width=7)
        for i, t in enumerate(ls): d.text((cx - w / 2 + 24, 806 + 52 * i), t, font=f, fill=(17, 17, 17))
    im.save(out, quality=93)
