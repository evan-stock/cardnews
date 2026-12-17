"""20261217-dawnban: 국토부 '새벽배송 제한 아니다' 말장난 논란. 표지 lay one(AI 사진) + 6번 흰 배경 캡처 4장 + 흰 반응 장. 저장소 루트에서 실행."""
import os, sys, json, subprocess
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter
D = Path("media/20261217-dawnban"); C = D / "cand"; W, H = 1080, 1350
RED = (226, 32, 32)

# 1) 표지 배경: 제미나이 생성 사진, 오른쪽 아래 별 표시 지우기
g = Image.open(C / "ai_cover.png").convert("RGB")
patch = g.crop((760, 1000, 840, 1080)).filter(ImageFilter.GaussianBlur(2))
g.paste(patch, (808, 1055))
g = g.crop((0, 0, g.width, round(g.width * 5 / 4))).resize((W, H), Image.LANCZOS)
g.save(C / "cover_bg.jpg", quality=95)

# 2) 캡처에 빨간 밑줄 (x0, x1, 글자 아래 y)
UL = {
    "c_edaily_title": [(77, 796, 399), (76, 742, 590)],
    "c_edaily_plan": [(560, 1186, 172), (272, 800, 276)],
    "c_mtn_bill": [(500, 911, 232), (652, 1100, 391)],
    "c_mtn_98": [(505, 1328, 532), (73, 434, 584), (335, 979, 732)],
}
for n, lines in UL.items():
    im = Image.open(C / f"{n}.png").convert("RGB")
    im = im.crop((0, 0, im.width - 40, im.height))
    d = ImageDraw.Draw(im)
    for x0, x1, y in lines:
        d.rectangle((x0, y + 8, x1, y + 15), fill=RED)
    im.save(C / f"{n}_ul.png")

COVER = os.environ.get("COVER", "국토부 “새벽배송 제한 검토 안 해”\n'말장난' 소리 나온 이유")
from cardnews.render import render
files = render([{"t": COVER, "b": "", "lay": "one", "shade": 1.02, "image": str(C / "cover_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir()

subprocess.run([sys.executable, "scripts/video_cap_card.py", str(D / "spec_light.json")], check=True)
subprocess.run([sys.executable, "scripts/react_light.py", str(D / "react.json")], check=True)

ims = [Image.open(D / f"{i:02d}.jpg").resize((360, 450)) for i in range(1, 7)]
sheet = Image.new("RGB", (360 * 3 + 40, 450 * 2 + 30), (30, 30, 30))
for i, im in enumerate(ims):
    sheet.paste(im, (10 + (i % 3) * 370, 10 + (i // 3) * 460))
sheet.save(D / "all.jpg", quality=88)
