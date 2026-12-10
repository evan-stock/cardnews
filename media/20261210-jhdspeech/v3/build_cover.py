import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[3]; sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent; S = D.parent / "src"
slides = [{"t": "조희대 직무정지 그 후\n대법원에 '벌어질 일'", "b": "", "lay": "one", "image": str(S / "johuidae_45.jpg")}]
fs = render(slides, str(D / "_r"))
Path(fs[0]).replace(D / "01.jpg"); (D / "_r").rmdir()
fs = render([{"t": "헌재 결론까지\n최장 '180일'", "b": "결론 나오면 이어서 정리해 올립니다", "image": str(S / "plenary.jpg")}], str(D / "_r"))
Path(fs[0]).replace(D / "07.jpg"); (D / "_r").rmdir()
