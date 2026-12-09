"""20261210-jiseongo 표지 v3 (사용자 12.10: todopick 표지처럼 신상공개 인물 정가운데·누끼 자연스럽게·AI 화질 업·유튜브 자료화면은 인물 위로).
인물: 연합뉴스 경찰 공개 사진 → gemini 화질 업(cand/mug_hq.jpg). 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter, ImageEnhance
from cardnews.render import render
D = Path("media/20261210-jiseongo"); C = D / "cand"; O = D / "v2"
W, H = 1080, 1350
src = Image.open(C / "mug_hq.jpg").convert("RGB")  # 1856x2304
CW_ = int(os.environ.get("CROPW", 1420)); X0 = (src.width - CW_) // 2; Y0 = int(os.environ.get("Y0", 330))
base = src.crop((X0, Y0, X0 + CW_, Y0 + round(CW_ * 1.25))).resize((W, H), Image.LANCZOS)
mp = C / "hq_mask.png"
if not mp.exists():
    from rembg import remove, new_session
    remove(base, session=new_session("isnet-general-use"), only_mask=True).save(mp)
mk = Image.open(mp).convert("L").point(lambda v: 255 if v > 190 else (0 if v < 120 else v)).filter(ImageFilter.GaussianBlur(1.0))
# 배경은 원래 벽 톤, 살짝 어둡게 → 인물 뒤 은은한 그림자 → 인물
bg = ImageEnhance.Brightness(base).enhance(0.88)
sh = Image.new("L", (W, H), 0); sh.paste(mk, (16, 22))
bg.paste(Image.new("RGB", (W, H), (20, 20, 22)), (0, 0), sh.filter(ImageFilter.GaussianBlur(30)).point(lambda v: int(v * 0.55)))
bg.paste(base, (0, 0), mk)
# 자료화면 카드: 인물 앞, 왼쪽 아래 가슴 높이
card = Image.open(C / "f" / "f27.png").convert("RGB").crop((230, 60, 950, 560))
cw = int(os.environ.get("CW", 430)); card = card.resize((cw, round(card.height * cw / card.width)), Image.LANCZOS)
cx, cy = int(os.environ.get("CX", 60)), int(os.environ.get("CY", 610))
csh = Image.new("L", (W, H), 0); ImageDraw.Draw(csh).rectangle((cx + 8, cy + 12, cx + cw + 8, cy + card.height + 12), fill=150)
bg.paste(Image.new("RGB", (W, H)), (0, 0), csh.filter(ImageFilter.GaussianBlur(16)))
bg.paste(card, (cx, cy))
bg.save(C / "cover_bg3.jpg", quality=95)
COVER = os.environ.get("COVER", "구독자 10만 복싱 유튜버가\n'61만 원'에 살인마 된 이유")
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(C / "cover_bg3.jpg"), "shade": float(os.environ.get("SHADE", 0.75)), "shade_top": 0.2},
                {"t": "x", "b": "", "image": str(C / "cover_bg3.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(O / "01.jpg", quality=94)
for f in files: os.remove(f)
(D / "_r").rmdir()
ims = [Image.open(O / f"{k:02d}.jpg") for k in range(1, 12)]
sheet = Image.new("RGB", (6 * 360, 2 * 450), "white")
for k, im in enumerate(ims): sheet.paste(im.resize((360, 450)), ((k % 6) * 360, (k // 6) * 450))
sheet.save(O / "all.jpg", quality=85)
print("ok")
