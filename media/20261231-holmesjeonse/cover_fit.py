"""표지(위: 2019년 방송 속 집 + 프로그램 로고 / 아래: 기자회견에 나선 세입자). 저장소 맨 위에서 bg → cover_lay_one.py → logo 순서로 실행."""
import sys
import numpy as np
from PIL import Image, ImageFilter
D = "media/20261231-holmesjeonse/"; L = Image.LANCZOS; Y = 440
def crop(p, x0, y0, x1, y1):
    im = Image.open(p).convert("RGB"); k = im.width / 1920
    return im.crop(tuple(int(v * k) for v in (x0, y0, x1, y1))).resize((1080, round(1080 * (y1 - y0) / (x1 - x0))), L)
if sys.argv[1] == "bg":
    b = crop(D + "cand/f_bldg.png", 110, 262, 1800, 955); u = crop(D + "video/up_u.png", 500, 146, 1850, 975)
    z = Image.new("RGB", (1080, 1350), (6, 6, 6)); z.paste(u, (0, Y)); h = Y + u.height
    f = np.clip((h - np.arange(1350)) / 200, 0, 1); f = (f * f * (3 - 2 * f))[:, None, None]
    z = Image.fromarray((np.asarray(z) * f + 6 * (1 - f)).astype("uint8"))
    z.paste(b.crop((0, b.height - Y, 1080, b.height)), (0, 0)); z.paste((255, 255, 255), (0, Y - 3, 1080, Y + 3)); z.save(D + "cand/fit_bg.png")
else:
    im = Image.open(sys.argv[2]); l = Image.open(D + "cand/art_poster.png").convert("RGB").crop((1341, 169, 2043, 554)).resize((330, 181), L)
    s = Image.new("L", im.size); s.paste(170, (40, 40, 376, 227)); im.paste((0, 0, 0), (0, 0), s.filter(ImageFilter.GaussianBlur(14)))
    im.paste(l, (36, 32)); im.save(sys.argv[2], quality=95)
