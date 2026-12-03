import sys, shutil, glob; sys.path.insert(0, ".")
from PIL import Image
from playwright.sync_api import BrowserType
_l = BrowserType.launch
EXE = (glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome') or ['/opt/pw-browsers/chromium'])[0]
BrowserType.launch = lambda self, **k: _l(self, executable_path=EXE, **k)
from cardnews.render import render
D = "media/20261203-toiletmeal/"
T = "애 낳기 전엔 몰랐다\n호텔 화장실의 '진짜 용도'"
for k in (1, 2):
    P = D + f"cand/closed{k}.png"
    cta = {"t": "우리 엄마아빠도\n'화장실'에서 먹었을지 몰라요", "b": "오늘은 사랑한다고 한마디 어때요", "image": P}
    f = render([{"t": T, "b": "", "lay": "one", "image": P}, cta], D + f"tmp{k}")
    shutil.copy(f[0], D + f"cand/coverA_closed{k}.jpg")
    if k == 1: shutil.copy(f[0], D + "01.jpg"); shutil.copy(f[1], D + "10.jpg")
    shutil.rmtree(D + f"tmp{k}")
ims = [Image.open(D + f"cand/coverA_closed{k}.jpg").resize((540, 675)) for k in (1, 2)]
c = Image.new("RGB", (1100, 675), (40, 40, 40)); c.paste(ims[0], (0, 0)); c.paste(ims[1], (560, 0)); c.save(D + "cover_compare.jpg", quality=90)
ims = [Image.open(D + f"{i:02d}.jpg").resize((360, 450)) for i in range(1, 11)]
a = Image.new("RGB", (1800, 900), (40, 40, 40))
for i, im in enumerate(ims): a.paste(im, ((i % 5) * 360, (i // 5) * 450))
a.save(D + "all.jpg", quality=88)
