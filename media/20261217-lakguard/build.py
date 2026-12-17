"""20261217-lakguard: LA 한인타운 85세 한인 경비원 폭행 사망. 표지 lay one(CBS LA 화면 서울떡집 상가) + 6번 흰 캡처 장(미주중앙일보) + 흰 반응 장. 저장소 루트에서 실행."""
import os, sys, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw
from cardnews.render import render
D = Path("media/20261217-lakguard"); C = D / "cand"; W, H = 1080, 1350
RED = (226, 32, 32)
# 1) 빨간 밑줄(글자 아래 6px, 두께 5)
UL = {"kd_lapd": [(809, 1147, 120), (27, 417, 168)],
      "kd_report": [(187, 744, 216), (157, 921, 264)],
      "kd_hate": [(157, 578, 168), (121, 509, 216), (875, 1090, 216)]}
for k, lines in UL.items():
    im = Image.open(C / f"{k}.jpg").convert("RGB"); d = ImageDraw.Draw(im)
    for x0, x1, yb in lines: d.rectangle((x0, yb + 6, x1, yb + 10), fill=RED)
    im.save(C / f"{k}_u.jpg", quality=95)
# 2) 표지 배경: 가로 화면을 폭에 맞춰 위부터, 아래는 검정으로 페이드
g = Image.open(C / "day_seoul_raw.jpg").convert("RGB").crop((14, 40, 1427, 958))
x0 = int(os.environ.get("SX", 380)); sw = int(os.environ.get("SW", g.width - x0))
g = g.crop((x0, 0, x0 + sw, g.height))
nh = round(g.height * W / g.width); g = g.resize((W, nh), Image.LANCZOS)
bg = Image.new("RGB", (W, H), (0, 0, 0)); bg.paste(g, (0, 0))
fade = 260; m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
for i in range(fade):
    dm.line((0, nh - fade + i, W, nh - fade + i), fill=int(255 * (i / fade) ** 1.3))
dm.rectangle((0, nh, W, H), fill=255)
bg.paste(Image.new("RGB", (W, H)), (0, 0), m)
bg.save(C / "cover_bg.jpg", quality=95)
T = os.environ.get("COVER", "LA 한인타운 85세 한인 경비원\n'신고 4시간 뒤' 벌어진 일")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(C / "cover_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
# 3) 안쪽 장
subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec_light.json")], check=True)
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)
# 4) 미리보기 한 장
fs = sorted(D.glob("0*.jpg")); th = [Image.open(f).resize((360, 450)) for f in fs]
cols = 4; rows = (len(th) + cols - 1) // cols
al = Image.new("RGB", (cols * 360 + (cols + 1) * 10, rows * 450 + (rows + 1) * 10), (40, 40, 40))
for i, t in enumerate(th): al.paste(t, (10 + (i % cols) * 370, 10 + (i // cols) * 460))
al.save(D / "all.jpg", quality=88)
print([f.name for f in fs])
