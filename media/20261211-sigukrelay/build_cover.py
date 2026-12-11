"""표지 카드: 선언문 제목 4개를 한 카드에 쌓음(릴레이 느낌). 표지 합성은 jhd-evt v3 스크립트 재사용."""
from pathlib import Path
from PIL import Image, ImageDraw
D = Path(__file__).resolve().parent; S = D / "src"
crops = [("full_hy", (40, 180, 962, 305)), ("full_ko", (0, 0, 1019, 75)), ("full_jy", (0, 0, 994, 112)),
         ("full_kt", (0, 0, 919, 80)), ("full_dg", (250, 10, 830, 80))]
ps = []
for n, box in crops:
    im = Image.open(S / f"{n}.png").convert("RGB").crop(box)
    if im.width > 1000 or n != "full_dg": im = im.resize((1000, round(im.height * 1000 / im.width)), Image.LANCZOS)
    ps.append(im)
gap = 34; H = sum(p.height for p in ps) + gap * (len(ps) - 1)
c = Image.new("RGB", (1000, H), "white"); d = ImageDraw.Draw(c); y = 0
for i, p in enumerate(ps):
    c.paste(p, ((1000 - p.width) // 2, y)); y += p.height
    if i < len(ps) - 1: d.line((60, y + gap // 2, 940, y + gap // 2), fill=(200, 200, 205), width=3); y += gap
c.save(S / "card_relay.png"); print(c.size)
