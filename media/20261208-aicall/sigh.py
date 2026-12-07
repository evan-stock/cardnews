import numpy as np
from PIL import Image, ImageDraw, ImageFilter
from scipy.ndimage import binary_fill_holes
D = __import__("os").path.dirname(__import__("os").path.abspath(__file__)) + "/"
S = 4
im = Image.open(D + "cand/pk_chars.png").convert("RGB").crop((1300, 1300, 1900, 1900))
a = np.asarray(im).astype(int)
gv = a[..., 1] - np.maximum(a[..., 0], a[..., 2])
body = binary_fill_holes(gv > 40)
soft = np.clip((gv - 10) / 40, 0, 1)  # 가장자리 부드럽게
alpha = np.where(body, 1.0, soft) * (binary_fill_holes(gv > 10))
ch = im.convert("RGBA"); ch.putalpha(Image.fromarray((alpha * 255).astype("uint8")))
dark = (a.sum(-1) < 150) & body
ys, xs = np.nonzero(dark)
eyes = [(xs[s].min(), ys[s].min(), xs[s].max(), ys[s].max()) for s in (xs < 300, xs >= 300)]
big = ch.resize((600 * S, 600 * S), Image.LANCZOS)
arr = np.asarray(im)
for i, (x0, y0, x1, y1) in enumerate(eyes):
    col = tuple(int(c) for c in arr[int(y0 - 14), int((x0 + x1) / 2)])
    x0, y0, x1, y1 = [v * S for v in (x0, y0, x1, y1)]
    h = y1 - y0
    cut = y0 + h * 0.56
    tilt = h * 0.07 * (1 if i == 0 else -1)
    pad = 20 * S
    lid = Image.new("L", big.size, 0)
    ImageDraw.Draw(lid).polygon([(x0 - pad, y0 - pad), (x1 + pad, y0 - pad), (x1 + pad, cut - tilt), (x0 - pad, cut + tilt)], fill=255)
    ea = Image.new("L", big.size, 0); ImageDraw.Draw(ea).ellipse((x0 - 7 * S, y0 - 7 * S, x1 + 7 * S, y1 + 7 * S), fill=255)
    lm = Image.fromarray(np.minimum(np.asarray(lid), np.asarray(ea))).filter(ImageFilter.GaussianBlur(S))
    big.paste(Image.new("RGBA", big.size, col + (255,)), mask=lm)
    # 눈꺼풀 아래 옅은 그림자 + 굵은 선
    sh = Image.new("RGBA", big.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).line([(x0, cut + tilt + 5 * S), (x1, cut - tilt + 5 * S)], fill=(0, 60, 20, 90), width=6 * S)
    big = Image.alpha_composite(big, sh.filter(ImageFilter.GaussianBlur(3 * S)))
    ImageDraw.Draw(big).line([(x0 - 3 * S, cut + tilt), (x1 + 3 * S, cut - tilt)], fill=(20, 20, 20, 255), width=8 * S)
big.resize((1200, 1200), Image.LANCZOS).save(D + "cand/clover_sigh.png")
