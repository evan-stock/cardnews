import os, sys
from pathlib import Path
from PIL import Image
R = Path(__file__).resolve().parents[2]; os.chdir(R); sys.path.insert(0, str(R))
from playwright.sync_api._generated import BrowserType
_o = BrowserType.launch
BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path("media/20261210-pdcheat2"); V = D / "video"
def P(f, y0, y1):
    im = Image.open(V / f).convert("RGB").crop((0, y0, Image.open(V / f).width, y1))
    return im.resize((1080, round(1080 * im.height / im.width)), Image.LANCZOS)
def bg(panels, name):
    c = Image.new("RGB", (1080, 1350), (8, 8, 10)); y = 0
    for p in panels: c.paste(p, (0, y)); y += p.height
    c.save(D / f"cand/{name}.jpg", quality=95); return str(D / f"cand/{name}.jpg")
C = {
 "A": (bg([P("v5.jpg", 0, 580), P("v6.jpg", 0, 450)], "bgA"), "PD수첩 연락 받은 부정행위 학생\n\"대학 어디 나왔어?\""),
 "B": (bg([P("v2.jpg", 280, 860), P("v7.jpg", 436, 780)], "bgB"), "교장 매수 텔레그램까지 공개\n\"제발 얘네부터 파세요\""),
 "C": (bg([P("v4.jpg", 0, 580), P("v7.jpg", 0, 436)], "bgC"), "ACT 부정행위 걸린 고위공직자 자녀\nPD에게 보낸 '막말 카톡'"),
}
for k, (im, t) in C.items():
    f = render([{"t": t, "b": "", "lay": "one", "image": im}], str(D / "_r"))[0]
    Path(f).replace(D / f"cand/cover{k}.jpg"); (D / "_r").rmdir()
s = Image.new("RGB", (540 * 3 + 40, 675), "white")
for i, k in enumerate(C): s.paste(Image.open(D / f"cand/cover{k}.jpg").resize((540, 675)), (i * 560, 0))
s.save(D / "cover_compare.jpg", quality=88)
