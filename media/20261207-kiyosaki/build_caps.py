"""20261207-kiyosaki 캡처 가공: 자르기·헤더 버튼 가리기·빨간 밑줄(2026.12.06 규칙)·이어 붙이기."""
from PIL import Image, ImageDraw
import numpy as np
from pathlib import Path
D = Path(__file__).resolve().parent / "cand"
RED = (226, 32, 32)

def load(n):
    return Image.open(D / f"c_{n}.png").convert("RGB")

def hide_header_buttons(im, h=60):
    d = ImageDraw.Draw(im)
    w = im.width
    d.rectangle([int(w * 0.62), 0, w, h], fill=(0, 0, 0))
    return im

def ul(im, band, x0=None, x1=None):
    """band=(top,bottom) 글자 줄. 밝은 글자 픽셀의 좌우 끝을 찾아 그 아래 6px에 두께 5 빨간 줄."""
    a = np.asarray(im.convert("L"))[band[0]:band[1]] > 120
    cols = np.where(a.sum(0) > 0)[0]
    lo = cols.min() if x0 is None else x0
    hi = cols.max() if x1 is None else x1
    y = band[1] + 6
    ImageDraw.Draw(im).rectangle([lo, y, hi, y + 4], fill=RED)
    return im

def stack(parts, gap=24):
    w = max(p.width for p in parts)
    h = sum(p.height for p in parts) + gap * (len(parts) - 1)
    c = Image.new("RGB", (w, h), (0, 0, 0))
    y = 0
    for p in parts:
        c.paste(p, (0, y)); y += p.height + gap
    return c

# 11.23 "더 산다"
a = hide_header_buttons(load("x1123_top"))
ul(a, (220, 247)); ul(a, (590, 618))
r = Image.open(D / "raw_x1123_rich.png").convert("RGB")
r = r.resize((round(r.width * 1200 / 1400), round(r.height * 1200 / 1400)), Image.LANCZOS)  # 위 조각과 같은 배율
b2 = r.crop((170, 20, 170 + a.width, r.height - 20))
bands = []
arr = np.asarray(b2.convert("L"))[:, 30:] > 150
rows = arr.sum(1) > 2; st = None
for y, v in enumerate(rows):
    if v and st is None: st = y
    if not v and st is not None:
        if y - st > 8: bands.append((st, y))
        st = None
ul(b2, bands[-1])
stack([a, b2], gap=10).save(D / "ul_1123.png")

# 12.02 "폭락 때 파는 건 가난한 사람"
a = hide_header_buttons(load("x1202_top")).crop((0, 0, 1175, 445))
b = load("x1202_poor")
ul(b, (215, 248))
stack([a, b], gap=20).save(D / "ul_1202.png")

# 12.06 오전 "100% 다 팔았다"
a = hide_header_buttons(load("x1206_sell")).crop((0, 0, 955, 590))
ul(a, (205, 229)); ul(a, (358, 383))
a.save(D / "ul_1206_sell.png")

# 12.06 오후 "다시 살 거냐? 네!"
a = hide_header_buttons(load("x1206_qa"), h=42).crop((0, 0, 778, 445))
ul(a, (104, 123)); ul(a, (135, 155)); ul(a, (415, 435))
a.save(D / "ul_1206_qa.png")

# 12.06 밤 사과
a = hide_header_buttons(load("x1206_sorry")).crop((0, 0, 1175, 345))
ul(a, (256, 288)); ul(a, (304, 336))
a.save(D / "ul_1206_sorry.png")

# 12.07 새벽 에스프레소
a = hide_header_buttons(load("x1207_espresso")).crop((0, 0, 1020, 680))
ul(a, (427, 454)); ul(a, (468, 494)); ul(a, (551, 576))
a.save(D / "ul_1207.png")

# 비트코인 1개월
a = load("g_btc1m")
ImageDraw.Draw(a).rectangle([1000, 50, 1267, 140], fill=a.getpixel((960, 30)))
ImageDraw.Draw(a).rectangle([30, 150, 476, 154], fill=RED)
a.save(D / "ul_btc.png")
print("ok")
