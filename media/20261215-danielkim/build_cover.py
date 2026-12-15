"""표지(v3, 규칙 파일 기준): 시위 사진 가로 맞춤+아래 페이드, 카드는 렌더 뒤 제목 바로 위 근처.
원래: 펨코 글 속 시위 사진(배경) + lay one 제목(shade 1.02) + 그 위 레이어에 대니얼 대 킴 인스타 성명 캡처 카드. 노란 딱지 없음."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
from cardnews.render import render
D = Path("media/20261215-danielkim"); C = D / "cand"; W, H = 1080, 1350
E = lambda k, d: float(os.environ.get(k, d))
full = Image.open(C / "fmk_full2x.png").convert("RGB")
ph = full.crop((95, 21290, 1050, 21955))  # 시위 사진
ph = ph.resize((W, round(ph.height * W / ph.width)), Image.LANCZOS)  # 가로 폭에 맞춰 맨 위부터, 아래는 검정으로 페이드(규칙: 4:5로 억지로 자르지 않음)
bg = Image.new("RGB", (W, H), (0, 0, 0)); bg.paste(ph, (0, 0))
fade = 250; m = Image.new("L", (W, H), 0); dm = ImageDraw.Draw(m)
for i in range(fade): dm.line((0, ph.height - fade + i, W, ph.height - fade + i), fill=round(255 * i / fade))
dm.rectangle((0, ph.height, W, H), fill=255); bg.paste(Image.new("RGB", (W, H)), (0, 0), m)
bg = bg.filter(ImageFilter.UnsharpMask(radius=2, percent=60, threshold=2))
bg.save(C / "cover_bg.jpg", quality=95)
T = os.environ.get("COVER", "꽈찌쭈형이 이번 미국 아시안 혐오 반대\n시위에 '끼친 영향'")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(C / "cover_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
im = Image.open(files[0]).convert("RGB")
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
card = Image.open(C / "ig.png").convert("RGB")
CW = int(E("CW", 340)); card = card.resize((CW, round(card.height * CW / card.width)), Image.LANCZOS)
cx, cy = int(E("CX", W - 340 - 48)), int(E("CY", 560))
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx + 10, cy + 18, cx + CW + 10, cy + card.height + 18), radius=24, fill=190)
im.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(22)))
fr = Image.new("RGB", (CW + 12, card.height + 12), (255, 255, 255))
m = Image.new("L", fr.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, fr.width - 1, fr.height - 1), radius=24, fill=255)
fr.paste(card, (6, 6)); im.paste(fr, (cx - 6, cy - 6), m)
im.save(D / "01.jpg", quality=94)
