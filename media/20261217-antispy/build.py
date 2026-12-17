"""20261217-antispy: 반도체 유출 국정원 제보한 삼성 출신 기술자 中 반간첩법 징역 8년. 표지 lay one(SBS 법정 자료화면) + 6번 흰 배경 캡처 7장 + 흰 반응 장. 저장소 루트에서 실행."""
import os, sys, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image
D = Path("media/20261217-antispy"); C = D / "cand"; W, H = 1080, 1350

# 1) 표지 배경: SBS 법정 자료화면, 원본 자막·로고·'자료화면' 딱지 빼고 위에서부터 꽉, 아래는 검정(lay one이 페이드)
g = Image.open(C / "court.png").convert("RGB").crop((380, 0, 1180, 640))
g = g.resize((W, round(g.height * W / g.width)), Image.LANCZOS)
bg = Image.new("RGB", (W, H), (0, 0, 0)); bg.paste(g, (0, 0))
fade = 260
for i in range(fade):
    y = g.height - fade + i; a = i / fade
    row = bg.crop((0, y, W, y + 1)); bg.paste(Image.blend(row, Image.new("RGB", (W, 1)), a), (0, y))
bg.save(C / "cover_bg.jpg", quality=95)

COVER = os.environ.get("COVER", "기술 유출 국정원에 제보한 삼성맨\n中서 '징역 8년' 받은 이유")
from cardnews.render import render
files = render([{"t": COVER, "b": "", "lay": "one", "shade": 1.02, "image": str(C / "cover_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir()

subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec_light.json")], check=True)
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)

n = len(list(D.glob("[0-9][0-9].jpg")))
ims = [Image.open(D / f"{i:02d}.jpg").resize((360, 450)) for i in range(1, n + 1)]
cols = 5; rows = (n + cols - 1) // cols
sheet = Image.new("RGB", (370 * cols + 10, 460 * rows + 10), (30, 30, 30))
for i, im in enumerate(ims):
    sheet.paste(im, (10 + (i % cols) * 370, 10 + (i // cols) * 460))
sheet.save(D / "all.jpg", quality=88)
