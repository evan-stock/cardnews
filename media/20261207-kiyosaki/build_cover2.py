import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent; C = D / "cand"
T = {"1": "'폭락 때 파는 건 가난한 사람'이라더니\n부자아빠, 비트코인 '오락가락'",
     "2": "'더 산다'→'다 팔았다'→'또 산다'\n부자아빠의 '오락가락' 비트코인"}
jobs = [(bg, t) for bg in "AB" for t in "12"]
for bg, t in jobs:
    f = render([{"t": T[t], "b": "", "lay": "one", "image": str(C / f"cutcover_{bg}.jpg")}], str(D / "_r"))[0]
    Path(f).replace(C / f"cover2_{bg}{t}.jpg")
(D / "_r").rmdir()
