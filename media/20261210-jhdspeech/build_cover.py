"""20261210-jhdspeech 표지(lay one) + 마지막 장."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent
slides = [{"t": "헌정사 첫 탄핵소추 대법원장\n\"탄핵 사유 '부당하다'\"", "b": "", "lay": "one", "image": str(D / "src/johuidae_45.jpg")},
          {"t": "\"국민이 공정한 재판 받을 권리\n'위태로워질 수' 있다\"", "b": "이제 헌법재판소가 판단합니다", "image": str(D / "src/plenary.jpg")}]
fs = render(slides, str(D / "_r"))
Path(fs[0]).replace(D / "01.jpg"); Path(fs[1]).replace(D / "06.jpg"); (D / "_r").rmdir()
print("ok")
