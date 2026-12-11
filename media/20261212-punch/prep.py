"""가로 사진을 4:5로: 가로 1080에 맞춰 맨 위부터 채우고 아래 250px를 검정으로 페이드(skill: 흐린 띠·늘리기 금지)."""
import sys
from pathlib import Path
from PIL import Image
C = Path(__file__).resolve().parent / "cand"
for n in ["press01", "press05", "press03", "p06c", "press04"]:
    im = Image.open(C / f"{n}.jpg").convert("RGB")
    h = round(im.height * 1080 / im.width); im = im.resize((1080, h), Image.LANCZOS)
    out = Image.new("RGB", (1080, 1350), (0, 0, 0)); out.paste(im, (0, 0))
    F = 250; px = out.load()
    for y in range(max(0, h - F), h):
        a = (y - (h - F)) / F; a = a * a * (3 - 2 * a)
        for x in range(1080):
            r, g, b = px[x, y]; px[x, y] = (round(r * (1 - a)), round(g * (1 - a)), round(b * (1 - a)))
    out.save(C / f"{n}_45.jpg", quality=95)
    print(n, h)
