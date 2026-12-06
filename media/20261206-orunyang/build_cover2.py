import sys, shutil, glob; sys.path.insert(0, ".")
from PIL import Image
from playwright.sync_api import BrowserType
_l = BrowserType.launch
EXE = (glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome') or ['/opt/pw-browsers/chromium'])[0]
BrowserType.launch = lambda self, **k: _l(self, executable_path=EXE, **k)
from cardnews.render import render
D = "media/20261206-orunyang/"
TS = ["'1년이면 서울대 보낸다'던\n'오르냥이', 해명할수록 들통",
      "4개월 25등급 '오르냥이'\n디시 옛 글까지 '다 털렸다'",
      "해명하러 나온 '오르냥이'\n결국 글 '다 지웠다'",
      "'오르냥이' 해명 들어보니\n'더 수상해졌다'",
      "4개월 만에 25등급 '오르냥이'\n해명 한 줄마다 '구멍'"]
for i, T in enumerate(TS):
    f = render([{"t": T, "b": "", "lay": "one", "image": D + "cand/orun_cat_mugshot.jpg"}], D + f"tmp{i}")
    shutil.copy(f[0], D + f"cand/title{i+1}.jpg"); shutil.rmtree(D + f"tmp{i}")
ims = [Image.open(D + f"cand/title{i+1}.jpg").resize((432, 540)) for i in range(len(TS))]
c = Image.new("RGB", (442 * len(TS) - 10, 540), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, (i * 442, 0))
c.save(D + "title_compare.jpg", quality=90)
