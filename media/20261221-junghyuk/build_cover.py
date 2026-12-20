"""20261221-junghyuk 표지: 정혁 누끼 메인 + 오른쪽 원 안 에일리 얼굴(사용자 12.21 요청). 기준 20261207-hemsworth v5 + 20261208-nimol v2."""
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
CX, CY, DIA = int(os.environ.get("CX", 800)), int(os.environ.get("CY", 420)), int(os.environ.get("DIA", 420))
T = os.environ.get("T", "에일리에게 \"부모님한테 물어보면…\"\n정혁이 '그대로 얼어붙은' 이유")
base = Image.open(D / "cand/cover_base.jpg").convert("RGB")  # 스포츠동아 사진(2023.11.24)
person = Image.open(D / "cand/person.png")  # rembg isnet 누끼
fr = Image.open(D / "cand/imbc_ailee.jpg").convert("RGB").crop((120, 90, 640, 610)).resize((DIA, DIA), Image.LANCZOS)  # iMBC연예 2025.11.12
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
base.save(D / "cand/cover_bg.jpg", quality=95)
slides = [{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(D / "cand/cover_bg.jpg")}]
f = render(slides, str(D / "_r"))[0]
Path(f).replace(D / "01.jpg"); (D / "_r").rmdir()
print("ok")
