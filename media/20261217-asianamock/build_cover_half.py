"""반반 표지(12.17 사용자 요청): 왼쪽 대한항공 승무원(대한항공 공식 사진) + 오른쪽 아시아나 꼬리날개(KBS 12.16), 가운데 220px 페이드. 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
import numpy as np
from PIL import Image, ImageFilter
from cardnews.render import render
D = Path("media/20261217-asianamock"); C = D / "cand"; W, H = 1080, 1350
E = lambda k, d: int(os.environ.get(k, d))
L = Image.open(C / "ke_crew_top.png").convert("RGB")
lx = E("LX", 690); L = L.crop((lx, 0, lx + 480, 997)).resize((650, H), Image.LANCZOS)
_t = L.crop((300, 640, 392, 684)).filter(ImageFilter.GaussianBlur(6)); L.paste(_t, (300, 640))  # 이름표 흐림
Rt = Image.open(C / "kbs49_tail.png").convert("RGB")
rx = E("RX", 560); Rt = Rt.crop((rx, 0, rx + 347, 720)).resize((650, H), Image.LANCZOS).filter(ImageFilter.UnsharpMask(2, 60, 2))
a = np.zeros((H, W, 3), np.float32); a[:, :650] = np.asarray(L); 
r = np.asarray(Rt).astype(np.float32)
x0 = 430
for x in range(x0, W):
    t = min(1, (x - x0) / 220); t = t * t * (3 - 2 * t)
    a[:, x] = a[:, x] * (1 - t) + r[:, x - x0] * t if x < 650 else r[:, x - x0]
Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(C / "cover_half_bg.jpg", quality=95)
T = os.environ.get("COVER", "\"낼부터 일 안하면 진짜 뚝배기 내려친다\"\n아시아나 조롱하는 '대한항공 직원들'")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(C / "cover_half_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_half_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94)
for f in files: os.remove(f)
(D / "_r").rmdir()
