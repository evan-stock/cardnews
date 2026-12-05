import sys, shutil, glob; sys.path.insert(0, ".")
from PIL import Image
from playwright.sync_api import BrowserType
_l = BrowserType.launch
EXE = (glob.glob('/opt/pw-browsers/chromium-*/chrome-linux*/chrome') or ['/opt/pw-browsers/chromium'])[0]
BrowserType.launch = lambda self, **k: _l(self, executable_path=EXE, **k)
from cardnews.render import render
D = "media/20261205-naesinnyang/"
T = "감독관은 절대 못 찾는다더니\n카메라는 '머리카락'에"
K = ["naesin_cam_hq", "naesin_hair_exam", "naesin_hair_macro", "naesin_exam_room"]
for k in K:
    shutil.copy(f"state/gemini_image/{k}.jpg", D + f"cand/{k}.jpg")
    f = render([{"t": T, "b": "", "lay": "one", "image": D + f"cand/{k}.jpg"}], D + "tmp" + k)
    shutil.copy(f[0], D + f"cand/cover2_{k}.jpg"); shutil.rmtree(D + "tmp" + k)
ims = [Image.open(D + "cand/cover_A.jpg")] + [Image.open(D + f"cand/cover2_{k}.jpg") for k in K]
ims = [im.resize((432, 540)) for im in ims]
c = Image.new("RGB", (432 * 5 + 40, 540), (40, 40, 40))
for i, im in enumerate(ims): c.paste(im, (i * 442, 0))
c.save(D + "cover_compare2.jpg", quality=90)
