"""반반 표지(12.16 사용자 요청): 왼쪽 AI 12월 크리스마스 트리 눈 광장(크롬 제미나이, v3) + 오른쪽 대구 벚꽃 영상 장면, 가운데 220px smoothstep 페이드. 저장소 루트에서 실행."""
import os
from pathlib import Path
import numpy as np
from PIL import Image
R = Path(__file__).resolve().parents[2]; os.chdir(R)
D = Path("media/20261216-daegublossom"); C = D / "cand"
a, b = Image.open(C / "ai_top.png").convert("RGB"), Image.open(C / "ai_bot.png").convert("RGB")
k = a.width / 756; off = round((873 - 471) * k)
ai = Image.new("RGB", (a.width, a.height + b.height - off)); ai.paste(a, (0, 0)); ai.paste(b.crop((0, off, b.width, b.height)), (0, a.height))
ai.save(C / "ai_winter.jpg", quality=95)
E = lambda n, d: float(os.environ.get(n, d))
# 왼쪽: 해·나무가 보이게
y0, y1 = int(E("AY0", 100)), int(E("AY1", 1700)); s = 1350 / (y1 - y0)
L = ai.crop((0, y0, ai.width, y1)).resize((round(ai.width * s), 1350), Image.LANCZOS)
lx = int(E("LX", 105)); L = L.crop((lx, 0, lx + 650, 1350))
# 오른쪽: 벚꽃 장면(원본 박힌 문구 위까지)
f = Image.open(C / "blossom_up.jpg").convert("RGB")  # 크롬 제미나이 화질 개선본(원본 f4.2 위쪽 720x900)
f = f.resize((round(f.width * 1350 / f.height), 1350), Image.LANCZOS)
rx = int(E("RX", 405)); Rr = f.crop((rx, 0, rx + 650, 1350))
out = np.zeros((1350, 1080, 3), np.float32)
la, ra = np.asarray(L, np.float32), np.asarray(Rr, np.float32)
out[:, :430] = la[:, :430]; out[:, 650:] = ra[:, 220:]
t = np.linspace(0, 1, 220)[None, :, None]; t = t * t * (3 - 2 * t)
out[:, 430:650] = la[:, 430:650] * (1 - t) + ra[:, :220] * t
Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(C / "cover_half.jpg", quality=95)
