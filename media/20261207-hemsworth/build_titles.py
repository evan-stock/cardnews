import os, sys
from pathlib import Path
R = Path("/home/claude/cardnews"); sys.path.insert(0, str(R))
from playwright.sync_api._generated import BrowserType
_o = BrowserType.launch
BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
from PIL import Image
D = R / "media/20261207-hemsworth"
T = ["\"제가 비구름 몰고 왔나요?\"\nKBS 기상캐스터 된 '토르'",
     "어제 9시 뉴스 날씨 전한 사람\n'천둥의 신' 토르였다",
     "비 오는 이유 알고 보니\n'토르'가 몰고 왔다"]
fs = []
for i, t in enumerate(T):
    fs.append(render([{"t": t, "b": "", "lay": "one", "image": str(D / "cand/cover_v5_bg.jpg")}], str(D / f"_r{i}"))[0])
ims = []
for n, f in zip("ABC", fs):
    p = D / f"cand/cover_t{n}.jpg"; Path(f).replace(p); ims.append(Image.open(p).resize((540, 675)))
[ (D / f"_r{i}").rmdir() for i in range(3) ]
s = Image.new("RGB", (540 * 3 + 40, 675), (255, 255, 255))
for i, im in enumerate(ims): s.paste(im, (i * 560, 0))
s.save(D / "cand/title_compare.jpg", quality=90)
