"""표지: 연극 공연 사진(꼬챙이에 꿴 아기 인형) 배경 + 오른쪽 머스크 누끼(그림자) + 왼쪽 위 'Pure evil' 답글 카드(인물 뒤) + lay one 제목."""
import os, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw, ImageFilter
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path("media/20261216-musk-evil"); C = D / "cand"; W, H = 1080, 1350
E = lambda k, d: float(os.environ.get(k, d))
# 배경: 공연 사진
p = Image.open(C / "play1.png").convert("RGB")
PS = E("PS", 1.35); p = p.resize((round(p.width * PS), round(p.height * PS)), Image.LANCZOS)
bg = Image.new("RGB", (W, H), (0, 0, 0)); bg.paste(p, (int(E("PX", -150)), int(E("PY", 120))))
# 머스크 누끼
src = Image.open(C / "getty_musk_china.jpg").convert("RGB")
K = E("K", 1.25); sc = src.resize((round(src.width * K), round(src.height * K)), Image.LANCZOS)
OX, OY = int(E("OX", -330)), int(E("OY", 0))
lay = Image.new("RGB", (W, H)); lay.paste(sc, (OX, OY))
mp = C / f"mask_{K}_{OX}_{OY}.png"
if not mp.exists():
    from rembg import remove, new_session
    remove(lay, session=new_session("isnet-general-use"), only_mask=True).save(mp)
pm = Image.open(mp).convert("L")
a = np.array(pm) > 128
from scipy import ndimage
lab, n = ndimage.label(a)
if n > 1:
    sizes = ndimage.sum(a, lab, range(1, n + 1)); keep = 1 + int(np.argmax(sizes))
    pm = Image.fromarray(((lab == keep) * np.array(pm)).astype(np.uint8))
pm = pm.filter(ImageFilter.GaussianBlur(1.2))
CUT, FADE = int(E("CUT", 660)), int(E("FADE", 160))  # 가슴 아래(박수 치는 손) 페이드로 지움
g = np.clip((CUT - np.arange(H)) / FADE, 0, 1)[:, None]
pm = np.array(pm) * g
HX, HY = int(E("HX", 0)), int(E("HY", 9999))  # 왼쪽 아래 손 조각 지우기
gx = np.clip((np.arange(W) - (HX - 50)) / 50, 0, 1)[None, :]
pm[HY:, :] = pm[HY:, :] * gx
pm = Image.fromarray(pm.astype(np.uint8))
# 카드(인물 뒤)
card = Image.open(C / "cap_pe.png").convert("RGB")
CW = int(E("CW", 470)); card = card.resize((CW, round(card.height * CW / card.width)), Image.LANCZOS)
cx, cy = int(E("CX", 40)), int(E("CY", 330))
cm = Image.new("L", card.size, 0); ImageDraw.Draw(cm).rounded_rectangle((0, 0, CW - 1, card.height - 1), 22, fill=255)
bd = Image.new("RGB", (CW + 6, card.height + 6), (90, 92, 98)); bm = Image.new("L", bd.size, 0)
ImageDraw.Draw(bm).rounded_rectangle((0, 0, bd.width - 1, bd.height - 1), 24, fill=255)
out = bg.copy()
sh = Image.new("L", (W, H), 0); sh.paste(bm.point(lambda v: int(v * 0.8)), (cx + 8, cy + 14))
out.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(18)))
out.paste(bd, (cx - 3, cy - 3), bm); out.paste(card, (cx, cy), cm)
ps = Image.new("L", (W, H), 0); ps.paste(pm.point(lambda v: int(v * 0.75)), (-18, 14))
out.paste(Image.new("RGB", (W, H)), (0, 0), ps.filter(ImageFilter.GaussianBlur(22)))
out.paste(lay, (0, 0), pm)
name = os.environ.get("OUT", "cover_a")
out.save(C / f"{name}_bg.jpg", quality=95)
T = os.environ.get("T", "'백인 아기 인형' 꼬챙이에 꿴 연극\n머스크 \"누가 돈 댔냐\"")
files = render([{"t": T, "b": "", "lay": "one", "shade": E("SHADE", 1.02), "image": str(C / f"{name}_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / f"{name}_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(C / f"{name}.jpg", quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir(); print("ok", C / f"{name}.jpg")
