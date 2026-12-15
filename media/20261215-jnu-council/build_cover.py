"""표지: 전남대 정문 사진(위키미디어 공용) + 에타 '나가주세요' 글 제목 캡처 카드 + lay one 제목. 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter
from cardnews.render import render
D = Path("media/20261215-jnu-council"); C = D / "cand"; W, H = 1080, 1350
E = lambda k, d: float(os.environ.get(k, d))
g = Image.open(D / "video/img1.jpg").convert("RGB")
cx = int(E("GX", 2300)); cw = int(g.height * 4 / 5)
bg = g.crop((cx - cw // 2, 0, cx + cw // 2, g.height)).resize((W, H), Image.LANCZOS)
card = Image.open(D / "video/v4.jpg").convert("RGB").crop((20, 318, 1260, 560))
CW = int(E("CW", 960)); card = card.resize((CW, round(card.height * CW / card.width)), Image.LANCZOS)
x0, y0 = (W - CW) // 2, int(E("CTOP", 690))
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 16, x0 + CW, y0 + card.height + 16), radius=24, fill=170)
bg.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(22)))
m = Image.new("L", card.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, card.width - 1, card.height - 1), radius=24, fill=255)
bg.paste(card, (x0, y0), m)
bg.save(C / "cover_bg.jpg", quality=95)
T = os.environ.get("COVER", "총학 직인 찍고 혼자 '탄핵 찬성' 성명\n전남대 에타 '뒤집힌' 이유")
CTA = os.environ.get("CTA", "학생 대표 직인은\n'2만 학우'의 이름이다")
files = render([{"t": T, "b": "", "lay": "one", "shade": 0.6, "image": str(C / "cover_bg.jpg")},
                {"t": CTA, "b": "학교 안 논란, 다음에도 이어서 전해드릴게요", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
print(files)
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94)
Image.open(files[-1]).convert("RGB").save(D / "08.jpg", quality=94)
for f in files: os.remove(f)
(D / "_r").rmdir()
ims = [Image.open(D / f"{k:02d}.jpg") for k in range(1, 9)]
s = Image.new("RGB", (4 * 405, 2 * 506), "white")
for k, im in enumerate(ims): s.paste(im.resize((405, 506)), ((k % 4) * 405, (k // 4) * 506))
s.save(D / "all.jpg", quality=85)
