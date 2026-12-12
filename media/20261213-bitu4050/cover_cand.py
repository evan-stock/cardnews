import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
from playwright.sync_api._generated import BrowserType
_o = BrowserType.launch
BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageEnhance
from cardnews.render import render
D = Path("media/20261213-bitu4050"); C = D / "cand"
T = "빚투 실패로 전재산 잃은\n'4050' 노후 근황"
def make(name, box, H=1000, cx=None, FD=260):
    src = Image.open(C / f"{name}.png").convert("RGB").crop(box)
    s = H / src.height; im = src.resize((round(src.width * s), H), Image.LANCZOS)
    cx = im.width // 2 if cx is None else round((cx - box[0]) * s)
    x0 = max(0, min(im.width - 1080, cx - 540)); im = im.crop((x0, 0, x0 + 1080, H))
    out = Image.new("RGB", (1080, 1350)); out.paste(im, (0, 0))
    m = Image.linear_gradient("L").resize((1080, FD))
    out.paste(Image.new("RGB", (1080, FD)), (0, H - FD), m)
    ImageEnhance.Sharpness(out).enhance(1.2).save(C / f"cov_{name}.jpg", quality=95)
    render([{"lay": "one", "image": str(C / f"cov_{name}.jpg"), "t": T, "b": ""}], str(D / f"cov_{name}"))
make("f062", (28, 125, 1456, 820), H=1080, cx=560, FD=170)
make("f051", (28, 125, 1456, 760), cx=700)
make("f615", (28, 125, 1456, 780), cx=900)
ims = [Image.open(D / f"cov_{n}/01.jpg").resize((540, 675)) for n in ("f062", "f051", "f615")]
sh = Image.new("RGB", (1620, 675)); [sh.paste(x, (i * 540, 0)) for i, x in enumerate(ims)]; sh.save(D / "cover_compare.jpg", quality=88)
