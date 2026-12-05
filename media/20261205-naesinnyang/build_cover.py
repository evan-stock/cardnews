import sys, shutil, glob; sys.path.insert(0, ".")
from PIL import Image
from playwright.sync_api import BrowserType
_l = BrowserType.launch
EXE = (glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome') or ['/opt/pw-browsers/chromium'])[0]
BrowserType.launch = lambda self, **k: _l(self, executable_path=EXE, **k)
from cardnews.render import render
D = "media/20261205-naesinnyang/"
C = {"A": "감독관은 절대 못 찾는다더니\n카메라는 '머리카락'에",
     "B": "세무냥이 다음은 고등학생\n이번엔 '내신냥이'",
     "C": "AI 커닝 인증한 고등학생\n'수학 빼고 다 1등급'"}
for k, t in C.items():
    f = render([{"t": t, "b": "", "lay": "one", "image": D + "cand/cover.jpg"}], D + "tmp" + k)
    shutil.copy(f[0], D + f"cand/cover_{k}.jpg"); shutil.rmtree(D + "tmp" + k)
ims = [Image.open(D + f"cand/cover_{k}.jpg").resize((540, 675)) for k in C]
c = Image.new("RGB", (1660, 675), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, (i * 560, 0))
c.save(D + "cover_compare.jpg", quality=90)
