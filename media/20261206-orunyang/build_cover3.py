import sys, shutil, glob; sys.path.insert(0, ".")
from PIL import Image
from playwright.sync_api import BrowserType
_l = BrowserType.launch
EXE = (glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome') or ['/opt/pw-browsers/chromium'])[0]
BrowserType.launch = lambda self, **k: _l(self, executable_path=EXE, **k)
from cardnews.render import render
D = "media/20261206-orunyang/"
A = "4개월 만에 25등급 '오르냥이'\n'AI 치팅' 의혹 일파만파"
B = "'AI 치팅' 의혹 '오르냥이'\n해명할수록 '더 수상'"
C = "수능 'AI 치팅' 의혹 '오르냥이'\n해명글 올리고 '삭제'"
J = [(A, "orun_cheat_exam_phone"), (A, "orun_cheat_spycam"), (A, "orun_cheat_caught"), (B, "orun_cheat_exam_phone"), (C, "orun_cheat_exam_phone")]
for i, (T, k) in enumerate(J):
    f = render([{"t": T, "b": "", "lay": "one", "image": D + f"cand/{k}.jpg"}], D + f"tmp{i}")
    shutil.copy(f[0], D + f"cand/cheat{i+1}.jpg"); shutil.rmtree(D + f"tmp{i}")
ims = [Image.open(D + f"cand/cheat{i+1}.jpg").resize((432, 540)) for i in range(len(J))]
c = Image.new("RGB", (442 * len(J) - 10, 540), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, (i * 442, 0))
c.save(D + "cheat_compare.jpg", quality=90)
