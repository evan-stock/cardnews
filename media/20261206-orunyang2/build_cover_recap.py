import sys, shutil, glob; sys.path.insert(0, ".")
from PIL import Image
from playwright.sync_api import BrowserType
_l = BrowserType.launch
EXE = (glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome') or ['/opt/pw-browsers/chromium'])[0]
BrowserType.launch = lambda self, **k: _l(self, executable_path=EXE, **k)
from cardnews.render import render
D = "media/20261206-orunyang2/"
A = "4개월 만에 25등급 '오르냥이'\n'AI 치팅' 의혹 일파만파"
B = "'AI 치팅' 의혹 '오르냥이'\n해명할수록 '더 수상'"
C = "수능 'AI 치팅' 의혹 '오르냥이'\n해명글 올리고 '삭제'"
TS = ["'4개월 25등급' 오르비 수험생\n'AI 치팅' 의혹 총정리", "노베 4개월 만에 '11213' 찍은 수험생\n'AI 치팅' 의혹 총정리", "'25등급 올렸다'던 오르비 수험생\n'AI 치팅' 의혹 총정리", "수능 '11213' 인증한 오르비 노베\n'AI 치팅' 의혹 총정리"]
J = [(t, "cover_capA") for t in TS]
for i, (T, k) in enumerate(J):
    f = render([{"t": T, "b": "", "lay": "one", "image": D + f"cand/{k}.jpg"}], D + f"tmp{i}")
    shutil.copy(f[0], D + f"cand/cheat{i+1}.jpg"); shutil.rmtree(D + f"tmp{i}")
ims = [Image.open(D + f"cand/cheat{i+1}.jpg").resize((432, 540)) for i in range(len(J))]
c = Image.new("RGB", (442 * len(J) - 10, 540), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, (i * 442, 0))
c.save(D + "cover_cmp.jpg", quality=90)
