"""20261208-nimol 표지 v2 (사용자 12.08: 제목은 '알고 보니'까지, 사칭 프로필 원은 오른쪽·인물 누끼 뒤, 인물 그림자 강조)."""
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
CX, CY, DIA = int(os.environ.get("CX", 790)), int(os.environ.get("CY", 320)), int(os.environ.get("DIA", 400))
base = Image.open(D / "src/cover_base.jpg").convert("RGB")  # NOB엔터테인먼트 제공 사진
person = Image.open(D / "src/person.png")  # rembg 누끼
fr = Image.open(D / "src/tt_profile.png").convert("RGB").crop((106, 46, 318, 258)).resize((DIA, DIA), Image.LANCZOS)  # 틱톡 프로필(12.08 밤)
bd = 9
m = Image.new("L", (DIA, DIA), 0); ImageDraw.Draw(m).ellipse((0, 0, DIA - 1, DIA - 1), fill=255)
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).ellipse((CX - DIA // 2 - bd, CY - DIA // 2 - bd + 10, CX + DIA // 2 + bd, CY + DIA // 2 + bd + 10), fill=150)
base.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
d = ImageDraw.Draw(base)
d.ellipse((CX - DIA // 2 - bd, CY - DIA // 2 - bd, CX + DIA // 2 + bd, CY + DIA // 2 + bd), fill=(255, 255, 255))
base.paste(fr, (CX - DIA // 2, CY - DIA // 2), m)
# 인물 그림자(오른쪽 아래로 번지게) + 인물
a = person.split()[3]
shadow = Image.new("L", (W, H), 0); shadow.paste(a.point(lambda v: int(v * 0.75)), (18, 14))
base.paste(Image.new("RGB", (W, H)), (0, 0), shadow.filter(ImageFilter.GaussianBlur(22)))
base.paste(person, (0, 0), person)
base.save(D / "src/cover_v2_bg.jpg", quality=95)
slides = [{"t": "갑작스런 닛몰캐쉬 복귀 사과문\n모두가 몰랐던\n'반전'의 정체", "b": "", "lay": "one", "image": str(D / "src/cover_v2_bg.jpg")}]
f = render(slides, str(D / "_r"))[0]
Path(f).replace(D / "v2_01.jpg"); (D / "_r").rmdir()
print("ok")
