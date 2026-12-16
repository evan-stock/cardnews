"""표지: 4개 대학 시국선언 비교 이미지(얼굴 모자이크) 위에 꽉 + 아래 lay one 제목. 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image
from cardnews.render import render
D = Path("media/20261216-sigookface"); C = D / "cand"; W, H = 1080, 1350
g = Image.open(C / "compare_mosaic.png").convert("RGB")
g = g.crop((0, 0, g.width, 1124))
X0 = int(os.environ.get("X0", 0)); g = g.crop((X0, 0, g.width, g.height))
g = g.resize((W, round(g.height * W / g.width)), Image.LANCZOS)
bg = Image.new("RGB", (W, H), (0, 0, 0)); bg.paste(g, (0, int(os.environ.get("Y0", 0))))
out = os.environ.get("OUT", "cover")
bg.save(C / f"{out}_bg.jpg", quality=95)
T = os.environ.get("COVER", "조희대 탄핵 찬성 시국선언\n'같은 얼굴' 나온 이유")
files = render([{"t": T, "b": "", "lay": "one", "shade": float(os.environ.get("SHADE", 1.02)), "image": str(C / f"{out}_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / f"{out}_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(C / f"{out}.jpg", quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
