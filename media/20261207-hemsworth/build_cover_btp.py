"""20261207-hemsworth 표지 (사용자 지시 2026.12.08: 참고 표지 배치 최대한 따라하기).
큰 기자회견 사진(톱스타뉴스, 손가락 하트) + 왼쪽 원형 방송 장면(KBS 뉴스9 '감사합니다') + 아래 큰 두 줄(흰 / 노랑) + 하단 로고."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageFilter
D = Path(__file__).resolve().parent; R = D.parents[1]
W, H = 1080, 1350
YE = (255, 216, 77)
src = Image.open(D / "cand/tsn_heart.jpg").convert("RGB")  # 톱스타뉴스(최규석 기자) 12.7 내한 기자간담회, 아래 워터마크는 잘라냄
base = src.crop((0, 0, 760, 950)).resize((W, H), Image.LANCZOS)
# 아래쪽 어둡게
g = Image.new("L", (1, H))
for y in range(H):
    t = max(0, (y - 620) / (H - 620))
    g.putpixel((0, y), int(255 * min(1, t * 1.25)))
base.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), g.resize((W, H)))
# 원형 방송 장면
fr = Image.open(D / "cand/thanks.png").convert("RGB").crop((290, 70, 900, 680))
dia, cx, cy, bd = 470, 175, 520, 9
fr = fr.resize((dia, dia), Image.LANCZOS)
m = Image.new("L", (dia, dia), 0); ImageDraw.Draw(m).ellipse((0, 0, dia - 1, dia - 1), fill=255)
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).ellipse((cx - dia // 2 - bd, cy - dia // 2 - bd + 10, cx + dia // 2 + bd, cy + dia // 2 + bd + 10), fill=150)
base.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
d = ImageDraw.Draw(base)
d.ellipse((cx - dia // 2 - bd, cy - dia // 2 - bd, cx + dia // 2 + bd, cy + dia // 2 + bd), fill=(255, 255, 255))
base.paste(fr, (cx - dia // 2, cy - dia // 2), m)
# 제목 두 줄 (왼쪽 정렬, 굵게)
F = ImageFont.truetype(str(R / "assets/fonts/Pretendard-Black.otf"), 100)
l1, l2 = "'제가 비구름 몰고 왔나요?'", "KBS 기상캐스터 된 토르"
for txt, y, col in [(l1, 945, (255, 255, 255)), (l2, 1075, YE)]:
    size = 100
    tr = -6
    def tw(f): return sum(d.textlength(c, font=f) + tr for c in txt) - tr
    size = 120
    while True:
        f = ImageFont.truetype(str(R / "assets/fonts/Pretendard-Black.otf"), size)
        if tw(f) <= W - 80: break
        size -= 2
    x = 40
    for c in txt:
        d.text((x, y), c, font=f, fill=col); x += d.textlength(c, font=f) + tr
# 로고
lg = Image.open(R / "brand/logo_typo_A.png").convert("RGBA")
lh = 54; lg = lg.resize((round(lg.width * lh / lg.height), lh), Image.LANCZOS)
base.paste(lg, ((W - lg.width) // 2, 1240), lg)
base.save(D / "01.jpg", quality=93)
print("ok")
