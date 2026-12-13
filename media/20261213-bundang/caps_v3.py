"""v3 추가 엑스 캡처 카드: 나경원(7.21), 대통령 불법투기 글(12.13 08:57)."""
import sys; from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from PIL import Image, ImageDraw
import importlib.util
C = Path(__file__).parent / "cand"
import numpy as np
RED = (226, 32, 32)
def rows(im, thr=120):
    a = np.asarray(im.convert("L")) < thr; on = a.sum(1) > 0; out, y = [], 0
    while y < len(on):
        if on[y]:
            y0 = y
            while y < len(on) and on[y]: y += 1
            if y - y0 > 8:
                xs = np.where(a[y0:y].any(0))[0]; out.append((y0, y, int(xs[0]), int(xs[-1])))
        y += 1
    return out
def ul(im, segs):
    d = ImageDraw.Draw(im)
    for y0, y1, x0, x1 in segs: d.rectangle((x0, y1 + 6, x1, y1 + 11), fill=RED)
n = Image.open(C / "raw_nakw.png").convert("RGB")
ImageDraw.Draw(n).rectangle((1390, 0, n.width, 90), fill=(255, 255, 255))
r = rows(n); print("nakw", r)
ul(n, [x for x in r if 360 < x[0] < 380])
n.crop((0, 0, n.width, n.height)).save(C / "c_nakw.jpg", quality=95)
k0 = Image.open(C / "raw_pres_crack.png").convert("RGB"); k = Image.new("RGB", (k0.width, k0.height + 24), (255, 255, 255)); k.paste(k0, (0, 0))
ImageDraw.Draw(k).rectangle((1390, 0, k.width, 90), fill=(255, 255, 255))
r = rows(k); print("crack", r)
ul(k, [(426, 467, 1188, 1522), (490, 530, 38, 76)])
k.save(C / "c_crack.jpg", quality=95)
