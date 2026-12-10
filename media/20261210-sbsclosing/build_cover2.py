"""20261210-sbsclosing 표지 v2: 사용자 지정 인용 제목."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent
img = str(D / "src/cover_anchor_up.jpg")
covers = {
 "D": "대법원장 탄핵 날 SBS 8뉴스 클로징\n\"탄핵을 거듭하는 동안\n우리는 '무엇을 얻었나'\"",
 "E": "대법원장 탄핵 날 SBS 앵커\n\"탄핵 거듭하는 동안 '무엇을 얻었나'\"",
 "F": "대법원장 탄핵 날 SBS 8뉴스 클로징\n\"탄핵 거듭하며 '무엇을 얻었나'\"",
 "H": "대법원장 탄핵 날 SBS 클로징\n\"탄핵으로 '무엇을 얻었나'\"",
}
for k, t in covers.items():
    fs = render([{"t": t, "b": "", "lay": "one", "image": img}], str(D / "_r"))
    Path(fs[0]).replace(D / f"cover_{k}.jpg")
    for f in (D / "_r").glob("*"): f.unlink()
    (D / "_r").rmdir()
print("ok")
