"""표지: 웃는 호날두 장면(현지 팬 영상 21초, 워터마크 아래 잘라냄) + lay one(shade 1.02) + 왼쪽 안전요원 얼굴 카드. 저장소 루트에서 실행.
COVER 환경변수로 문구, OUT으로 파일 이름, CARD=0이면 카드 없음."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter
from cardnews.render import render
D = Path("media/20261217-ronaldo"); C = D / "cand"; W, H = 1080, 1350
E = lambda k, d: float(os.environ.get(k, d))
T = os.environ.get("COVER", "안전요원과 악수 후 웃으며 한 말\n호날두 '인성 논란'")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(C / "cover_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
bg = Image.open(files[0]).convert("RGB")
if os.environ.get("CARD", "1") != "0":
    card = Image.open(C / "card_steward.jpg").convert("RGB")
    CW = int(E("CW", 300)); card = card.resize((CW, round(card.height * CW / card.width)), Image.LANCZOS)
    cx, cy = int(E("CX", 56)), int(E("CY", 560))
    sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx + 10, cy + 16, cx + CW + 10, cy + card.height + 16), radius=22, fill=170)
    bg.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
    fr = Image.new("RGB", (CW + 12, card.height + 12), (255, 255, 255))
    m = Image.new("L", fr.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, fr.width - 1, fr.height - 1), radius=22, fill=255)
    fr.paste(card, (6, 6)); bg.paste(fr, (cx - 6, cy - 6), m)
bg.save(D / os.environ.get("OUT", "01.jpg"), quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
