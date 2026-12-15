"""표지: 연세대 언더우드관(위키미디어 공용, 퍼블릭 도메인) + lay one(shade 1.02) + 에타 글 카드(렌더 뒤 붙임). 마지막 장 CTA. 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter
from cardnews.render import render
D = Path("media/20261216-yonsei-ai"); C = D / "cand"; W, H = 1080, 1350
E = lambda k, d: float(os.environ.get(k, d))
g = Image.open(D / "video/img1.jpg").convert("RGB")
cw = round(g.height * 4 / 5); cx = int(E("GX", 993))
bg = g.crop((cx - cw // 2, 0, cx + cw // 2, g.height)).resize((W, H), Image.LANCZOS)
bg.save(C / "cover_bg.jpg", quality=95)
T = os.environ.get("COVER", "연세대 1학년 기말 마지막 문제\n'맞히면 AI' 의심받은 이유")
CTA = os.environ.get("CTA", "AI로 맞힌 정답은\n'내 실력'이 아니다")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(C / "cover_bg.jpg")},
                {"t": CTA, "b": "시험·입시 AI 커닝 소식, 이어서 전해드릴게요", "image": str(C / "cover_bg.jpg")}], str(D / "_r"))
cov = Image.open(files[0]).convert("RGB")
card = Image.open(D / "src/c1.png").convert("RGB").crop((0, 0, 1372, int(E("CB", 420))))
CW = int(E("CW", 900)); card = card.resize((CW, round(card.height * CW / card.width)), Image.LANCZOS)
x0, y0 = (W - CW) // 2, int(E("CTOP", 700))
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((x0, y0 + 16, x0 + CW, y0 + card.height + 16), radius=24, fill=190)
cov.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(22)))
m = Image.new("L", card.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, card.width - 1, card.height - 1), radius=24, fill=255)
cov.paste(card, (x0, y0), m)
cov.save(D / "01.jpg", quality=94)
Image.open(files[-1]).convert("RGB").save(D / "09.jpg", quality=94)
for f in files: os.remove(f)
(D / "_r").rmdir()
