import sys, shutil, glob; sys.path.insert(0, ".")
from PIL import Image
from playwright.sync_api import BrowserType
_l = BrowserType.launch
EXE = (glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome') or ['/opt/pw-browsers/chromium'])[0]
BrowserType.launch = lambda self, **k: _l(self, executable_path=EXE, **k)
from cardnews.render import render
D = "media/20261205-naesinnyang/"
IMG = D + "cand/naesin_hair_exam.jpg"
C = {"1": "중간고사 수학 빼고 다 1등급\n비결은 '머리카락'이었다",
     "2": "고등학생이 직접 올린 인증글\n'AI로 1등급' 받았다",
     "3": "세무냥이 다음은 고등학생\n이번엔 '내신냥이'",
     "4": "\"머리카락은 검사 안 하니까\"\n경찰 '수사 착수'",
     "5": "AI 커닝 자랑하던 고등학생\n결국 '경찰 수사'"}
for k, t in C.items():
    f = render([{"t": t, "b": "", "lay": "one", "image": IMG}], D + "tmp" + k)
    shutil.copy(f[0], D + f"cand/cover3_{k}.jpg"); shutil.rmtree(D + "tmp" + k)
ims = [Image.open(D + f"cand/cover3_{k}.jpg").resize((432, 540)) for k in C]
c = Image.new("RGB", (432 * 5 + 40, 540), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, (i * 442, 0))
c.save(D + "cover_compare3.jpg", quality=90)
