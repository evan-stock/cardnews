"""20261207-hemsworth 표지 v5 (사용자 지시 12.08: 원형 자료화면은 오른쪽, 인물이 그 앞에. 제목은 우리 1번 lay one 양식)."""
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
base = Image.open(D / "cand/tsn_heart.jpg").convert("RGB").crop((0, 0, 760, 950)).resize((W, H), Image.LANCZOS)  # 톱스타뉴스 12.7
person = Image.open(D / "cand/person.png")  # rembg 인물 따기
fr = Image.open(D / "cand/thanks.png").convert("RGB").crop((290, 70, 900, 680))  # KBS 뉴스9 '감사합니다'
dia, cx, cy, bd = 470, 880, 450, 9
fr = fr.resize((dia, dia), Image.LANCZOS)
m = Image.new("L", (dia, dia), 0); ImageDraw.Draw(m).ellipse((0, 0, dia - 1, dia - 1), fill=255)
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).ellipse((cx - dia // 2 - bd, cy - dia // 2 - bd + 10, cx + dia // 2 + bd, cy + dia // 2 + bd + 10), fill=150)
base.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
d = ImageDraw.Draw(base)
d.ellipse((cx - dia // 2 - bd, cy - dia // 2 - bd, cx + dia // 2 + bd, cy + dia // 2 + bd), fill=(255, 255, 255))
base.paste(fr, (cx - dia // 2, cy - dia // 2), m)
base.paste(person, (0, 0), person)
base.save(D / "cand/cover_v5_bg.jpg", quality=95)
slides = [{"t": "\"제가 비구름 몰고 왔나요?\"\nKBS 기상캐스터 된 '토르'", "b": "", "lay": "one", "image": str(D / "cand/cover_v5_bg.jpg")}]
f = render(slides, str(D / "_r"))[0]
Path(f).replace(D / "01.jpg"); (D / "_r").rmdir()
print("ok")
