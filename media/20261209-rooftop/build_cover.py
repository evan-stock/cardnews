"""20261209-rooftop 표지: 할아버지 장면(온라인 확산 영상) + 오른쪽 원 속 1992년 사진, 인물 누끼 + 그림자."""
import os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent
W, H = 1080, 1350
CX, CY, DIA = int(os.environ.get("CX", 840)), int(os.environ.get("CY", 330)), int(os.environ.get("DIA", 420))
base = Image.open(D / "src/cover_base.jpg").convert("RGB")
person = Image.open(D / "src/person.png")
y = Image.open(D / "cand/young.jpg").convert("RGB")
fr = y.crop((60, 120, 340, 400)).resize((DIA, DIA), Image.LANCZOS)  # 얼굴·소총
bd = 9
m = Image.new("L", (DIA, DIA), 0); ImageDraw.Draw(m).ellipse((0, 0, DIA - 1, DIA - 1), fill=255)
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).ellipse((CX - DIA // 2 - bd, CY - DIA // 2 - bd + 10, CX + DIA // 2 + bd, CY + DIA // 2 + bd + 10), fill=150)
base.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
d = ImageDraw.Draw(base)
d.ellipse((CX - DIA // 2 - bd, CY - DIA // 2 - bd, CX + DIA // 2 + bd, CY + DIA // 2 + bd), fill=(255, 255, 255))
base.paste(fr, (CX - DIA // 2, CY - DIA // 2), m)
a = person.split()[3]
shadow = Image.new("L", (W, H), 0); shadow.paste(a.point(lambda v: int(v * 0.75)), (18, 14))
base.paste(Image.new("RGB", (W, H)), (0, 0), shadow.filter(ImageFilter.GaussianBlur(22)))
base.paste(person, (0, 0), person)
base.save(D / "src/cover_bg.jpg", quality=95)
t = os.environ.get("T", "가게서 손님 내쫓은 LA 한인 할아버지\n알고 보니 '그 사진' 주인공")
f = render([{"t": t, "b": "", "lay": "one", "image": str(D / "src/cover_bg.jpg")}], str(D / "_r"))[0]
Path(f).replace(D / "01.jpg"); (D / "_r").rmdir()
print("ok")
