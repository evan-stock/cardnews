"""표지 v2(12.16 사용자 '표지가 심심해'): 배경 3안 + 원글 핵심 문장(한글 번역) 캡처 카드. 저장소 루트에서 실행. BGV=a|b|c"""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from PIL import Image, ImageDraw, ImageFilter, ImageOps
from cardnews.render import render
D = Path("media/20261215-hanja"); V = D / "video"; C = D / "cand"; W, H = 1080, 1350
BGV = os.environ.get("BGV", "a")
if BGV == "a":
    bg = Image.open(C / "cover_bg.jpg").convert("RGB")
elif BGV == "b":
    bg = ImageOps.fit(Image.open(V / "p1_3.jpg").convert("RGB"), (W, H), centering=(0.5, 0.3))
else:  # 안내판 4장 모자이크
    t = [Image.open(V / f).convert("RGB") for f in ("p1_1.jpg", "p1_2.jpg", "p1_4.jpg", "p1_5.jpg")]
    bg = Image.new("RGB", (W, H))
    for i, im in enumerate(t):
        bg.paste(ImageOps.fit(im, (W // 2, H // 2)), ((i % 2) * (W // 2), (i // 2) * (H // 2)))
bg.save(C / f"cover2_{BGV}_bg.jpg", quality=95)
T = os.environ.get("COVER", "한국인들은 한자를 버리지 않았다\n한자를 버린건 '일본'이다")
files = render([{"t": T, "b": "", "lay": "one", "shade": 1.02, "image": str(C / f"cover2_{BGV}_bg.jpg")},
                {"t": "x", "b": "", "image": str(C / f"cover2_{BGV}_bg.jpg")}], str(D / "_r"))
out = Image.open(files[0]).convert("RGB")
for f_ in files: os.remove(f_)
(D / "_r").rmdir()
# 카드: 원글 머리(작성자) + 마지막 두 문단(크롬 한글 번역)
p = Image.open(C / "post_ko.png").convert("RGB")
head, body = p.crop((0, 0, 900, 92)), p.crop((0, 1000, 900, 1162))
card = Image.new("RGB", (900, 92 + 14 + 162), (0, 0, 0)); card.paste(head, (0, 0)); card.paste(body, (0, 106))
dd = ImageDraw.Draw(card)  # 핵심 대목 노란 밑줄
dd.line((24, 106 + 38, 805, 106 + 38), fill=(255, 216, 77), width=4)
dd.line((24, 106 + 108, 456, 106 + 108), fill=(255, 216, 77), width=4)
CW = int(os.environ.get("CW", 980)); card = card.resize((CW, round(card.height * CW / card.width)), Image.LANCZOS)
cx, cy = (W - CW) // 2, int(os.environ.get("CY", 610))
sh = Image.new("L", (W, H), 0); ImageDraw.Draw(sh).rounded_rectangle((cx + 8, cy + 18, cx + CW + 8, cy + card.height + 18), 24, fill=200)
out.paste(Image.new("RGB", (W, H)), (0, 0), sh.filter(ImageFilter.GaussianBlur(22)))
m = Image.new("L", card.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, CW - 1, card.height - 1), 24, fill=255)
out.paste(card, (cx, cy), m)
ImageDraw.Draw(out).rounded_rectangle((cx, cy, cx + CW - 1, cy + card.height - 1), 24, outline=(80, 84, 92), width=2)
out.save(C / f"cover2_{BGV}.jpg", quality=94)
print(C / f"cover2_{BGV}.jpg")
