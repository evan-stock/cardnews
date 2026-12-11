"""20261211-sunungface 표지: 뉴스1 꽃다발 사진(박준혁 군) 누끼 + 그림자, 배경은 같은 사진 흐리게."""
import os, sys
from pathlib import Path
from PIL import Image, ImageFilter, ImageEnhance
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent
W, H = 1080, 1350
X0, Y0, CW = int(os.environ.get("X0", 375)), 0, int(os.environ.get("CW", 660))
box = (X0, Y0, X0 + CW, Y0 + int(CW * 1.25))
src = Image.open(D / "cand/n1_flower.jpg").convert("RGB")
cut = Image.open(D / "src/flower_cut.png").convert("RGBA")
_a = cut.split()[3]; from PIL import ImageDraw as _ID; _ID.Draw(_a).rectangle((1138, 420, cut.width, cut.height), fill=0); cut.putalpha(_a)  # 뒤 학생 조각 지움
def fit(im):
    c = im.crop(box)
    return c.resize((W, H), Image.LANCZOS)
if os.environ.get("BG","wall")=="wall":
    wall = Image.open(D / "cand/n1_clap.jpg").convert("RGB").crop((150, 0, 1250, 1375 if False else 918))
    # 위쪽 문성고등학교 간판 벽(사람 머리 아래는 잘라내고 늘림)
    wall = Image.open(D / "cand/n1_clap.jpg").convert("RGB").crop((180, 40, 1300, 360))
    wall = wall.resize((int(wall.width * H / wall.height * 0.62), int(H * 0.62)), Image.LANCZOS)
    bg = Image.new("RGB", (W, H), (60, 45, 30))
    lx = (W - wall.width) // 2
    bg.paste(wall, (lx, 0))
    bot = wall.crop((0, wall.height - 4, wall.width, wall.height)).resize((wall.width, H - wall.height))
    bg.paste(bot, (lx, wall.height))
    bg = bg.filter(ImageFilter.GaussianBlur(6))
    bg = ImageEnhance.Brightness(bg).enhance(0.7)
else:
    bg = fit(src).filter(ImageFilter.GaussianBlur(18))
    bg = ImageEnhance.Brightness(bg).enhance(0.72)
person = fit(cut)
rgb = person.convert("RGB").filter(ImageFilter.UnsharpMask(radius=2, percent=80, threshold=2))
person = Image.merge("RGBA", (*rgb.split(), person.split()[3]))
a = person.split()[3]
sh = Image.new("L", (W, H), 0); sh.paste(a.point(lambda v: int(v * 0.8)), (22, 16))
bg.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(24)))
bg.paste(person, (0, 0), person)
bg.save(D / "src/cover_bg.jpg", quality=95)
T = os.environ.get("T", "AI 부정행위 의심에 다 숨었는데\n수능 만점자 '얼굴 공개'한 이유")
slides = [{"t": T, "b": "", "lay": "one", "image": str(D / "src/cover_bg.jpg")}]
f = render(slides, str(D / "_r"))[0]
Path(f).replace(D / os.environ.get("OUT", "01.jpg")); (D / "_r").rmdir()
print("ok")
