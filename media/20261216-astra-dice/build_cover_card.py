"""표지 + 챗GPT 질문 화면 캡처 카드(12.16 사용자 '표지 심심'). 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter
from cardnews.render import render
D = Path("media/20261216-astra-dice"); C = D / "cand"; W, H = 1080, 1350
E = lambda k, d: float(os.environ.get(k, d))
T = os.environ.get("COVER", "미래를 예측한다는\n'GPT 6.3 아스트라' 근황")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(C / "cover_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
bg = Image.open(files[0]).convert("RGB")
src = Image.open(C / "prompt_ko.png").convert("RGB"); ImageDraw.Draw(src).rectangle((430, 320, 520, 385), fill=src.getpixel((600, 300)))  # 마우스 커서 지움
card = src.crop((196, 242, 790, 448))
CW = int(E("CW", 700)); card = card.resize((CW, round(card.height * CW / card.width)), Image.LANCZOS)
cx = int(E("CX", (W - CW) // 2)); cy = int(E("CY", 970 - card.height))
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx + 8, cy + 14, cx + CW + 8, cy + card.height + 14), radius=26, fill=190)
bg.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(22)))
m = Image.new("L", card.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, card.width - 1, card.height - 1), radius=26, fill=255)
bg.paste(card, (cx, cy), m)
bg.save(D / "01.jpg", quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
