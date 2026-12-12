"""반반 표지 AI판(사용자 12.13: 영상 말고 AI 생성). 왼쪽 밤 배달 오토바이 행렬, 오른쪽 음식 배달 기사. 둘 다 gemini-3.1-flash-image 생성."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
from playwright.sync_api._generated import BrowserType
_o = BrowserType.launch
BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image
from cardnews.render import render
D = Path("media/20261213-bitu4050"); C = D / "cand"
H, LW, FS = 980, 650, 200
def strip(name, x, w):
    im = Image.open(C / name).convert("RGB"); s = H / im.height
    im = im.resize((round(im.width * s), H), Image.LANCZOS); return im.crop((x, 0, x + w, H))
L = strip("bitu_riders.jpg", 40, LW)
Rt = strip("bitu_delivery.jpg", 20, 1080 - (LW - FS))
out = Image.new("RGB", (1080, 1350)); out.paste(Rt, (LW - FS, 0))
mask = Image.new("L", (LW, H), 255)
for x in range(LW - FS, LW):
    t = (x - (LW - FS)) / FS; mask.paste(int(255 * (1 - t * t * (3 - 2 * t))), (x, 0, x + 1, H))
out.paste(L, (0, 0), mask)
FD = 240; m = Image.linear_gradient("L").resize((1080, FD))
out.paste(Image.new("RGB", (1080, FD)), (0, H - FD), m)
out.save(C / "cover_ai.jpg", quality=95)
render([{"lay": "one", "image": str(C / "cover_ai.jpg"), "t": "빚투 실패로 전재산 잃은\n'4050' 노후 근황", "b": ""}], str(D / "cov_ai"))
