"""연대·고대 선언문 전문 캡처(중략 없음). 연대는 두 장으로 나눔."""
from pathlib import Path
from PIL import Image, ImageDraw
D = Path(__file__).resolve().parent; RED = (226, 32, 32)
def ul(im, segs):
    d = ImageDraw.Draw(im)
    for x0, x1, y in segs: d.rectangle((x0, y, x1, y + 5), fill=RED)
    return im
def vcat(ps, bg):
    w = max(p.width for p in ps); im = Image.new("RGB", (w, sum(p.height for p in ps)), bg); y = 0
    for p in ps: im.paste(p, (0, y)); y += p.height
    return im
y1 = Image.open(D / "src/yon1.png").convert("RGB"); y2 = Image.open(D / "src/yon2.png").convert("RGB")
a = vcat([y1.crop((40, 150, 1010, 930)), y2.crop((40, 0, 1010, 36))], (255, 255, 255))
ul(a, [(777 - 40, 935 - 40, 718 - 150), (110 - 40, 405 - 40, 745 - 150 - 6)])
a.save(D / "src/full_yon_a.png")
b = y2.crop((40, 36, 1010, 690)); ul(b, [(125 - 40, 360 - 40, 541 - 36)]); b.save(D / "src/full_yon_b.png")
k1 = Image.open(D / "src/ko1.png").convert("RGB"); k2 = Image.open(D / "src/ko2.png").convert("RGB")
bg = k1.getpixel((400, 200))
# 제목 아래·서명 위 빈 여백만 줄임(글은 전부 그대로)
parts = [k1.crop((175, 60, 1395, 160)), Image.new("RGB", (1220, 40), bg), k1.crop((175, 280, 1395, 782)),
         k2.crop((175, 0, 1395, 470)), k2.crop((175, 560, 1395, 705))]
k = vcat(parts, bg)
off = 100 + 40 - 280  # k1 y → k 좌표
ul(k, [(1120 - 175, 1335 - 175, 500 + off), (220 - 175, 762 - 175, 568 + off)])
off2 = 100 + 40 + 502 - 0
ul(k, [(220 - 175, 630 - 175, 452 + off2)])
k.save(D / "src/full_ko.png")
print(a.size, b.size, k.size)
