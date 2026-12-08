"""20261208-dongbuk 표지·CTA (1번 lay one)."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent
COVER = "분홍 한복 입고 한국어로 시작한 中 영상\n\"'한복이 아닙니다'\""
CTA = "한복은 '한국 옷'입니다\n이름부터 바꾸는 문화공정, 그냥 두면 안 됩니다"
files = render([{"t": COVER, "b": "", "lay": "one", "image": str(D / "sc" / "cover_bg.png")},
                {"t": CTA, "b": "", "image": str(D / "sc" / "cover_bg.png")}], str(D / "_r"))
Path(files[0]).replace(D / "01.jpg"); Path(files[1]).replace(D / "09.jpg"); (D / "_r").rmdir()
