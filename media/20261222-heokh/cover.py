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
T = os.environ.get("T", "허경환 '결혼' 맞힌 무당\n발표 '46일 전' 소름 영상")
Q = os.environ.get("Q", "\"경환님\n결혼하실 거예요?\"")
OUT = os.environ.get("OUT", "01.jpg")
def grab(t, delogo, out):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", str(t), "-i", str(D / "video/src.mp4"), "-frames:v", "1", "-vf", "delogo=" + delogo, str(D / "cand" / out)], check=True)
grab(35.2, "x=60:y=20:w=230:h=170", "seolhwa.png")   # 두 손이 안 보이는 정면 컷
grab(19.4, "x=660:y=220:w=220:h=120", "heo.png")       # 원본 '(!!!)' 지움
def side(f, z, cx, ey, tx, ty=350, cut=1080):
    """얼굴 중심 cx·눈높이 ey(원본 좌표)를 (tx, ty)에 맞춘다. 원본 cut 아래는 마지막 줄을 늘리며 검정으로 흐려 제목 그라데이션에 잇는다."""
    im = Image.open(D / "cand" / f).convert("RGB").crop((0, 0, 1920, cut))
    s = np.asarray(im.resize((int(1920 * z), int(cut * z)), Image.LANCZOS))
    x, y = int(cx * z - tx), int(ey * z - ty)
    assert x >= 0
    s = np.pad(s[max(0, y):, x:x + W], ((max(0, -y), 0), (0, 0), (0, 0)), mode="edge")[:H]
    s = np.pad(s, ((0, 0), (0, W - s.shape[1]), (0, 0)), mode="edge")
    n = len(s); s = np.pad(s, ((0, H - n), (0, 0), (0, 0)), mode="edge").astype("float32")
    if n < H:
        k = np.clip(1 - (np.arange(H) - (n - 150)) / 260, 0, 1); k = k * k * (3 - 2 * k)
        s = s * k[:, None, None] + 14 * (1 - k[:, None, None])
    return Image.fromarray(s.astype("uint8"))
# 사용자 12.22 "표지 구도가 비대칭임": 두 얼굴 크기·눈높이·좌우 위치를 맞춤
l = side("seolhwa.png", float(os.environ.get("LZ", 0.79)), 978, 428, 270, cut=984)
r = side("heo.png", float(os.environ.get("RZ", 1.34)), float(os.environ.get("HX", 1180)), 284, 805)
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
