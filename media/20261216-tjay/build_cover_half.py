"""표지 반반: 왼쪽 숨진 셰프 재키 량 추모 사진(가족 제공, 스카이뉴스) / 오른쪽 뮤비 속 우는 빨간 후드 소년, 가운데 220px smoothstep 페이드 + lay one shade 1.02. 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
import numpy as np
from PIL import Image
from cardnews.render import render
D = Path("media/20261216-tjay"); C = D / "cand"
W, H = 1080, 1350
PH = int(os.environ.get("PH", 940))
def panel(path, fx, ph):
    im = Image.open(path).convert("RGB")
    s = ph / im.height; im = im.resize((round(im.width * s), ph), Image.LANCZOS)
    cx = round(fx * s); x0 = max(0, min(im.width - 760, cx - 380))
    a = np.zeros((H, 760, 3), np.float32); a[:ph] = np.asarray(im.crop((x0, 0, x0 + 760, ph)), np.float32)
    tt = np.clip((np.arange(H) - (ph - 260)) / 260.0, 0, 1); a *= (1 - tt * tt * (3 - 2 * tt))[:, None, None]
    return Image.fromarray(a.astype(np.uint8))
L = panel(C / os.environ.get("LIMG", "liang_memorial.png"), float(os.environ.get("LFX", 760)), int(os.environ.get("LPH", 820)))
Rt = panel(C / "f205_cry.jpg", float(os.environ.get("RFX", 600)), PH)
a = np.zeros((H, W, 3), np.float32)
la = np.asarray(L, np.float32); ra = np.asarray(Rt, np.float32)
# 왼쪽 패널은 x -110..650, 오른쪽은 430..1190
a[:, 0:650] = la[:, 110:760]
t = (np.arange(220) / 219.0); t = t * t * (3 - 2 * t)
blend = la[:, 540:760] * (1 - t[None, :, None]) + ra[:, 0:220] * t[None, :, None]
a[:, 430:650] = blend
a[:, 650:1080] = ra[:, 220:650]
Image.fromarray(a.clip(0, 255).astype(np.uint8)).save(C / "half_raw.jpg", quality=95)
if os.environ.get("GEM"):  # 크롬 제미나이(규리) 화질 개선본: 오른쪽 소년은 반반 개선본, 왼쪽 재키 량은 단독 복원본(liang_gemini.png)
    g = np.asarray(Image.open(C / "gemini_up.jpg").convert("RGB"), np.float32)
    out = g.copy(); out[:, 0:430] = la[:, 110:540]
    out[:, 430:650] = la[:, 540:760] * (1 - t[None, :, None]) + g[:, 430:650] * t[None, :, None]
    Image.fromarray(out.clip(0, 255).astype(np.uint8)).save(C / "half_raw.jpg", quality=95)
T = os.environ.get("COVER", "뉴욕 아시안 혐오 범죄 가해자\n'옹호 뮤비' 낸 美 래퍼")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(C / "half_raw.jpg")},
                {"t": "x", "b": "", "image": str(C / "half_raw.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / os.environ.get("OUT", "01.jpg"), quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
