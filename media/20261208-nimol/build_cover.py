"""20261208-nimol 표지: NOB 제공 사진 꽉 + 왼쪽 위 원 안에 지금 틱톡 프로필 '사칭' 사진, 제목은 lay one."""
import os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageOps
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent
W, H = 1080, 1350
base = ImageOps.fit(Image.open(D / "video/img2.webp").convert("RGB"), (W, H), Image.LANCZOS, centering=(0.5, 0.3))  # NOB엔터테인먼트 제공
fr = Image.open(D / "src/tt_profile.png").convert("RGB").crop((106, 46, 318, 258))  # 틱톡 프로필 '사칭' 사진(12.08 밤)
dia, cx, cy, bd = 400, 250, 300, 9
fr = fr.resize((dia, dia), Image.LANCZOS)
m = Image.new("L", (dia, dia), 0); ImageDraw.Draw(m).ellipse((0, 0, dia - 1, dia - 1), fill=255)
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).ellipse((cx - dia // 2 - bd, cy - dia // 2 - bd + 10, cx + dia // 2 + bd, cy + dia // 2 + bd + 10), fill=150)
base.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(14)))
d = ImageDraw.Draw(base)
d.ellipse((cx - dia // 2 - bd, cy - dia // 2 - bd, cx + dia // 2 + bd, cy + dia // 2 + bd), fill=(255, 255, 255))
base.paste(fr, (cx - dia // 2, cy - dia // 2), m)
base.save(D / "src/cover_bg.jpg", quality=95)
slides = [{"t": "닛몰캐쉬 '복귀 사과문' 떴는데\n알고 보니 '사칭'이었다", "b": "", "lay": "one", "image": str(D / "src/cover_bg.jpg")}]
f = render(slides, str(D / "_r"))[0]
Path(f).replace(D / "v1/01.jpg"); (D / "_r").rmdir()
print("ok")
