import os, sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFilter
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
from playwright.sync_api._generated import BrowserType
_o = BrowserType.launch
BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path("media/20261210-pdcheat2")
cap = Image.open(D / "video/v5.jpg").convert("RGB").crop((250, 20, 1010, 400))
CW = 760; cap = cap.resize((CW, round(CW * cap.height / cap.width)), Image.LANCZOS)
def rr(im, r):
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).rounded_rectangle((0, 0, *im.size), r, fill=255); return m
def compose(bgf, out, y=330):
    bg = Image.open(bgf).convert("RGB").resize((1080, 1350), Image.LANCZOS)
    b = 6; card = Image.new("RGB", (cap.width + 2*b, cap.height + 2*b), (255, 255, 255)); card.paste(cap, (b, b))
    x = (1080 - card.width) // 2
    sh = Image.new("RGBA", bg.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((x+10, y+24, x+card.width+10, y+card.height+24), 26, fill=(0, 0, 0, 170))
    bg = Image.alpha_composite(bg.convert("RGBA"), sh.filter(ImageFilter.GaussianBlur(22))).convert("RGB")
    bg.paste(card, (x, y), rr(card, 26)); bg.save(out, quality=95); return str(out)
T = "ACT 부정행위 걸린 고위공직자 자녀\nPD에게 보낸 '막말 카톡'"
for k in ("1", "2"):
    im = compose(D / f"cand/pdcheat2_bg{k}.jpg", D / f"cand/aibg{k}.jpg")
    f = render([{"t": T, "b": "", "lay": "one", "image": im}], str(D / "_r"))[0]
    Path(f).replace(D / f"cand/coverAI{k}.jpg"); (D / "_r").rmdir()
s = Image.new("RGB", (540 * 2 + 20, 675), "white")
for i, k in enumerate("12"): s.paste(Image.open(D / f"cand/coverAI{k}.jpg").resize((540, 675)), (i * 560, 0))
s.save(D / "cover_ai_compare.jpg", quality=88)
