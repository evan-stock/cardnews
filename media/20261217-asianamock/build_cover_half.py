"""반반 표지(12.17 사용자 요청): 왼쪽 대한항공 승무원(대한항공 공식 사진, 얼굴 모자이크) + 오른쪽 아시아나 A350(위키미디어 공용 HL8383, 로고·꼬리 보이게), 가운데 220px 페이드. 저장소 루트에서 실행."""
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
fx0, fy0, fx1, fy1 = 190, 160, 430, 420  # 얼굴 모자이크(12.17 사용자 요청)
_f = L.crop((fx0, fy0, fx1, fy1)); _f = _f.resize(((fx1 - fx0) // 24, (fy1 - fy0) // 24), Image.BILINEAR).resize(_f.size, Image.NEAREST); L.paste(_f, (fx0, fy0))
P = Image.open(C / "asiana_plane.png").convert("RGB")  # 1568x740, 비행기 x 60~1390
pa = np.asarray(P).astype(np.float32)
sky = pa[:, 1440:1560].mean(1)  # 줄별 하늘색
yy = np.arange(pa.shape[0]); co = [np.polyfit(yy, sky[:, c], 1) for c in range(3)]
sc = float(os.environ.get("PSC", 0.43)); pw, ph = round(P.width * sc), round(P.height * sc)
py = E("PY", 300); px = E("PX", 650 - pw + 30)  # 패널 안 위치(코 끝이 오른쪽 가장자리 근처)
Ys = (np.arange(H) - py) / sc
Rt = np.stack([np.polyval(co[c], Ys) for c in range(3)], -1)[:, None, :].repeat(650, 1)
Ps = np.asarray(P.resize((pw, ph), Image.LANCZOS)).astype(np.float32)
m = np.ones(ph); fe = 25; m[:fe] = np.linspace(0, 1, fe); m[-fe:] = np.linspace(1, 0, fe)
x_a, x_b = max(0, px), min(650, px + pw)
seg = Ps[:, x_a - px:x_b - px]
Rt[py:py + ph, x_a:x_b] = Rt[py:py + ph, x_a:x_b] * (1 - m[:, None, None]) + seg * m[:, None, None]
Rt = Image.fromarray(Rt.clip(0, 255).astype(np.uint8))
a = np.zeros((H, W, 3), np.float32); a[:, :650] = np.asarray(L); 
r = np.asarray(Rt).astype(np.float32)
x0 = 430
for x in range(x0, W):
    t = min(1, (x - x0) / 220); t = t * t * (3 - 2 * t)
    a[:, x] = a[:, x] * (1 - t) + r[:, x - x0] * t if x < 650 else r[:, x - x0]
Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(C / "cover_half_bg.jpg", quality=95)
T = os.environ.get("COVER", "\"질질 짜고 불쌍한 척\"\n마지막 아시아나 본 '대한항공 직원'")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(C / "cover_half_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_half_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94)
for f in files: os.remove(f)
(D / "_r").rmdir()
