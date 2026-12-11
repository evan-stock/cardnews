"""조희대 없는 표지 두 안. A: 국회 본회의 탄핵소추안 화면 사진 + 선언문 제목 카드. B: 선언문 6장 부채꼴."""
import os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance, ImageOps
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent; S = D / "src"; W, H = 1080, 1350
T = os.environ.get("T", "조희대 탄핵 하루 만에\n대학가 '시국선언' 릴레이")
def rounded(img, r=16):
    m = Image.new("L", img.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, img.width - 1, img.height - 1), r, fill=255); return m
def drop(base, img, mask, x, y, a=.6, blur=18, off=(10, 16)):
    sh = Image.new("L", base.size, 0); sh.paste(mask.point(lambda v: int(v * a)), (x + off[0], y + off[1]))
    base.paste(Image.new("RGB", base.size), (0, 0), sh.filter(ImageFilter.GaussianBlur(blur))); base.paste(img, (x, y), mask)
asm = Image.open(S / "assembly.png").convert("RGB")
# A
a = asm.crop((0, 0, 672, 840)).resize((W, H), Image.LANCZOS)
a = ImageEnhance.Brightness(a).enhance(0.8)
c = Image.open(S / "card_relay.png").convert("RGB"); CW = 500
c = c.resize((CW, round(c.height * CW / c.width)), Image.LANCZOS)
card = Image.new("RGB", (CW + 30, c.height + 30), "white"); card.paste(c, (15, 15))
drop(a, card, rounded(card), 535, 120)
a.save(S / "coverA_bg.jpg", quality=95)
# B
b = ImageEnhance.Brightness(ImageOps.fit(asm, (W, H)).filter(ImageFilter.GaussianBlur(22))).enhance(0.45)
docs = ["full_hy", "full_ko", "full_jy", "full_kt", "full_aj_a", "full_dg"]
pos = [(-14, 40, 170), (-7, 230, 120), (0, 420, 90), (7, 610, 120), (14, 790, 170)]
order = ["full_kt", "full_aj_a", "full_jy", "full_dg", "full_ko"]
for (ang, x, y), n in zip(pos, order):
    im = Image.open(S / f"{n}.png").convert("RGB"); w = 330
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    fr = Image.new("RGB", (w + 16, im.height + 16), "white"); fr.paste(im, (8, 8))
    m = rounded(fr, 10); fr = fr.convert("RGBA"); fr.putalpha(m); fr = fr.rotate(-ang, expand=True, resample=Image.BICUBIC)
    sh = Image.new("L", (W, H), 0); sh.paste(fr.split()[3].point(lambda v: int(v * .6)), (x - 40 + 10, y + 16))
    b.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(16))); b.paste(fr, (x - 40, y), fr)
# 맨 앞 한양대(직인) 크게
im = Image.open(S / "full_hy.png").convert("RGB"); w = 420
im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
fr = Image.new("RGB", (w + 16, im.height + 16), "white"); fr.paste(im, (8, 8))
drop(b, fr, rounded(fr, 10), (W - fr.width) // 2, 130, a=.75, blur=22)
b.save(S / "coverB_bg.jpg", quality=95)
slides = [{"t": T, "b": "", "lay": "one", "image": str(S / "coverA_bg.jpg")}, {"t": T, "b": "", "image": str(S / "coverB_bg.jpg")}]
fs = render(slides[:1], str(D / "_ra")); Path(fs[0]).replace(D / "coverA.jpg")
fs = render([dict(slides[1], lay="one")], str(D / "_rb")); Path(fs[0]).replace(D / "coverB.jpg")
for d in ("_ra", "_rb"):
    for f in (D / d).glob("*"): f.unlink()
    (D / d).rmdir()
print("ok")
