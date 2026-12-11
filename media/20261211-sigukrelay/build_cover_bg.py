"""20261211-jhd-evt 표지: 조희대 누끼+그림자, 에타 글 캡처 카드는 인물 뒤 오른쪽."""
import os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent; J = R / "media/20261211-jhd-evt"
W, H = 1080, 1350
S = float(os.environ.get("S", 1.15)); OX = int(os.environ.get("OX", -290)); OY = int(os.environ.get("OY", 220))
src = Image.open(J / "src/robe_top.jpg").convert("RGB")
cut = Image.open(J / "src/robe_cut_top.png").convert("RGBA")
sz = (round(src.width * S), round(src.height * S))
from PIL import ImageOps
bg = ImageOps.fit(src, (W, H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(30))
base = ImageEnhance.Brightness(bg).enhance(0.42)
# 캡처 카드(에타 글 제목까지) — 인물 뒤
CW = int(os.environ.get("CW", 520)); CX = int(os.environ.get("CX", 480)); CY = int(os.environ.get("CY", 360))
c = Image.open(D / os.environ.get("CARD", "src/card_yon.png")).convert("RGB")
c = c.resize((CW, round(c.height * CW / c.width)), Image.LANCZOS)
pad = 18
card = Image.new("RGB", (CW + 2 * pad, c.height + 2 * pad), (255, 255, 255)); card.paste(c, (pad, pad))
m = Image.new("L", card.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, card.width - 1, card.height - 1), 18, fill=255)
sh = Image.new("L", (W, H), 0); sh.paste(m.point(lambda v: int(v * .6)), (CX + 10, CY + 16))
base.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(18)))
base.paste(card, (CX, CY), m)
# 인물 그림자 + 인물
p = cut.resize(sz, Image.LANCZOS)
pl = Image.new("RGBA", (W, H), (0, 0, 0, 0)); pl.paste(p, (OX, OY), p)
a = pl.split()[3]
shadow = Image.new("L", (W, H), 0); shadow.paste(a.point(lambda v: int(v * 0.8)), (22, 16))
base.paste(Image.new("RGB", (W, H)), (0, 0), shadow.filter(ImageFilter.GaussianBlur(24)))
base.paste(pl, (0, 0), pl)
base.save(D / "src/cover_bg.jpg", quality=95)
T = os.environ.get("T", "\"제발 헌법은 찢지 마세요\"\n조희대 탄핵에 '대학생들' 반응")
slides = [{"t": T, "b": "", "lay": "one", "image": str(D / "src/cover_bg.jpg")},
          {"t": "재판 중 출마는 괜찮고\n'파기환송'은 탄핵 사유?", "b": "이제 헌법재판소가 판단합니다", "image": str(J / "src/johuidae.jpg")}]
fs = render(slides, str(D / "_r"))
Path(fs[0]).replace(D / "v1_01.jpg"); Path(fs[1]).replace(D / "_cta_unused.jpg"); (D / "_r").rmdir()
print("ok")
