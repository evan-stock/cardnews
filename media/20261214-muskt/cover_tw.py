"""표지: 중국 방문 보도사진(게티) 머스크 누끼를 오른쪽으로 크게 + 왼쪽 대만 국기 카드(인물 뒤) + 그림자. 제목은 lay one(T 환경변수)."""
import math, os, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
from playwright.sync_api._generated import BrowserType
_o = BrowserType.launch
BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path("media/20261214-muskt"); C = D / "cand"; W, H = 1080, 1350
K = float(os.environ.get("K", 1.35)); OX = int(os.environ.get("OX", -265)); OY = int(os.environ.get("OY", 0))
src = Image.open(C / "getty_musk_china.jpg").convert("RGB")
sc = src.resize((round(src.width * K), round(src.height * K)), Image.LANCZOS)
base = Image.new("RGB", (W, H)); base.paste(sc, (OX, OY))
base = base.filter(ImageFilter.UnsharpMask(2, 40, 2))
mp = C / f"mask_tw_{K}_{OX}_{OY}.png"
if not mp.exists():
    from rembg import remove, new_session
    remove(base, session=new_session("isnet-general-use"), only_mask=True).save(mp)
pm = Image.open(mp).convert("L")
# 사람 마스크에서 오른쪽 아래 다른 사람 손 등은 빼고 머스크만: 연결 영역 중 가장 큰 것
a = np.array(pm) > 128
from scipy import ndimage
lab, n = ndimage.label(a)
if n > 1:
    sizes = ndimage.sum(a, lab, range(1, n + 1)); keep = 1 + int(np.argmax(sizes))
    pm = Image.fromarray(((lab == keep) * np.array(pm)).astype(np.uint8))
pm = pm.filter(ImageFilter.GaussianBlur(1.2))

def flag(w):
    h = round(w * 2 / 3); f = Image.new("RGB", (w, h), (254, 0, 0)); d = ImageDraw.Draw(f)
    cw, ch = w // 2, h // 2; d.rectangle((0, 0, cw, ch), fill=(0, 0, 149))
    cx, cy = cw / 2, ch / 2; R1 = ch * 0.375; R0 = ch * 0.2
    pts = []
    for i in range(24):
        r = R1 if i % 2 == 0 else R1 * 0.62
        t = math.pi / 2 + i * math.pi / 12
        pts.append((cx + r * math.cos(t), cy - r * math.sin(t)))
    d.polygon(pts, fill=(255, 255, 255))
    d.ellipse((cx - R0 * 1.17, cy - R0 * 1.17, cx + R0 * 1.17, cy + R0 * 1.17), fill=(0, 0, 149))
    d.ellipse((cx - R0, cy - R0, cx + R0, cy + R0), fill=(255, 255, 255))
    return f

CW = int(os.environ.get("CW", 400)); CX0 = int(os.environ.get("CX0", 40)); CTOP = int(os.environ.get("CTOP", 470))
pad = 16; fl = flag(CW - 2 * pad)
ch = fl.height + 2 * pad
card = Image.new("RGB", (CW, ch), (255, 255, 255)); card.paste(fl, (pad, pad))
cm = Image.new("L", (CW, ch), 0); ImageDraw.Draw(cm).rounded_rectangle((0, 0, CW - 1, ch - 1), 18, fill=255)
out = base.copy()
sh = Image.new("L", (W, H), 0); sh.paste(cm.point(lambda v: int(v * 0.6)), (CX0 + 10, CTOP + 14))
out.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(18)))
out.paste(card, (CX0, CTOP), cm)
# 인물 그림자 + 인물(카드 위로)
ps = Image.new("L", (W, H), 0); ps.paste(pm.point(lambda v: int(v * 0.75)), (18, 14))
out.paste(Image.new("RGB", (W, H)), (0, 0), ps.filter(ImageFilter.GaussianBlur(22)))
out.paste(base, (0, 0), pm)
out.save(C / "cover_tw_bg.jpg", quality=95)
T = os.environ.get("T", "머스크 \"T로 시작하는 나라 때문에\n'시끄러워질 것'\"")
f = render([{"t": T, "b": "", "lay": "one", "image": str(C / "cover_tw_bg.jpg")}], str(D / "_r"))[0]
Path(f).replace(D / os.environ.get("OUT", "cand/cover_tw.jpg")); (D / "_r").rmdir()
print("ok")
