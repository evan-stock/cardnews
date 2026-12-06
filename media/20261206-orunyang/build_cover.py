import sys, shutil, glob; sys.path.insert(0, ".")
from PIL import Image
from playwright.sync_api import BrowserType
_l = BrowserType.launch
EXE = (glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome') or ['/opt/pw-browsers/chromium'])[0]
BrowserType.launch = lambda self, **k: _l(self, executable_path=EXE, **k)
from cardnews.render import render
D = "media/20261206-orunyang/"
T = "4개월 만에 25등급 올렸다던\n'오르냥이', 해명할수록 꼬였다"
K = ["sunung_cat_speed", "orun_cat_yarn", "orun_cat_interrogation", "orun_cat_phone_night"]
for k in K:
    f = render([{"t": T, "b": "", "lay": "one", "image": D + f"cand/{k}.jpg"}], D + "tmp" + k)
    shutil.copy(f[0], D + f"cand/cover_{k}.jpg"); shutil.rmtree(D + "tmp" + k)
ims = [Image.open(D + f"cand/cover_{k}.jpg").resize((432, 540)) for k in K]
c = Image.new("RGB", (442 * len(K) - 10, 540), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, (i * 442, 0))
c.save(D + "cover_compare.jpg", quality=90)
