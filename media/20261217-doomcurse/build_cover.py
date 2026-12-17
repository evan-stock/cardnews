"""표지: 둠스데이 코리아 스페셜 예고편 닥터 둠 장면(위) + 로튼토마토 44% 카드(제목 위 왼쪽) + lay one shade 1.02. 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter
from cardnews.render import render
D = Path("media/20261217-doomcurse"); C = D / "cand"
W, H = 1080, 1350
TOPH = int(os.environ.get("TOPH", 960)); CXF = int(os.environ.get("CXF", 1000))
src = Image.open(C / os.environ.get("SRC", "f73.jpg")).convert("RGB").crop((0, 140, 1920, 942))
s = TOPH / src.height; sc = src.resize((round(src.width * s), TOPH), Image.LANCZOS)
cx = round(CXF * s); off = max(0, min(sc.width - W, cx - W // 2))
raw = Image.new("RGB", (W, H), (0, 0, 0)); raw.paste(sc.crop((off, 0, off + W, TOPH)), (0, 0))
fade = Image.new("L", (1, TOPH))
for y in range(TOPH):
    t = max(0, (y - (TOPH - 260)) / 260); fade.putpixel((0, y), round(255 * (1 - t * t * (3 - 2 * t))))
fade = fade.resize((W, TOPH)); blk = Image.new("RGB", (W, TOPH), (0, 0, 0))
raw.paste(Image.composite(raw.crop((0, 0, W, TOPH)), blk, fade), (0, 0))
raw.save(C / "cover_raw.jpg", quality=95)
T = os.environ.get("COVER", "어벤져스 시리즈 첫 '썩은 토마토'\n'닥터 둠 저주' 소환된 이유")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(C / "cover_raw.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_raw.jpg")}], str(D / "_r"))
im = Image.open(files[0]).convert("RGB")
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
if os.environ.get("CARD", "1") == "1":
    rt = Image.open(C / "rt_doomsday.png").convert("RGB").crop((356, 14, 980, 190))
    cw = int(os.environ.get("CW", 330)); ch = round(cw * rt.height / rt.width)
    rt = rt.resize((cw, ch), Image.LANCZOS)
    x0, y0 = int(os.environ.get("CX", 70)), int(os.environ.get("CY", 700))
    m = Image.new("L", (cw, ch), 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, cw - 1, ch - 1), 18, fill=255)
    sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((x0 + 8, y0 + 12, x0 + cw + 8, y0 + ch + 12), 18, fill=170)
    sh = sh.filter(ImageFilter.GaussianBlur(18)); im.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), sh)
    im.paste(rt, (x0, y0), m)
im.save(D / os.environ.get("OUT", "01.jpg"), quality=94)
