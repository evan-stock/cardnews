"""4장용: 역대 닥터 둠 3명(2005·2015·2026) 세로 3단 + 연도·배우·점수. 저장소 루트에서 실행."""
from pathlib import Path
from PIL import Image, ImageDraw, ImageOps
F = lambda w, s: __import__("PIL.ImageFont", fromlist=["x"]).truetype(f"assets/fonts/Pretendard-{w}.otf", s)
C = Path("media/20261217-doomcurse/cand")
rows = [("doom2005.png", (0, 40, 1282, 700), "2005 「판타스틱 4」", "줄리언 맥마흔", "28%"),
        ("doom2015.png", (0, 60, 1282, 720), "2015 「판타스틱 4」", "토비 케벨", "9%"),
        ("f79.jpg", (0, 140, 1920, 942), "2026 「어벤져스: 둠스데이」", "로버트 다우니 주니어", "44%")]
W, RH = 960, 300
out = Image.new("RGB", (W, RH * 3 + 8 * 2), (0, 0, 0))
for i, (f, cr, ttl, actor, sc) in enumerate(rows):
    im = ImageOps.fit(Image.open(C / f).convert("RGB").crop(cr), (W, RH), Image.LANCZOS, centering=(0.55, 0.3))
    ov = Image.new("RGBA", (W, RH), (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    for x in range(W // 2):
        d.line([(x, 0), (x, RH)], fill=(0, 0, 0, round(190 * (1 - x / (W / 2)))))
    im = Image.alpha_composite(im.convert("RGBA"), ov).convert("RGB"); d = ImageDraw.Draw(im)
    d.text((32, 30), ttl, font=F("ExtraBold", 34), fill=(255, 255, 255))
    d.text((32, 76), actor, font=F("Medium", 28), fill=(200, 202, 208))
    d.text((32, RH - 130), sc, font=F("Black", 96), fill=(255, 216, 77))
    out.paste(im, (0, i * (RH + 8)))
out.save(C / "collage3.jpg", quality=94)
