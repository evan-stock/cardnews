"""20261221-junghyuk 표지 v3(사용자 12.21: 얼빡 말고 방송 화면·표정이 같이 보이게 넓게, 제목은 '논란' 넣은 낚시형). 옛 v2(사용자 12.21: 보도사진 대신 방송 중 얼어붙은 장면 7초, 크롬 제미나이로 화질 개선. 인물이 화면을 꽉 채워 원을 인물 앞 오른쪽 아래에 둠). 옛 v1: 정혁 누끼 메인 + 오른쪽 원 안 에일리 얼굴(사용자 12.21 요청). 기준 20261207-hemsworth v5 + 20261208-nimol v2."""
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
CX, CY, DIA = int(os.environ.get("CX", 895)), int(os.environ.get("CY", 255)), int(os.environ.get("DIA", 340))
T = os.environ.get("T", "에일리와 방송 중 논란 터진\n정혁 '그 한마디'")
src = Image.open(D / "cand/gemini_wide.png").convert("RGB")  # 치지직 쩡혁 방송(12.19) 7초 장면 넓게, 크롬 제미나이 화질 개선
sw = 1380; sh_ = round(src.height * sw / src.width)
src = src.resize((sw, sh_), Image.LANCZOS).crop((150, 0, 150 + W, sh_))
base = Image.new("RGB", (W, H), (0, 0, 0)); base.paste(src, (0, 0))
fade = Image.new("L", (1, H), 0)
for y in range(H):
    fade.putpixel((0, y), 0 if y < sh_ - 300 else min(255, int(255 * ((y - (sh_ - 300)) / 300) ** 1.2)))
base.paste(Image.new("RGB", (W, H), (0, 0, 0)), (0, 0), fade.resize((W, H)))
fr = Image.open(D / "cand/imbc_ailee.jpg").convert("RGB").crop((120, 90, 640, 610)).resize((DIA, DIA), Image.LANCZOS)  # iMBC연예 2025.11.12
bd = 9
m = Image.new("L", (DIA, DIA), 0); ImageDraw.Draw(m).ellipse((0, 0, DIA - 1, DIA - 1), fill=255)
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).ellipse((CX - DIA // 2 - bd, CY - DIA // 2 - bd + 10, CX + DIA // 2 + bd, CY + DIA // 2 + bd + 10), fill=150)
base.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
d = ImageDraw.Draw(base)
d.ellipse((CX - DIA // 2 - bd, CY - DIA // 2 - bd, CX + DIA // 2 + bd, CY + DIA // 2 + bd), fill=(255, 255, 255))
base.paste(fr, (CX - DIA // 2, CY - DIA // 2), m)
base.save(D / "cand/cover_bg.jpg", quality=95)
slides = [{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(D / "cand/cover_bg.jpg")}]
f = render(slides, str(D / "_r"))[0]
Path(f).replace(D / "01.jpg"); (D / "_r").rmdir()
print("ok")
