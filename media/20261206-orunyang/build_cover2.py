import sys, shutil, glob; sys.path.insert(0, ".")
from PIL import Image
from playwright.sync_api import BrowserType
_l = BrowserType.launch
EXE = (glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome') or ['/opt/pw-browsers/chromium'])[0]
BrowserType.launch = lambda self, **k: _l(self, executable_path=EXE, **k)
from cardnews.render import render
D = "media/20261206-orunyang/"
TS = ["4개월 만에 25등급 '오르냥이'\n해명글 올렸다가 '삭제'",
      "노베였다던 '오르냥이'\n석 달 전엔 '수능 공부 끝났다'",
      "해명하다 더 털린 '오르냥이'\n디시엔 '대리시험' 글까지",
      "'오르냥이'의 해명\n'거짓말은 아니지만 호도했다'"]
for i, T in enumerate(TS):
    f = render([{"t": T, "b": "", "lay": "one", "image": D + "cand/orun_cat_yarn.jpg"}], D + f"tmp{i}")
    shutil.copy(f[0], D + f"cand/title{i+1}.jpg"); shutil.rmtree(D + f"tmp{i}")
ims = [Image.open(D + f"cand/title{i+1}.jpg").resize((432, 540)) for i in range(len(TS))]
c = Image.new("RGB", (442 * len(TS) - 10, 540), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, (i * 442, 0))
c.save(D + "title_compare.jpg", quality=90)
