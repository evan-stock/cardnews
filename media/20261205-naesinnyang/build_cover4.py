import sys, shutil, glob; sys.path.insert(0, ".")
from PIL import Image
from playwright.sync_api import BrowserType
_l = BrowserType.launch
EXE = (glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome') or ['/opt/pw-browsers/chromium'])[0]
BrowserType.launch = lambda self, **k: _l(self, executable_path=EXE, **k)
from cardnews.render import render
D = "media/20261205-naesinnyang/"
T = "세무냥이 다음은 고등학생\n이번엔 '내신냥이'"
K = ["naesin_cat_exam", "naesin_cat_hair", "naesin_reportcard", "naesin_metal_detector", "naesin_hair_exam"]
for k in K:
    shutil.copy(f"state/gemini_image/{k}.jpg", D + f"cand/{k}.jpg")
    f = render([{"t": T, "b": "", "lay": "one", "image": D + f"cand/{k}.jpg"}], D + "tmp" + k)
    shutil.copy(f[0], D + f"cand/cover4_{k}.jpg"); shutil.rmtree(D + "tmp" + k)
ims = [Image.open(D + f"cand/cover4_{k}.jpg").resize((432, 540)) for k in K]
c = Image.new("RGB", (432 * 5 + 40, 540), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, (i * 442, 0))
c.save(D + "cover_compare4.jpg", quality=90)
