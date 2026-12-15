"""표지: 12.14 출시 행사 배경훈 부총리(연합뉴스 사진, 조선비즈 게재) 가로 사진을 위부터 채우고 아래 페이드 + lay one. 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw
from cardnews.render import render
D = Path("media/20261215-moduai"); C = D / "cand"; W, H = 1080, 1350
E = lambda k, d: float(os.environ.get(k, d))
src = Image.open(C / os.environ.get("SRC", "bae_launch.jpg")).convert("RGB")
x0, x1, y0 = int(E("X0", 520)), int(E("X1", 4120)), int(E("Y0", 300))
top = src.crop((x0, y0, x1, src.height)); top = top.resize((W, round(top.height * W / top.width)), Image.LANCZOS)
bg = Image.new("RGB", (W, H)); oy = int(E("OY", 40)); bg.paste(top, (0, oy))
fade = int(E("FADE", 280)); th = top.height + oy
m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
for y in range(H):
    if y >= th - fade: dm.line((0, y, W, y), fill=255 if y >= th else int(255 * ((y - (th - fade)) / fade) ** 1.3))
    if y < oy: dm.line((0, y, W, y), fill=255)
bg.paste(Image.new("RGB", (W, H)), (0, 0), m)
from PIL import ImageFilter
if os.environ.get("CARD"):
    cs = Image.open(C / os.environ.get("CARDSRC", "pp_carwash.png")).convert("RGB"); card = cs.crop((0, int(E("CT", 0)), cs.width, int(E("CH", 690))))
    CW = int(E("CW", 470)); card = card.resize((CW, round(card.height * CW / card.width)), Image.LANCZOS)
    cx, cy = int(E("CX", 50)), int(E("CY", 420))
    sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx + 10, cy + 16, cx + CW + 10, cy + card.height + 16), radius=20, fill=170)
    bg.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
    mm = Image.new("L", card.size, 0); ImageDraw.Draw(mm).rounded_rectangle((0, 0, card.width - 1, card.height - 1), radius=20, fill=255)
    bg.paste(card, (cx, cy), mm)
    ImageDraw.Draw(bg).rounded_rectangle((cx, cy, cx + CW - 1, cy + card.height - 1), radius=20, outline=(120, 120, 128), width=2)
out = os.environ.get("OUT", "cover_v1"); bg.save(C / f"{out}_bg.jpg", quality=95)
T = os.environ.get("COVER", "\"해외 유료 AI 90%\"라더니\n출시 첫날 벌어진 일")
files = render([{"t": T, "b": "", "lay": "one", "shade": float(os.environ.get("SHADE", 1.02)), "image": str(C / f"{out}_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / f"{out}_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(C / f"{out}.jpg", quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir(); print(C / f"{out}.jpg")
