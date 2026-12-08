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
C = ["한복 입고 한국어로 시작한 中 영상\n\"'한복이 아닙니다'\"",
     "한복 입고 \"여기는 한국이 아닙니다\"\n36초 끝에 나온 '한 마디'",
     "김치·짜장면까지 꺼낸 中 영상\n\"'그들만의 것'이 아닙니다\"",
     "한국어로 시작해 중국어로 끝난 영상\n\"이 옷은 '중국'에 속합니다\"",
     "연변 거리에서 한복 입고 찍은 36초\n한국인들 '뿔난' 이유"]
out = D / "cand"; out.mkdir(exist_ok=True)
for i, t in enumerate(C):
    f = render([{"t": t, "b": "", "lay": "one", "image": str(D / "sc" / "cover_bg.png")}], str(D / "_r"))[0]
    Path(f).replace(out / f"cover_{i+1}.jpg")
(D / "_r").rmdir()
ims = [Image.open(out / f"cover_{i+1}.jpg").resize((432, 540)) for i in range(len(C))]
s = Image.new("RGB", (432 * len(C), 590), "white"); d = ImageDraw.Draw(s)
fnt = ImageFont.truetype(str(next(R.glob("**/Pretendard-Black*.otf"), None) or next(R.glob("**/Pretendard*Black*")) ), 36)
for i, im in enumerate(ims):
    s.paste(im, (432 * i, 50)); d.text((432 * i + 190, 5), str(i + 1), font=fnt, fill="black")
s.save(D / "cover_compare.jpg", quality=88)
