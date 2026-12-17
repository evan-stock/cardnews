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
bgim = Image.fromarray(a.clip(0, 255).astype(np.uint8))
bgim.save(C / "cover_half_bg.jpg", quality=95)
T = os.environ.get("COVER", "합병 전 아시아나 마지막 날\n'대한항공 직원'의 조롱")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(C / "cover_half_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_half_bg.jpg")}], str(D / "_r"))
out = Image.open(files[0]).convert("RGB")
# 캡처 카드(12.17 사용자 요청): 블라인드 원문 "질질짜고 불쌍한 척" 한 줄, 제목 바로 위 가운데(사용자 지정). 어둡기 그라데이션 위에 붙인다
from PIL import ImageDraw
cap = Image.open(C / "c7_show.jpg").convert("RGB").crop((20, 268, 830, 400))
cw = E("CW", 760); cap = cap.resize((cw, round(cap.height * cw / cap.width)), Image.LANCZOS)
cx, cy = (W - cw) // 2, E("CY", 0) or None; rad = 18
cy = cy or (E("TITLE_TOP", 1010) - 24 - cap.height)
mk = Image.new("L", cap.size, 0); ImageDraw.Draw(mk).rounded_rectangle((0, 0, cap.width - 1, cap.height - 1), rad, fill=255)
sh = Image.new("L", (cap.width + 80, cap.height + 80), 0); ImageDraw.Draw(sh).rounded_rectangle((40, 48, 40 + cap.width, 48 + cap.height), rad, fill=150)
sh = sh.filter(ImageFilter.GaussianBlur(16)); out.paste(Image.new("RGB", sh.size, (0, 0, 0)), (cx - 40, cy - 40), sh)
out.paste(cap, (cx, cy), mk)
ImageDraw.Draw(out).rounded_rectangle((cx, cy, cx + cap.width - 1, cy + cap.height - 1), rad, outline=(110, 110, 118), width=2)
out.save(D / "01.jpg", quality=94)
for f in files: os.remove(f)
(D / "_r").rmdir()
