"""박상용 면직 표지: 12.10 징계위 출석 사진(연합) 4:5 + 인물 누끼·그림자 + 왼쪽 '주문' 의결서 카드(인물 뒤) + lay one shade 1.02. 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter
from cardnews.render import render

D = Path("media/20261215-parksy"); C = D / "cand"; W, H = 1080, 1350
E = lambda k, d: float(os.environ.get(k, d))
src = Image.open(C / "park_1210_law.jpg").convert("RGB")
per = Image.open(C / "person.png").convert("RGBA")
ch = src.height; cw = round(ch * 4 / 5); x0 = int(E("GX", 230))
box = (x0, 0, x0 + cw, ch)
bg = src.crop(box).resize((W, H), Image.LANCZOS)
pp = per.crop(box).resize((W, H), Image.LANCZOS)

# 의결서 카드 (주문 + 면직 줄)
eg = Image.open(C / "euigyul.jpg").convert("RGB").crop((120, 212, 480, 338))
CW = int(E("CW", 400)); eg = eg.resize((CW, round(eg.height * CW / eg.width)), Image.LANCZOS)
pad = 22
card = Image.new("RGB", (CW + pad * 2, eg.height + pad * 2), (255, 255, 255)); card.paste(eg, (pad, pad))
d = ImageDraw.Draw(card)
# 면직 줄 빨간 상자
fy0 = round(card.height * 0.55); fy1 = round(card.height * 0.86)
d.rectangle((18, fy0, card.width - 18, fy1), outline=(226, 32, 32), width=5)
cx, cy = int(E("CX", 34)), int(E("CY", 430))
sh = Image.new("L", (W, H), 0)
ImageDraw.Draw(sh).rounded_rectangle((cx + 10, cy + 14, cx + card.width + 10, cy + card.height + 14), radius=16, fill=170)
bg.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(18)))
m = Image.new("L", card.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, card.width - 1, card.height - 1), radius=16, fill=255)
bg.paste(card, (cx, cy), m)

# 인물 그림자 + 인물 (카드 위)
a = pp.split()[3]
shadow = Image.new("L", (W, H), 0); shadow.paste(a.point(lambda v: int(v * 0.75)), (18, 14))
bg.paste(Image.new("RGB", (W, H)), (0, 0), shadow.filter(ImageFilter.GaussianBlur(22)))
bg.paste(pp.convert("RGB"), (0, 0), a.filter(ImageFilter.GaussianBlur(1)))
bg.save(C / "cover_bg.jpg", quality=95)

T = os.environ.get("COVER", "이 대통령 수사한 검사 '면직'\n\"진실을 징계할 수는 없다\"")
files = render([{"t": T, "b": "", "lay": "one", "shade": float(os.environ.get("SHADE", 1.02)), "image": str(C / "cover_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / os.environ.get("OUTF","01.jpg"), quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
