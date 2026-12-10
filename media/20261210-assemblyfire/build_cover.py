"""20261210-assemblyfire 표지(lay one) + 마지막 장."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent
slides = [{"t": "조희대 탄핵 표결 몇 시간 전\n국회 정문 앞 '벌어진 일'", "b": "", "lay": "one", "image": str(D / "src/scene_45.jpg")},
          {"t": "조희대 \"소추 사유 부당\"\n이제 '헌재'가 판단합니다", "b": "힘든 마음은 혼자 견디지 마세요 · 자살예방상담전화 109", "image": str(D / "src/johuidae_45.jpg")}]
fs = render(slides, str(D / "_r"))
Path(fs[0]).replace(D / "01.jpg"); Path(fs[1]).replace(D / "05.jpg"); (D / "_r").rmdir()
print("ok")
