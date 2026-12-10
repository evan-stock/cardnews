"""사용자 12.10 '우리 규칙 아니지 않냐': 화보 사진(user_up2) 인물을 오른쪽으로 보내려고 왼쪽에 벽을 이어 붙인 원본(user_shift.jpg)을 만든다."""
import sys
from PIL import Image, ImageFilter
import numpy as np
C = "media/20261210-shuhua/cand/"
im = Image.open(C + "user_up2.jpg").convert("RGB"); a = np.asarray(im).astype(float)
h, w, _ = a.shape; pad = int(sys.argv[1]) if len(sys.argv) > 1 else 700
col = a[:, 0:30].mean(axis=1)            # 줄마다 왼쪽 끝 색
wall_end = int(h * 0.30)                 # 위 30%는 확실히 벽
top = col[:wall_end].mean(axis=0)
rows = np.zeros((h, 3))
for y in range(h):
    t = y / h
    rows[y] = col[y] if y < wall_end else top * (1 - 0.35 * (t - 0.30) / 0.70)  # 아래로 갈수록 조금 어둡게
bg = np.repeat(rows[:, None, :], pad + w, axis=1)
# 가장자리 쪽으로 살짝 밝은 빛(원본 조명 느낌)
xs = np.linspace(0, 1, pad + w)[None, :, None]; bg = bg * (0.93 + 0.07 * xs)
out = Image.fromarray(bg.clip(0, 255).astype("uint8")).filter(ImageFilter.GaussianBlur(30))
# 원본을 오른쪽에 붙이되 왼쪽 120px는 부드럽게 섞는다
m = Image.new("L", (w, h), 255); ramp = np.tile(np.linspace(0, 255, 120), (h, 1)).astype("uint8")
m.paste(Image.fromarray(ramp), (0, 0))
out.paste(im, (pad, 0), m)
out.save(C + "user_shift.jpg", quality=95); print(out.size)
