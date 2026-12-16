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
bg.save(C / "cover2_bg.jpg", quality=95)
T = os.environ.get("T", "'백인 아기 인형' 꼬챙이에 꿴 연극\n머스크 \"누가 돈 댔냐\"")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(C / "cover2_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / "cover2_bg.jpg")}], str(D / "_r"))
out = Image.open(files[0]).convert("RGB")
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
card = Image.open(C / "cap_pe.png").convert("RGB")
CW = int(E("CW", 500)); card = card.resize((CW, round(card.height * CW / card.width)), Image.LANCZOS)
cx, cy = int(E("CX", 60)), int(E("CY", 110))
cm = Image.new("L", card.size, 0); ImageDraw.Draw(cm).rounded_rectangle((0, 0, CW - 1, card.height - 1), 22, fill=255)
bd = Image.new("RGB", (CW + 6, card.height + 6), (90, 92, 98)); bm = Image.new("L", bd.size, 0)
ImageDraw.Draw(bm).rounded_rectangle((0, 0, bd.width - 1, bd.height - 1), 24, fill=255)
out.paste(bd, (cx - 3, cy - 3), bm); out.paste(card, (cx, cy), cm)
out.save(D / "01.jpg", quality=94); print("ok")
