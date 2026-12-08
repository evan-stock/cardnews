"""표지 후보 비교(1번 lay one)."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
from PIL import Image, ImageDraw, ImageFont
D = Path(__file__).resolve().parent
C = ["한복 입고 \"여기는 한국이 아닙니다\"\n이번엔 진짜 '선 넘었다'",
     "우리 한복 입고 찍은 中 홍보 영상\n이건 좀 '선 넘었죠'",
     "한복 입고 한국말로 시작하더니\n끝내 '선 넘은' 中 영상",
     "김치·짜장면에 한복까지\n中 영상, 이번엔 '선 넘었다'"]
out = D / "cand5"; out.mkdir(exist_ok=True)
for i, t in enumerate(C):
    f = render([{"t": t, "b": "", "lay": "one", "image": str(D / "sc" / "cover_bg.png")}], str(D / "_r"))[0]
    Path(f).replace(out / f"cover_{i+1}.jpg")
(D / "_r").rmdir()
ims = [Image.open(out / f"cover_{i+1}.jpg").resize((432, 540)) for i in range(len(C))]
s = Image.new("RGB", (432 * len(C), 590), "white"); d = ImageDraw.Draw(s)
fnt = ImageFont.truetype(str(next(R.glob("**/Pretendard-Black*.otf"), None) or next(R.glob("**/Pretendard*Black*")) ), 36)
for i, im in enumerate(ims):
    s.paste(im, (432 * i, 50)); d.text((432 * i + 190, 5), str(i + 1), font=fnt, fill="black")
s.save(D / "cover_compare5.jpg", quality=88)
