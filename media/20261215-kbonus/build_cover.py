"""표지: 김민석(JTBC 12.14 최고위 화면) 왼쪽 + 장동혁 페이스북 캡처 카드 오른쪽(인물 뒤) + lay one. 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from cardnews.render import render
D = Path("media/20261215-kbonus"); C = D / "cand"; W, H = 1080, 1350
E = lambda k, d: float(os.environ.get(k, d))

def stitched(t):
    L = Image.open(C / f"{t}_L.png").convert("RGB"); Rr = Image.open(C / f"{t}_R.png").convert("RGB")
    h = min(L.height, Rr.height); im = Image.new("RGB", (L.width + Rr.width, h))
    im.paste(L.crop((0, 0, L.width, h)), (0, 0)); im.paste(Rr.crop((0, 0, Rr.width, h)), (L.width, 0)); return im

src = stitched("t23"); s = src.width / 1920
x0 = int(E("X0", 930) * s); cw = int(E("CWID", 700) * s); yh = int(E("YH", 770) * s)
top = src.crop((x0, 0, x0 + cw, yh)); k = W / cw; top = top.resize((W, round(yh * k)), Image.LANCZOS)
bg = Image.new("RGB", (W, H), (0, 0, 0)); bg.paste(top, (0, 0))
# 아래 페이드
fade = 260; th = top.height
m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
for y in range(th - fade, H):
    a = min(255, int(255 * ((y - (th - fade)) / fade) ** 1.3)) if y < th else 255
    dm.line((0, y, W, y), fill=a)
bg.paste(Image.new("RGB", (W, H)), (0, 0), m)
# 인물 누끼
from rembg import new_session, remove
pers = remove(bg, session=new_session("u2net_human_seg"))
# 카드: 장동혁 페이스북(JTBC 화면)
fb = stitched("t71"); s2 = fb.width / 1920
card = fb.crop(tuple(int(v * s2) for v in (125, 22, 1160, 412)))
CW = int(E("CW", 470)); card = card.resize((CW, round(card.height * CW / card.width)), Image.LANCZOS)
cx, cy = int(E("CX", 575)), int(E("CY", 470))
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx + 10, cy + 16, cx + CW + 10, cy + card.height + 16), radius=20, fill=170)
bg.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
fr = Image.new("RGB", (CW + 12, card.height + 12), (255, 255, 255))
mm = Image.new("L", fr.size, 0); ImageDraw.Draw(mm).rounded_rectangle((0, 0, fr.width - 1, fr.height - 1), radius=20, fill=255)
fr.paste(card, (6, 6)); bg.paste(fr, (cx - 6, cy - 6), mm)
d = ImageDraw.Draw(bg); f = ImageFont.truetype("assets/fonts/Pretendard-Black.otf", 28)
lab = "장동혁 국민의힘 대표 페이스북"; tw = d.textlength(lab, font=f)
d.rounded_rectangle((cx, cy + card.height + 14, cx + tw + 28, cy + card.height + 60), 8, fill=(255, 216, 77))
d.text((cx + 14, cy + card.height + 19), lab, font=f, fill=(12, 12, 14))
# 인물 그림자 + 인물 앞으로
a = pers.split()[3]
shadow = a.filter(ImageFilter.GaussianBlur(18)).point(lambda v: int(v * 0.55))
bg.paste(Image.new("RGB", (W, H)), (14, 10), shadow)
bg.paste(pers.convert("RGB"), (0, 0), a)
# 페이드 다시(인물 아래쪽이 검정 위로 튀지 않게)
bg.paste(Image.new("RGB", (W, H)), (0, 0), m)
out = os.environ.get("OUT", "cover_v1")
bg.save(C / f"{out}_bg.jpg", quality=95)
T = os.environ.get("COVER", "세금 101조 더 걷히자 또 '국민배당'\n\"'돈 뿌리는 것'밖에 없다\"")
files = render([{"t": T, "b": "", "lay": "one", "shade": float(os.environ.get("SHADE", 1.02)), "image": str(C / f"{out}_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / f"{out}_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(C / f"{out}.jpg", quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
print(C / f"{out}.jpg")
