"""표지: 삼성 깃발 배경 + 이재용 누끼(그림자) + lay one(shade 1.02). 저장소 루트에서 실행.
env: PERSON(인물 원본), ZM(인물 높이 비율), PX(인물 중심 x), PY(인물 위 y), COVER(제목)"""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageFilter, ImageEnhance
from cardnews.render import render
D = Path("media/20261216-samsung300"); C = D / "cand"; W, H = 1080, 1350
E = lambda k, d: float(os.environ.get(k, d))
# 배경: 깃발 사진 4:5
g = Image.open(C / os.environ.get("BGSRC", "press03.jpg")).convert("RGB")
cw = round(g.height * 4 / 5); x0 = int(E("BX", (g.width - cw) / 2))
bg = g.crop((x0, 0, x0 + cw, g.height)).resize((W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(E("BLUR", 3)))
bg = ImageEnhance.Brightness(bg).enhance(E("BRI", 0.8))
# 인물 누끼
cut = C / "person_cut.png"
if not cut.exists() or os.environ.get("RECUT"):
    from rembg import remove, new_session
    src = Image.open(os.environ["PERSON"]).convert("RGB")
    out = remove(src, session=new_session(os.environ.get("RM", "isnet-general-use")))
    out.save(cut)
p = Image.open(cut).convert("RGBA")
if os.environ.get("PCROP"):
    p = p.crop(tuple(int(v) for v in os.environ["PCROP"].split(",")))
ph = int(H * E("ZM", 1.0)); p = p.resize((round(p.width * ph / p.height), ph), Image.LANCZOS)
a = p.split()[3].filter(ImageFilter.GaussianBlur(1.2)); p.putalpha(a)
px = int(E("PX", 540) - p.width / 2); py = int(E("PY", 90))
sh = Image.new("RGBA", (W, H), (0, 0, 0, 0))
sa = a.point(lambda v: int(v * 0.75))
shadow = Image.new("RGBA", p.size, (0, 0, 0, 255)); shadow.putalpha(sa)
sh.paste(shadow, (px + 18, py + 14), shadow)
bg = Image.alpha_composite(bg.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(22)))
bg.alpha_composite(p, (max(px, 0), py) if px >= 0 else (0, py), (0 if px >= 0 else -px, 0))
bg = bg.convert("RGB"); out = os.environ.get("OUT", "cover")
bg.save(C / f"{out}_bg.jpg", quality=95)
T = os.environ.get("COVER", "5년 만에 삼성이 쏜다, 크리스마스이브\n기본급 '300%' 받는 곳")
files = render([{"t": T, "b": "", "lay": "one", "shade": float(os.environ.get("SHADE", 1.02)), "image": str(C / f"{out}_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / f"{out}_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(C / f"{out}.jpg", quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
print(C / f"{out}.jpg")
