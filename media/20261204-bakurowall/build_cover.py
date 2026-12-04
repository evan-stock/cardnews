import sys, shutil, glob; sys.path.insert(0, ".")
from PIL import Image
from playwright.sync_api import BrowserType
_l = BrowserType.launch
EXE = (glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome') or ['/opt/pw-browsers/chromium'])[0]
BrowserType.launch = lambda self, **k: _l(self, executable_path=EXE, **k)
from cardnews.render import render
D = "media/20261204-bakurowall/"
C = {"A": "남자만 줄 선 도쿄 승강장\n알고 보니 '이 사건' 때문",
     "B": "도쿄 여자들이 벽에 붙어\n기다리는 '진짜 이유'",
     "C": "일본 지하철에선 이제\n'맨 앞줄'에 안 선다"}
for k, t in C.items():
    f = render([{"t": t, "b": "", "lay": "one", "image": D + "cand/cover.jpg"}], D + "tmp" + k)
    shutil.copy(f[0], D + f"cand/cover_{k}.jpg"); shutil.rmtree(D + "tmp" + k)
ims = [Image.open(D + f"cand/cover_{k}.jpg").resize((540, 675)) for k in C]
c = Image.new("RGB", (1660, 675), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, (i * 560, 0))
c.save(D + "cover_compare.jpg", quality=90)
