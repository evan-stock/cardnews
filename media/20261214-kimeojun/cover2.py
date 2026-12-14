"""표지 v2(사용자 12.14 준 김어준 사진): 사진 3배 확대 꽉 + 누끼 그림자 + 이순채 영상 캡처 카드(인물 뒤). 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter
from cardnews.render import render
D = Path("media/20261214-kimeojun"); C = D / "cand"; W, H = 1080, 1350
src = Image.open(C / os.environ.get("KIMSRC", "gemini_up.png")).convert("RGB")
k = float(os.environ.get("K", 1.6)); kim = src.resize((round(src.width * k), round(src.height * k)), Image.LANCZOS)
kim = kim.filter(ImageFilter.UnsharpMask(radius=3, percent=60, threshold=2))
kx, ky = int(os.environ.get("KX", -144)), int(os.environ.get("KY", -570))
base = Image.new("RGB", (W, H)); base.paste(kim, (kx, ky))
if ky + kim.height < H:  # 아래 빈 곳은 마지막 줄을 늘려 채움(어두운 제목 자리)
    row = kim.crop((0, kim.height - 4, kim.width, kim.height)).resize((kim.width, H - ky - kim.height + 4))
    base.paste(row, (kx, ky + kim.height - 4))
mk = C / "kim_user_mask.png"
if not mk.exists() or os.environ.get("REMASK"):
    from rembg import remove, new_session
    remove(base, session=new_session(os.environ.get("SEG", "u2net_human_seg")), only_mask=True).save(mk)
pm = Image.open(mk).convert("L").filter(ImageFilter.GaussianBlur(1.5))
cover = base.copy()
card = Image.open(C / "toastcard.png").convert("RGB")
cw = int(os.environ.get("CW", 500)); card = card.resize((cw, round(card.height * cw / card.width)), Image.LANCZOS)
cx0, cy0 = int(os.environ.get("CX0", 24)), int(os.environ.get("CTOP", 560))
cm = Image.new("L", card.size, 0); ImageDraw.Draw(cm).rounded_rectangle((0, 0, card.width - 1, card.height - 1), radius=22, fill=255)
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx0, cy0 + 14, cx0 + card.width, cy0 + card.height + 14), radius=22, fill=170)
cover.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
cover.paste(card, (cx0, cy0), cm)
s2 = Image.new("L", (W, H), 0); s2.paste(pm.point(lambda v: int(v * .75)), (18, 14))
cover.paste(Image.new("RGB", (W, H)), (0, 0), s2.filter(ImageFilter.GaussianBlur(22)))
cover.paste(base, (0, 0), pm)
cover.save(C / "cover_bg2.jpg", quality=95)
COVER = os.environ.get("COVER", "김어준이 본 이순채 인기\n\"'노동을 안 해본' 세대여서\"")
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(C / "cover_bg2.jpg"), "shade": float(os.environ.get("SHADE", 0.72)), "shade_top": 0.55},
                {"t": "x", "b": "", "image": str(C / "cover_bg2.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94); os.remove(files[0]); Path(files[1]).unlink(); (D / "_r").rmdir()
ims = [Image.open(D / f"{i:02d}.jpg") for i in range(1, 8)]
sheet = Image.new("RGB", (4 * 405, 2 * 506), "white")
for i, im in enumerate(ims): sheet.paste(im.resize((405, 506)), ((i % 4) * 405, (i // 4) * 506))
sheet.save(D / "all.jpg", quality=85); print("ok")
