"""20261208-aicall 반반 표지(위 AI 피클 / 아래 JTBC 실제 상담사 장면, 가운데 페이드 220). 사용: python half_cover.py <피클 그림> <결과>"""
import sys
import numpy as np
from PIL import Image, ImageOps
D = __import__("os").path.dirname(__import__("os").path.abspath(__file__)) + "/"
W, H, F = 1080, 1350, 220
top = ImageOps.fit(Image.open(sys.argv[1]).convert("RGB"), (W, H // 2 + F // 2), Image.LANCZOS, centering=(0.5, 0.45))
real = Image.open(D + "frames/v1_0122.jpg").convert("RGB").crop((0, 110, 1280, 720))
bot = ImageOps.fit(real, (W, H // 2 + F // 2), Image.LANCZOS, centering=(0.55, 0.5))
out = Image.new("RGB", (W, H))
out.paste(bot, (0, H - bot.height))
t = np.asarray(top).astype(float); o = np.asarray(out).astype(float)
y0 = H // 2 - F // 2
for y in range(top.height):
    if y < y0: o[y] = t[y]
    else:
        k = (y - y0) / F; k = k * k * (3 - 2 * k)
        o[y] = t[y] * (1 - k) + o[y] * k
Image.fromarray(o.clip(0, 255).astype("uint8")).save(sys.argv[2], quality=95)
