"""20261214-ahnlab: 보안주 급등으로 안철수 안랩 주식 가치 급증. 김남국(20261125-kimnamguk) 틀: 표지(lay one) + 재산 캡처 1장(raw).
표지 = 안철수 누끼(오른쪽, 그림자) + 안랩 주가 캡처 카드(왼쪽, 인물 뒤). 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter
from cardnews.render import render
D = Path("media/20261214-ahnlab"); C = D / "cand"
W, H = 1080, 1350
E = lambda k, v: type(v)(os.environ.get(k, v))

# --- 표지 배경 + 인물 ---
src = Image.open(C / "ahn_newsis.jpg").convert("RGB").crop((0, 0, 720, 930))  # 아래 명패·뉴시스 표시 잘라냄
kw = round(W * E("ZM", 1.25)); per = src.resize((kw, round(src.height * kw / src.width)), Image.LANCZOS)
bg = src.crop((470, 0, 720, 120)).resize((W, H)).filter(ImageFilter.GaussianBlur(30))
kx = W - per.width + E("KX", 330); ky = H - per.height + E("KY", 60)
base = bg.copy(); base.paste(per, (kx, ky))
mk = C / "per_mask.png"
if not mk.exists() or os.environ.get("REMASK"):
    from rembg import remove, new_session
    remove(src, session=new_session(os.environ.get("SEG", "u2net_human_seg")), only_mask=True).save(mk)
pm = Image.new("L", (W, H), 0); pm.paste(Image.open(mk).convert("L").resize(per.size, Image.LANCZOS), (kx, ky))
pm = pm.filter(ImageFilter.GaussianBlur(1.2))
cover = bg.copy()

# --- 안랩 주가 카드(사용자 캡처에서 오려냄) ---
cap = Image.open(C / "user_capture.png").convert("RGB")
card = cap.crop((606, 608, 1238, 1002))
cw = E("CW", 520); card = card.resize((cw, round(card.height * cw / card.width)), Image.LANCZOS)
cx0, cy0 = E("CX0", 30), E("CTOP", 430)
cm = Image.new("L", card.size, 0); ImageDraw.Draw(cm).rounded_rectangle((0, 0, card.width - 1, card.height - 1), radius=22, fill=255)
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx0, cy0 + 14, cx0 + card.width, cy0 + card.height + 14), radius=22, fill=150)
cover.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
cover.paste(card, (cx0, cy0), cm)
shp = pm.point(lambda v: int(v * .6)); s2 = Image.new("L", (W, H), 0); s2.paste(shp, (-18, 14))
cover.paste(Image.new("RGB", (W, H)), (0, 0), s2.filter(ImageFilter.GaussianBlur(22)))
cover.paste(base, (0, 0), pm)
cover.save(C / "cover_bg.jpg", quality=95)

# --- 2장: 재산 캡처를 4:5 흰 바탕에 그대로 ---
c2 = Image.new("RGB", (W, H), "white")
im = cap.resize((W, round(cap.height * W / cap.width)), Image.LANCZOS)
c2.paste(im, (0, (H - im.height) // 2)); c2.save(C / "c02.jpg", quality=95)

COVERS = {"A": "보안주 폭등으로\n주식 '4배' 넘게 뛴 국회의원", "B": "보안주 폭등으로\n주식만 '5천억' 된 국회의원"}
for k, t in COVERS.items():
    files = render([{"t": t, "b": "", "lay": "one", "image": str(C / "cover_bg.jpg"), "shade": E("SHADE", 0.45), "shade_top": 0.6},
                    {"t": "", "b": "", "raw": True, "image": str(C / "c02.jpg")}], str(D / "_r"))
    Image.open(files[0]).convert("RGB").save(D / f"cover_{k}.jpg", quality=94)
    Image.open(files[1]).convert("RGB").save(D / "02.jpg", quality=94)
    for f in files: os.remove(f)
(D / "_r").rmdir()
Image.open(D / "cover_A.jpg").save(D / "01.jpg", quality=94)
sheet = Image.new("RGB", (3 * 540, 675), "white")
for i, p in enumerate(["cover_A.jpg", "cover_B.jpg", "02.jpg"]):
    sheet.paste(Image.open(D / p).resize((540, 675)), (i * 540, 0))
sheet.save(D / "all.jpg", quality=85)
print("ok")
