"""표지: AI 배경(pdcheat2_bg2, 가상 인물 뒷모습) + 학생 A 카톡 카드(학생이 보낸 말만) 작게, 인물 뒤(지침 '인물+캡처 카드' 구도)."""
import os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
from playwright.sync_api._generated import BrowserType
_o = BrowserType.launch
BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path("media/20261210-pdcheat2"); C = D / "cand"; W, H = 1080, 1350
base = Image.open(C / os.environ.get("BG","pdcheat2_bg2.jpg")).convert("RGB").resize((W, H), Image.LANCZOS)
pm = Image.open(C / os.environ.get("MASK","bg2_mask.png")).convert("L").filter(ImageFilter.GaussianBlur(1.2))
cap = Image.open(D / "video/v5.jpg").convert("RGB").crop((430, 170, 685, 360))
cw = int(os.environ.get("CW", 470)); cx0, cy0 = int(os.environ.get("CX0", 28)), int(os.environ.get("CTOP", 520))
capc = Image.new("RGB", (cap.width + int(os.environ.get("PAD",3))*2, cap.height + int(os.environ.get("PAD",3))*2), (255, 255, 255)); capc.paste(cap, (int(os.environ.get("PAD",3)),)*2)
capc = capc.resize((cw, round(capc.height * cw / capc.width)), Image.LANCZOS); ch = capc.height
dim = base.copy()
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx0, cy0 + 14, cx0 + cw, cy0 + ch + 14), radius=22, fill=170)
dim.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
cm = Image.new("L", (cw, ch), 0); ImageDraw.Draw(cm).rounded_rectangle((0, 0, cw - 1, ch - 1), radius=22, fill=255)
dim.paste(capc, (cx0, cy0), cm)
ps = Image.new("L", (W, H), 0); ps.paste(pm.point(lambda v: int(v * 0.75)), (18, 14))
dim.paste(Image.new("RGB", (W, H)), (0, 0), ps.filter(ImageFilter.GaussianBlur(22)))
dim.paste(base, (0, 0), pm)
dim.save(C / ("card_" + os.environ.get("OUT","coverAI2b.jpg")), quality=95)
T = "부정행위 걸린 고위공직자 자녀\nPD에게 \"'대학 어디 나왔어?'\""
f = render([{"t": T, "b": "", "lay": "one", "image": str(C / ("card_" + os.environ.get("OUT","coverAI2b.jpg"))), "shade": 0.6, "shade_top": 0.55}], str(D / "_r"))[0]
Path(f).replace(C / os.environ.get("OUT","coverAI2b.jpg")); (D / "_r").rmdir()
