import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent; S = D.parent / "src"
slides = [{"t": "헌정사 첫 대법원장 탄핵\n조희대 \"사유 '부당하다'\"", "b": "", "lay": "one", "image": str(S / "johuidae_45.jpg")}]
fs = render(slides, str(D / "_r"))
Path(fs[0]).replace(D / "01.jpg"); (D / "_r").rmdir()
