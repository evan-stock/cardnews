"""반반 표지(사용자 12.13 요청: 유튜브 썸네일처럼 왼쪽 오토바이 행렬, 오른쪽 음식 배달).
왼쪽 = 원본 유튜브 썸네일 왼쪽(글자 없는 위쪽만), 오른쪽 = 영상 3:27 엘리베이터 배달 봉투 장면. 가운데 220px 페이드."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
from playwright.sync_api._generated import BrowserType
_o = BrowserType.launch
BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageEnhance
from cardnews.render import render
D = Path("media/20261213-bitu4050"); C = D / "cand"
H = 940
def strip(name, x0, w, box=None):
    im = Image.open(C / name).convert("RGB")
    if box: im = im.crop(box)
    s = H / im.height; im = im.resize((round(im.width * s), H), Image.LANCZOS)
    x = max(0, min(im.width - w, round(x0 * s))); return im.crop((x, 0, x + w, H))
LW, FS = 740, 220  # 왼쪽 폭, 페이드 폭
L = strip("thumb_left.png", 520, LW, (0, 8, 1456, 825))
Rt = strip("elev207.png", 560, 1080 - (LW - FS), (0, 0, 1389, 868))
out = Image.new("RGB", (1080, 1350)); out.paste(Rt, (LW - FS, 0))
mask = Image.new("L", (LW, H), 255)
for x in range(LW - FS, LW):
    t = (x - (LW - FS)) / FS; mask.paste(int(255 * (1 - t * t * (3 - 2 * t))), (x, 0, x + 1, H))
out.paste(L, (0, 0), mask)
FD = 230; m = Image.linear_gradient("L").resize((1080, FD))
out.paste(Image.new("RGB", (1080, FD)), (0, H - FD), m)
ImageEnhance.Sharpness(out).enhance(1.15).save(C / "cover_half.jpg", quality=95)
render([{"lay": "one", "image": str(C / "cover_half.jpg"), "t": "빚투 실패로 전재산 잃은\n'4050' 노후 근황", "b": ""}], str(D / "cov_half"))
