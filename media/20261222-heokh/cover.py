"""20261222-heokh 표지: 설화(왼쪽)·허경환(오른쪽) 같은 영상 두 장면 반반 페이드 + lay one + 인용 상자."""
import os, sys, subprocess
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
import numpy as np
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent
W, H = 1080, 1350
T = os.environ.get("T", "\"새신랑 기운이 느껴져\"\n무당 말에 '귀 빨개진' 허경환")  # 사용자 12.22 후보 C 선택(B에서 다시 바꿈)
Q = os.environ.get("Q", "\"경환님\n결혼하실 거예요?\"")
OUT = os.environ.get("OUT", "01.jpg")
def grab(t, delogo, out):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(D / "video/src.mp4"), "-frames:v", "1", "-vf", "delogo=" + delogo, str(D / "cand" / out)], check=True)
grab(29.6, "x=390:y=868:w=1130:h=92", "seolhwa.png")   # 원본 말자막 지움
grab(19.4, "x=660:y=220:w=220:h=120", "heo.png")       # 원본 '(!!!)' 지움
def side(f, z, cx, cy, tx, ty):
    im = Image.open(D / "cand" / f).convert("RGB")
    s = im.resize((int(im.width * z), int(im.height * z)), Image.LANCZOS)
    x, y = int(cx * z - tx), max(0, min(int(cy * z - ty), s.height - H))
    return s.crop((x, y, x + W, y + H))
l = side("seolhwa.png", 1.35, 985, 230, 285, 400)
r = side("heo.png", 1.45, float(os.environ.get("HX", 1140)), 270, 800, 400)
x = np.clip((np.arange(W) - 430) / 220, 0, 1); x = x * x * (3 - 2 * x)
m = Image.fromarray(np.tile((x * 255).astype("uint8"), (H, 1)))
Image.composite(r, l, m).save(D / "cand/cover_bg.jpg", quality=95)
f = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(D / "cand/cover_bg.jpg")}], str(D / "_r"))[0]
im = Image.open(f).convert("RGB"); Path(f).unlink(); (D / "_r").rmdir()
fq = ImageFont.truetype(str(R / "assets/fonts/Pretendard-Medium.otf"), 46)
d = ImageDraw.Draw(im); ql = Q.split("\n")
bw = int(max(d.textlength(a, font=fq) for a in ql) + 56); bh = 36 + 62 * len(ql)
bx, by = int(os.environ.get("QX", 350)), int(os.environ.get("QY", 790))
d.rectangle((bx, by, bx + bw, by + bh), fill=(255, 255, 255), outline=(226, 32, 32), width=7)
for i, a in enumerate(ql): d.text((bx + 28, by + 22 + i * 62), a, font=fq, fill=(17, 17, 17))
im.save(D / OUT, quality=93)
