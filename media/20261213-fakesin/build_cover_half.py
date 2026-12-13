"""반반 표지: 왼쪽 한준호(뉴스1 황기선, 12.10 청문회, 오른쪽 봄) + 오른쪽 이재명 대통령(뉴스1 청와대통신사진기자단, 12.10, 왼쪽 봄).
각 높이 1350, 650px씩 잘라 가운데 220px smoothstep 페이드. 얼굴 x=270/810. 워터마크는 자른 범위 밖."""
from pathlib import Path
from PIL import Image
import numpy as np
C = Path(__file__).resolve().parent / "cand"; W, H = 1080, 1350

PH = 1000  # 사진 높이(맨 위부터), 아래는 페이드로 검정(lay one 기준: 아래 250px 안팎 페이드 후 글씨)
def half(path, face_x, target_x, x0_final):
    im = Image.open(path).convert("RGB")
    k = PH / im.height
    im = im.resize((round(im.width * k), PH), Image.LANCZOS)
    fx = face_x * k
    left = round(fx - (target_x - x0_final))
    return im.crop((left, 0, left + 650, PH))

han = half(C / "raw_hanphoto.png", 640, 230, 0)      # 최종 x 0~650
pres = half(C / "raw_presphoto.png", 790, 850, 430)  # 최종 x 430~1080
a = np.zeros((H, W, 3)); a[:PH, :650] = np.asarray(han); b = np.zeros((H, W, 3)); b[:PH, 430:] = np.asarray(pres)
t = np.clip((np.arange(W) - 430) / 220, 0, 1); t = t * t * (3 - 2 * t)
out = a * (1 - t)[None, :, None] + b * t[None, :, None]
v = np.clip((PH - np.arange(H)) / 260, 0, 1); v = v * v * (3 - 2 * v); out = out * v[:, None, None]
Image.fromarray(out.astype(np.uint8)).save(C / "cover_half.jpg", quality=95)
print("ok")
