"""20261207-speed199 표지 (1번 lay one). CTA 없음."""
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
T = "제한 100km 고속도로에서 199km\n배 아프다던 운전자의 '최후'"
files = render([{"t": T, "b": "", "lay": "one", "image": str(D / "sc" / "cover_bg2.jpg")}], str(D / "_r"))
Path(files[0]).replace(D / "01.jpg"); (D / "_r").rmdir()
