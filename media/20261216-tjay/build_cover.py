"""표지: 뮤비 속 경찰차 안에서 우는 빨간 후드 소년(위) + 릴 티제이 얼굴 카드(제목 위 왼쪽) + lay one shade 1.02. 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter
from cardnews.render import render
D = Path("media/20261216-tjay"); C = D / "cand"
W, H = 1080, 1350
TOPH = int(os.environ.get("TOPH", 900)); OFF = int(os.environ.get("OFF", 230))
src = Image.open(C / "f205_cry.jpg").convert("RGB")
s = TOPH / src.height; sc = src.resize((round(src.width * s), TOPH), Image.LANCZOS)
raw = Image.new("RGB", (W, H), (0, 0, 0)); raw.paste(sc.crop((OFF, 0, OFF + W, TOPH)), (0, 0))
# 아래 260px 페이드
fade = Image.new("L", (1, TOPH)); 
for y in range(TOPH):
    t = max(0, (y - (TOPH - 260)) / 260); fade.putpixel((0, y), round(255 * (1 - t * t * (3 - 2 * t))))
fade = fade.resize((W, TOPH)); blk = Image.new("RGB", (W, TOPH), (0, 0, 0))
raw.paste(Image.composite(raw.crop((0, 0, W, TOPH)), blk, fade), (0, 0))
raw.save(C / "cover_raw.jpg", quality=95)
T = os.environ.get("COVER", "지하철 살인 혐의 12살 감싼 美 래퍼\n'\"12살한테 종신형?\"'")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(C / "cover_raw.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_raw.jpg")}], str(D / "_r"))
im = Image.open(files[0]).convert("RGB")
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
if os.environ.get("CARD", "1") == "1":
    tj = Image.open(C / "f135_tjay.jpg").convert("RGB").crop((720, 20, 1116, 560))
    cw = int(os.environ.get("CW", 280)); ch = round(cw * tj.height / tj.width)
    tj = tj.resize((cw, ch), Image.LANCZOS)
    cx, cy = int(os.environ.get("CX", 70)), int(os.environ.get("CY", 560))
    m = Image.new("L", (cw, ch), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, cw - 1, ch - 1), 22, fill=255)
    sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx + 8, cy + 12, cx + cw + 8, cy + ch + 12), 22, fill=170)
    sh = sh.filter(ImageFilter.GaussianBlur(18)); im.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), sh)
    bd = Image.new("L", (cw + 12, ch + 12), 0); ImageDraw.Draw(bd).rounded_rectangle((0, 0, cw + 11, ch + 11), 26, fill=255)
    im.paste(Image.new("RGB", (cw + 12, ch + 12), (255, 255, 255)), (cx - 6, cy - 6), bd)
    im.paste(tj, (cx, cy), m)
im.save(D / os.environ.get("OUT", "01.jpg"), quality=94)
