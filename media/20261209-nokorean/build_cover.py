"""20261209-nokorean 표지: 채널A 뉴스A(12.02) 안내문 장면(로고·자막 잘라냄)을 위에 꽉 + 아래 페이드."""
import os, sys
from pathlib import Path
from PIL import Image
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent
W, H = 1080, 1350
im = Image.open(D / "src/sign.jpg").convert("RGB").crop((425, 125, 1545, 1080))
im = im.resize((W, round(im.height * W / im.width)), Image.LANCZOS)
base = Image.new("RGB", (W, H), (0, 0, 0)); base.paste(im, (0, 0))
fade = 200; top = im.height - fade
m = Image.new("L", (W, H), 0)
for y in range(top, H):
    v = min(255, int(255 * ((y - top) / fade) ** 1.2)); m.paste(v, (0, y, W, y + 1))
base.paste(Image.new("RGB", (W, H)), (0, 0), m)
base.save(D / "src/cover_bg.jpg", quality=95)
t = os.environ.get("T", "'중국인 금지' 카페는 떼게 하더니\n한국인 금지엔 '제재 못 해'")
f = render([{"t": t, "b": "", "lay": "one", "image": str(D / "src/cover_bg.jpg")}], str(D / "_r"))[0]
Path(f).replace(D / "01.jpg"); (D / "_r").rmdir()
print("ok")
