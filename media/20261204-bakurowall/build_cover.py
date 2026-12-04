import sys, shutil, glob; sys.path.insert(0, ".")
from PIL import Image
from playwright.sync_api import BrowserType
_l = BrowserType.launch
EXE = (glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome') or ['/opt/pw-browsers/chromium'])[0]
BrowserType.launch = lambda self, **k: _l(self, executable_path=EXE, **k)
from cardnews.render import render
D = "media/20261204-bakurowall/"
C = {"D": "중국 유학생 살인 사건 후\n도쿄 승강장에 '생긴 변화'",
     "E": "중국 유학생이 여대생 떠민 그 역\n'나흘 뒤' 풍경",
     "F": "중국인 유학생 살인 이후\n일본 여자들이 '벽에 붙었다'"}
for k, t in C.items():
    f = render([{"t": t, "b": "", "lay": "one", "image": D + "cand/cover.jpg"}], D + "tmp" + k)
    shutil.copy(f[0], D + f"cand/cover_{k}.jpg"); shutil.rmtree(D + "tmp" + k)
ims = [Image.open(D + f"cand/cover_{k}.jpg").resize((540, 675)) for k in C]
c = Image.new("RGB", (1660, 675), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, (i * 560, 0))
c.save(D + "cover_compare2.jpg", quality=90)
