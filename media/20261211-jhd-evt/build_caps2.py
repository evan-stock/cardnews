"""연대·고대 실명 선언문 캡처 조립(중략 표시 + 핵심 줄 빨간 밑줄)."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
D = Path(__file__).resolve().parent; R = D.parents[1]
FN = ImageFont.truetype(str(R / "assets/fonts/Pretendard-Medium.otf"), 30)
RED = (226, 32, 32)
def stitch(pieces, out, bg):
    w = max(p.width for p in pieces); gap = 70
    h = sum(p.height for p in pieces) + gap * (len(pieces) - 1)
    im = Image.new("RGB", (w, h), bg); d = ImageDraw.Draw(im); y = 0
    for i, p in enumerate(pieces):
        im.paste(p, ((w - p.width) // 2, y)); y += p.height
        if i < len(pieces) - 1:
            t = "(중략)"; tw = d.textlength(t, font=FN)
            d.text(((w - tw) / 2, y + gap / 2 - 18), t, font=FN, fill=(160, 160, 166)); y += gap
    im.save(D / "src" / out); print(out, im.size)
def ul(im, segs):
    d = ImageDraw.Draw(im)
    for x0, x1, y in segs: d.rectangle((x0, y, x1, y + 5), fill=RED)
    return im
# 연세대(에타 화면)
a = Image.open(D / "src/yon1.png").convert("RGB")
b = Image.open(D / "src/yon2.png").convert("RGB")
p1 = ul(a.crop((40, 150, 1010, 745)), [(777 - 40, 935 - 40, 718 - 150), (110 - 40, 405 - 40, 745 - 150 - 6)])
p2 = ul(b.crop((40, 505, 1010, 690)), [(125 - 40, 360 - 40, 541 - 505)])
stitch([p1, p2], "cap_yon.png", (255, 255, 255))
# 고려대
k1 = Image.open(D / "src/ko1.png").convert("RGB"); k2 = Image.open(D / "src/ko2.png").convert("RGB")
bgk = k1.getpixel((400, 200))
q1 = k1.crop((175, 60, 1395, 160))
q2 = ul(k1.crop((175, 440, 1395, 640)), [(1120 - 175, 1335 - 175, 500 - 440), (220 - 175, 762 - 175, 568 - 440)])
q3 = ul(k2.crop((175, 390, 1395, 705)), [(220 - 175, 630 - 175, 452 - 390)])
stitch([q1, q2, q3], "cap_ko.png", bgk)
