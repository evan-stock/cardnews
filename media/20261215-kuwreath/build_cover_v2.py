"""표지 v2(12.15 사용자 '밋밋, 피드 결 맞추기'): 근조화환 클로즈업 꽉 + 13일 찢긴 대자보 사진 카드(왼쪽 위) + lay one. 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter
from cardnews.render import render
D = Path("media/20261215-kuwreath"); C = D / "cand"; W, H = 1080, 1350
E = lambda k, d: float(os.environ.get(k, d))
SRC = os.environ.get("BG", "wreath_orig.png")
g = Image.open(C / SRC).convert("RGB")
if SRC == "wreath_orig.png":
    ch = round(g.width * 5 / 4); y0 = int(E("GY", 180)); bg = g.crop((0, y0, g.width, y0 + ch))
else:  # gate: 화환 쪽으로 확대
    x0 = int(E("GX", 0)); cw = int(E("GW", 560)); ch = round(cw * 5 / 4); y0 = int(E("GY", 150)); bg = g.crop((x0, y0, x0 + cw, y0 + ch))
bg = bg.resize((W, H), Image.LANCZOS)
card = Image.open(C / "torn.jpg").convert("RGB")
cw2, chh = card.size; card = card.crop((0, int(chh * 0.25), cw2, int(chh * 0.85)))
CW = int(E("CW", 440)); card = card.resize((CW, round(card.height * CW / card.width)), Image.LANCZOS)
cx, cy = int(E("CX", 44)), int(E("CY", 70))
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx + 10, cy + 16, cx + CW + 10, cy + card.height + 16), radius=22, fill=170)
bg.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
fr = Image.new("RGB", (CW + 12, card.height + 12), (255, 255, 255))
m = Image.new("L", fr.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, fr.width - 1, fr.height - 1), radius=22, fill=255)
fr.paste(card, (6, 6)); bg.paste(fr, (cx - 6, cy - 6), m)
d = ImageDraw.Draw(bg)
from PIL import ImageFont
f = ImageFont.truetype("assets/fonts/Pretendard-Black.otf", 30)
lab = "13일, 찢긴 대자보"; tw = d.textlength(lab, font=f)
d.rounded_rectangle((cx, cy + card.height + 14, cx + tw + 28, cy + card.height + 62), 8, fill=(255, 216, 77))
d.text((cx + 14, cy + card.height + 20), lab, font=f, fill=(12, 12, 14))
out = os.environ.get("OUT", "cover_v2")
bg.save(C / f"{out}_bg.jpg", quality=95)
T = os.environ.get("COVER", "대자보 찢긴 고려대에 근조화환\n\"'일베 이대남'은 각성하라\"")
files = render([{"t": T, "b": "", "lay": "one", "shade": float(os.environ.get("SHADE", 1.02)), "image": str(C / f"{out}_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / f"{out}_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(C / f"{out}.jpg", quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
