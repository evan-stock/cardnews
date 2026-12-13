"""표지 B: 인물 강조 + 캡처 카드(지침 '인물 + 직접 한 말 캡처 카드' 구도, 기준 20261209-ningning).
배경 = 크롬 제미나이 화질본(cand/gemini_up.png) 확대·오른쪽 이동, 인물 누끼 + 그림자.
카드 = 영상 111.5초 화면(쇼츠 머리 제목 + '탄압하는 식으로 하고 있어요' 자막) 이어붙임, 인물 뒤 왼쪽 입·턱 높이."""
import os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
from playwright.sync_api._generated import BrowserType
_o = BrowserType.launch
BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
E = os.environ.get
D = Path("media/20261214-bubryun"); C = D / "cand"; W, H = 1080, 1350
ZM = float(E("ZM", 1.35)); DX = int(E("DX", 0)); DY = int(E("DY", -122))
g = Image.open(C / "gemini_up.png").convert("RGB").resize((W, H), Image.LANCZOS)
bgc = g.getpixel((30, 30))
big = g.resize((round(W * ZM), round(H * ZM)), Image.LANCZOS)
base = Image.new("RGB", (W, H), bgc); base.paste(big, (DX, DY))
if DX > 0:  # 왼쪽 빈 곳은 원본 가장자리 열을 늘려 이음(이음매 없게)
    edge = base.crop((DX, 0, DX + 6, H)).resize((1, H)).resize((DX, H)); base.paste(edge, (0, 0))
# 왼쪽 빈 곳(확대로 생긴 가장자리)은 가장자리 색으로 채워져 있음
mp = C / f"mask_cardcover_{ZM}_{DX}_{DY}.png"
if not mp.exists():
    from rembg import remove, new_session
    remove(base, session=new_session("isnet-general-use"), only_mask=True).save(mp)
pm = Image.open(mp).convert("L").filter(ImageFilter.GaussianBlur(1.5))
if E("BGDARK"):  # 배경만 어둡게 + 가장자리 비네트(인물 강조)
    import numpy as np
    k = float(E("BGDARK")); yy, xx = np.mgrid[0:H, 0:W]
    v = 1 - 0.35 * np.clip(((xx - 700) ** 2 / 900 ** 2 + (yy - 500) ** 2 / 900 ** 2), 0, 1)
    dark = (np.asarray(base).astype(np.float32) * (k * v)[..., None]).clip(0, 255).astype("uint8")
    bd = Image.fromarray(dark); bd.paste(base, (0, 0), Image.open(mp).convert("L")); base_bg = bd
else:
    base_bg = base
# 카드
f = Image.open(C / ("full_" + E("CF", "111.5") + ".png")).convert("RGB")
head = f.crop((0, 150, 720, 326)); sub = f.crop((0, 872, 720, 1026))
card = Image.new("RGB", (720, head.height + sub.height)); card.paste(head, (0, 0)); card.paste(sub, (0, head.height))
if E("CARD"): card = Image.open(C / E("CARD")).convert("RGB")
cw = int(E("CW", 480)); card = card.resize((cw, round(card.height * cw / card.width)), Image.LANCZOS); ch = card.height
cx0, cy0 = int(E("CX0", 36)), int(E("CTOP", 560))
out = base_bg.copy()
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx0, cy0 + 14, cx0 + cw, cy0 + ch + 14), radius=22, fill=170)
out.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
cm = Image.new("L", (cw, ch), 0); ImageDraw.Draw(cm).rounded_rectangle((0, 0, cw - 1, ch - 1), radius=22, fill=255)
out.paste(card, (cx0, cy0), cm)
if E("NOCARD"): out = base.copy()  # 카드 없이 인물 강조만
ps = Image.new("L", (W, H), 0); ps.paste(pm.point(lambda v: int(v * 0.75)), (18, 14))
out.paste(Image.new("RGB", (W, H)), (0, 0), ps.filter(ImageFilter.GaussianBlur(22)))
out.paste(base, (0, 0), pm)
if E("FRONT"):  # 카드를 인물 앞에(신상공개형 구도)
    out.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
    out.paste(card, (cx0, cy0), cm)
out.save(C / "card_cover.jpg", quality=95)
T = E("T", '법륜스님 "청년들의 민주화 세대 반감"\n\'탄압\'하고 있는 세태')
r = render([{"t": T, "b": "", "lay": "one", "thin": int(E("THIN", 1)), "image": str(C / "card_cover.jpg")}], str(D / "_r"))[0]
Path(r).replace(D / E("OUT", "cover_B.jpg")); (D / "_r").rmdir()
