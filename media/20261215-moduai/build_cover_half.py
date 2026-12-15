"""반반 표지: 왼쪽 배경훈(연합 bae_launch), 오른쪽 '모두의 AI' 로고(user_logo 파란 화면). 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter
from cardnews.render import render
D = Path("media/20261215-moduai"); C = D / "cand"; W, H = 1080, 1350
E = lambda k, d: float(os.environ.get(k, d))
PH = int(E("PH", 1050))  # 사진 영역 높이
bg = Image.new("RGB", (W, H))
# 오른쪽: 파란 화면
u = Image.open(C / "user_logo.jpg").convert("RGB")
import numpy as np
c1 = np.array(u.crop((0, 0, 600, 240)).resize((1, 1), Image.BOX)).reshape(3)
g = np.zeros((PH, W, 3), np.float32); yy = np.linspace(0, 1, PH)[:, None]; xx = np.linspace(0, 1, W)[None, :]
t = np.clip(0.55 * xx + 0.45 * yy, 0, 1)[..., None]
top = np.array([40, 120, 235], np.float32); bot = np.array([10, 45, 150], np.float32)
g = top * (1 - t) + bot * t
blue = Image.fromarray(g.astype(np.uint8))
bg.paste(blue, (0, 0))
# 로고 글자: 밝은 픽셀만 뽑아 흰색으로
lc = u.crop((80, 5, 530, 215)); LW = int(E("LW", 500)); lc = lc.resize((LW, round(lc.height * LW / lc.width)), Image.LANCZOS)
m = lc.convert("L").point(lambda v: 255 if v > 215 else (0 if v < 185 else int((v - 185) * 255 / 30))).filter(ImageFilter.GaussianBlur(0.8))
lx, ly = int(E("LX", 555)), int(E("LY", 330))
mf = Image.new("L", (W, PH), 0); mf.paste(m, (lx, ly))
glow = mf.filter(ImageFilter.GaussianBlur(14)).point(lambda v: int(v * 0.6))
bg.paste(Image.new("RGB", (W, PH), (170, 205, 255)), (0, 0), glow)
bg.paste(Image.new("RGB", (W, PH), (255, 255, 255)), (0, 0), mf)
# 왼쪽: 인물
b = Image.open(C / "bae_launch.jpg").convert("RGB")
cx, cw = int(E("BCX", 3120)), int(E("BCW", 1500)); by0 = int(E("BY0", 650))
LWID = int(E("LWID", 600)); ch = round(cw * PH / LWID)
left = b.crop((cx - cw // 2, by0, cx + cw // 2, by0 + ch)).resize((LWID, PH), Image.LANCZOS)
SEAM = int(E("SEAM", 140))
mk = Image.new("L", (LWID, PH), 255); dm = ImageDraw.Draw(mk)
for x in range(LWID - SEAM, LWID): dm.line((x, 0, x, PH), fill=int(255 * (LWID - x) / SEAM))
bg.paste(left, (0, 0), mk)
# 아래 페이드
FADE = int(E("FADE", 260)); fm = Image.new("L", (W, H), 0); df = ImageDraw.Draw(fm)
for y in range(PH - FADE, H): df.line((0, y, W, y), fill=255 if y >= PH else int(255 * ((y - (PH - FADE)) / FADE) ** 1.3))
bg.paste(Image.new("RGB", (W, H)), (0, 0), fm)
cards = os.environ.get("CARDS") or ("fm_judge_top.png:%s:%s:%s" % (os.environ.get("CX", 590), os.environ.get("CY", 560), os.environ.get("CW", 440)) if os.environ.get("CARD") else "")
for spec in [c for c in cards.split(",") if c]:
    fn, x0, y0, CW = spec.split(":"); x0, y0, CW = int(x0), int(y0), int(CW)
    cs = Image.open(C / fn).convert("RGB"); card = cs.resize((CW, round(cs.height * CW / cs.width)), Image.LANCZOS)
    sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((x0 + 10, y0 + 16, x0 + CW + 10, y0 + card.height + 16), radius=20, fill=170)
    bg.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
    mm = Image.new("L", card.size, 0); ImageDraw.Draw(mm).rounded_rectangle((0, 0, card.width - 1, card.height - 1), radius=20, fill=255)
    bg.paste(card, (x0, y0), mm)
    ImageDraw.Draw(bg).rounded_rectangle((x0, y0, x0 + CW - 1, y0 + card.height - 1), radius=20, outline=(110, 110, 120), width=2)
out = os.environ.get("OUT", "coverM"); bg.save(C / f"{out}_bg.jpg", quality=95)
T = os.environ.get("COVER", "\"해외 유료 AI 90%\"라더니\n'모두의 AI' 출시 근황")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(C / f"{out}_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / f"{out}_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(C / f"{out}.jpg", quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir(); print(C / f"{out}.jpg")
