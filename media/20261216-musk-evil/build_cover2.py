"""표지 v2(12.16 사용자 '두 번째 장 사진으로만'): 공연 사진(인형 꼬챙이) 한 장 + 왼쪽 위 머스크 'Pure evil' 답글 카드 + lay one(shade 1.02). 카드는 렌더 뒤에 붙여 그라데이션에 안 어두워지게."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw
from cardnews.render import render
D = Path("media/20261216-musk-evil"); C = D / "cand"; W, H = 1080, 1350
E = lambda k, d: float(os.environ.get(k, d))
p = Image.open(C / "play1.png").convert("RGB")
PS = E("PS", 1.0); p = p.resize((round(p.width * PS), round(p.height * PS)), Image.LANCZOS)
bg = Image.new("RGB", (W, H), (0, 0, 0)); bg.paste(p, (int(E("PX", -150)), int(E("PY", 250))))
import numpy as np
py0 = int(E("PY", 250)); bot = py0 + p.height; a = np.array(bg).astype(np.float32)
g = np.clip((bot - np.arange(H)) / 180, 0, 1)[:, None, None]; bg = Image.fromarray((a * g).astype(np.uint8))  # 사진 아래 끝 경계 없애기
bg.save(C / "cover2_bg.jpg", quality=95)
T = os.environ.get("T", "'백인 혐오' 논란 터진 프랑스 연극\n\"인종 바뀌었으면 '체포감'\"")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(C / "cover2_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover2_bg.jpg")}], str(D / "_r"))
out = Image.open(files[0]).convert("RGB")
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
card = Image.open(C / "cap_pe.png").convert("RGB")
CW = int(E("CW", 520)); card = card.resize((CW, round(card.height * CW / card.width)), Image.LANCZOS)
cx, cy = int(E("CX", 50)), int(E("CY", 405))
cm = Image.new("L", card.size, 0); ImageDraw.Draw(cm).rounded_rectangle((0, 0, CW - 1, card.height - 1), 22, fill=255)
bd = Image.new("RGB", (CW + 6, card.height + 6), (90, 92, 98)); bm = Image.new("L", bd.size, 0)
ImageDraw.Draw(bm).rounded_rectangle((0, 0, bd.width - 1, bd.height - 1), 24, fill=255)
base = out.copy()
out.paste(bd, (cx - 3, cy - 3), bm); out.paste(card, (cx, cy), cm)
# 사용자 12.16: 인형·배우 누끼를 따서 카드 위로 살짝 올라오게
mp = C / "cover2_mask.png"
if not mp.exists():
    from rembg import remove, new_session
    remove(Image.open(C / "cover2_bg.jpg").convert("RGB"), session=new_session("isnet-general-use"), only_mask=True).save(mp)
from PIL import ImageFilter
pm = Image.open(mp).convert("L").filter(ImageFilter.GaussianBlur(1.2))
sh = Image.new("L", (W, H), 0); sh.paste(pm.point(lambda v: int(v * 0.6)), (0, -10))
sh = Image.composite(sh, Image.new("L", (W, H), 0), Image.new("L", (W, H), 0).point(lambda v: 0))
out.paste(Image.new("RGB", (W, H)), (0, 0), Image.fromarray(__import__("numpy").minimum(__import__("numpy").array(sh.filter(ImageFilter.GaussianBlur(16))), 255).astype("uint8")))
out.paste(base, (0, 0), pm)
out.save(D / "01.jpg", quality=94); print("ok")
