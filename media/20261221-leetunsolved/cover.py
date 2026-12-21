"""표지: 블랙박스 속 이진우(f13) + lay one + 인용 상자(방송 속 마지막 말)."""
import os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont, ImageOps
D = Path(__file__).resolve().parent; R = D.parents[1]; sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
W, H = 1080, 1350
T = os.environ.get("T", "그알 공개 '리트냥이' 블박\n20만 원 '자해공갈' 수법")  # 사용자 12.21
src = Image.open(D / "cand/f13.png").convert("RGB").crop((205, 128, 1389, 868))  # 1184x740
FX = float(os.environ.get("FX", 0.5))
base = ImageOps.fit(src, (W, H), Image.LANCZOS, centering=(FX, 0.5))
base.save(D / "cand/cover_bg.jpg", quality=95)
f = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(D / "cand/cover_bg.jpg")}], str(D / "_r"))[0]
Path(f).replace(D / "01.jpg"); (D / "_r").rmdir()
Q = os.environ.get("Q", "\"찾아보시면 아시겠지만\n싸게 해 드린 거\"")
QY = int(os.environ.get("QY", 600))
fq = ImageFont.truetype(str(R / "assets/fonts/Pretendard-Medium.otf"), 46)
im = Image.open(D / "01.jpg").convert("RGB"); d = ImageDraw.Draw(im)
ql = Q.split("\n"); qw = max(d.textlength(l, font=fq) for l in ql)
bw, bh = int(qw + 56), 30 + 62 * len(ql) + 6
bx = W - 40 - bw
d.rectangle((bx, QY, bx + bw, QY + bh), fill=(255, 255, 255), outline=(226, 32, 32), width=7)
for i, l in enumerate(ql):
    d.text((bx + 28, QY + 22 + i * 62), l, font=fq, fill=(17, 17, 17))
im.save(D / "01.jpg", quality=93); print("ok")
