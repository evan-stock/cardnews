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
T = {"I": "\"요즘 술집은 거대한 전자레인지\"\n이런 말 나오는 '진짜 이유'",
 "J": "\"요즘 술집은 거대한 전자레인지\"\n주방 보고 다 '이해'됐다",
 "K": "\"요즘 술집은 거대한 전자레인지\"\n손님들이 '분노'한 이유",
 "L": "\"요즘 술집은 거대한 전자레인지\"\n9천원 내고 받은 '이것'"}
fs = []
for i, t in enumerate(T.values()):
    f = render([{"t": t, "b": "", "lay": "one", "image": str(D/"cand/cover_bg.jpg")}], str(D/"_c"))[0]
    q = D/f"_c/x{i}.jpg"; Path(f).replace(q); fs.append(q)
ims = []
for k, f in zip(T, fs):
    p = D/f"cand/cover_{k}.jpg"; Path(f).replace(p); ims.append(Image.open(p).resize((540, 675)))
(D/"_c").rmdir()
c = Image.new("RGB", (540*4+60, 675), (255, 255, 255))
for i, im in enumerate(ims): c.paste(im, (i*560, 0))
c.save(D/"cand/cover_compare3.jpg", quality=90); print("ok")
