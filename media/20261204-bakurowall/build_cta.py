import sys, shutil, glob; sys.path.insert(0, ".")
from PIL import Image
from playwright.sync_api import BrowserType
_l = BrowserType.launch
EXE = (glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome') or ['/opt/pw-browsers/chromium'])[0]
BrowserType.launch = lambda self, **k: _l(self, executable_path=EXE, **k)
from cardnews.render import render
D = "media/20261204-bakurowall/"
C = {"4": ("범인은 한 명이었는데\n바뀐 건 '모두의' 출근길", "일본 여행 가는 친구에게 보내주세요"),
     "5": ("줄 서 있던 남자들도\n사실 '등 뒤'가 무서웠다", "일본 여행 가는 친구에게 보내주세요"),
     "6": ("무서운 건 열차가 아니라\n'뒤에 선 사람'이 됐다", "일본 여행 가는 친구에게 보내주세요")}
for k, (t, b) in C.items():
    f = render([{"t": "x", "b": "", "lay": "one", "image": D + "cand/cover.jpg"}, {"t": t, "b": b, "image": D + "cand/cover.jpg"}], D + "tmp" + k)
    shutil.copy(f[1], D + f"cand/cta_{k}.jpg"); shutil.rmtree(D + "tmp" + k)
ims = [Image.open(D + f"cand/cta_{k}.jpg").resize((540, 675)) for k in C]
c = Image.new("RGB", (1660, 675), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, (i * 560, 0))
c.save(D + "cta_compare2.jpg", quality=90)
