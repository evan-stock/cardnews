import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
from PIL import Image, ImageDraw, ImageFont
D = Path(__file__).resolve().parent
T = "제한 100km 고속도로에서 199km\n배 아프다던 운전자의 '최후'"
for n in ("03", "04"):
    f = render([{"t": T, "b": "", "lay": "one", "image": str(D / "sc" / f"cover_g{n}.jpg")}], str(D / "_r"))[0]
    can = Image.open(f).convert("RGB"); os.remove(f); d = ImageDraw.Draw(can, "RGBA")
    ft = ImageFont.truetype(str(R / "assets/fonts/Pretendard-ExtraBold.otf"), 62)
    t = '"지금 배가 너무 아파서요"'; tw = d.textlength(t, font=ft); x = (1080 - tw) / 2; y = 835
    d.rounded_rectangle((x - 34, y - 16, x + tw + 34, y + 86), radius=14, fill=(16, 16, 20, 215))
    d.text((x, y), t, font=ft, fill=(255, 255, 255))
    can.save(D / f"cover_ai{n}.jpg", quality=94)
(D / "_r").rmdir()
