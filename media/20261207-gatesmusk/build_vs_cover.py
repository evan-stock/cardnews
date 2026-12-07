"""20261207-gatesmusk 대립 표지(제미나이 AI vs1~3) + 머스크 말풍선 '쓰레기 같은 놈'. 1번 lay one.
사용: python media/20261207-gatesmusk/build_vs_cover.py"""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]
D = Path(__file__).resolve().parent
sys.path.insert(0, str(R)); sys.path.insert(0, str(R / "scripts"))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
from PIL import Image
import sseol_mag_card as M

T = "게이츠 \"끔찍한 거짓말\" 한마디에\n머스크 4일째 '막말 폭주'"
# 말풍선 자리(1080x1350 기준): 머스크 머리 위쪽 빈 곳, 꼬리는 머스크 입 쪽
BUB = {
    "vs1": {"text": "빌 게이츠는\n쓰레기 같은 놈", "x": 300, "y": 120, "size": 46, "w": 470, "h": 190, "tail": [260, 330]},
    "vs2": {"text": "빌 게이츠는\n쓰레기 같은 놈", "x": 560, "y": 175, "size": 46, "w": 460, "h": 190, "tail": [500, 495]},
    "vs3": {"text": "빌 게이츠는\n쓰레기 같은 놈", "x": 300, "y": 110, "size": 46, "w": 470, "h": 190, "tail": [420, 260]},
}
out = D / "cover_vs"; out.mkdir(exist_ok=True)
for n, b in BUB.items():
    src = R / "state/gemini_image" / f"{n}.jpg"
    files = render([{"t": T, "b": "", "lay": "one", "image": str(src)}], str(out / "_r"))
    im = Image.open(files[0]).convert("RGB")
    M.bubble(im, b)
    im.save(out / f"cover_{n}.jpg", quality=93)
    Path(files[0]).unlink()
(out / "_r").rmdir()
ims = [Image.open(out / f"cover_{n}.jpg").resize((540, 675)) for n in BUB]
sheet = Image.new("RGB", (540 * 3 + 20, 675), (40, 40, 40))
for k, m in enumerate(ims):
    sheet.paste(m, (k * 550, 0))
sheet.save(out / "compare.jpg", quality=90)
