"""표지 + 작은 사진 카드(12.15 사용자 '밋밋, 카드 넣을 거 없나'). VAR=wig|score. 저장소 루트에서 실행."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter, ImageFont
from cardnews.render import render
D = Path("media/20261215-missgrand"); C = D / "cand"; W, H = 1080, 1350
E = lambda k, d: float(os.environ.get(k, d))
VAR = os.environ.get("VAR", "wig")  # 최종: BG=cover_v480_bg.jpg CW=300 CX=40 CY=640 (y4 37.3초 세로 원본 프레임, 얼굴이 더 크고 선명)
bg = Image.open(C / os.environ.get("BG", "cover_bg.jpg")).convert("RGB")
if VAR == "wig":
    card = Image.open(C / "gown.jpg").convert("RGB"); card = card.crop((60, 0, 560, 520)); lab = "가발 썼을 때"
else:
    card = Image.open(C / "score_src.png").convert("RGB").crop((0, 870, 1080, 1075)); lab = "민낯 심사 점수"
CW = int(E("CW", 380 if VAR == "wig" else 560)); card = card.resize((CW, round(card.height * CW / card.width)), Image.LANCZOS)
out = f"cover_{VAR}"; bg.save(C / f"{out}_bg.jpg", quality=95)
T = os.environ.get("COVER", "외모 논란 태국 참가자\n세계미인대회 '3등' 한 이유")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(C / f"{out}_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / f"{out}_bg.jpg")}], str(D / "_r"))
bg = Image.open(files[0]).convert("RGB")  # 그라데이션 들어간 표지 위에 카드를 붙인다(12.15 사용자: 카드가 그라데이션에 어두워짐)
cx = int(E("CX", W - CW - 44)); cy = int(E("CY", 64))
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx + 10, cy + 16, cx + CW + 10, cy + card.height + 16), radius=22, fill=170)
bg.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(20)))
fr = Image.new("RGB", (CW + 12, card.height + 12), (255, 255, 255))
m = Image.new("L", fr.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, fr.width - 1, fr.height - 1), radius=22, fill=255)
fr.paste(card, (6, 6)); bg.paste(fr, (cx - 6, cy - 6), m)
bg.save(C / f"{out}.jpg", quality=94)
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
