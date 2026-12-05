import sys, shutil, glob; sys.path.insert(0, ".")
from playwright.sync_api import BrowserType
_l = BrowserType.launch
EXE = (glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome') or ['/opt/pw-browsers/chromium'])[0]
BrowserType.launch = lambda self, **k: _l(self, executable_path=EXE, **k)
from cardnews.render import render
D = "media/20261205-naesinnyang/"
f = render([{"t": "x", "b": "", "lay": "one", "image": D + "cand/naesin_cat_exam.jpg"},
            {"t": "1등급의 비결이\n'머리카락 속 카메라'였다면", "b": "시험 앞둔 친구에게 보내주세요", "image": D + "cand/naesin_cat_exam.jpg"}], D + "tmpcta")
shutil.copy(f[1], D + "07.jpg"); shutil.rmtree(D + "tmpcta")
