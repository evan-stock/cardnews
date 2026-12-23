"""9장: 신촌→국회 행진 시간표 한 장 정리(6번 흰 배경)."""
import sys
sys.path.insert(0, "scripts")
from PIL import Image, ImageDraw
from xpost_cards import W, H, YE, F
from video_cap_card import draw_rich_center, logo
INK, GR = (24, 24, 28), (110, 112, 118)
ROWS = [("17:30", "신촌 연세로 집결", "약 2,500명"),
        ("20:05", "국회로 출발", "약 5,000명"),
        ("20:50", "서강대교 진입", ""),
        ("21:22", "선두, 다리 남단 도착", ""),
        ("21:52", "마지막 행렬 국회 앞 도착", "약 8,500명"),
        ("22:55", "집회 종료", "")]
im = Image.new("RGB", (W, H), (247, 246, 242)); d = ImageDraw.Draw(im)
f = F("SemiBold", 40); t = "신촌에서 국회까지"
d.text(((W - d.textlength(t, font=f)) / 2, 90), t, font=f, fill=GR)
draw_rich_center(d, W / 2, 148, "한눈에 보는 '그날 밤'", F("Black", 64), base=INK, marker=True)
x0, x1, y0, rh = 40, 1040, 270, 142
d.rounded_rectangle((x0, y0, x1, y0 + rh * 6 + 30), 18, fill=(255, 255, 255), outline=(222, 220, 214), width=2)
lx = 290
d.line((lx, y0 + 15 + rh // 2, lx, y0 + 15 + rh * 5 + rh // 2), fill=(205, 203, 196), width=6)
for i, (tm, a, b) in enumerate(ROWS):
    cy = y0 + 15 + rh * i + rh // 2
    d.text((lx - 50, cy), tm, font=F("Black", 54), fill=INK, anchor="rm")
    d.ellipse((lx - 17, cy - 17, lx + 17, cy + 17), fill=YE, outline=INK, width=5)
    d.text((lx + 52, cy - (28 if b else 0)), a, font=F("Black", 46), fill=INK, anchor="lm")
    if b: d.text((lx + 52, cy + 32), b, font=F("SemiBold", 36), fill=GR, anchor="lm")
n = "시각은 보도 기준 / 인원은 주최 측 집계·추산"
fn = F("Medium", 24); d.text(((W - d.textlength(n, font=fn)) / 2, y0 + rh * 6 + 54), n, font=fn, fill=(140, 142, 148))
logo(im, 0, H - 78, 40, center=True, dark=True)
im.save("media/20261224-studentbridge/09.jpg", quality=92)
