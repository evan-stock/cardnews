"""반반 표지(12.17 사용자 요청): 왼쪽 대한항공 승무원(대한항공 공식 사진, 얼굴 모자이크) + 오른쪽 아시아나 A380 앞부분(위키미디어 공용 HL7625, 로고 크게), 가운데 220px 페이드. 저장소 루트에서 실행."""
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
# 오른쪽: 아시아나 A380 앞부분(로고 크게, 12.17 사용자 요청). 캡처 972x1982, 기수 x=32, 'AIRLINES' 끝 x=900, 동체 위 y=680
P = np.asarray(Image.open(C / "asiana_a380_front.png").convert("RGB"))
sc = float(os.environ.get("PSC", 0.58)); nose = E("NOSE", 130); ptop = E("PTOP", 470)
cl = round(32 - nose / sc); ct = round(680 - ptop / sc); cw, ch = round(650 / sc), round(H / sc)
pl, pt = max(0, -cl), max(0, -ct); pb = max(0, ct + ch - P.shape[0]); pr = max(0, cl + cw - P.shape[1])
Q = np.pad(P, ((0, pb), (pl, pr), (0, 0)), mode="reflect")
if pt:  # 위는 하늘색으로 채움
    sky = P[:15].reshape(-1, 3).mean(0); Q = np.concatenate([np.tile(sky, (pt, Q.shape[1], 1)).astype(np.uint8), Q])
Rt = Image.fromarray(Q[ct + pt:ct + pt + ch, cl + pl:cl + pl + cw]).resize((650, H), Image.LANCZOS)
a = np.zeros((H, W, 3), np.float32); a[:, :650] = np.asarray(L); 
r = np.asarray(Rt).astype(np.float32)
x0 = 430
for x in range(x0, W):
    t = min(1, (x - x0) / 220); t = t * t * (3 - 2 * t)
    a[:, x] = a[:, x] * (1 - t) + r[:, x - x0] * t if x < 650 else r[:, x - x0]
Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(C / "cover_half_bg.jpg", quality=95)
T = os.environ.get("COVER", "합병 전 아시아나 마지막 날\n\"질질 짜고 불쌍한 척\"\n'대한항공 직원'의 조롱")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "thin": 2, "image": str(C / "cover_half_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_half_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94)
for f in files: os.remove(f)
(D / "_r").rmdir()
