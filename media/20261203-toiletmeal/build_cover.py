import sys, shutil; sys.path.insert(0, ".")
from PIL import Image
import glob
from playwright.sync_api import BrowserType
_l = BrowserType.launch
EXE = (glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome') or ['/opt/pw-browsers/chromium'])[0]
BrowserType.launch = lambda self, **k: _l(self, executable_path=EXE, **k)
from cardnews.render import render
D = "media/20261203-toiletmeal/"
P = D + "cand/photo_cover.jpg"
C = {"A": "아기랑 간 호텔 여행\n부모들은 '여기서' 밥 먹었다",
     "B": "애 재우고 숨어든 곳\n호텔 '화장실 바닥' 저녁",
     "C": "우리 엄마아빠도 그랬다\n호텔 '화장실'에서 먹은 밥"}
cta = {"t": "우리 엄마아빠도\n'화장실'에서 먹었을지 몰라요", "b": "오늘은 사랑한다고 한마디 어때요", "image": P}
for k, t in C.items():
    f = render([{"t": t, "b": "", "lay": "one", "image": P}, cta], D + "tmp_" + k)
    shutil.copy(f[0], D + f"cand/cover_{k}.jpg")
    if k == "A": shutil.copy(f[0], D + "01.jpg"); shutil.copy(f[1], D + "10.jpg")
    shutil.rmtree(D + "tmp_" + k)
ims = [Image.open(D + f"cand/cover_{k}.jpg").resize((540, 675)) for k in C]
c = Image.new("RGB", (540 * 3 + 20, 675), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, (i * 550, 0))
c.save(D + "cover_compare.jpg", quality=90)
ims = [Image.open(D + f"{i:02d}.jpg").resize((360, 450)) for i in range(1, 11)]
a = Image.new("RGB", (360 * 5, 900), (40, 40, 40))
for i, im in enumerate(ims): a.paste(im, ((i % 5) * 360, (i // 5) * 450))
a.save(D + "all.jpg", quality=88)
