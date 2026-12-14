"""표지 v3: 인물(누끼+그림자) 오른쪽 + 왼쪽에 본인 발언 자막 장면 카드(인물 뒤). 기준 ningning 구도.
build.py 다음에 실행(cand/cover_bg.jpg 사용). 저장소 루트에서."""
import os, subprocess, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter
from cardnews.render import render
D = Path("media/20261214-leeyh"); C = D / "cand"; W, H = 1080, 1350
E = lambda k, d: float(os.environ.get(k, d))
src = Image.open(C / "cover_bg.jpg").convert("RGB")
ZM = E("ZM", 1.22); per = src.resize((round(W * ZM), round(H * ZM)), Image.LANCZOS)
kx = round(E("KX", -40)); ky = H - per.height + round(E("KY", 60))  # 얼굴 중심 x≈620~
# 배경: 왼쪽 벽 가장자리 색을 늘림(민무늬 벽)
bg = Image.new("RGB", (W, H)); bg.paste(per, (kx, ky))
if kx > 0:
    edge = per.crop((0, 0, kx, per.height)).transpose(Image.FLIP_LEFT_RIGHT); bg.paste(edge, (0, ky))  # 거울로 이어 붙임
mk = C / "per_mask.png"
if not mk.exists() or os.environ.get("REMASK"):
    from rembg import remove, new_session
    remove(src, session=new_session("isnet-general-use"), only_mask=True).save(mk)
pm = Image.new("L", (W, H), 0); pm.paste(Image.open(mk).convert("L").resize(per.size, Image.LANCZOS), (kx, ky))
pm = pm.filter(ImageFilter.MinFilter(5)).filter(ImageFilter.GaussianBlur(1.5))  # 벽 테두리 번짐 제거
# 카드: 영상 속 본인 자막 장면 "이건 사법부 길들이기용"
cp = C / "card_src.png"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "69.2", "-i", str(D / "video/y1.mp4"), "-frames:v", "1",
                "-vf", "crop=700:660:190:600", str(cp)], check=True)
card = Image.open(cp).convert("RGB")
cw = round(E("CW", 440)); card = card.resize((cw, round(card.height * cw / card.width)), Image.LANCZOS)
cx0, cy0 = round(E("CX0", 28)), round(E("CTOP", 560))
cover = bg.copy()
cm = Image.new("L", card.size, 0); ImageDraw.Draw(cm).rounded_rectangle((0, 0, card.width - 1, card.height - 1), radius=20, fill=255)
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx0, cy0 + 14, cx0 + card.width, cy0 + card.height + 14), radius=20, fill=150)
s2 = Image.new("L", (W, H), 0); s2.paste(pm.point(lambda v: int(v * .75)), (18, 14))
cover.paste(Image.new("RGB", (W, H)), (0, 0), s2.filter(ImageFilter.GaussianBlur(22)))
cover.paste(bg, (0, 0), pm)
# 카드는 인물 앞(자막이 어깨에 가리지 않게)
cover.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
cover.paste(card, (cx0, cy0), cm)
cover.save(C / "cover_card_bg.jpg", quality=95)
COVER = os.environ.get("COVER", "경찰대 수석·반부패부 검사 출신\n대법원장 탄핵 '반대' 이유")
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(C / "cover_card_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover_card_bg.jpg")}], str(D / "_r"))
Image.open(files[0]).convert("RGB").save(D / "01.jpg", quality=94); os.remove(files[0]); Path(files[1]).unlink(); (D / "_r").rmdir()
print("ok")
