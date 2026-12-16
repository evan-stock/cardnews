"""표지(참고 healing.zip 1장 배치): 김혜경 여사 오찬 사진(뉴스1 공동취재) 꽉 + 왼쪽 이 대통령 원형(청와대 사진기자단) + 김 여사 누끼·그림자 + lay one. 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter
from cardnews.render import render
D = Path("media/20261216-hkbracelet"); C = D / "cand"; W, H = 1080, 1350
E = lambda k, d: float(os.environ.get(k, d))
X0 = int(E("X0", 60))
src = Image.open(C / "donga898.jpg").convert("RGB")
bg = src.crop((X0, 0, X0 + 853, 1067)).resize((W, H), Image.LANCZOS)
cut = Image.open(C / "kim_cut.png").convert("RGBA").resize((W, H), Image.LANCZOS)
a = cut.split()[3]
m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle((int(E("CUTX", 545)), 0, W, H), fill=255)
a = Image.composite(a, Image.new("L", (W, H), 0), m).filter(ImageFilter.GaussianBlur(1.2))
# 원형 이 대통령
lee = Image.open(C / "lee_g20.png").convert("RGB")
fx, fy, fs = int(E("FX", 330)), int(E("FY", 120)), int(E("FS", 420))
lee = lee.crop((fx, fy, fx + fs, fy + fs))
DI = int(E("DI", 450)); lee = lee.resize((DI, DI), Image.LANCZOS)
cx, cy = int(E("CX", 300)), int(E("CY", 470)); B = 9
x0, y0 = cx - DI // 2, cy - DI // 2
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).ellipse((x0 - B + 8, y0 - B + 14, x0 + DI + B + 8, y0 + DI + B + 14), fill=170)
bg.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(18)))
ImageDraw.Draw(bg).ellipse((x0 - B, y0 - B, x0 + DI + B, y0 + DI + B), fill=(255, 255, 255))
cm = Image.new("L", (DI, DI), 0); ImageDraw.Draw(cm).ellipse((0, 0, DI - 1, DI - 1), fill=255)
bg.paste(lee, (x0, y0), cm)
# 인물 그림자 + 인물
ps = Image.new("L", (W, H), 0); ps.paste(a.point(lambda v: int(v * 0.75)), (18, 14))
bg.paste(Image.new("RGB", (W, H)), (0, 0), ps.filter(ImageFilter.GaussianBlur(22)))
bg.paste(cut.convert("RGB"), (0, 0), a)
out = os.environ.get("OUT", "cover_v1")
bg.save(C / f"{out}_bg.jpg", quality=95)
T = os.environ.get("COVER", "김혜경 여사 '2억 착장' 논란에 대통령\n\"남대문 한번 가 보십시오\"")
files = render([{"t": T, "b": "", "lay": "one", "shade": float(os.environ.get("SHADE", 1.02)), "image": str(C / f"{out}_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / f"{out}_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(C / f"{out}.jpg", quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
print(C / f"{out}.jpg")
