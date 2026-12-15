"""표지 B: 출시 행사 배경훈 부총리 확대(누끼+그림자) + 왼쪽 검열 캡처 카드(인물 뒤) + lay one. 저장소 루트에서 실행."""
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
bg = Image.open(C / "zoom_bg.jpg").convert("RGB")
pers = Image.open(C / "zoom_person.png")
a = pers.split()[3]
m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).rectangle((int(E("PX0", 380)), 0, int(E("PX1", 820)), int(E("PY1", 1150))), fill=255)
a = Image.composite(a, Image.new("L", (W, H), 0), m).filter(ImageFilter.GaussianBlur(1))
cs = Image.open(C / os.environ.get("CARDSRC", "fm_judge_top.png")).convert("RGB")
CW = int(E("CW", 470)); card = cs.resize((CW, round(cs.height * CW / cs.width)), Image.LANCZOS)
cx, cy = int(E("CX", 30)), int(E("CY", 400))
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx + 10, cy + 16, cx + CW + 10, cy + card.height + 16), radius=20, fill=170)
bg.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
mm = Image.new("L", card.size, 0); ImageDraw.Draw(mm).rounded_rectangle((0, 0, card.width - 1, card.height - 1), radius=20, fill=255)
bg.paste(card, (cx, cy), mm)
shadow = a.filter(ImageFilter.GaussianBlur(22)).point(lambda v: int(v * 0.75))
bg.paste(Image.new("RGB", (W, H)), (18, 14), shadow)
bg.paste(pers.convert("RGB"), (0, 0), a)
out = os.environ.get("OUT", "coverB"); bg.save(C / f"{out}_bg.jpg", quality=95)
T = os.environ.get("COVER", "\"해외 유료 AI 90%\"라더니\n'모두의 AI' 출시 근황")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(C / f"{out}_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / f"{out}_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(C / f"{out}.jpg", quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir(); print(C / f"{out}.jpg")
