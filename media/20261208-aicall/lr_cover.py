"""20261208-aicall 좌우 반반 표지(왼쪽 AI 피클 세로 / 오른쪽 JTBC 상담사 자료화면, 가운데 페이드 220). 사용: python lr_cover.py <피클> <피클 가운데 x비율> <결과>"""
import sys
import numpy as np
from PIL import Image
D = __import__("os").path.dirname(__import__("os").path.abspath(__file__)) + "/"
W, H, F = 1080, 1350, 220
HW = W // 2 + F // 2  # 650
def side(im, cx):
    im = im.resize((round(im.width * H / im.height), H), Image.LANCZOS)
    x = min(max(round(im.width * cx - HW / 2), 0), im.width - HW)
    return im.crop((x, 0, x + HW, H))
L = side(Image.open(sys.argv[1]).convert("RGB"), float(sys.argv[2]))
R = side(Image.open(D + "frames/v1_0122.jpg").convert("RGB").crop((0, 110, 1280, 720)), 0.70)
l = np.asarray(L).astype(float); r = np.asarray(R).astype(float)
o = np.zeros((H, W, 3))
o[:, :W // 2 - F // 2] = l[:, :W // 2 - F // 2]
o[:, W // 2 + F // 2:] = r[:, F:]
for x in range(W // 2 - F // 2, W // 2 + F // 2):
    k = (x - (W // 2 - F // 2)) / F; k = k * k * (3 - 2 * k)
    o[:, x] = l[:, x] * (1 - k) + r[:, x - (W // 2 - F // 2)] * k
Image.fromarray(o.clip(0, 255).astype("uint8")).save(sys.argv[3], quality=95)
