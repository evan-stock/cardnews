"""누끼 표지 배경 2종: A 검정+빨간 하락 차트, B 노란 원형 조명. 인물엔 흰 외곽선."""
from PIL import Image, ImageDraw, ImageFilter, ImageChops
from pathlib import Path
C = Path(__file__).resolve().parent / "cand"
W, H = 1080, 1350
cut = Image.open(C / "cut.png").convert("RGBA")
bb = cut.getbbox(); cut = cut.crop(bb)
s = 980 / cut.width
cut = cut.resize((round(cut.width * s), round(cut.height * s)), Image.LANCZOS)
x, y = (W - cut.width) // 2, 150
def outlined(base):
    a = cut.split()[3].point(lambda v: 255 if v > 128 else 0)
    big = Image.new("L", (W, H)); big.paste(a, (x, y))
    stroke = big.filter(ImageFilter.MaxFilter(23))
    glow = big.filter(ImageFilter.MaxFilter(41)).filter(ImageFilter.GaussianBlur(28))
    base = base.convert("RGBA")
    base.paste(Image.new("RGBA", (W, H), (255, 216, 77, 255)), (0, 0), glow.point(lambda v: v * 0.8))
    base.paste(Image.new("RGBA", (W, H), (255, 255, 255, 255)), (0, 0), stroke)
    base.alpha_composite(cut, (x, y))
    return base.convert("RGB")
# A: 검정 + 빨간 하락 차트
a = Image.new("RGB", (W, H), (12, 12, 14)); d = ImageDraw.Draw(a)
for gy in range(150, 1000, 120): d.line([(0, gy), (W, gy)], fill=(40, 40, 46), width=2)
pts = [(0, 180), (110, 230), (190, 210), (300, 330), (380, 300), (480, 450), (560, 420), (660, 600), (740, 560), (860, 790), (950, 760), (1080, 980)]
d.line(pts, fill=(226, 32, 32), width=22, joint="curve")
d.polygon([(1080, 980), (990, 900), (1080, 880)], fill=(226, 32, 32))
outlined(a).save(C / "cutcover_A.jpg", quality=95)
# B: 노란 원형 조명
b = Image.new("RGB", (W, H), (12, 12, 14))
m = Image.new("L", (W, H)); ImageDraw.Draw(m).ellipse([90, 60, 990, 960], fill=255)
b.paste((255, 216, 77), (0, 0), m.filter(ImageFilter.GaussianBlur(6)))
outlined(b).save(C / "cutcover_B.jpg", quality=95)
print("ok")
