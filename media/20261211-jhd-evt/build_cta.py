import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent
f = render([{"t": "재판 중 출마는 괜찮고\n'파기환송'은 탄핵 사유?", "b": "이제 헌법재판소가 판단합니다", "lay": "one", "image": str(D / "src/robe_top.jpg")},
            {"t": "재판 중 출마는 괜찮고\n'파기환송'은 탄핵 사유?", "b": "이제 헌법재판소가 판단합니다", "image": str(D / "src/robe_top.jpg")}], str(D / "_r"))
Path(f[1]).replace(D / "v3/06.jpg"); Path(f[0]).unlink(); (D / "_r").rmdir(); print("ok")
