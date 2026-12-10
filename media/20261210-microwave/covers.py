import os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent
T = {"B": "청첩장 모임서 시킨 9천원 안주\n주방 보고 '경악'한 이유",
     "C": "\"여기 오지 말라고 소문내는 중\"\n9천원 닭곰탕의 '정체'",
     "D": "술집서 9천원 닭곰탕 시키자\n주방에서 보인 '이것'"}
fs = []
for i, t in enumerate(T.values()):
    f = render([{"t": t, "b": "", "lay": "one", "image": str(D/"cand/cover_bg.jpg")}], str(D/"_c"))[0]
    q = D/f"_c/x{i}.jpg"; Path(f).replace(q); fs.append(q)
ims = []
for k, f in zip(T, fs):
    p = D/f"cand/cover_{k}.jpg"; Path(f).replace(p); ims.append(Image.open(p).resize((540, 675)))
(D/"_c").rmdir()
c = Image.new("RGB", (540*3+40, 675), (255, 255, 255))
for i, im in enumerate(ims): c.paste(im, (i*560, 0))
c.save(D/"cand/cover_compare.jpg", quality=90); print("ok")
