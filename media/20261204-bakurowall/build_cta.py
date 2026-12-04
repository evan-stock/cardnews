import sys, shutil, glob; sys.path.insert(0, ".")
from PIL import Image
from playwright.sync_api import BrowserType
_l = BrowserType.launch
EXE = (glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome') or ['/opt/pw-browsers/chromium'])[0]
BrowserType.launch = lambda self, **k: _l(self, executable_path=EXE, **k)
from cardnews.render import render
D = "media/20261204-bakurowall/"
C = {"1": ("여러분이라면 이 승강장에서\n'어디에' 서서 기다릴 건가요?", "댓글로 의견 남겨 주세요"),
     "2": ("이 사건 재판 소식\n'나오면 바로' 이어서 올릴게요", "팔로우해 두면 놓치지 않아요"),
     "3": ("일본 여행 전에\n'이 사진' 공유해 주세요", "스크린도어 없는 역에선 한 걸음 뒤에서")}
for k, (t, b) in C.items():
    f = render([{"t": "x", "b": "", "lay": "one", "image": D + "cand/cover.jpg"}, {"t": t, "b": b, "image": D + "cand/cover.jpg"}], D + "tmp" + k)
    shutil.copy(f[1], D + f"cand/cta_{k}.jpg"); shutil.rmtree(D + "tmp" + k)
ims = [Image.open(D + f"cand/cta_{k}.jpg").resize((540, 675)) for k in C]
c = Image.new("RGB", (1660, 675), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, (i * 560, 0))
c.save(D + "cta_compare.jpg", quality=90)
