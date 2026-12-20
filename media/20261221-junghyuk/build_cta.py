"""20261221-junghyuk 5장 CTA(lay one 마지막 장 = 팔로우 장)."""
import os, sys
from pathlib import Path
R = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(R))
if os.path.exists("/opt/pw-browsers/chromium"):
    from playwright.sync_api._generated import BrowserType
    _o = BrowserType.launch
    BrowserType.launch = lambda self, **k: _o(self, executable_path="/opt/pw-browsers/chromium", **k)
from cardnews.render import render
D = Path(__file__).resolve().parent
slides = [{"t": "x\ny", "b": "", "lay": "one", "shade": 1.02, "image": str(D / "cand/cover_bg.jpg")},
          {"t": "방송 중 '아찔한 말실수'\n떠오르는 친구에게 보내주세요", "b": "팔로우하면 매일 화제 소식을 먼저 받아보실 수 있습니다", "lay": "one", "image": str(D / "cand/cover_bg.jpg")}]
f = render(slides, str(D / "_r"))
Path(f[1]).replace(D / "05.jpg"); Path(f[0]).unlink(); (D / "_r").rmdir()
print("ok")
